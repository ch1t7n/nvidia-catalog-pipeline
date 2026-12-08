"""Optional output: the catalog as one markdown file an agent can ingest.

Spreadsheet cell comments (where provenance lives in the .xlsx) are usually
dropped when a file is uploaded to an LLM platform, so we render each product
as a block of `column: value [file, p.N]` lines, the fields its sheet leaves
out, and its QA notes.
"""
from __future__ import annotations

from pathlib import Path

from .normalize import Product, wide_columns
from .schema import ATTRIBUTE_MAP, DERIVED_FIELDS

SKIP = {"product_id", "product_name", "summary", "dimensions_mm_a", "dimensions_mm_b", "dimensions_mm_c"}
PRINTED_COLS = [c for f in ATTRIBUTE_MAP.values() for c in wide_columns(f)]
# Fields that exist only for some generations/modes: their absence is not a gap in the sheet.
GENERATION_SPECIFIC = ("_super", "_super_w_min", "_super_w_max", "_super_gbps", "fp4_tflops")


def _fmt(v):
    if isinstance(v, bool):
        return "Yes" if v else "No"
    return str(v)


def write_agent_markdown(products: list[Product], catalog_flags: list[tuple], path: Path) -> None:
    unit = {c: f.unit for f in list(ATTRIBUTE_MAP.values()) + DERIVED_FIELDS for c in wide_columns(f)}
    out = ["# NVIDIA Marketplace product catalog (generated, do not edit)", "",
           "Each product lists `field: value [source file, page]`.",
           "Fields ending in _super are Super-mode values; the matching field without _super is the base value.",
           "'Not stated on this sheet' lists fields that other datasheets of the same product category print but this one "
           "does not: answer 'the datasheet does not state it', never 'no'. Fields printed for no product of that category "
           "(for example PoE ports on a bare module) do not apply to it.",
           "", "## Catalog-wide notes"]
    out += [f"- ({s}) {d}" for s, _, d in catalog_flags]
    for p in products:
        v = p.values
        cat = v.get("product_category")
        out += ["", f"## {v['product_name']}  (`{p.pid}`)", "", f"Summary (p.1): {v.get('summary', '')}", ""]
        for col, val in v.items():
            if col in SKIP or val is None:
                continue
            pv = p.prov.get(col)
            src = f"[{pv.source_file}, p.{pv.page}]" if pv and pv.page else "[derived]"
            u = unit.get(col, "")
            out.append(f"- {col}: {_fmt(val)}{(' ' + u) if u and not isinstance(val, str) else ''} {src}")
        peers = [q for q in products if q is not p and q.values.get("product_category") == cat]
        missing = [c for c in PRINTED_COLS
                   if c not in v and any(c in q.values for q in peers) and not c.endswith(("_a", "_b", "_c"))
                   and not any(g in c for g in GENERATION_SPECIFIC)]
        if missing:
            out += ["", f"Not stated on this sheet (other {cat} sheets state it): {', '.join(missing)}"]
        if p.flags:
            out += ["", "QA notes:"] + [f"- ({s}) {d}" for s, _, d, _ in p.flags]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
