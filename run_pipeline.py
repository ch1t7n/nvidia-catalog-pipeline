#!/usr/bin/env python3
"""Datasheet PDFs -> one Excel product catalog. Deterministic; no LLM calls.

Usage:
    python run_pipeline.py --input datasheets --output output/nvidia_marketplace_catalog.xlsx

Exit codes: 0 = every PDF ingested; 1 = catalog written but some PDFs failed or
produced no spec rows (listed in the log and in the QA_Flags sheet); 2 = no
input PDFs / nothing to write.
"""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from pipeline.export_agent import write_agent_markdown
from pipeline.extract import read_datasheet
from pipeline.normalize import normalize
from pipeline.qa import link_modules, run_checks
from pipeline.write_excel import write

log = logging.getLogger("pipeline")


def build(input_dir: Path, output: Path, quiet: bool = False) -> dict:
    """Run the whole pipeline. Returns stats, including the PDFs that failed."""
    if not input_dir.is_dir():
        raise SystemExit(f"Input folder not found: {input_dir}")
    pdfs = sorted(input_dir.glob("*.pdf"))
    if not pdfs:
        raise SystemExit(f"No PDFs found in {input_dir}")

    products, failed = [], []
    for pdf in pdfs:
        try:
            raw = read_datasheet(pdf)                 # 1. read PDF
            product = normalize(raw)                  # 2. extract + normalise specs
        except Exception as exc:                      # corrupt / encrypted / unreadable PDF
            log.error("FAILED %s: %s: %s", pdf.name, type(exc).__name__, exc)
            failed.append((pdf.name, f"{type(exc).__name__}: {exc}"))
            continue
        if not raw.rows:
            log.warning("NO SPEC ROWS %s (%s)", pdf.name, "; ".join(raw.warnings) or "no table found")
            failed.append((pdf.name, "no specification rows extracted"))
        for w in raw.warnings:
            log.warning("%s: %s", pdf.name, w)
        products.append(product)
        if not quiet:
            log.info("read %-60s %3d spec rows, %d page(s)", pdf.name, len(raw.rows), raw.n_pages)
    if not products:
        raise SystemExit("No datasheet could be read; nothing written.")

    link_modules(products)                            # 3. link systems -> modules
    catalog_flags = run_checks(products)              #    + QA checks
    catalog_flags = [("error", "ingestion", f"{name}: {why}") for name, why in failed] + catalog_flags
    stats = write(products, catalog_flags, output, input_dir.name)   # 4. write Excel (+CSV)
    write_agent_markdown(sorted(products, key=lambda p: p.pid), catalog_flags,
                         output.with_name(output.stem + "_agent.md"))   # knowledge file for the demo agent
    stats["pdfs"] = len(pdfs)
    stats["failed"] = failed
    return stats


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--input", "-i", type=Path, default=Path("datasheets"), help="folder of datasheet PDFs")
    ap.add_argument("--output", "-o", type=Path, default=Path("output/nvidia_marketplace_catalog.xlsx"))
    ap.add_argument("--quiet", "-q", action="store_true", help="only warnings, errors and the summary line")
    args = ap.parse_args(argv)
    logging.basicConfig(level=logging.WARNING if args.quiet else logging.INFO, format="%(levelname)-7s %(message)s")
    try:
        stats = build(args.input, args.output, args.quiet)
    except SystemExit as exc:
        log.error("%s", exc)
        return 2
    print(f"Wrote {args.output}: {stats['products']} products from {stats['pdfs']} PDFs, {stats['columns']} columns, "
          f"{stats['spec_rows']} spec rows, {stats['qa_flags']} QA flags"
          + (f", {len(stats['failed'])} PDF(s) FAILED" if stats["failed"] else ""))
    return 1 if stats["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
