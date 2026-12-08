#!/usr/bin/env python3
"""Independent check of the catalog against the PDFs.

It deliberately shares NO extraction code with the pipeline:
  * PDF text comes from poppler (`pdftotext -bbox-layout`), not pdfplumber.
  * Rows are rebuilt from word coordinates here, and values are converted with
    the small converter below, not pipeline/normalize.py.
Only the attribute -> column name table (pipeline/schema.py) is shared, because
that is a naming decision, not an extraction result. That table is printed so
a reviewer can check it by eye (--show-mapping).

For every printed spec row it checks, in the generated catalog:
  1. Specs sheet: a row with the same file, page, attribute and printed value.
  2. Products sheet: the typed value(s) equal this script's own conversion.
  3. Products cell comment: names the same file and page.
Then it checks the reverse: every populated Products cell is backed either by a
printed row (above) or by a documented derivation rule (title, summary regex,
module link, category, filename).

Usage:  python tools/verify_catalog.py --pdfs datasheets --catalog output/nvidia_marketplace_catalog.xlsx
Exit code 0 = no discrepancies.
"""
from __future__ import annotations

import argparse
import csv
import html
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.schema import ATTRIBUTE_MAP  # noqa: E402  (naming table only)

WORD_RE = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
PAGE_RE = re.compile(r"<page [^>]*>(.*?)</page>", re.S)


# ---------------------------------------------------------------- independent extraction
def poppler_rows(pdf: Path):
    out = subprocess.run(["pdftotext", "-bbox-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
    title, rows = None, []
    for pno, page in enumerate(PAGE_RE.findall(out), start=1):
        words = [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t in WORD_RE.findall(page)]
        lines = []
        for w in sorted(words, key=lambda w: (round(w[1]), w[0])):
            if lines and abs(lines[-1][0][1] - w[1]) < 2.5:
                lines[-1].append(w)
            else:
                lines.append([w])
        if pno == 1 and lines:
            title = " ".join(w[4] for w in lines[0])
        cols = None
        for line in lines:
            text = [w[4] for w in line]
            if text[:2] == ["Spec", "type"] and "Attribute" in text and "Value" in text:
                cols = (line[text.index("Attribute")][0] - 2, line[text.index("Value")][0] - 2)
                continue
            if cols is None or re.fullmatch(r"Page \d+", " ".join(text)):
                continue
            st = " ".join(w[4] for w in line if w[0] < cols[0])
            at = " ".join(w[4] for w in line if cols[0] <= w[0] < cols[1])
            va = " ".join(w[4] for w in line if w[0] >= cols[1])
            if st:
                rows.append([st, at, va, pno])
            elif rows:
                rows[-1][1] = (rows[-1][1] + " " + at).strip()
                rows[-1][2] = (rows[-1][2] + " " + va).strip()
    return title, [tuple(r) for r in rows]


# ---------------------------------------------------------------- independent conversion
def num(s):
    v = float(s.replace(",", ""))
    return int(v) if v.is_integer() else v


def expected(attr: str, raw: str) -> dict:
    """What the Products sheet should hold for this printed row (column -> value)."""
    f = ATTRIBUTE_MAP[attr]
    c = f.column
    if raw in ("Yes", "No"):
        return {c: raw == "Yes"}
    m = re.fullmatch(r"(-?[\d.,]+)\s*[–-]\s*(-?[\d.,]+)\s*(W|V)", raw)
    if m:
        return {c + "_min": num(m[1]), c + "_max": num(m[2])}
    m = re.fullmatch(r"([\d.]+) × ([\d.]+) × ([\d.]+) mm", raw)
    if m:
        return {c: raw, c + "_a": num(m[1]), c + "_b": num(m[2]), c + "_c": num(m[3])}
    m = re.fullmatch(r"(\d+)GbE", raw)
    if m:
        return {c: num(m[1])}
    m = re.fullmatch(r"(-?[\d.,]+)\s*(TOPS|TFLOPS|GB|W|g|°C)?", raw)
    if m and f.kind in ("number", "temp"):
        return {c: num(m[1])}
    return {c: raw}


def cell(v):
    """Normalise a value read back from the workbook for comparison."""
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdfs", type=Path, default=Path("datasheets"))
    ap.add_argument("--catalog", type=Path, default=Path("output/nvidia_marketplace_catalog.xlsx"))
    ap.add_argument("--show-mapping", action="store_true")
    ap.add_argument("--report", type=Path, help="write a CSV of every check")
    a = ap.parse_args()

    if a.show_mapping:
        for attr, f in ATTRIBUTE_MAP.items():
            print(f"{attr:45s} -> {f.column:32s} {f.kind:7s} {f.unit}")
        return 0

    wb = load_workbook(a.catalog)
    ws = wb["Products"]
    header = [c.value for c in ws[1]]
    products, comments = {}, {}
    for row in ws.iter_rows(min_row=2):
        rec = {h: cell(c.value) for h, c in zip(header, row)}
        products[rec["source_file"]] = rec
        comments[rec["source_file"]] = {h: (c.comment.text if c.comment else None) for h, c in zip(header, row)}
    specs = defaultdict(list)
    sh = wb["Specs"]
    sh_header = [c.value for c in sh[1]]
    for row in sh.iter_rows(min_row=2, values_only=True):
        r = dict(zip(sh_header, row))
        specs[r["source_file"]].append(r)

    pdfs = sorted(a.pdfs.glob("*.pdf"))
    checks, problems = [], []

    def record(file, kind, what, ok, detail=""):
        checks.append((file, kind, what, "OK" if ok else "MISMATCH", detail))
        if not ok:
            problems.append(f"{file}: {kind} {what}: {detail}")

    if len(pdfs) != len(products):
        problems.append(f"{len(pdfs)} PDFs but {len(products)} catalog rows")
    backed = defaultdict(set)  # file -> Products columns backed by a printed row
    for pdf in pdfs:
        f = pdf.name
        if f not in products:
            record(f, "product", "present", False, "no catalog row for this PDF")
            continue
        p, com = products[f], comments[f]
        title, rows = poppler_rows(pdf)
        record(f, "product", "name", p["product_name"] == title, f"catalog={p['product_name']!r} pdf={title!r}")
        sp = [s for s in specs[f] if s["extraction_method"] in ("ruled-table", "text-fallback")]
        record(f, "rows", "count", len(sp) == len(rows), f"catalog={len(sp)} pdf={len(rows)}")
        for st, attr, raw, page in rows:
            what = f"{attr} = {raw!r} (p.{page})"
            hit = [s for s in sp if s["attribute"] == attr and s["value_raw"] == raw and s["source_page"] == page and s["spec_type"] == st]
            record(f, "specs-row", what, len(hit) == 1, "" if hit else "not found with same page/text")
            if attr not in ATTRIBUTE_MAP:
                record(f, "products", what, False, "attribute not in schema")
                continue
            for col, val in expected(attr, raw).items():
                backed[f].add(col)
                got = p.get(col)
                record(f, "products-value", f"{col} <- {what}", got == val, f"catalog={got!r} expected={val!r}")
                cm = com.get(col) or ""
                record(f, "products-source", f"{col}", f"{f}, p.{page}" in cm, f"comment={cm.splitlines()[0] if cm else None!r}")

    # reverse direction: no unsupported values
    derived_ok = {"product_id", "product_name", "manufacturer", "product_category", "summary", "linked_module_id",
                  "catalog_modules_in_family", "source_file", "source_pages", "spec_rows_extracted", "qa_flags"}
    for f, p in products.items():
        for col, v in p.items():
            if v is None or col in backed[f] or col in derived_ok:
                continue
            if col.startswith("summary_"):
                cm = comments[f].get(col) or ""
                summary = p["summary"] or ""
                printed = cm.split("Printed: Summary = ", 1)[-1].splitlines()[0] if "Printed:" in cm else ""
                spans = [s for s in printed.split(" | ") if s]
                record(f, "summary-derived", f"{col}={v!r}", bool(spans) and all(s in summary for s in spans), f"span={printed!r}")
                continue
            record(f, "unbacked", f"{col}={v!r}", False, "populated but no printed row or rule backs it")

    if a.report:
        with open(a.report, "w", newline="") as fh:
            w = csv.writer(fh)
            w.writerow(["file", "check", "what", "result", "detail"])
            w.writerows(checks)
    kinds = defaultdict(lambda: [0, 0])
    for _, k, _, res, _ in checks:
        kinds[k][0 if res == "OK" else 1] += 1
    print(f"PDFs: {len(pdfs)}  catalog rows: {len(products)}")
    for k, (ok, bad) in kinds.items():
        print(f"  {k:18s} {ok:5d} ok  {bad:3d} mismatch")
    print(f"TOTAL checks: {len(checks)}, mismatches: {len(problems)}")
    for pr in problems[:50]:
        print("  !", pr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
