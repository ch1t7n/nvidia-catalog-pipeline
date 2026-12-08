"""Accuracy tests for the catalog.

Run:  DATASHEETS_DIR=datasheets pytest -q

1. Completeness: every spec row printed in each PDF (counted independently
   with `pdftotext -layout`) appears in the Specs sheet.
2. Faithfulness: every raw value in Specs appears verbatim in the PDF text.
3. Golden values: hand-checked cells, read by a human from the PDFs.
4. Provenance: every non-empty Products cell carries a source comment.
5. Parsers: unit tests for the value normaliser.
6. Determinism: two runs produce identical CSVs.
"""
import csv
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest
from openpyxl import load_workbook

from pipeline.normalize import parse_value
from pipeline.schema import ATTRIBUTE_MAP
from run_pipeline import build

DATA = Path(os.environ.get("DATASHEETS_DIR", "datasheets"))
HAVE_PDFS = any(DATA.glob("*.pdf"))
# Tests that re-read the PDFs skip without them; the rest then check the committed catalog in output/.
needs_pdfs = pytest.mark.skipif(not HAVE_PDFS, reason=f"no PDFs in {DATA}: checking the committed catalog only")
COMMITTED = Path(__file__).resolve().parents[1] / "output" / "nvidia_marketplace_catalog.xlsx"
SPEC_TYPE_RE = re.compile(r"^\s*(Power|Memory|Compute|Thermal|Identity|Mechanical|Performance|Compatibility|I/O|Storage|"
                          r"Software|Ecosystem|Compliance|Connectivity|Environmental|Application)\s{2,}")


@pytest.fixture(scope="session")
def catalog(tmp_path_factory):
    """A fresh build from the PDFs when they are present; otherwise the catalog committed in output/."""
    if HAVE_PDFS:
        out = tmp_path_factory.mktemp("out") / "catalog.xlsx"
        build(DATA, out, quiet=True)
    else:
        out = COMMITTED
    stem = out.with_name(out.stem)
    products = {r["product_id"]: r for r in csv.DictReader(open(f"{stem}_products.csv"))}
    specs = list(csv.DictReader(open(f"{stem}_specs.csv")))
    return out, products, specs


def pdftext(pdf: Path) -> str:
    return subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True, check=True).stdout


def squash(s: str) -> str:
    return re.sub(r"\s+", "", s)


def in_order(needle: str, haystack: str, window: int = 8) -> bool:
    """True if needle's tokens occur in haystack in order, allowing a few tokens in between
    (a wrapped cell is interleaved with the neighbouring column in pdftotext's layout output)."""
    n, h = needle.split(), haystack.split()
    for start in (i for i, t in enumerate(h) if t == n[0]):
        j, ok = start, True
        for tok in n[1:]:
            nxt = next((k for k in range(j + 1, min(len(h), j + 1 + window)) if h[k] == tok), None)
            if nxt is None:
                ok = False
                break
            j = nxt
        if ok:
            return True
    return False


# 1 + 2 -----------------------------------------------------------------------
@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="pdftotext not installed")
@needs_pdfs
def test_every_printed_row_is_captured_and_verbatim(catalog):
    _, _, specs = catalog
    for pdf in sorted(DATA.glob("*.pdf")):
        text = pdftext(pdf)
        printed = sum(1 for l in text.splitlines() if SPEC_TYPE_RE.match(l))
        rows = [s for s in specs if s["source_file"] == pdf.name and s["extraction_method"] in ("ruled-table", "text-fallback")]
        assert len(rows) == printed, f"{pdf.name}: printed {printed} rows, captured {len(rows)}"
        for s in rows:
            assert in_order(s["attribute"], text), (pdf.name, s["attribute"])
            assert in_order(s["value_raw"], text), (pdf.name, s["value_raw"])


@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="pdftotext not installed")
@needs_pdfs
def test_source_page_is_correct(catalog):
    _, _, specs = catalog
    for s in specs:
        if s["extraction_method"] != "ruled-table":
            continue
        page = subprocess.run(["pdftotext", "-layout", "-f", s["source_page"], "-l", s["source_page"],
                               str(DATA / s["source_file"]), "-"], capture_output=True, text=True).stdout
        assert in_order(s["value_raw"], page), (s["source_file"], s["source_page"], s["attribute"])



@needs_pdfs
def test_text_fallback_matches_ruled_tables():
    """If a datasheet came without ruling lines, the word-position fallback must give the same rows."""
    import pdfplumber
    from pipeline.extract import _fallback_rows, read_datasheet
    for pdf in sorted(DATA.glob("*.pdf")):
        ruled = [(r.spec_type, r.attribute, r.value, r.page) for r in read_datasheet(pdf).rows]
        with pdfplumber.open(pdf) as doc:
            fb = [(r.spec_type, r.attribute, r.value, r.page) for i, pg in enumerate(doc.pages, 1) for r in _fallback_rows(pg, i)]
        assert fb == ruled, pdf.name


# 3 ---------------------------------------------------------------------------
GOLDEN = [  # (product_id, column, expected value as it appears in the CSV) — read by hand from the PDFs
    ("nvidia-jetson-orin-nano-8gb", "power_envelope_w_max", "15"),
    ("nvidia-jetson-orin-nano-8gb", "power_envelope_super_w_max", "25"),
    ("nvidia-jetson-orin-nano-8gb", "memory_bandwidth_gbps", "68"),
    ("nvidia-jetson-orin-nano-8gb", "memory_bandwidth_super_gbps", "102"),
    ("nvidia-jetson-orin-nano-8gb", "ai_tops", "40"),
    ("nvidia-jetson-orin-nano-8gb", "ai_tops_super", "67"),
    ("nvidia-jetson-orin-nano-8gb", "fp32_tflops", ""),          # only a Super-mode FP32 is printed
    ("nvidia-jetson-orin-nano-8gb", "fp32_tflops_super", "2.1"),
    ("nvidia-jetson-orin-nx-16gb", "ai_tops_super", "157"),
    ("nvidia-jetson-orin-nx-16gb", "power_envelope_w_max", "25"),
    ("nvidia-jetson-agx-orin-32gb", "ai_tops_basis", "INT8 TOPS (sparse, Base)"),
    ("nvidia-jetson-agx-orin-32gb", "gpu_cuda_cores", "1792"),
    ("nvidia-jetson-agx-orin-64gb", "memory_bandwidth_gbps", "204.8"),
    ("nvidia-jetson-agx-orin-industrial", "power_envelope_w_max", "75"),
    ("nvidia-jetson-agx-orin-industrial", "module_max_ttp_c", "85"),
    ("nvidia-jetson-agx-thor-t5000", "fp4_tflops", "2070"),
    ("nvidia-jetson-agx-thor-t5000", "ai_tops", "1035"),
    ("nvidia-jetson-agx-thor-t5000", "fp32_tflops", "8.064"),
    ("nvidia-jetson-t4000", "gpu_cuda_cores", "1536"),
    ("nvidia-jetson-t4000", "module_max_ttp_c", "75"),
    ("nvidia-jetson-tx2", "power_envelope_w_min", "7.5"),
    ("nvidia-jetson-tx2", "lifecycle_status", "EOL"),
    ("nvidia-jetson-tx2", "form_factor", "400-pin B2B (50x87mm)"),
    ("nvidia-jetson-nano", "memory_bandwidth_gbps", "25.6"),
    ("nvidia-jetson-nano", "ai_tops", ""),
    ("nvidia-jetson-xavier-nx-16gb", "module_max_junction_c", "90"),
    ("nvidia-igx-orin-700", "ai_tops", "1705"),
    ("nvidia-igx-orin-700", "product_category", "Board Kit"),
    ("nvidia-igx-t5000", "summary_part_numbers", "900-23834-0080-000, 900-13834-0080-001"),
    ("nvidia-igx-thor-developer-kit-mini", "max_ethernet_gbps", "25"),
    ("nvidia-jetson-orin-nano-super-developer-kit", "summary_price_usd", "249"),
    ("nvidia-jetson-orin-nano-super-developer-kit", "operating_temp_max_c", "35"),
    ("neousys-nru-120s", "ai_tops", "22"),
    ("neousys-nru-120s", "weight_g", "2700"),
    ("neousys-nru-120s", "power_input_v_max", "35"),
    ("neousys-nru-120s", "poe_ports", "4"),
    ("neousys-nru-120s", "linked_module_id", "nvidia-jetson-agx-xavier-32gb"),
    ("neousys-nru-120s", "certifications", "CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G"),
    ("aetina-aib-mn33-s1", "operating_temp_max_c", "80"),
    ("aetina-aib-mn33-s1", "operating_temp_min_c", "-25"),
    ("aetina-aib-mn33-s1", "ai_tops_super", "117"),
    ("aetina-aib-mn33-s1", "vibration_rating", "1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis"),
    ("aetina-aib-mn33-s1", "linked_module_id", ""),               # Orin NX 8GB has no datasheet here
    ("seeed-studio-recomputer-industrial-j2012", "ip_rating", "IP40"),
    ("seeed-studio-recomputer-industrial-j2012", "lifecycle_status", "EOL"),
    ("seeed-studio-recomputer-industrial-j2012", "mounting_type", "Desktop, DIN rail, Wall mount, VESA"),
    ("vecow-eac-2100", "gmsl_camera_inputs", "4"),
    ("vecow-eac-2100", "power_input_v_min", "9"),
    ("vecow-eac-2100", "power_input_v_max", "50"),
    ("vecow-eac-2100", "application_domains", "railway"),
    ("vecow-eac-2100", "dimensions_mm_a", "106.2"),
    ("ai-blox-blox-mx1010-1", "ip_rating", "IP67"),
    ("ai-blox-blox-mx1010-1", "memory_gb", ""),
    ("ai-blox-blox-mx1010-1", "manufacturer", "AI Blox"),
    ("ai-blox-blox-mx1010-1", "dio_channels_total", "12"),
]


@pytest.mark.parametrize("pid,col,expected", GOLDEN)
def test_golden_values(catalog, pid, col, expected):
    _, products, _ = catalog
    assert products[pid][col] == expected


@needs_pdfs
def test_twenty_products_one_row_each(catalog):
    _, products, _ = catalog
    assert len(products) == len(list(DATA.glob("*.pdf")))
    assert len({p["source_file"] for p in products.values()}) == len(products)


# 4 ---------------------------------------------------------------------------
def test_every_products_cell_has_source(catalog):
    out, _, _ = catalog
    ws = load_workbook(out)["Products"]
    header = [c.value for c in ws[1]]
    skip = {"source_file", "source_pages", "spec_rows_extracted", "qa_flags"}
    for row in ws.iter_rows(min_row=2):
        for h, cell in zip(header, row):
            if h in skip or cell.value is None:
                continue
            assert cell.comment is not None and "Source:" in cell.comment.text, (row[0].value, h)


# 5 ---------------------------------------------------------------------------
@pytest.mark.parametrize("attr,raw,expect", [
    ("Power Envelope", "7.5–15 W", (7.5, 15)),
    ("Power Input", "9–50 V", (9, 50)),
    ("GPU CUDA Cores", "2,048", 2048),
    ("Max AI Performance (TOPS)", "1,705 TOPS", 1705),
    ("Min Operating Temp (device)", "-25 °C", -25),
    ("Max Ethernet Speed", "25GbE", 25),
    ("PoE", "Yes", True),
    ("Weight", "2,700 g", 2700),
])
def test_parsers(attr, raw, expect):
    p = parse_value(raw, ATTRIBUTE_MAP[attr])
    got = (p.vmin, p.vmax) if isinstance(expect, tuple) else p.value
    assert got == expect and p.status == "ok"


def test_parser_flags_unit_mismatch():
    p = parse_value("40 W", ATTRIBUTE_MAP["Max AI Performance (TOPS)"])
    assert p.status.startswith("unit-mismatch")


# 6 ---------------------------------------------------------------------------
@needs_pdfs
def test_deterministic(catalog, tmp_path):
    out, _, _ = catalog
    out2 = tmp_path / "catalog.xlsx"
    build(DATA, out2, quiet=True)
    for suffix in ("_products.csv", "_specs.csv", "_qa_flags.csv"):
        a = out.with_name(out.stem + suffix).read_text()
        b = out2.with_name(out2.stem + suffix).read_text()
        assert a == b, suffix


# 7 ---------------------------------------------------------------------------
@needs_pdfs
def test_bad_pdf_is_reported_not_fatal(tmp_path):
    """A corrupt PDF must not stop the run: it is logged, flagged in QA_Flags, and the exit code is 1."""
    import run_pipeline
    src = tmp_path / "in"
    src.mkdir()
    good = sorted(DATA.glob("*.pdf"))[0]
    shutil.copy(good, src / good.name)
    (src / "Broken_Vendor_X1_datasheet.pdf").write_bytes(b"%PDF-1.4 this is not a real pdf")
    out = tmp_path / "out" / "catalog.xlsx"
    code = run_pipeline.main(["-q", "-i", str(src), "-o", str(out)])
    assert code == 1
    flags = list(csv.DictReader(open(out.with_name("catalog_qa_flags.csv"))))
    assert any(f["severity"] == "error" and "Broken_Vendor_X1_datasheet.pdf" in f["detail"] for f in flags)
    products = list(csv.DictReader(open(out.with_name("catalog_products.csv"))))
    assert [p["source_file"] for p in products] == [good.name]


def test_missing_input_folder_exits_2(tmp_path):
    import run_pipeline
    assert run_pipeline.main(["-q", "-i", str(tmp_path / "nope"), "-o", str(tmp_path / "x.xlsx")]) == 2


# 8 ---------------------------------------------------------------------------
@pytest.mark.skipif(shutil.which("pdftotext") is None, reason="pdftotext not installed")
@needs_pdfs
def test_independent_verifier_finds_no_discrepancies(catalog):
    """tools/verify_catalog.py re-reads the PDFs with poppler (not pdfplumber) and checks every cell."""
    out, _, _ = catalog
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
    import verify_catalog
    assert verify_catalog.main.__module__ == "verify_catalog"
    argv = sys.argv
    sys.argv = ["verify_catalog", "--pdfs", str(DATA), "--catalog", str(out)]
    try:
        assert verify_catalog.main() == 0
    finally:
        sys.argv = argv
