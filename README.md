# NVIDIA Marketplace: datasheet → catalog → demo agent

A Rapidflare FDE take-home: a deterministic Python pipeline that turns 20 NVIDIA Jetson / IGX and partner-system datasheet PDFs into **one Excel product catalog**. Every value in it can be traced to its datasheet and page. The catalog then powers a demo agent for the prospect, NVIDIA Marketplace.

**No LLM or ML model runs inside the pipeline.** PDFs go in, Excel comes out, with only rules in between. The only third-party libraries it imports are `pdfplumber` (PDF text and tables) and `openpyxl` (Excel).

| Output | What it is |
|---|---|
| [`output/nvidia_marketplace_catalog.xlsx`](output/nvidia_marketplace_catalog.xlsx) | **The catalog.** Sheets: `Read_Me`, `Products`, `Specs`, `QA_Flags`, `Data_Dictionary` |
| `output/*_products.csv`, `*_specs.csv`, `*_qa_flags.csv` | The same data as CSV, easy to diff in git and to load into tools |
| `output/nvidia_marketplace_catalog_agent.md` | The same data as one markdown knowledge file for the agent, with a source on every line |
| [`agent/system_prompt.md`](agent/system_prompt.md) | Instructions that make an LLM behave like Rapidflare's agent on this catalog |
| [`agent/answer_key.py`](agent/answer_key.py) | Computes the correct answer to each demo query from the CSV, to check the agent against |
| [`tools/verify_catalog.py`](tools/verify_catalog.py) | **Independent check.** Re-reads the PDFs with a different library (poppler) and checks every catalog cell's value, file and page |

Result on the 20 PDFs: **20 products · 99 columns · 466 printed spec rows captured (all of them) · 575 provenance rows in `Specs` · 29 QA flags · 73 tests passing · independent verifier: 1,545 checks, 0 mismatches.**

---

## How to run

```bash
# Python 3.10+ (tested on 3.10 and 3.13)
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt               # pinned: pdfplumber, pdfminer.six, openpyxl
pip install -r requirements-dev.txt           # + pytest, for the tests

# put the 20 PDFs from fde-datasheets.zip into ./datasheets (they are not committed to this repo)
python run_pipeline.py --input datasheets --output output/nvidia_marketplace_catalog.xlsx

pytest -q                                      # 73 tests
python tools/verify_catalog.py                 # independent check of every cell against the PDFs (needs poppler's pdftotext)
python agent/answer_key.py                     # ground truth for the demo queries
```

**Reviewing without the PDFs?** The PDFs are not in this repo, so with no `datasheets/` folder `pytest` runs the 66 tests that check the committed catalog in `output/` and skips the 7 that re-read the PDFs (each skip says why). The committed `output/nvidia_marketplace_catalog.xlsx` is the pipeline output to review. To run everything, put the 20 PDFs in `datasheets/`, or point the tests elsewhere with `DATASHEETS_DIR=/path/to/pdfs pytest -q`.

A run takes about 5 seconds and writes everything under `output/`. It was re-run from a fresh virtual environment with only the pinned requirements, and produced byte-identical CSVs and agent file; only the timestamp in the `Read_Me` sheet changes between runs.

**When something goes wrong.** Each PDF is processed on its own. A corrupt, encrypted or table-less PDF is logged (`ERROR` / `WARNING` lines), listed as an `error` in `QA_Flags`, and skipped; the rest of the catalog is still written. Exit codes: `0` every PDF ingested · `1` catalog written, but some PDFs failed or had no spec rows · `2` no input folder or no readable PDFs. Use `-q` for warnings only.

---

## End-to-end workflow

```mermaid
flowchart LR
    A[20 datasheet PDFs] --> B["1. extract.py<br/>pdfplumber<br/>title = largest font<br/>summary = text above 'Specifications'<br/>ruled table → (Spec type, Attribute, Value, page, row)<br/>fallback: word x-positions"]
    B --> C["2. normalize.py<br/>schema.py maps 77 printed attributes → typed columns<br/>parse numbers / ranges / °C / dims / Yes-No<br/>regexes on the summary (price, P/N, CPU…)<br/>unknown attribute → new column + flag"]
    C --> D["3. qa.py<br/>link systems → modules<br/>summary vs table<br/>system vs module<br/>TOPS basis, coverage"]
    D --> E["4. write_excel.py<br/>Products (wide, cell comments = source)<br/>Specs (long, lossless)<br/>QA_Flags · Data_Dictionary"]
    E --> F[(catalog.xlsx + CSV + agent.md)]
    F --> G["Agent<br/>Claude Project + system_prompt.md"]
    G --> H[Demo call]
    F --> T["tests/ (pdfplumber + pdftotext)<br/>tools/verify_catalog.py (poppler, independent)<br/>agent/answer_key.py"]
```

---

## Which information matters, and why

The users are customers choosing a product on the website, distributors, and NVIDIA Marketplace's applications engineers and sales team. Their questions are *which product fits my spec*, *how do two compare*, and *where is that value in the datasheet*. That decided what I kept:

| Kept | Why it matters for the agent |
|---|---|
| **Compute and AI performance**: architecture, CUDA / Tensor / CPU cores, NVDLA, TOPS, **TOPS basis**, FP4, FP32 | Sizing a model to a module. Basis is kept because TOPS figures aren't comparable across generations without it. |
| **Base vs Super-mode values**, in separate columns | Orin Nano / Orin NX (and the AGX Orin 32GB and the Aetina system) have two operating points. The summary line quotes Super while the table's default is base, which is a common source of wrong answers. |
| **Memory**: size, type, bandwidth | LLM / VLM fit and throughput |
| **Power**: module envelope min/max, system input voltage, max draw, PoE budget | Thermal and power-supply design, and vehicle / 24 V systems |
| **Environment**: operating temperature min/max **plus its printed condition**, cooling, IP, shock, vibration, humidity | Industrial and outdoor filters. The condition ("Depends on power mode") is a caveat customers need to hear. |
| **I/O**: Ethernet count and speed, PoE ports, USB, CAN, serial, DIO, M.2 keys, camera inputs (MIPI / GMSL), PCIe gen | The most common filter questions for partner systems |
| **Mechanical**: form factor, dimensions (split into numbers), weight, mounting | Fit and enclosure design. Form factor tells you whether modules are swappable. |
| **Lifecycle and SDK**: Active / EOL, JetPack version | Don't recommend EOL parts; software compatibility |
| **Compatibility**: platform, module family, exact module, **linked catalog module** | Connects a partner box to the module inside it, so system and module specs can be answered together |
| **Summary paragraph, verbatim**, plus regex facts from it (price, part numbers, CPU model, FP16, lifecycle-until year) | Some facts exist **only** there, such as the $249 dev-kit price, the IGX T5000 part numbers and "10-year lifecycle (until 2033)" |
| **Provenance**: file, page, row, printed text, extraction method, parse status | The prospect's third question is "*where* is this in the datasheet". Every answer can be cited. |

Nothing printed is dropped. Every table row lands in `Specs`, even if a future attribute isn't in the schema yet (it gets an auto-generated column and a `new-attribute` QA flag).

---

## Catalog format, and why

**`Products`: wide, one row per product (20 × 99).** This is what filtering and comparing need: *temp_min ≤ −20 AND can_bus AND poe*. Numbers are stored as numbers, ranges are split into `_min` / `_max`, `Yes` becomes TRUE, and units live in the column name and the dictionary, not in the cell. Hovering over any cell shows a comment with its **source file, page, row, and the exact printed text**. A blank cell means *not stated*, never *no*.

**`Specs`: long, one row per fact (575 rows).** Columns: `product_id, spec_type, attribute (as printed), value_raw (as printed), column, value, value_min, value_max, unit, source_file, source_page, source_row, extraction_method, parse_status`. This is the lossless source of truth and the audit trail. Every row has a `source_page`. Derived values are also here, with the rule that produced them in `parse_status`: product category, module links, summary-regex facts, and the manufacturer for NVIDIA sheets. Their `source_page` is the page of the row they were derived from, or `filename` / `derived (no Device Type row)` when no printed row exists. (`product_id` is a slug of the Title row.)

**`QA_Flags`: things to know before trusting a value.** Each flag has a severity, a check name, the product, a detail and the page. **`Data_Dictionary`**: each column's meaning, unit, the printed attribute it maps from, how many products have it, its coverage per product category, and **`applies_to`**.

**Not stated vs not applicable.** A blank cell never means "no". `applies_to` lists the product categories whose datasheets print that field. A blank in one of those categories means **not stated** on that sheet; for example, lifecycle status is missing on 11 of 12 module sheets. A blank in any other category means **not applicable**; for example, PoE ports on a bare module. The agent file spells this out per product, as a "Not stated on this sheet" line.

Why this shape:
- **Wide alone loses provenance and raw text. Long alone is painful to filter.** Both are generated from the same records, so they can't drift apart.
- **One sheet for all product types, not one per type.** Modules, dev kits and partner systems share about 20 columns (memory, TOPS, temperature, compatibility). Customers ask across types ("a module *or* a box that does X"), and `product_category` separates them when needed. The cost is sparsity: I/O columns are blank for modules.
- **Typed columns, not free text.** An agent (or a SQL / pandas tool it calls) can filter exactly instead of guessing from strings.
- **Keep both the as-printed value and the normalised value.** Customers quote datasheets back to us, so the agent must be able to show the exact printed text.

---

## Where extraction falls short

- **Summary facts are only partly structured.** I extract price, part numbers, CPU model, FP16 and lifecycle year with regexes. Other facts live only in prose and stay as text: IGX Orin 700's "up to 125 W without dGPU", "dual 100Gb/s ConnectX-7" and "ECC"; Thor's "PCIe Gen5", "MIG-capable" and "25GbE"; IGX T5000's "no dGPU support (use IGX T7000)"; AGX Orin Industrial's "pin-compatible with AGX Orin"; the IGX Thor Developer Kit Mini "built on the IGX T5000". As a result, a filter on `max_ethernet_gbps ≥ 100` misses IGX Orin 700. The agent still sees these facts through the summary text.
- **TOPS are copied as printed, not normalised.** The basis is printed in the table on 2 sheets, the summary hints at it ("INT8 TOPS") on 6 more, and the Thor sheets give TOPS with no basis next to FP4 TFLOPS. Converting everything to one basis would need rules I can't verify from these PDFs, so I flag the gap instead of inventing a number.
- **Dimension order isn't stated.** For example AI Blox is `115 × 41 × 227.2 mm`, so I store `_a/_b/_c` as printed rather than claiming L×W×H.
- **The category for partner systems is derived.** Only NVIDIA sheets print a Device Type, so partner sheets get "Partner Edge AI System". Manufacturer for NVIDIA sheets comes from the filename.
- **Module linking is by exact name.** "Jetson Orin NX 8GB" (Aetina) has no datasheet here, so it is flagged rather than fuzzy-matched to the 16 GB module.
- **Lists stay as comma strings** in the wide sheet (certifications, mounting, M.2 keys). That's fine for "contains" filters, but not normalised to a controlled vocabulary.

## What would break with a different layout

The pipeline assumes these datasheets' template: a ruled 3-column table with a `Spec type | Attribute | Value` header, the title in the largest font, and a "Specifications" heading.

| Change | What happens | Why |
|---|---|---|
| Table without ruling lines | **Still works.** It falls back to word x-positions under the header and marks rows `text-fallback`. | Tested: on all 20 PDFs the fallback produces identical rows. |
| Columns in a different order (ruled tables), or a table continuing across pages | Works | The header is found by name, and the header mapping carries over to the next page. |
| A new attribute name, such as "Thermal Design Power" | **Not lost**: it gets its own column plus a `new-attribute` flag | It isn't mapped to an existing concept until someone adds it to `schema.py`. |
| A synonym, such as "Operating Temperature: −25~70 °C" in one row | Lands as an unmapped column, and the range isn't split | Each synonym needs one line in the schema. |
| **Real vendor datasheets** (multi-column prose, specs spread over 20 pages, specs as bullet lists, several SKUs per table with one column each) | **Breaks** | That is a different problem: entity and variant detection, and table-structure recognition. |
| Scanned PDFs | No text: a warning plus an `error` QA flag, no rows, exit code 1 | Needs OCR (Tesseract, or a layout model) |
| Corrupt or encrypted PDF | Logged, flagged as an `error` and skipped; the rest of the catalog is still written; exit code 1 | Covered by a test |
| Units like "mW", "°F" or "Gbps" in a TOPS row | Kept raw with `parse_status = unit-mismatch` and a QA flag | They are never silently converted. |

## Where an LLM would help, and why it is kept out of the pipeline

**Why no LLM in the PDF → Excel path:**
- The brief forbids it.
- It would also make the catalog worse as a source of truth. The same PDF must always give the same catalog, so a re-run can be diffed and trusted.
- Every value must be a span of printed text with a page number, never a model's paraphrase.
- An extraction error must be reproducible, so it can be fixed once with a rule and a test.

An LLM in the loop gives none of these guarantees, and its mistakes look plausible, which is the worst kind for spec data that engineers design against.

Where it *would* help, outside the run-time pipeline:

1. **Schema mapping for new vendors.** Propose `"Operating Temperature" → operating_temp_min_c / max_c` for unmapped attributes, and have a human approve each mapping once. The pipeline stays deterministic at run time.
2. **Structuring summary prose** into typed facts (power without dGPU, pin-compatibility, successor parts), with the quoted span kept as provenance.
3. **Messy real-world layouts**: locate the spec tables, split multi-SKU tables into one row per variant, and read bullet lists.
4. **Resolving entities**: is "Jetson Orin NX 8GB (Super Mode)" the same product as "Orin NX 8GB"? Is "Xavier NX" in the Vecow summary the 8 GB or the 16 GB module?
5. **Explaining discrepancies** for the agent, for example why Neousys says 22 TOPS (dense) while the AGX Xavier sheet says 32.

In each case the LLM proposes and the rules and tests verify. Its output goes through the same parsers, provenance and QA checks.

---

## What I noticed reviewing my own catalog

Found by the QA checks (`QA_Flags`) and by reading the output against the PDFs:

1. **Summaries quote Super-mode figures as if they were the default.** The Orin Nano 8GB summary says "8GB LPDDR5 (102 GB/s), 7–25W", but the table's base values are 68 GB/s and 7–15 W. The Orin NX 16GB summary says "10–40W" against a base of 10–25 W. A chatbot that reads only the summary would give a customer the wrong power budget.
2. **The same module gets different TOPS in different places.** Neousys NRU-120S (built on AGX Xavier 32GB) prints **22 TOPS, "INT8 TOPS (dense)"**, while the AGX Xavier 32GB sheet says **32 TOPS** with no basis. The two sheets agree on FP32 (1.41 TFLOPS), which suggests the difference is the basis, not the hardware.
3. **AI performance bases are inconsistent.** The bases seen are INT8 sparse, INT8 dense and FP4 TFLOPS, and most sheets print none. Jetson Nano and TX2 have no TOPS at all, only FP16 in the summary. Thor T5000 prints both 1,035 TOPS and 2,070 FP4 TFLOPS (exactly half), with the basis of the TOPS figure unstated.
4. **Super mode is not only an Orin Nano / NX feature.** The AGX Orin 32GB sheet lists Super-mode values (241 TOPS, 15–60 W). That matches NVIDIA's [JetPack 7.2 announcement](https://developer.nvidia.com/blog/deploy-agentic-ready-ai-at-the-edge-with-memory-efficiency-in-nvidia-jetpack-7-2) (June 2026), which takes the AGX Orin 32GB from 200 to 241 TOPS at up to 60 W. The AGX Orin 64GB and Industrial sheets list no Super mode, so the agent must not assume one.
5. **Coverage is thin where buyers care.** Lifecycle status appears on 5 of 20 products (3 are EOL: TX2, Neousys NRU-120S, Seeed J2012). Memory is missing on AI Blox. IGX Orin 700 has no power row. Jetson Thor T5000 and T4000 have no form-factor row, although the IGX T5000 summary says it is pin-compatible with Jetson T5000.
6. **Partner systems use module variants that aren't in the catalog.** Aetina uses an Orin NX **8GB**, and Vecow lists **8 GB** memory on the Xavier NX family, while the catalog only has the 16 GB versions of both.
7. **Possible copy errors in source data.** AI Blox lists the identical text "EN 60068-2-6/EN 60068-2-27" for both shock and vibration. Seeed is "Fanless" but its operating-temperature condition says "Requires airflow". The developer kits list the *module's* form factor.
8. **A blank cell means "not stated", not "no".** No module lists HDMI. The agent must not tell a customer "the Orin NX has no HDMI".
9. **IGX Orin 700's 1,705 TOPS includes an optional discrete GPU.** Its summary reads "dGPU support … up to 1705 TOPS … up to 125 W without dGPU". Comparing it with module-only figures (AGX Orin 64GB: 275) would mislead. This is flagged automatically (`tops-includes-dgpu`).

**What I'd change in the structure:**
- **Split variants from products.** A `Product → Variant (SKU / P/N) → Operating mode (base / Super)` hierarchy, instead of `_super` columns and part numbers in a text field.
- **Model AI performance as rows** (`value, precision, sparsity, mode`), not a single `ai_tops` column, so the agent can compare like with like.
- **Store compatibility as a relationship table** (system ↔ module, module ↔ carrier, successor ↔ EOL part), rather than one `linked_module_id`.
- **Use controlled vocabularies** for certifications, mounting and M.2 keys. Move the catalog into a database (SQLite / Postgres) that the agent queries through a tool, and keep Excel as an export for people.
- **Track lifecycle and provenance per field over time.** When a datasheet revision changes a value, keep both versions and their dates.

---

## Automating this for many companies

The 3 hours here are about 80% generic. The company-specific parts are the schema mapping and the QA rules.

1. **Ingestion as a service.** Watch a drive / S3 / website sitemap for new or changed PDFs, and hash them so only new revisions are processed.
2. **Layout router.** Classify each PDF (ruled table / text table / prose / scanned). Use the deterministic extractor when the template is known; otherwise call an LLM or layout model to *locate* tables and spans, then validate with the same parsers.
3. **A schema registry per customer, seeded from a shared electronics ontology** (power, thermal, I/O, compliance). An LLM proposes mappings for unseen attributes, a human approves each one once, and it is stored as a rule.
4. **QA as code, with a review queue.** Cross-checks like the ones in `qa.py` (summary vs table, system vs module, unit mismatch, coverage) feed a queue for the customer's applications engineers. Their fixes become overrides, with provenance.
5. **Confidence per value, and review by exception.** Each value already records how it was obtained (`ruled-table`, `text-fallback`, `summary-regex`, `derived`). At scale this becomes a confidence score: ruled-table values publish automatically, while fallback and LLM-located values go to the review queue first.
6. **Versions and conflicts.** Key every value by (product, attribute, document hash). When a new datasheet revision or a second source disagrees, keep both with dates and sources, apply a precedence rule (newest official datasheet first), and flag it, rather than silently overwriting.
7. **Golden tests per customer.** About 50 hand-verified cells (as in `tests/`), an independent re-extraction check (as in `tools/verify_catalog.py`), and about 20 agent Q&A pairs (as in `answer_key.py`) run on every re-ingest and every prompt change.
8. **Monitoring.** Per run, track rows per PDF, parse failures, new attributes and QA-flag counts. Alert when a vendor's template changes (rows per PDF drop, new-attribute flags spike) before bad data reaches the agent.
9. **Publish to the agent.** Typed rows go to a SQL / filter tool, documents to retrieval, and every answer carries file and page citations.

---

## Repo layout

```
run_pipeline.py          entry point (read → normalise → QA → write)
pipeline/extract.py      PDF → raw rows (title, summary, table rows with page/row)
pipeline/schema.py       printed attribute → typed column, unit, description
pipeline/normalize.py    value parsing, summary regexes, provenance
pipeline/qa.py           module linking + consistency checks
pipeline/write_excel.py  workbook + CSV
pipeline/export_agent.py markdown knowledge file for the agent
tests/test_pipeline.py   completeness, faithfulness, golden values, provenance, determinism, bad-PDF handling
tools/verify_catalog.py  independent verifier (poppler), shares no extraction code with the pipeline
agent/                   system prompt + answer key for the demo queries
output/                  generated catalog (committed)
requirements*.txt        pinned dependencies (runtime / dev)
```
