"""Step 3: cross-product linking and deterministic quality checks.

Nothing here edits a printed value. Checks only *flag* things a human (or the
agent) should know about: e.g. the summary quoting a Super-mode figure while
the table's base value differs, or a partner system quoting a different TOPS
number than the module it is built on.
"""
from __future__ import annotations

import re

from .normalize import DASH, NUM, Product, Provenance, _spec_row, to_number

SOM = "System-on-Module"


def _key(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).strip().lower()


def link_modules(products: list[Product]) -> None:
    soms = {_key(p.values["product_name"]): p for p in products if p.values.get("product_category") == SOM}
    by_family: dict[str, list[Product]] = {}
    for p in products:
        if p.values.get("product_category") == SOM and p.values.get("module_family"):
            by_family.setdefault(_key(p.values["module_family"]), []).append(p)

    for p in products:
        v = p.values
        mod = v.get("compute_module")
        if mod:
            hit = soms.get(_key(mod))
            src = p.prov["compute_module"]
            if hit:
                rule = "derived: Compute Modules matched a catalog SoM by name"
                p.set("linked_module_id", hit.pid, Provenance(p.source_file, src.page, src.row, src.attribute, src.raw, "derived", rule))
                p.spec_rows.append(_spec_row(p, "Derived", "Linked catalog module", src.raw, "linked_module_id", hit.pid,
                                             None, None, "", src.page, src.row, "derived", rule))
            else:
                p.flags.append(("info", "module-link", f"compute module '{mod}' is not one of the catalog's datasheets", src.page))
        if v.get("product_category") != SOM and v.get("module_family"):
            fam = by_family.get(_key(v["module_family"]), [])
            if fam:
                src = p.prov["module_family"]
                rule = "derived: catalog SoMs with the same Compute Module Family"
                val = ", ".join(m.pid for m in fam)
                p.set("catalog_modules_in_family", val, Provenance(p.source_file, src.page, src.row, src.attribute, src.raw, "derived", rule))
                p.spec_rows.append(_spec_row(p, "Derived", "Catalog modules in family", src.raw, "catalog_modules_in_family", val,
                                             None, None, "", src.page, src.row, "derived", rule))


# ---------------------------------------------------------------------------
# Summary-vs-table consistency
# Each rule: (name, regex, base column(s), super column(s) or None, how to read the match)
# ---------------------------------------------------------------------------
def _range(m):  # -> (min, max)
    return (to_number(m[1]), to_number(m[2]))


def _one(m):
    return to_number(m[1])


def _cpu(m):
    return to_number(m[2]) + (2 if m[1] else 0)   # "dual-Denver + 4-core" -> 6


SUMMARY_RULES = [
    ("power (W)", re.compile(rf"({NUM})\s*{DASH}\s*({NUM})\s*W\b"), ("power_envelope_w_min", "power_envelope_w_max"), ("power_envelope_super_w_min", "power_envelope_super_w_max"), _range),
    ("input voltage (V)", re.compile(rf"({NUM})\s*{DASH}\s*({NUM})\s*V(?:DC)?\b"), ("power_input_v_min", "power_input_v_max"), None, _range),
    ("operating temp (°C)", re.compile(rf"({NUM})\s*(?:to|~)\s*\+?({NUM})\s*°?\s*C\b"), ("operating_temp_min_c", "operating_temp_max_c"), None, _range),
    ("memory bandwidth (GB/s)", re.compile(rf"({NUM})\s*GB/s"), ("memory_bandwidth_gbps",), ("memory_bandwidth_super_gbps",), _one),
    ("memory (GB)", re.compile(r"(\d+)\s*GB\s+(?:LPDDR\w*|memory)"), ("memory_gb",), None, _one),
    ("storage (GB)", re.compile(r"(\d+)\s*GB\s+NVMe"), ("onboard_storage_gb",), None, _one),
    ("AI TOPS", re.compile(rf"({NUM})\s+(?:INT8\s+)?TOPS"), ("ai_tops",), ("ai_tops_super",), _one),
    ("FP4 TFLOPS", re.compile(rf"({NUM})\s+FP4\s+TFLOPS"), ("fp4_tflops",), None, _one),
    ("CUDA cores", re.compile(rf"({NUM})\s+CUDA|(\d+)-core\s+\w+\s+GPU"), ("gpu_cuda_cores",), None, lambda m: to_number(m[1] or m[2])),
    ("Tensor cores", re.compile(rf"({NUM})\s+Tensor"), ("tensor_cores",), None, _one),
    ("CPU cores", re.compile(r"(dual-\w+\s*\+\s*)?(\d+)-core\s+(?!\w+\s+GPU)"), ("cpu_cores",), None, _cpu),
    ("PoE budget (W)", re.compile(rf"({NUM})\s*W\s+total"), ("poe_total_budget_w",), None, _one),
]


def _vals(p: Product, cols):
    if not cols:
        return None
    got = tuple(p.values.get(c) for c in cols)
    if any(g is None for g in got):
        return None
    return got if len(got) > 1 else got[0]


def check_summary_vs_table(p: Product) -> None:
    s = p.values.get("summary", "")
    for name, rx, base_cols, super_cols, read in SUMMARY_RULES:
        for m in rx.finditer(s):
            said = read(m)
            base, sup = _vals(p, base_cols), _vals(p, super_cols)
            context = s[max(0, m.start() - 25): m.end() + 25]
            if base is None and sup is None:
                p.flags.append(("info", "summary-only", f"summary states {name} '{m.group(0)}' but the table has no matching row", 1))
            elif said == base:
                continue
            elif said == sup:
                if "super" not in context.lower():
                    p.flags.append(("info", "summary-vs-table",
                                    f"summary {name} '{m.group(0)}' is the Super-mode value; table base value is {base}", 1))
            else:
                p.flags.append(("warning", "summary-vs-table",
                                f"summary {name} '{m.group(0)}' does not match table ({base}{f' / Super {sup}' if sup is not None else ''})", 1))


COMPARE_WITH_MODULE = ["ai_tops", "ai_tops_super", "fp32_tflops", "fp32_tflops_super", "memory_gb", "gpu_cuda_cores"]


def check_against_module(p: Product, by_id: dict[str, Product]) -> None:
    v = p.values
    if v.get("linked_module_id"):
        m = by_id[v["linked_module_id"]]
        for col in COMPARE_WITH_MODULE:
            a, b = v.get(col), m.values.get(col)
            if a is not None and b is not None and a != b:
                basis_a = v.get("ai_tops_basis", "not printed") if "tops" in col else ""
                basis_b = m.values.get("ai_tops_basis", "not printed") if "tops" in col else ""
                extra = f" (basis: system {basis_a!r}, module {basis_b!r})" if "tops" in col else ""
                p.flags.append(("warning", "system-vs-module",
                                f"{col} = {a} but its module {m.pid} lists {b}{extra}", p.prov[col].page))
    elif v.get("catalog_modules_in_family") and v.get("memory_gb") is not None:
        fam = [by_id[i] for i in v["catalog_modules_in_family"].split(", ")]
        mems = sorted({f.values.get("memory_gb") for f in fam if f.values.get("memory_gb") is not None})
        if mems and v["memory_gb"] not in mems:
            p.flags.append(("info", "system-vs-module",
                            f"memory {v['memory_gb']} GB matches no catalog module in family '{v['module_family']}' "
                            f"(catalog has {mems} GB): likely a module variant without a datasheet here", p.prov["memory_gb"].page))


def check_misc(p: Product) -> None:
    v = p.values
    if v.get("ai_tops") is not None and not v.get("ai_tops_basis"):
        hint = v.get("summary_ai_perf_basis")
        if hint and "TFLOPS" in hint:   # e.g. Thor: summary talks FP4 TFLOPS, a different metric
            hint = None
        p.flags.append(("info", "tops-basis",
                        f"ai_tops={v['ai_tops']} has no printed basis (INT8/FP8/FP4, sparse/dense)"
                        + (f"; summary wording: '{hint}'" if hint else ""), p.prov["ai_tops"].page))
    if v.get("ai_tops") is not None and re.search(r"\bdGPU\b|discrete GPU", v.get("summary", ""), re.I):
        p.flags.append(("warning", "tops-includes-dgpu",
                        f"ai_tops={v['ai_tops']} may include an optional discrete GPU (summary mentions dGPU); "
                        "do not compare it with module-only TOPS", p.prov["ai_tops"].page))
    if v.get("shock_rating") and v.get("shock_rating") == v.get("vibration_rating"):
        p.flags.append(("info", "same-value", f"shock and vibration rating are the identical text '{v['shock_rating']}'", p.prov["shock_rating"].page))
    if v.get("form_factor") and v.get("product_category") not in (SOM, None):
        p.flags.append(("info", "form-factor", f"{v['product_category']} lists form factor '{v['form_factor']}' — likely the module's, not the kit's", p.prov["form_factor"].page))
    if v.get("cooling", "").lower() == "fanless" and "airflow" in str(v.get("operating_temp_condition", "")).lower():
        p.flags.append(("info", "thermal-caveat", f"fanless but operating temp condition says '{v['operating_temp_condition']}'", p.prov["cooling"].page))


def run_checks(products: list[Product]) -> list[tuple]:
    """Returns catalog-level flags; per-product flags are appended to each Product."""
    by_id = {p.pid: p for p in products}
    catalog_flags = []
    if len(by_id) != len(products):
        catalog_flags.append(("error", "duplicate-id", "two datasheets produced the same product_id"))
    for p in products:
        check_summary_vs_table(p)
        check_against_module(p, by_id)
        check_misc(p)
    for col, label in [("lifecycle_status", "lifecycle status"), ("ai_tops", "TOPS figure"), ("memory_gb", "memory")]:
        missing = [p.pid for p in products if p.values.get(col) is None]
        if missing:
            catalog_flags.append(("info", "coverage", f"{len(missing)}/{len(products)} products have no printed {label}: {', '.join(missing)}"))
    bases = sorted({str(p.values.get("ai_tops_basis")) for p in products if p.values.get("ai_tops_basis")})
    catalog_flags.append(("info", "comparability",
                          f"ai_tops mixes bases across products (printed bases: {bases}; most sheets print none). "
                          "Compare TOPS only within a family; use fp32_tflops for a like-for-like figure."))
    return catalog_flags
