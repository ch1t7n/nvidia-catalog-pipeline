#!/usr/bin/env python3
"""Ground truth for the demo queries, computed from the catalog CSV (no LLM).

Run after the pipeline:  python agent/answer_key.py
Use it to check the agent's answers before the demo call: if the agent says
something this script does not support, the agent is wrong.
"""
import csv
import sys
from pathlib import Path

CSV = Path(sys.argv[1] if len(sys.argv) > 1 else "output/nvidia_marketplace_catalog_products.csv")
P = {r["product_id"]: r for r in csv.DictReader(open(CSV, encoding="utf-8"))}


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def show(pid, cols):
    r = P[pid]
    return f"{r['product_name']}: " + ", ".join(f"{c}={r[c] or '—'}" for c in cols)


def section(title):
    print(f"\n=== {title}")


section("Q1 lookup — Jetson Orin Nano 8GB memory bandwidth & power")
print(show("nvidia-jetson-orin-nano-8gb", ["memory_bandwidth_gbps", "memory_bandwidth_super_gbps",
      "power_envelope_w_min", "power_envelope_w_max", "power_envelope_super_w_max", "ai_tops", "ai_tops_super", "source_file"]))

section("Q2 compare — Jetson AGX Orin 64GB vs Jetson T4000")
cols = ["gpu_architecture", "gpu_cuda_cores", "tensor_cores", "cpu_cores", "memory_gb", "memory_type", "memory_bandwidth_gbps",
        "ai_tops", "ai_tops_basis", "summary_ai_perf_basis", "fp4_tflops", "fp32_tflops",
        "power_envelope_w_min", "power_envelope_w_max", "module_max_ttp_c", "form_factor"]
for pid in ("nvidia-jetson-agx-orin-64gb", "nvidia-jetson-t4000"):
    print(show(pid, cols))

section("Q3 filter — fanless, operates at <= -20 °C, CAN bus, PoE; show lifecycle")
for pid, r in sorted(P.items()):
    tmin = num(r["operating_temp_min_c"])
    checks = {
        "fanless": r["cooling"] == "Fanless",
        "<=-20C": tmin is not None and tmin <= -20,
        "CAN": r["can_bus"] == "True",
        "PoE": r["poe"] == "True",
    }
    if sum(checks.values()) >= 3:  # show near-misses too
        miss = [k for k, ok in checks.items() if not ok]
        print(f"{'MATCH ' if not miss else 'near  '} {r['product_name']:<30} cooling={r['cooling'] or '—':<12} "
              f"temp={r['operating_temp_min_c']}..{r['operating_temp_max_c']} °C lifecycle={r['lifecycle_status'] or 'not stated'}"
              + (f"  missing: {miss}" if miss else ""))

section("Q4 recommend — rail onboard video analytics, 4 cameras, vehicle DC power")
for pid, r in sorted(P.items()):
    if r["product_category"] != "Partner Edge AI System":
        continue
    print(f"{r['product_name']:<30} gmsl={r['gmsl_camera_inputs'] or '—'} mipi={r['mipi_camera_inputs'] or '—'} "
          f"poe_ports={r['poe_ports'] or '—'} input={r['power_input_v_min']}-{r['power_input_v_max']} V "
          f"domain={r['application_domains'] or '—'} certs={r['certifications']} shock={r['shock_rating']!r} "
          f"lifecycle={r['lifecycle_status'] or 'not stated'} tops={r['ai_tops'] or '—'}")

section("Q5 not in catalog — price / lead time / MOQ for Jetson AGX Orin Industrial")
price_cols = [c for c in next(iter(P.values())).keys() if "price" in c or "lead" in c]
print("price-like columns:", price_cols)
print("products with any price:", {P[p]["product_name"]: P[p]["summary_price_usd"] for p in P if P[p]["summary_price_usd"]})

section("Backup A — modules with >= 100 TOPS (base) at <= 25 W max (base)")
for pid, r in sorted(P.items()):
    if r["product_category"] == "System-on-Module" and (num(r["ai_tops"]) or 0) >= 100:
        ok = (num(r["power_envelope_w_max"]) or 1e9) <= 25
        print("MATCH " if ok else "no    ", show(pid, ["ai_tops", "ai_tops_super", "power_envelope_w_max", "power_envelope_super_w_max", "form_factor"]))

section("Backup B — Neousys NRU-120S TOPS vs its module")
print(show("neousys-nru-120s", ["ai_tops", "ai_tops_basis", "compute_module", "linked_module_id", "fp32_tflops"]))
print(show("nvidia-jetson-agx-xavier-32gb", ["ai_tops", "ai_tops_basis", "summary_ai_perf_basis", "fp32_tflops"]))

section("Backup C — IGX T5000 vs Jetson AGX Thor T5000")
cols = ["device_type", "compute_platform", "ai_tops", "fp4_tflops", "fp32_tflops", "memory_gb", "power_envelope_w_max",
        "module_max_ttp_c", "form_factor", "summary_part_numbers"]
for pid in ("nvidia-igx-t5000", "nvidia-jetson-agx-thor-t5000"):
    print(show(pid, cols))
print("IGX T5000 summary:", P["nvidia-igx-t5000"]["summary"])

section("Backup D — EOL products and current modules at similar power")
for pid, r in sorted(P.items()):
    if r["lifecycle_status"] == "EOL":
        print("EOL:", show(pid, ["product_category", "module_family", "power_envelope_w_max", "memory_gb", "form_factor"]))
