"""Step 2: turn raw printed rows into typed catalog values, keeping provenance.

Rules are deliberately explicit (regexes + a schema), never an ML model:
the same PDF always produces the same catalog, and every value can be traced
back to the exact (file, page, row, printed text) it came from.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .extract import RawDatasheet
from .schema import ATTRIBUTE_MAP, Field

DASH = r"[–—\-~]"            # en dash, em dash, hyphen, tilde all used as range separators
NUM = r"-?\d[\d,]*(?:\.\d+)?"


def to_number(s: str) -> float | int:
    v = float(s.replace(",", ""))
    return int(v) if v.is_integer() else v


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


@dataclass
class Parsed:
    value: object = None
    vmin: float | None = None
    vmax: float | None = None
    parts: tuple = ()
    unit: str = ""
    status: str = "ok"


def parse_value(raw: str, f: Field) -> Parsed:
    """Parse one printed value according to the field kind. Never raises."""
    s = raw.strip()
    if f.kind == "bool":
        if s.lower() in ("yes", "true", "y"):
            return Parsed(True)
        if s.lower() in ("no", "false", "n"):
            return Parsed(False)
        return Parsed(s, status="unparsed: expected Yes/No")

    if f.kind == "range":
        m = re.fullmatch(rf"({NUM})\s*{DASH}\s*({NUM})\s*([A-Za-z]+)", s)
        if not m:
            return Parsed(s, status="unparsed: expected 'min–max unit'")
        lo, hi, unit = to_number(m[1]), to_number(m[2]), m[3]
        st = "ok" if unit == f.unit else f"unit-mismatch: got {unit}, expected {f.unit}"
        return Parsed(s, lo, hi, unit=unit, status=st)

    if f.kind == "temp":
        m = re.fullmatch(rf"({NUM})\s*°?\s*C", s)
        if not m:
            return Parsed(s, status="unparsed: expected '<n> °C'")
        return Parsed(to_number(m[1]), unit="°C")

    if f.kind == "dims":
        m = re.fullmatch(rf"({NUM})\s*[×xX]\s*({NUM})\s*[×xX]\s*({NUM})\s*mm", s)
        if not m:
            return Parsed(s, status="unparsed: expected 'a × b × c mm'")
        return Parsed(s, parts=tuple(to_number(m[i]) for i in (1, 2, 3)), unit="mm")

    if f.kind == "speed":
        m = re.fullmatch(rf"({NUM})\s*(GbE|G|Gbps|Gb/s)", s)
        if not m:
            return Parsed(s, status="unparsed: expected '<n>GbE'")
        return Parsed(to_number(m[1]), unit="Gbps")

    if f.kind == "number":
        m = re.fullmatch(rf"({NUM})\s*(.*)", s)
        if not m:
            return Parsed(s, status="unparsed: expected a number")
        unit = m[2].strip()
        if f.unit and unit and unit != f.unit:
            return Parsed(s, status=f"unit-mismatch: got {unit}, expected {f.unit}")
        if not f.unit and unit:
            return Parsed(s, status=f"unexpected-unit: {unit}")
        return Parsed(to_number(m[1]), unit=f.unit)

    if f.kind == "list":
        items = [i.strip() for i in re.split(r",\s*", s) if i.strip()]
        return Parsed(", ".join(items))

    return Parsed(s)  # text


def wide_columns(f: Field) -> list[str]:
    """The wide-sheet columns a field expands into."""
    if f.kind == "range":
        return [f"{f.column}_min", f"{f.column}_max"]
    if f.kind == "dims":
        return [f.column, f"{f.column}_a", f"{f.column}_b", f"{f.column}_c"]
    return [f.column]


@dataclass
class Provenance:
    source_file: str
    page: int | None
    row: int | None
    attribute: str
    raw: str
    method: str
    status: str


@dataclass
class Product:
    source_file: str
    values: dict = field(default_factory=dict)        # wide column -> value
    prov: dict = field(default_factory=dict)          # wide column -> Provenance
    spec_rows: list = field(default_factory=list)     # long-sheet rows
    flags: list = field(default_factory=list)         # (severity, check, detail, page)
    unknown_fields: list = field(default_factory=list)

    @property
    def pid(self) -> str:
        return self.values.get("product_id", "")

    def set(self, col, value, prov: Provenance):
        if value is None or value == "":
            return
        if col in self.values and self.values[col] != value:
            self.flags.append(("warning", "duplicate-attribute",
                               f"{col} printed twice with different values: {self.values[col]!r} vs {value!r}", prov.page))
        self.values[col] = value
        self.prov[col] = prov


def _unknown_field(spec_type: str, attribute: str) -> Field:
    col = slugify(attribute).replace("-", "_") or "unnamed"
    return Field(col, spec_type or "Other", "text", "", f"(auto) '{attribute}' — not in schema")


def _manufacturer_from_filename(filename: str, title: str) -> str | None:
    """Datasheets are named '<Maker>_<Product>_datasheet.pdf'. Strip the product slug to get the maker."""
    stem = re.sub(r"_datasheet$", "", filename.rsplit(".", 1)[0], flags=re.I)
    title_slug = re.sub(r"[^A-Za-z0-9]+", "_", title).strip("_")
    if title_slug and stem.lower().endswith(title_slug.lower()):
        prefix = stem[: -len(title_slug)].strip("_")
        return prefix.replace("_", " ") if prefix else None
    return None


# --- summary (free text) extraction: a few generic, conservative regexes -----
SUMMARY_PATTERNS = {
    "summary_price_usd": re.compile(r"\$\s?(\d[\d,]*(?:\.\d+)?)"),
    "summary_lifecycle_until": re.compile(r"lifecycle\s*\(?\s*until\s+(\d{4})", re.I),
    "summary_fp16": re.compile(rf"({NUM}\s*(?:GFLOPS|TFLOPS)\s+FP16)", re.I),
    "summary_cpu": re.compile(r"((?:dual-\w+\s*\+\s*)?\d+-core\s+(?!\w+\s+GPU)[A-Z][\w-]*)"),
    "summary_ai_perf_basis": re.compile(rf"{NUM}\s+((?:INT8|FP\d+)\s+(?:TOPS|TFLOPS)(?:\s*\([^)]*\))?)"),
}
PART_NO = re.compile(r"P/N\s*([0-9][0-9A-Z-]{6,})")


def normalize(ds: RawDatasheet) -> Product:
    p = Product(ds.source_file)
    page1 = 1

    # --- identity from title/summary/filename -------------------------------
    p.set("product_name", ds.title, Provenance(ds.source_file, page1, None, "Title", ds.title, "title (largest font, p.1)", "ok"))
    p.set("summary", ds.summary, Provenance(ds.source_file, page1, None, "Summary", ds.summary, "summary paragraph (p.1)", "ok"))
    p.spec_rows.append(_spec_row(p, "Header", "Title", ds.title, "product_name", ds.title, None, None, "", page1, None, "title (largest font, p.1)", "ok"))
    p.spec_rows.append(_spec_row(p, "Header", "Summary", ds.summary, "summary", ds.summary, None, None, "", page1, None, "summary paragraph (p.1)", "ok"))
    for w in ds.warnings:
        p.flags.append(("warning", "extraction", w, None))

    # --- table rows -----------------------------------------------------------
    for r in ds.rows:
        f = ATTRIBUTE_MAP.get(r.attribute)
        if f is None:
            f = _unknown_field(r.spec_type, r.attribute)
            p.unknown_fields.append(f)
            p.flags.append(("info", "new-attribute", f"'{r.attribute}' ({r.spec_type}) is not in the schema; stored as '{f.column}'", r.page))
        parsed = parse_value(r.value, f)
        if parsed.status != "ok":
            p.flags.append(("warning", "parse", f"{r.attribute} = {r.value!r}: {parsed.status}", r.page))
        prov = Provenance(ds.source_file, r.page, r.row_on_page, r.attribute, r.value, r.method, parsed.status)
        cols = wide_columns(f)
        if f.kind == "range" and parsed.vmin is not None:
            p.set(cols[0], parsed.vmin, prov)
            p.set(cols[1], parsed.vmax, prov)
        elif f.kind == "dims":
            p.set(cols[0], parsed.value, prov)
            for c, v in zip(cols[1:], parsed.parts):
                p.set(c, v, prov)
        else:
            p.set(cols[0], parsed.value, prov)
        p.spec_rows.append(_spec_row(p, r.spec_type, r.attribute, r.value, f.column,
                                     parsed.value if f.kind not in ("range",) else None,
                                     parsed.vmin, parsed.vmax, parsed.unit or f.unit,
                                     r.page, r.row_on_page, r.method, parsed.status))

    # --- derived identity -----------------------------------------------------
    fn_maker = _manufacturer_from_filename(ds.source_file, ds.title)
    if "manufacturer" in p.values:
        if fn_maker and fn_maker.lower() != str(p.values["manufacturer"]).lower():
            p.flags.append(("info", "manufacturer", f"table says {p.values['manufacturer']!r}, filename says {fn_maker!r}", None))
    elif fn_maker:
        prov = Provenance(ds.source_file, None, None, "(filename)", ds.source_file, "derived", "derived: filename prefix before product name")
        p.set("manufacturer", fn_maker, prov)
        p.spec_rows.append(_spec_row(p, "Derived", "Manufacturer", ds.source_file, "manufacturer", fn_maker, None, None, "", "filename", None, "derived", prov.status))
    else:
        p.flags.append(("warning", "manufacturer", "manufacturer not printed and not derivable from filename", None))

    pid = slugify(f"{p.values.get('manufacturer', '')} {ds.title}")
    p.values = {"product_id": pid, **p.values}
    p.prov["product_id"] = Provenance(ds.source_file, page1, None, "Title", ds.title, "derived", "derived: slug(manufacturer + title)")

    if "device_type" in p.values:
        cat, rule, src = p.values["device_type"], "derived: = Device Type", p.prov["device_type"]
    else:
        cat, rule, src = "Partner Edge AI System", "derived: no Device Type printed (partner sheet)", None
    p.set("product_category", cat, Provenance(ds.source_file, src.page if src else None, src.row if src else None,
                                              "Device Type" if src else "(none)", src.raw if src else "", "derived", rule))
    p.spec_rows.append(_spec_row(p, "Derived", "Product Category", src.raw if src else "", "product_category", cat, None, None, "",
                                 src.page if src else "derived (no Device Type row)", src.row if src else None, "derived", rule))

    # --- summary facts (regex over the free-text paragraph) -------------------
    for col, rx in SUMMARY_PATTERNS.items():
        m = rx.search(ds.summary)
        if not m:
            continue
        raw = m.group(1)
        val = to_number(raw) if col in ("summary_price_usd", "summary_lifecycle_until") else raw
        rule = f"regex on summary: {rx.pattern}"
        p.set(col, val, Provenance(ds.source_file, page1, None, "Summary", m.group(0), "summary-regex", rule))
        p.spec_rows.append(_spec_row(p, "Summary", col, m.group(0), col, val, None, None, "", page1, None, "summary-regex", rule))
    pn_matches = list(PART_NO.finditer(ds.summary))
    if pn_matches:
        val = ", ".join(m.group(1) for m in pn_matches)
        spans = " | ".join(m.group(0) for m in pn_matches)   # exact printed text of each match
        rule = f"regex on summary: {PART_NO.pattern}"
        p.set("summary_part_numbers", val, Provenance(ds.source_file, page1, None, "Summary", spans, "summary-regex", rule))
        p.spec_rows.append(_spec_row(p, "Summary", "summary_part_numbers", spans, "summary_part_numbers", val, None, None, "", page1, None, "summary-regex", rule))

    # spec rows were created before product_id existed: fill it in
    for row in p.spec_rows:
        row["product_id"] = pid
    return p


def _spec_row(p: Product, spec_type, attribute, raw, column, value, vmin, vmax, unit, page, row, method, status) -> dict:
    return {
        "product_id": p.values.get("product_id", ""),
        "product_name": p.values.get("product_name", ""),
        "spec_type": spec_type,
        "attribute": attribute,
        "value_raw": raw,
        "column": column,
        "value": value,
        "value_min": vmin,
        "value_max": vmax,
        "unit": unit,
        "source_file": p.source_file,
        "source_page": page,
        "source_row": row,
        "extraction_method": method,
        "parse_status": status,
    }
