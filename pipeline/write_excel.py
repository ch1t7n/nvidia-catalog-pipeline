"""Step 4: write the catalog workbook (+ CSV copies for agents/tools)."""
from __future__ import annotations

import csv
from datetime import datetime, timezone
from pathlib import Path

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

from .normalize import Product, wide_columns
from .schema import ATTRIBUTE_MAP, DERIVED_FIELDS, GROUP_ORDER, Field

HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(bold=True, color="FFFFFF")
GROUP_FILLS = ["DDEBF7", "E2EFDA", "FFF2CC", "FCE4D6", "EDEDED", "E4DFEC"]
SEVERITY_FILL = {"error": "F8CBAD", "warning": "FFE699", "info": "DDEBF7"}

PROVENANCE_COLS = ["source_file", "source_pages", "spec_rows_extracted", "qa_flags"]


def ordered_fields(products: list[Product]) -> list[Field]:
    derived = {f.column: f for f in DERIVED_FIELDS}
    fields: list[Field] = []
    seen = set()
    # identity first, in a fixed order
    for col in ["product_id", "product_name", "manufacturer", "product_category"]:
        fields.append(derived.get(col) or next(f for f in ATTRIBUTE_MAP.values() if f.column == col))
        seen.add(col)
    pool = [f for f in list(ATTRIBUTE_MAP.values()) + DERIVED_FIELDS if f.column not in seen]
    for p in products:  # attributes not in the schema still get a column
        pool += [f for f in p.unknown_fields if f.column not in {x.column for x in pool}]
    for g in GROUP_ORDER + sorted({f.group for f in pool} - set(GROUP_ORDER)):
        for f in pool:
            if f.group == g and f.column not in seen:
                fields.append(f)
                seen.add(f.column)
    # drop columns no product has a value for
    return [f for f in fields if any(c in p.values for p in products for c in wide_columns(f))]


def category_counts(rows) -> dict[str, int]:
    cats: dict[str, int] = {}
    for r in rows:
        cats[r["product_category"]] = cats.get(r["product_category"], 0) + 1
    return cats


def coverage(rows, col, cats) -> tuple[str, str]:
    """'System-on-Module 12/12; Partner Edge AI System 0/5 …' and the categories the field is printed for.

    A blank cell in a category listed in applies_to = 'not stated on that sheet';
    a blank in a category NOT listed = the field is not part of that kind of datasheet (not applicable)."""
    per = {c: sum(1 for r in rows if r["product_category"] == c and r.get(col) is not None) for c in cats}
    cov = "; ".join(f"{c} {per[c]}/{n}" for c, n in sorted(cats.items()))
    applies = ", ".join(c for c in sorted(cats) if per[c]) or "—"
    return cov, applies


def _style_header(ws, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill, cell.font = HEADER_FILL, HEADER_FONT
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = f"A1:{get_column_letter(ncols)}1"


def _autowidth(ws, cap=48):
    for col in ws.columns:
        width = max((len(str(c.value)) for c in col if c.value is not None), default=8)
        ws.column_dimensions[get_column_letter(col[0].column)].width = min(max(10, width + 2), cap)


def products_table(products: list[Product], fields: list[Field]):
    cols = [c for f in fields for c in wide_columns(f)] + PROVENANCE_COLS
    rows = []
    for p in products:
        pages = sorted({r["source_page"] for r in p.spec_rows if isinstance(r["source_page"], int)})
        row = {c: p.values.get(c) for c in cols}
        row.update(source_file=p.source_file, source_pages=", ".join(map(str, pages)),
                   spec_rows_extracted=sum(1 for r in p.spec_rows if r["extraction_method"] in ("ruled-table", "text-fallback")),
                   qa_flags=len(p.flags))
        rows.append(row)
    return cols, rows


def write(products: list[Product], catalog_flags: list[tuple], out_xlsx: Path, input_dir: str) -> dict:
    products = sorted(products, key=lambda p: (p.values.get("manufacturer") != "NVIDIA",
                                               str(p.values.get("product_category")), p.pid))
    fields = ordered_fields(products)
    cols, rows = products_table(products, fields)
    col_field = {c: f for f in fields for c in wide_columns(f)}

    wb = Workbook()

    # ---- Read_Me -----------------------------------------------------------
    ws = wb.active
    ws.title = "Read_Me"
    n_specs = sum(len(p.spec_rows) for p in products)
    n_flags = sum(len(p.flags) for p in products) + len(catalog_flags)
    lines = [
        ("NVIDIA Marketplace — product catalog", None),
        (f"Generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC} by run_pipeline.py from {len(products)} datasheet PDFs in '{input_dir}'. No LLM used.", None),
        ("", None),
        ("Sheet", "What it is"),
        ("Products", "One row per product, typed columns (numbers are numbers, ranges split into _min/_max). Hover any cell for its source file, page, row and the printed text. Blank = not stated in the datasheet (NOT 'no')."),
        ("Specs", "One row per extracted fact (long format): printed attribute + raw value + normalised value + unit + source file/page/row. Lossless: every printed table row is here, even ones not mapped to a column."),
        ("QA_Flags", "Things to know before trusting a value: summary vs table disagreements, system vs module disagreements, missing basis for TOPS, parse problems."),
        ("Data_Dictionary", "Every Products column: meaning, unit, source attribute, how many products have it."),
        ("", None),
        ("Conventions", ""),
        ("Units", "Units live in the column name / dictionary: _w = watts, _v = volts, _c = °C, _gb = GB, _gbps = GB/s or Gbps (see dictionary), _g = grams, _mm = mm."),
        ("Base vs Super", "Jetson Orin Nano/NX (and one AGX Orin sheet) print a base value and a 'Super mode' value. Both are kept in separate columns; the summary line often quotes only the Super value."),
        ("TOPS", "ai_tops is copied as printed. Its basis (INT8 sparse/dense, FP8, FP4) is printed on only a few sheets, so TOPS is not comparable across generations. fp32_tflops is the most like-for-like compute figure."),
        ("Blank cells", "A blank never means 'no'. Data_Dictionary.applies_to lists the product categories whose datasheets print that field: a blank in one of those categories = NOT STATED on that sheet (ask the vendor); a blank in any other category = NOT APPLICABLE (e.g. PoE ports on a bare module)."),
        ("Derived", "product_id, product_category, manufacturer (for NVIDIA sheets), linked_module_id, catalog_modules_in_family and summary_* columns are derived by rules; the rule is recorded in Specs.parse_status."),
        ("", None),
        ("Counts", f"{len(products)} products · {len(cols)} columns · {n_specs} spec rows · {n_flags} QA flags"),
    ]
    for r in lines:
        ws.append(list(r))
    ws["A1"].font = Font(bold=True, size=14)
    for r in (4, 10):
        ws.cell(row=r, column=1).font = Font(bold=True)
        ws.cell(row=r, column=2).font = Font(bold=True)
    ws.column_dimensions["A"].width = 18
    ws.column_dimensions["B"].width = 140
    for row in ws.iter_rows(min_row=5):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")

    # ---- Products ------------------------------------------------------------
    ws = wb.create_sheet("Products")
    ws.append(cols)
    by_pid = {p.pid: p for p in products}
    for r in rows:
        ws.append([r[c] for c in cols])
        p = by_pid[r["product_id"]]
        excel_row = ws.max_row
        for j, c in enumerate(cols, start=1):
            pv = p.prov.get(c)
            if pv and r[c] is not None:
                where = f"{pv.source_file}, p.{pv.page}" + (f", row {pv.row}" if pv.row else "") if pv.page else pv.source_file
                text = f"Source: {where}\nPrinted: {pv.attribute} = {pv.raw}"
                if pv.status != "ok":
                    text += f"\n{pv.status}"
                ws.cell(row=excel_row, column=j).comment = Comment(text[:900], "pipeline", width=320, height=110)
    _style_header(ws, len(cols))
    # colour header by group so wide sheet is navigable
    groups, k = {}, 0
    for j, c in enumerate(cols, start=1):
        g = col_field[c].group if c in col_field else "Provenance"
        if g not in groups:
            groups[g] = GROUP_FILLS[k % len(GROUP_FILLS)]
            k += 1
        ws.cell(row=1, column=j).fill = PatternFill("solid", fgColor=groups[g])
        ws.cell(row=1, column=j).font = Font(bold=True, color="000000")
    _autowidth(ws, cap=40)
    ws.row_dimensions[1].height = 32

    # ---- Specs (long) --------------------------------------------------------
    ws = wb.create_sheet("Specs")
    spec_cols = ["product_id", "product_name", "spec_type", "attribute", "value_raw", "column", "value",
                 "value_min", "value_max", "unit", "source_file", "source_page", "source_row",
                 "extraction_method", "parse_status"]
    ws.append(spec_cols)
    all_specs = [r for p in products for r in p.spec_rows]
    for r in all_specs:
        ws.append([r[c] if not isinstance(r[c], bool) else ("Yes" if r[c] else "No") for c in spec_cols])
    _style_header(ws, len(spec_cols))
    _autowidth(ws, cap=60)

    # ---- QA_Flags ------------------------------------------------------------
    ws = wb.create_sheet("QA_Flags")
    ws.append(["severity", "check", "product_id", "detail", "source_file", "source_page"])
    flag_rows = [(s, chk, "(catalog)", d, "", None) for s, chk, d in catalog_flags]
    for p in products:
        flag_rows += [(s, chk, p.pid, d, p.source_file, pg) for s, chk, d, pg in p.flags]
    order = {"error": 0, "warning": 1, "info": 2}
    flag_rows.sort(key=lambda f: (order.get(f[0], 3), f[1], f[2]))
    for f in flag_rows:
        ws.append(list(f))
        ws.cell(row=ws.max_row, column=1).fill = PatternFill("solid", fgColor=SEVERITY_FILL.get(f[0], "FFFFFF"))
    _style_header(ws, 6)
    _autowidth(ws, cap=110)
    for row in ws.iter_rows(min_row=2):
        row[3].alignment = Alignment(wrap_text=True, vertical="top")

    # ---- Data_Dictionary -----------------------------------------------------
    ws = wb.create_sheet("Data_Dictionary")
    ws.append(["column", "group", "kind", "unit", "description", "printed attribute", "products_with_value",
               "coverage by product category", "applies_to"])
    attr_for = {f.column: a for a, f in ATTRIBUTE_MAP.items()}
    cats = category_counts(rows)
    for c in cols:
        f = col_field.get(c)
        n = sum(1 for r in rows if r.get(c) is not None)
        cov, applies = coverage(rows, c, cats)
        if f:
            ws.append([c, f.group, f.kind, f.unit, f.description, attr_for.get(f.column, "(derived)"), n, cov, applies])
        else:
            ws.append([c, "Provenance", "", "", "Provenance / bookkeeping column", "(pipeline)", n, cov, applies])
    _style_header(ws, 9)
    _autowidth(ws, cap=80)

    out_xlsx.parent.mkdir(parents=True, exist_ok=True)
    wb.save(out_xlsx)

    # CSV copies (easy to load into an agent, diff in git, or query with pandas)
    with open(out_xlsx.with_name(out_xlsx.stem + "_products.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with open(out_xlsx.with_name(out_xlsx.stem + "_specs.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=spec_cols)
        w.writeheader()
        w.writerows(all_specs)
    with open(out_xlsx.with_name(out_xlsx.stem + "_qa_flags.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["severity", "check", "product_id", "detail", "source_file", "source_page"])
        w.writerows(flag_rows)

    return {"products": len(products), "columns": len(cols), "spec_rows": len(all_specs), "qa_flags": len(flag_rows)}
