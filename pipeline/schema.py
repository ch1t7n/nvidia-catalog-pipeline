"""Catalog schema: maps datasheet attributes to typed catalog columns.

Each datasheet row is (Spec type, Attribute, Value). We map the printed
Attribute name to one canonical column with a value *kind* that tells the
normaliser how to parse it. Attributes we have never seen are NOT dropped:
they get an auto-generated column and a QA flag (see normalize.py).
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Field:
    column: str          # canonical column name (wide sheet)
    group: str           # logical group, used for ordering + data dictionary
    kind: str            # number | range | bool | temp | dims | speed | text | list
    unit: str = ""       # expected unit after parsing ("" = unitless)
    description: str = ""


# Printed attribute name (as it appears in the PDF) -> Field
ATTRIBUTE_MAP: dict[str, Field] = {
    # ---- Identity / ecosystem ---------------------------------------------
    "Manufacturer": Field("manufacturer", "Identity", "text", "", "Maker. Printed on partner sheets; for NVIDIA sheets derived from the filename (see Specs)"),
    "Device Type": Field("device_type", "Identity", "text", "", "Device type as printed (NVIDIA sheets only)"),
    "Product Line": Field("product_line", "Identity", "text", "", "Product line / series"),
    "Lifecycle Status": Field("lifecycle_status", "Identity", "text", "", "Active / EOL, when the datasheet states it"),
    "SDK Support": Field("sdk_support", "Software", "text", "", "JetPack version listed"),
    "Marketplace Listings": Field("marketplace_listings", "Ecosystem", "list", "", "Marketplaces the product is listed on"),
    "Partner Programs": Field("partner_programs", "Ecosystem", "list", "", "Partner programmes"),
    "Application Domains": Field("application_domains", "Ecosystem", "list", "", "Target application domains"),
    # ---- Compatibility ----------------------------------------------------
    "Compute Platforms": Field("compute_platform", "Compatibility", "text", "", "NVIDIA Jetson or NVIDIA IGX"),
    "Compute Module Families": Field("module_family", "Compatibility", "text", "", "Module family the product is (or is built on)"),
    "Compute Modules": Field("compute_module", "Compatibility", "text", "", "Exact module inside a partner system, when stated"),
    # ---- Compute ----------------------------------------------------------
    "GPU Architecture": Field("gpu_architecture", "Compute", "text", "", "Maxwell / Pascal / Volta / Ampere / Blackwell"),
    "GPU CUDA Cores": Field("gpu_cuda_cores", "Compute", "number", "", "CUDA cores"),
    "Tensor Cores": Field("tensor_cores", "Compute", "number", "", "Tensor cores"),
    "NVDLA Engines": Field("nvdla_engines", "Compute", "number", "", "Deep-learning accelerator engines"),
    "CPU Cores": Field("cpu_cores", "Compute", "number", "", "CPU cores"),
    # ---- Performance ------------------------------------------------------
    "Max AI Performance (TOPS)": Field("ai_tops", "Performance", "number", "TOPS", "Max AI performance, default/base mode, as printed (basis varies: see ai_tops_basis)"),
    "Max AI Performance, Super mode (TOPS)": Field("ai_tops_super", "Performance", "number", "TOPS", "Max AI performance in Super mode"),
    "AI Performance Basis": Field("ai_tops_basis", "Performance", "text", "", "Precision/sparsity basis of ai_tops, when printed"),
    "Max FP4 AI Performance (TFLOPS)": Field("fp4_tflops", "Performance", "number", "TFLOPS", "FP4 AI performance (Blackwell/Thor)"),
    "Max FP32 TFLOPS": Field("fp32_tflops", "Performance", "number", "TFLOPS", "FP32 performance, base mode"),
    "Max FP32 TFLOPS, Super mode": Field("fp32_tflops_super", "Performance", "number", "TFLOPS", "FP32 performance, Super mode"),
    # ---- Memory / storage -------------------------------------------------
    "Memory": Field("memory_gb", "Memory", "number", "GB", "System memory"),
    "Memory Type": Field("memory_type", "Memory", "text", "", "LPDDR4 / LPDDR4x / LPDDR5 / LPDDR5X"),
    "Memory Bandwidth (GB/s)": Field("memory_bandwidth_gbps", "Memory", "number", "GB/s", "Memory bandwidth, base mode"),
    "Memory Bandwidth, Super mode (GB/s)": Field("memory_bandwidth_super_gbps", "Memory", "number", "GB/s", "Memory bandwidth, Super mode"),
    "Onboard Storage": Field("onboard_storage_gb", "Storage", "number", "GB", "Onboard storage"),
    '2.5" Drive Bays': Field("drive_bays_2_5in", "Storage", "number", "", '2.5" drive bays'),
    # ---- Power ------------------------------------------------------------
    "Power Envelope": Field("power_envelope_w", "Power", "range", "W", "Module power envelope, base mode (min/max)"),
    "Power Envelope, Super mode": Field("power_envelope_super_w", "Power", "range", "W", "Module power envelope, Super mode (min/max)"),
    "Power Input": Field("power_input_v", "Power", "range", "V", "DC input voltage range (systems)"),
    "Max Power Consumption": Field("max_power_consumption_w", "Power", "number", "W", "Max system power draw"),
    "PoE Standard": Field("poe_standard", "Power", "text", "", "802.3af / 802.3at"),
    "PoE Total Power Budget (W)": Field("poe_total_budget_w", "Power", "number", "W", "Total PoE budget across ports"),
    # ---- Thermal ----------------------------------------------------------
    "Module Max TTP Temperature": Field("module_max_ttp_c", "Thermal", "temp", "°C", "Max thermal-transfer-plate temperature (modules)"),
    "Module Max Junction Temperature": Field("module_max_junction_c", "Thermal", "temp", "°C", "Max junction temperature (modules)"),
    "Min Operating Temp (device)": Field("operating_temp_min_c", "Thermal", "temp", "°C", "Min ambient operating temperature (devices/systems)"),
    "Max Operating Temp (device)": Field("operating_temp_max_c", "Thermal", "temp", "°C", "Max ambient operating temperature (devices/systems)"),
    "Operating Temp Condition": Field("operating_temp_condition", "Thermal", "text", "", "Caveat attached to the operating temperature range"),
    "Cooling": Field("cooling", "Thermal", "text", "", "Fanless / Fan / Fan/Fanless"),
    "Humidity Rating": Field("humidity_rating", "Environmental", "text", "", "Humidity rating (as printed)"),
    # ---- Mechanical -------------------------------------------------------
    "Form Factor": Field("form_factor", "Mechanical", "text", "", "Module connector / footprint"),
    "Dimensions": Field("dimensions_mm", "Mechanical", "dims", "mm", "Dimensions as printed (L x W x H)"),
    "Weight": Field("weight_g", "Mechanical", "number", "g", "Weight"),
    "IP Rating": Field("ip_rating", "Mechanical", "text", "", "Ingress protection rating"),
    "Shock Rating": Field("shock_rating", "Mechanical", "text", "", "Shock test standard / level"),
    "Vibration Rating": Field("vibration_rating", "Mechanical", "text", "", "Vibration test standard / level"),
    "Mounting Type": Field("mounting_type", "Mechanical", "list", "", "Mounting options"),
    # ---- Compliance -------------------------------------------------------
    "Certifications": Field("certifications", "Compliance", "list", "", "Certifications / compliance references"),
    # ---- I/O --------------------------------------------------------------
    "Ethernet Ports": Field("ethernet_ports", "I/O", "number", "", "Ethernet port count"),
    "Max Ethernet Speed": Field("max_ethernet_gbps", "I/O", "speed", "Gbps", "Fastest Ethernet port"),
    "SFP/QSFP Ports": Field("sfp_qsfp_ports", "I/O", "number", "", "SFP/QSFP cages"),
    "PoE": Field("poe", "I/O", "bool", "", "Has PoE"),
    "PoE Port Count": Field("poe_ports", "I/O", "number", "", "PoE port count"),
    "USB Ports": Field("usb_ports", "I/O", "number", "", "USB port count"),
    "HDMI": Field("hdmi", "I/O", "bool", "", "Has HDMI"),
    "DisplayPort": Field("displayport", "I/O", "bool", "", "Has DisplayPort"),
    "CAN Bus": Field("can_bus", "I/O", "bool", "", "Has CAN bus"),
    "CAN Port Count": Field("can_ports", "I/O", "number", "", "CAN port count"),
    "Serial COM": Field("serial_com", "I/O", "bool", "", "Has serial COM"),
    "Serial Port Count": Field("serial_ports", "I/O", "number", "", "Serial port count"),
    "Digital IO": Field("digital_io", "I/O", "bool", "", "Has digital I/O"),
    "Digital I/O Channels (Total)": Field("dio_channels_total", "I/O", "number", "", "Total digital I/O channels"),
    "Digital Input Channels": Field("di_channels", "I/O", "number", "", "Digital input channels"),
    "Digital Output Channels": Field("do_channels", "I/O", "number", "", "Digital output channels"),
    "M.2 Slot": Field("m2_slot", "I/O", "bool", "", "Has M.2 slot(s)"),
    "M.2 Slot Count": Field("m2_slots", "I/O", "number", "", "M.2 slot count"),
    "M.2 Slots (Key / Size)": Field("m2_keys", "I/O", "list", "", "M.2 key / size"),
    "mPCIe": Field("mpcie", "I/O", "bool", "", "Has mini-PCIe"),
    "Mini-PCIe Slot Count": Field("mpcie_slots", "I/O", "number", "", "Mini-PCIe slot count"),
    "PCIe Max Generation": Field("pcie_max_gen", "I/O", "number", "", "Highest PCIe generation"),
    "SIM Slot": Field("sim_slot", "I/O", "bool", "", "Has SIM slot"),
    "SD/TF Card": Field("sd_card", "I/O", "bool", "", "Has SD/TF slot"),
    "MIPI Camera Inputs": Field("mipi_camera_inputs", "I/O", "number", "", "MIPI CSI camera inputs"),
    "GMSL Camera Inputs": Field("gmsl_camera_inputs", "I/O", "number", "", "GMSL camera inputs"),
    # ---- Connectivity -----------------------------------------------------
    "WiFi/Bluetooth": Field("wifi_bluetooth", "Connectivity", "bool", "", "Has Wi-Fi/Bluetooth"),
    "Cellular": Field("cellular", "Connectivity", "text", "", "Cellular generation (4G/LTE, 5G)"),
}

# Columns the pipeline derives (not printed as a table row). Provenance for
# each is recorded in the Specs sheet with parse_status explaining the rule.
DERIVED_FIELDS: list[Field] = [
    Field("product_id", "Identity", "text", "", "Stable slug of the product name (derived)"),
    Field("product_name", "Identity", "text", "", "Product name = datasheet title (page 1)"),
    Field("product_category", "Identity", "text", "", "Device Type if printed, else 'Partner Edge AI System' (derived)"),
    Field("linked_module_id", "Compatibility", "text", "", "product_id of compute_module if that module is in this catalog (derived)"),
    Field("catalog_modules_in_family", "Compatibility", "list", "", "Catalog SoMs in the same module family (derived)"),
    Field("summary", "Summary", "text", "", "One-paragraph description under the title (page 1), verbatim"),
    Field("summary_price_usd", "Summary", "number", "USD", "Price, if the summary mentions one (regex)"),
    Field("summary_cpu", "Summary", "text", "", "CPU description, if the summary mentions one (regex)"),
    Field("summary_fp16", "Summary", "text", "", "FP16 performance, if the summary mentions it (regex)"),
    Field("summary_part_numbers", "Summary", "list", "", "Part numbers mentioned in the summary (regex)"),
    Field("summary_lifecycle_until", "Summary", "number", "", "Lifecycle end year, if the summary mentions one (regex)"),
    Field("summary_ai_perf_basis", "Summary", "text", "", "Precision/sparsity wording of the headline AI figure in the summary (regex)"),
]

GROUP_ORDER = [
    "Identity", "Compatibility", "Compute", "Performance", "Memory", "Power",
    "Thermal", "Environmental", "Mechanical", "I/O", "Storage", "Connectivity",
    "Compliance", "Software", "Ecosystem", "Summary", "Other",
]

# Columns that get split into numeric sub-columns in the wide sheet.
RANGE_SUFFIXES = ("_min", "_max")
DIMS_SUFFIXES = ("_l", "_w", "_h")
