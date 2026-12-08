"""Step 1: read a datasheet PDF into raw, untyped records.

No interpretation happens here: we only recover *what is printed* and *where*
(file, page, row). Typing and mapping happen in normalize.py.

Strategy (deterministic, no ML):
  * Title   = the largest-font text on page 1.
  * Summary = page-1 text between the title and the "Specifications" heading.
  * Specs   = ruled tables found by pdfplumber whose header row is
              (Spec type | Attribute | Value). Cells that wrap onto two lines
              are re-joined. If a page has no ruled table, fall back to a
              whitespace-column parse of the page text and mark the rows
              extraction_method="text-fallback" so they can be reviewed.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import pdfplumber

HEADER = ("spec type", "attribute", "value")
SECTION_HEADING = "specifications"
FOOTER_RE = re.compile(r"^\s*Page\s+(\d+)\s*$", re.I)


@dataclass
class RawRow:
    spec_type: str
    attribute: str
    value: str
    page: int                 # 1-based PDF page index
    row_on_page: int          # 1-based row within the spec table on that page
    method: str = "ruled-table"


@dataclass
class RawDatasheet:
    source_file: str
    n_pages: int
    title: str
    summary: str
    rows: list[RawRow] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def clean(text: str | None) -> str:
    """Join wrapped cell lines and collapse whitespace."""
    if text is None:
        return ""
    return re.sub(r"\s+", " ", text.replace("\n", " ")).strip()


def _lines(words: list[dict], tol: float = 2.0) -> list[list[dict]]:
    """Group words into visual lines by their top coordinate."""
    lines: list[list[dict]] = []
    for w in sorted(words, key=lambda w: (round(w["top"]), w["x0"])):
        if lines and abs(lines[-1][0]["top"] - w["top"]) <= tol:
            lines[-1].append(w)
        else:
            lines.append([w])
    return [sorted(l, key=lambda w: w["x0"]) for l in lines]


def _title_and_summary(page) -> tuple[str, str, list[str]]:
    warnings: list[str] = []
    words = page.extract_words(extra_attrs=["size"], keep_blank_chars=False)
    if not words:
        return "", "", ["page 1 has no extractable text (scanned PDF?)"]
    max_size = max(w["size"] for w in words)
    title_words = [w for w in words if abs(w["size"] - max_size) < 0.5]
    title = clean(" ".join(w["text"] for l in _lines(title_words) for w in l))
    title_bottom = max(w["bottom"] for w in title_words)

    heading = [w for w in words if w["text"].lower() == SECTION_HEADING and w["top"] > title_bottom]
    tables = page.find_tables()
    if heading:
        stop = min(w["top"] for w in heading)
    elif tables:
        stop = min(t.bbox[1] for t in tables)
        warnings.append("no 'Specifications' heading; summary cut at table top")
    else:
        stop = page.height
        warnings.append("no 'Specifications' heading and no table on page 1")
    summary_words = [w for w in words if w["top"] > title_bottom and w["bottom"] <= stop + 1]
    summary = clean(" ".join(w["text"] for l in _lines(summary_words) for w in l))
    return title, summary, warnings


def _header_index(row: list[str | None]) -> dict[str, int] | None:
    cells = [clean(c).lower() for c in row]
    if all(h in cells for h in HEADER):
        return {h: cells.index(h) for h in HEADER}
    return None


def _ruled_rows(page, page_no: int, last_header: dict[str, int] | None):
    rows: list[RawRow] = []
    header = last_header
    found_table = False
    for table in page.find_tables():
        data = table.extract()
        if not data:
            continue
        hdr = _header_index(data[0])
        if hdr:
            header, data = hdr, data[1:]
        if header is None:
            continue  # a table that is not a spec table
        found_table = True
        for r in data:
            st, at, va = (clean(r[header[h]]) if header[h] < len(r) else "" for h in HEADER)
            if not (st or at or va):
                continue
            rows.append(RawRow(st, at, va, page_no, len(rows) + 1))
    return rows, header, found_table


def _fallback_rows(page, page_no: int) -> list[RawRow]:
    """Whitespace-column parse for pages without ruled tables (best effort)."""
    rows: list[RawRow] = []
    cols: tuple[float, float] | None = None  # x positions where Attribute / Value columns start
    for line in _lines(page.extract_words()):
        texts = [w["text"].lower() for w in line]
        if "attribute" in texts and "value" in texts and "spec" in texts:
            cols = (line[texts.index("attribute")]["x0"] - 2, line[texts.index("value")]["x0"] - 2)
            continue
        joined = " ".join(w["text"] for w in line)
        if cols is None or FOOTER_RE.match(joined):
            continue
        a, v = cols
        st = clean(" ".join(w["text"] for w in line if w["x0"] < a))
        at = clean(" ".join(w["text"] for w in line if a <= w["x0"] < v))
        va = clean(" ".join(w["text"] for w in line if w["x0"] >= v))
        if st:
            rows.append(RawRow(st, at, va, page=page_no, row_on_page=len(rows) + 1, method="text-fallback"))
        elif rows:
            # wrapped continuation line: append to whichever column it sits in
            if at:
                rows[-1].attribute = clean(rows[-1].attribute + " " + at)
            if va:
                rows[-1].value = clean(rows[-1].value + " " + va)
    return rows


def read_datasheet(path: Path) -> RawDatasheet:
    with pdfplumber.open(path) as pdf:
        title, summary, warnings = _title_and_summary(pdf.pages[0])
        ds = RawDatasheet(path.name, len(pdf.pages), title, summary, warnings=warnings)
        header = None
        for i, page in enumerate(pdf.pages, start=1):
            rows, header, found = _ruled_rows(page, i, header)
            if not found:
                rows = _fallback_rows(page, i)
                if rows:
                    ds.warnings.append(f"page {i}: no ruled table, used text fallback")
            # sanity: printed footer page number should equal the PDF page index
            footer = [m.group(1) for l in (page.extract_text() or "").splitlines() if (m := FOOTER_RE.match(l))]
            if footer and int(footer[-1]) != i:
                ds.warnings.append(f"page {i}: footer says 'Page {footer[-1]}'")
            ds.rows.extend(rows)
        if not ds.rows:
            ds.warnings.append("no specification rows extracted")
    return ds
