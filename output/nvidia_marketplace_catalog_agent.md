# NVIDIA Marketplace product catalog (generated, do not edit)

Each product lists `field: value [source file, page]`.
Fields ending in _super are Super-mode values; the matching field without _super is the base value.
'Not stated on this sheet' lists fields that other datasheets of the same product category print but this one does not: answer 'the datasheet does not state it', never 'no'. Fields printed for no product of that category (for example PoE ports on a bare module) do not apply to it.

## Catalog-wide notes
- (info) 15/20 products have no printed lifecycle status: ai-blox-blox-mx1010-1, nvidia-igx-orin-700, nvidia-igx-t5000, nvidia-igx-thor-developer-kit-mini, nvidia-jetson-agx-orin-32gb, nvidia-jetson-agx-orin-64gb, nvidia-jetson-agx-orin-industrial, nvidia-jetson-agx-thor-t5000, nvidia-jetson-agx-xavier-32gb, nvidia-jetson-nano, nvidia-jetson-orin-nx-16gb, nvidia-jetson-orin-nano-8gb, nvidia-jetson-orin-nano-super-developer-kit, nvidia-jetson-t4000, nvidia-jetson-xavier-nx-16gb
- (info) 5/20 products have no printed TOPS figure: ai-blox-blox-mx1010-1, nvidia-igx-t5000, nvidia-igx-thor-developer-kit-mini, nvidia-jetson-nano, nvidia-jetson-tx2
- (info) 1/20 products have no printed memory: ai-blox-blox-mx1010-1
- (info) ai_tops mixes bases across products (printed bases: ['INT8 TOPS (dense)', 'INT8 TOPS (sparse, Base)']; most sheets print none). Compare TOPS only within a family; use fp32_tflops for a like-for-like figure.

## AIB-MN33-S1  (`aetina-aib-mn33-s1`)

Summary (p.1): Aetina Mini Series palm-sized carrier board + Jetson Orin NX 8GB (Super Mode) platform, 117 TOPS, 1x GbE + 2x GbE PoE PSE (802.3af, 30W total), 2x 4-lane MIPI CSI-2, HDMI 2.0, 3x USB Type-A + OTG Type-C, CAN FD, RS-232/422/485, 7x GPIO, M.2 B/E/M-key with 128GB NVMe, 12-24 VDC, -25 to +80 °C.

- poe: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- hdmi: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- can_bus: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- m2_slot: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- m2_keys: B-key 3052, E-key 2230, M-key 2242 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- sim_slot: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- usb_ports: 4 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- digital_io: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- serial_com: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- mipi_camera_inputs: 2 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- m2_slots: 3 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- can_ports: 1 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- ethernet_ports: 3 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- poe_ports: 2 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- dio_channels_total: 7 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- serial_ports: 1 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- max_ethernet_gbps: 1 Gbps [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- poe_standard: 802.3af [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- power_input_v_min: 12 V [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- power_input_v_max: 24 V [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- poe_total_budget_w: 30 W [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- max_power_consumption_w: 78 W [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- memory_gb: 8 GB [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- onboard_storage_gb: 128 GB [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- operating_temp_max_c: 80 °C [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- operating_temp_min_c: -25 °C [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- operating_temp_condition: Depends on power mode [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- manufacturer: Aetina [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- product_line: Mini Series [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- lifecycle_status: Active [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- sdk_support: JetPack 6.2 [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- partner_programs: NVIDIA Jetson Partner Network [Aetina_AIB_MN33_S1_datasheet.pdf, p.1]
- certifications: CE, FCC Class A, UKCA [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- weight_g: 164 g [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- shock_rating: 10 G, IEC 60068-2-27, half sine, 11 ms duration [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- dimensions_mm: 128 × 96.75 × 27.44 mm [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- vibration_rating: 1 Grms, IEC 60068-2-64, random, 5 ~ 500 Hz, 1 hr/axis [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- ai_tops: 70 TOPS [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- fp32_tflops: 1.56 TFLOPS [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- ai_tops_super: 117 TOPS [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- fp32_tflops_super: 2.4 TFLOPS [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- wifi_bluetooth: Yes [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- cellular: 5G [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- compute_module: Jetson Orin NX 8GB [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- compute_platform: NVIDIA Jetson [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- module_family: Jetson Orin NX [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- humidity_rating: 95% @ 40°C (104°F) (non-condensing) [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]
- product_category: Partner Edge AI System [derived]
- catalog_modules_in_family: nvidia-jetson-orin-nx-16gb [Aetina_AIB_MN33_S1_datasheet.pdf, p.2]

Not stated on this sheet (other Partner Edge AI System sheets state it): marketplace_listings, application_domains, ai_tops_basis, drive_bays_2_5in, cooling, ip_rating, mounting_type, displayport, di_channels, do_channels, mpcie, mpcie_slots, pcie_max_gen, sd_card, gmsl_camera_inputs

QA notes:
- (info) compute module 'Jetson Orin NX 8GB' is not one of the catalog's datasheets
- (info) memory 8 GB matches no catalog module in family 'Jetson Orin NX' (catalog has [16] GB): likely a module variant without a datasheet here
- (info) ai_tops=70 has no printed basis (INT8/FP8/FP4, sparse/dense)

## Blox - MX1010-1  (`ai-blox-blox-mx1010-1`)

Summary (p.1): AI Blox BLOX edge AI system; supported Jetson families: Jetson Nano; cooling: Fanless.

- poe: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- hdmi: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- mpcie: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- can_bus: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- m2_slot: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- sim_slot: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- usb_ports: 1 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- digital_io: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- sd_card: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- can_ports: 1 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- ethernet_ports: 1 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- mpcie_slots: 1 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- dio_channels_total: 12 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- max_ethernet_gbps: 1 Gbps [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- power_input_v_min: 12 V [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- power_input_v_max: 24 V [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- onboard_storage_gb: 16 GB [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- cooling: Fanless [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- operating_temp_max_c: 60 °C [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- operating_temp_min_c: -25 °C [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- manufacturer: AI Blox [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- product_line: BLOX [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- marketplace_listings: NVIDIA Jetson Marketplace [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- partner_programs: NVIDIA Jetson Partner Network [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- certifications: CE [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- weight_g: 700 g [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- ip_rating: IP67 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- shock_rating: EN 60068-2-6/EN 60068-2-27 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- dimensions_mm: 115 × 41 × 227.2 mm [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- vibration_rating: EN 60068-2-6/EN 60068-2-27 [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- fp32_tflops: 0.236 TFLOPS [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- wifi_bluetooth: Yes [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- cellular: 4G/LTE [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.1]
- module_family: Jetson Nano [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.2]
- product_category: Partner Edge AI System [derived]
- catalog_modules_in_family: nvidia-jetson-nano [AI_Blox_Blox_MX1010_1_datasheet.pdf, p.2]

Not stated on this sheet (other Partner Edge AI System sheets state it): lifecycle_status, sdk_support, application_domains, compute_module, ai_tops, ai_tops_basis, memory_gb, drive_bays_2_5in, max_power_consumption_w, poe_standard, poe_total_budget_w, operating_temp_condition, humidity_rating, mounting_type, poe_ports, displayport, serial_com, serial_ports, di_channels, do_channels, m2_slots, m2_keys, pcie_max_gen, mipi_camera_inputs, gmsl_camera_inputs

QA notes:
- (info) shock and vibration rating are the identical text 'EN 60068-2-6/EN 60068-2-27'

## NRU-120S  (`neousys-nru-120s`)

Summary (p.1): Neousys NRU-120S belongs to NRU-120S Series and lists these compliance or environmental test references: CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G.

- poe: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- mpcie: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- can_bus: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- m2_slot: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- m2_keys: M-key 2280 [Neousys_NRU_120S_datasheet.pdf, p.1]
- sim_slot: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- usb_ports: 4 [Neousys_NRU_120S_datasheet.pdf, p.1]
- digital_io: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- serial_com: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- displayport: Yes [Neousys_NRU_120S_datasheet.pdf, p.1]
- pcie_max_gen: 3 [Neousys_NRU_120S_datasheet.pdf, p.1]
- m2_slots: 1 [Neousys_NRU_120S_datasheet.pdf, p.1]
- can_ports: 1 [Neousys_NRU_120S_datasheet.pdf, p.1]
- ethernet_ports: 4 [Neousys_NRU_120S_datasheet.pdf, p.1]
- poe_ports: 4 [Neousys_NRU_120S_datasheet.pdf, p.1]
- mpcie_slots: 1 [Neousys_NRU_120S_datasheet.pdf, p.1]
- dio_channels_total: 7 [Neousys_NRU_120S_datasheet.pdf, p.1]
- serial_ports: 1 [Neousys_NRU_120S_datasheet.pdf, p.1]
- max_ethernet_gbps: 1 Gbps [Neousys_NRU_120S_datasheet.pdf, p.1]
- di_channels: 3 [Neousys_NRU_120S_datasheet.pdf, p.1]
- do_channels: 4 [Neousys_NRU_120S_datasheet.pdf, p.1]
- poe_standard: 802.3at [Neousys_NRU_120S_datasheet.pdf, p.1]
- power_input_v_min: 8 V [Neousys_NRU_120S_datasheet.pdf, p.1]
- power_input_v_max: 35 V [Neousys_NRU_120S_datasheet.pdf, p.1]
- max_power_consumption_w: 30 W [Neousys_NRU_120S_datasheet.pdf, p.1]
- memory_gb: 32 GB [Neousys_NRU_120S_datasheet.pdf, p.1]
- onboard_storage_gb: 32 GB [Neousys_NRU_120S_datasheet.pdf, p.1]
- drive_bays_2_5in: 2 [Neousys_NRU_120S_datasheet.pdf, p.1]
- cooling: Fan/Fanless [Neousys_NRU_120S_datasheet.pdf, p.1]
- operating_temp_max_c: 70 °C [Neousys_NRU_120S_datasheet.pdf, p.1]
- operating_temp_min_c: -25 °C [Neousys_NRU_120S_datasheet.pdf, p.1]
- operating_temp_condition: Depends on power mode, Depends on installed peripherals [Neousys_NRU_120S_datasheet.pdf, p.1]
- manufacturer: Neousys [Neousys_NRU_120S_datasheet.pdf, p.1]
- product_line: NRU-120S Series [Neousys_NRU_120S_datasheet.pdf, p.2]
- lifecycle_status: EOL [Neousys_NRU_120S_datasheet.pdf, p.2]
- sdk_support: JetPack 4.4 [Neousys_NRU_120S_datasheet.pdf, p.2]
- marketplace_listings: NVIDIA Jetson Marketplace [Neousys_NRU_120S_datasheet.pdf, p.2]
- partner_programs: NVIDIA Jetson Partner Network [Neousys_NRU_120S_datasheet.pdf, p.2]
- certifications: CE, FCC Class A, EN 55032, EN 55035, MIL-STD-810G [Neousys_NRU_120S_datasheet.pdf, p.2]
- weight_g: 2700 g [Neousys_NRU_120S_datasheet.pdf, p.2]
- shock_rating: MIL-STD-810G, Method 516.7, Procedure I [Neousys_NRU_120S_datasheet.pdf, p.2]
- dimensions_mm: 173 × 230 × 66 mm [Neousys_NRU_120S_datasheet.pdf, p.2]
- mounting_type: Wall mount [Neousys_NRU_120S_datasheet.pdf, p.2]
- vibration_rating: MIL-STD-810G, Method 514.7, Category 4 [Neousys_NRU_120S_datasheet.pdf, p.2]
- ai_tops: 22 TOPS [Neousys_NRU_120S_datasheet.pdf, p.2]
- ai_tops_basis: INT8 TOPS (dense) [Neousys_NRU_120S_datasheet.pdf, p.2]
- fp32_tflops: 1.41 TFLOPS [Neousys_NRU_120S_datasheet.pdf, p.2]
- wifi_bluetooth: Yes [Neousys_NRU_120S_datasheet.pdf, p.2]
- cellular: 4G/LTE [Neousys_NRU_120S_datasheet.pdf, p.2]
- compute_module: Jetson AGX Xavier 32GB [Neousys_NRU_120S_datasheet.pdf, p.2]
- compute_platform: NVIDIA Jetson [Neousys_NRU_120S_datasheet.pdf, p.2]
- module_family: Jetson AGX Xavier [Neousys_NRU_120S_datasheet.pdf, p.2]
- humidity_rating: 10%~90%, non-condensing [Neousys_NRU_120S_datasheet.pdf, p.2]
- product_category: Partner Edge AI System [derived]
- linked_module_id: nvidia-jetson-agx-xavier-32gb [Neousys_NRU_120S_datasheet.pdf, p.2]
- catalog_modules_in_family: nvidia-jetson-agx-xavier-32gb [Neousys_NRU_120S_datasheet.pdf, p.2]

Not stated on this sheet (other Partner Edge AI System sheets state it): application_domains, poe_total_budget_w, ip_rating, hdmi, sd_card, mipi_camera_inputs, gmsl_camera_inputs

QA notes:
- (warning) ai_tops = 22 but its module nvidia-jetson-agx-xavier-32gb lists 32 (basis: system 'INT8 TOPS (dense)', module 'not printed')

## IGX Orin 700  (`nvidia-igx-orin-700`)

Summary (p.1): IGX Orin MicroATX board kit with dGPU support, functional safety, integrated dual 100Gb/s ConnectX-7 and BMC; up to 1705 TOPS, 64GB LPDDR5 with ECC, up to 125 W without dGPU, 10-year lifecycle (until 2033).

- memory_gb: 64 GB [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- cpu_cores: 12 [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- tensor_cores: 64 [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- gpu_cuda_cores: 2048 [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- device_type: Board Kit [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- ai_tops: 1705 TOPS [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- compute_platform: NVIDIA IGX [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- module_family: IGX Orin [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: Board Kit [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]
- summary_lifecycle_until: 2033 [NVIDIA_IGX_Orin_700_datasheet.pdf, p.1]

QA notes:
- (info) ai_tops=1705 has no printed basis (INT8/FP8/FP4, sparse/dense)
- (warning) ai_tops=1705 may include an optional discrete GPU (summary mentions dGPU); do not compare it with module-only TOPS

## IGX T5000  (`nvidia-igx-t5000`)

Summary (p.1): IGX Thor system-on-module (P/N 900-23834-0080-000) for custom carrier boards with optional functional safety; a separate SKU from Jetson T5000 (P/N 900-13834-0080-001) but form-factor and pin-compatible with it. 2070 FP4 TFLOPS (sparse), 2560-core Blackwell GPU, 14-core Neoverse-V3AE, 128GB LPDDR5X, 4x 25GbE, 699-pin B2B, 40-130 W; no dGPU support (use IGX T7000).

- power_envelope_w_min: 40 W [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- power_envelope_w_max: 130 W [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- memory_gb: 128 GB [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- memory_type: LPDDR5X [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 273 GB/s [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- cpu_cores: 14 [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- gpu_cuda_cores: 2560 [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- gpu_architecture: Blackwell [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- fp4_tflops: 2070 TFLOPS [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- compute_platform: NVIDIA IGX [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- module_family: IGX Thor [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- summary_cpu: 14-core Neoverse-V3AE [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- summary_ai_perf_basis: FP4 TFLOPS (sparse) [NVIDIA_IGX_T5000_datasheet.pdf, p.1]
- summary_part_numbers: 900-23834-0080-000, 900-13834-0080-001 [NVIDIA_IGX_T5000_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, tensor_cores, nvdla_engines, ai_tops, ai_tops_basis, fp32_tflops

## IGX Thor Developer Kit Mini  (`nvidia-igx-thor-developer-kit-mini`)

Summary (p.1): Compact IGX Thor development kit for robotic safety built on the IGX T5000 module; 2070 FP4 TFLOPS (sparse), 128GB LPDDR5X, QSFP28 4x25GbE, 5GbE RJ45, Wi-Fi 6E, safety MCU, 40-130 W. Size 243.19 x 112.40 x 56.88 mm (height includes feet, carrier board, module and thermal solution).

- sfp_qsfp_ports: 1 [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- max_ethernet_gbps: 25 Gbps [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- power_envelope_w_min: 40 W [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- power_envelope_w_max: 130 W [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- memory_gb: 128 GB [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- memory_type: LPDDR5X [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 273 GB/s [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- cpu_cores: 14 [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- gpu_cuda_cores: 2560 [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- gpu_architecture: Blackwell [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- device_type: Developer Kit [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- dimensions_mm: 243.19 × 112.4 × 56.88 mm [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- fp4_tflops: 2070 TFLOPS [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- compute_platform: NVIDIA IGX [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- module_family: IGX Thor [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: Developer Kit [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- summary_ai_perf_basis: FP4 TFLOPS (sparse) [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]
- catalog_modules_in_family: nvidia-igx-t5000 [NVIDIA_IGX_Thor_Developer_Kit_Mini_datasheet.pdf, p.1]

Not stated on this sheet (other Developer Kit sheets state it): tensor_cores, nvdla_engines, ai_tops

QA notes:
- (info) Developer Kit lists form factor '699-pin B2B (100x87mm)' — likely the module's, not the kit's

## Jetson AGX Orin 32GB  (`nvidia-jetson-agx-orin-32gb`)

Summary (p.1): Ampere SoM; up to 200 INT8 TOPS (sparse), 1792 CUDA + 56 Tensor cores, 8-core Cortex-A78AE, 32GB LPDDR5, 15–40W.

- power_envelope_w_min: 15 W [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- power_envelope_w_max: 40 W [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- power_envelope_super_w_min: 15 W [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- power_envelope_super_w_max: 60 W [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- memory_gb: 32 GB [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 204.8 GB/s [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- cpu_cores: 8 [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- tensor_cores: 56 [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 1792 [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- module_max_ttp_c: 80 °C [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- ai_tops: 200 TOPS [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- ai_tops_basis: INT8 TOPS (sparse, Base) [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- fp32_tflops: 3.8 TFLOPS [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- ai_tops_super: 241 TOPS [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- module_family: Jetson AGX Orin [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- summary_cpu: 8-core Cortex-A78AE [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS (sparse) [NVIDIA_Jetson_AGX_Orin_32GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status

## Jetson AGX Orin 64GB  (`nvidia-jetson-agx-orin-64gb`)

Summary (p.1): Flagship Ampere SoM; up to 275 INT8 TOPS (sparse), 2048 CUDA + 64 Tensor cores, 12-core Cortex-A78AE, 64GB LPDDR5 (204.8 GB/s), dual NVDLA, 15–60W.

- power_envelope_w_min: 15 W [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- power_envelope_w_max: 60 W [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- memory_gb: 64 GB [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 204.8 GB/s [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- cpu_cores: 12 [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- tensor_cores: 64 [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 2048 [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- module_max_ttp_c: 80 °C [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- ai_tops: 275 TOPS [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- fp32_tflops: 5.3 TFLOPS [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- module_family: Jetson AGX Orin [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- summary_cpu: 12-core Cortex-A78AE [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS (sparse) [NVIDIA_Jetson_AGX_Orin_64GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis

QA notes:
- (info) ai_tops=275 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS (sparse)'

## Jetson AGX Orin Industrial  (`nvidia-jetson-agx-orin-industrial`)

Summary (p.1): Industrial-grade Ampere SoM; up to 248 INT8 TOPS, 2048 CUDA + 64 Tensor cores, 64GB LPDDR5, extended temp, 15–75W; pin-compatible with AGX Orin.

- power_envelope_w_min: 15 W [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- power_envelope_w_max: 75 W [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- memory_gb: 64 GB [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 204.8 GB/s [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- cpu_cores: 12 [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- tensor_cores: 64 [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- gpu_cuda_cores: 2048 [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- module_max_ttp_c: 85 °C [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- ai_tops: 248 TOPS [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- fp32_tflops: 4.8 TFLOPS [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- module_family: Jetson AGX Orin [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS [NVIDIA_Jetson_AGX_Orin_Industrial_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis

QA notes:
- (info) ai_tops=248 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS'

## Jetson AGX Thor T5000  (`nvidia-jetson-agx-thor-t5000`)

Summary (p.1): Flagship Blackwell-generation SoM for physical AI/humanoid robotics; up to 2070 FP4 TFLOPS, 128GB LPDDR5X (273 GB/s), PCIe Gen5, 25GbE, dual NVDEC/NVENC, MIG-capable.

- power_envelope_w_min: 40 W [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- power_envelope_w_max: 130 W [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- memory_gb: 128 GB [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- memory_type: LPDDR5X [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 273 GB/s [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- cpu_cores: 14 [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- gpu_cuda_cores: 2560 [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- gpu_architecture: Blackwell [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- module_max_ttp_c: 80 °C [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- module_max_junction_c: 115 °C [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- ai_tops: 1035 TOPS [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- fp4_tflops: 2070 TFLOPS [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- fp32_tflops: 8.064 TFLOPS [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- module_family: Jetson Thor [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]
- summary_ai_perf_basis: FP4 TFLOPS [NVIDIA_Jetson_AGX_Thor_T5000_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, tensor_cores, nvdla_engines, ai_tops_basis, form_factor

QA notes:
- (info) ai_tops=1035 has no printed basis (INT8/FP8/FP4, sparse/dense)

## Jetson AGX Xavier 32GB  (`nvidia-jetson-agx-xavier-32gb`)

Summary (p.1): Volta SoM; up to 32 INT8 TOPS, 512 CUDA + 64 Tensor cores, 8-core Carmel, 32GB LPDDR4x, 10–30W.

- power_envelope_w_min: 10 W [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- power_envelope_w_max: 30 W [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- memory_gb: 32 GB [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- memory_type: LPDDR4x [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 136.5 GB/s [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- cpu_cores: 8 [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- tensor_cores: 64 [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 512 [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- gpu_architecture: Volta [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- module_max_ttp_c: 80 °C [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- form_factor: 699-pin B2B (100x87mm) [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- ai_tops: 32 TOPS [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- fp32_tflops: 1.41 TFLOPS [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- module_family: Jetson AGX Xavier [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- summary_cpu: 8-core Carmel [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS [NVIDIA_Jetson_AGX_Xavier_32GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis

QA notes:
- (info) ai_tops=32 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS'

## Jetson Nano  (`nvidia-jetson-nano`)

Summary (p.1): Entry Maxwell SoM; 472 GFLOPS FP16, 128 CUDA cores, 4-core Cortex-A57, 4GB LPDDR4 (25.6 GB/s), 5–10W; for entry edge AI/IoT.

- power_envelope_w_min: 5 W [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- power_envelope_w_max: 10 W [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- memory_gb: 4 GB [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- memory_type: LPDDR4 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 25.6 GB/s [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- cpu_cores: 4 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- tensor_cores: 0 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- nvdla_engines: 0 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- gpu_cuda_cores: 128 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- gpu_architecture: Maxwell [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- form_factor: 260-pin SO-DIMM (69.6x45mm) [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- fp32_tflops: 0.236 TFLOPS [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- module_family: Jetson Nano [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- summary_fp16: 472 GFLOPS FP16 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]
- summary_cpu: 4-core Cortex-A57 [NVIDIA_Jetson_Nano_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops, ai_tops_basis

## Jetson Orin Nano 8GB  (`nvidia-jetson-orin-nano-8gb`)

Summary (p.1): Entry Ampere SoM; up to 67 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 6-core Cortex-A78AE, 8GB LPDDR5 (102 GB/s), 7–25W.

- power_envelope_w_min: 7 W [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- power_envelope_w_max: 15 W [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- power_envelope_super_w_min: 7 W [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- power_envelope_super_w_max: 25 W [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- memory_gb: 8 GB [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 68 GB/s [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- memory_bandwidth_super_gbps: 102 GB/s [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- cpu_cores: 6 [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- tensor_cores: 32 [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- nvdla_engines: 0 [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 1024 [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- module_max_junction_c: 105 °C [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- form_factor: 260-pin SO-DIMM (69.6x45mm) [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- ai_tops: 40 TOPS [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- ai_tops_super: 67 TOPS [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- fp32_tflops_super: 2.1 TFLOPS [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- module_family: Jetson Orin Nano [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- summary_cpu: 6-core Cortex-A78AE [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS (Super mode) [NVIDIA_Jetson_Orin_Nano_8GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis, fp32_tflops

QA notes:
- (info) summary power (W) '7–25W' is the Super-mode value; table base value is (7, 15)
- (info) summary memory bandwidth (GB/s) '102 GB/s' is the Super-mode value; table base value is 68
- (info) ai_tops=40 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS (Super mode)'

## Jetson Orin Nano Super Developer Kit  (`nvidia-jetson-orin-nano-super-developer-kit`)

Summary (p.1): Compact dev kit (67 TOPS Super mode), $249; reference carrier compatible with all Orin NX/Orin Nano modules.

- max_ethernet_gbps: 1 Gbps [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- power_envelope_w_min: 7 W [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- power_envelope_w_max: 15 W [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- power_envelope_super_w_min: 7 W [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- power_envelope_super_w_max: 25 W [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- memory_gb: 8 GB [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 68 GB/s [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- memory_bandwidth_super_gbps: 102 GB/s [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- cpu_cores: 6 [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- tensor_cores: 32 [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- nvdla_engines: 0 [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- gpu_cuda_cores: 1024 [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- operating_temp_max_c: 35 °C [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- operating_temp_min_c: 0 °C [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- device_type: Developer Kit [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- form_factor: 260-pin SO-DIMM (69.6x45mm) [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- ai_tops: 40 TOPS [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- ai_tops_super: 67 TOPS [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- fp32_tflops_super: 2.1 TFLOPS [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- module_family: Jetson Orin Nano [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: Developer Kit [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- summary_price_usd: 249 USD [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]
- catalog_modules_in_family: nvidia-jetson-orin-nano-8gb [NVIDIA_Jetson_Orin_Nano_Super_Developer_Kit_datasheet.pdf, p.1]

Not stated on this sheet (other Developer Kit sheets state it): dimensions_mm, sfp_qsfp_ports

QA notes:
- (info) ai_tops=40 has no printed basis (INT8/FP8/FP4, sparse/dense)
- (info) Developer Kit lists form factor '260-pin SO-DIMM (69.6x45mm)' — likely the module's, not the kit's

## Jetson Orin NX 16GB  (`nvidia-jetson-orin-nx-16gb`)

Summary (p.1): Compact Ampere SoM; up to 157 INT8 TOPS (Super mode), 1024 CUDA + 32 Tensor cores, 8-core Cortex-A78AE, 16GB LPDDR5, 10–40W.

- power_envelope_w_min: 10 W [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- power_envelope_w_max: 25 W [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- power_envelope_super_w_min: 10 W [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- power_envelope_super_w_max: 40 W [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- memory_gb: 16 GB [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- memory_type: LPDDR5 [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 102 GB/s [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- memory_bandwidth_super_gbps: 102 GB/s [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- cpu_cores: 8 [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- tensor_cores: 32 [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 1024 [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- gpu_architecture: Ampere [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- module_max_junction_c: 105 °C [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- form_factor: 260-pin SO-DIMM (69.6x45mm) [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- ai_tops: 100 TOPS [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- fp32_tflops: 1.88 TFLOPS [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- ai_tops_super: 157 TOPS [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- fp32_tflops_super: 2.4 TFLOPS [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- module_family: Jetson Orin NX [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- summary_cpu: 8-core Cortex-A78AE [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS (Super mode) [NVIDIA_Jetson_Orin_NX_16GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis

QA notes:
- (info) summary power (W) '10–40W' is the Super-mode value; table base value is (10, 25)
- (info) ai_tops=100 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS (Super mode)'

## Jetson T4000  (`nvidia-jetson-t4000`)

Summary (p.1): Mid-tier Blackwell Thor SoM; up to 1200 FP4 TFLOPS, 64GB memory, 40–70W — over 4x AGX Orin AI compute with high energy efficiency.

- power_envelope_w_min: 40 W [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- power_envelope_w_max: 70 W [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- memory_gb: 64 GB [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- memory_type: LPDDR5X [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 273 GB/s [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- cpu_cores: 12 [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- gpu_cuda_cores: 1536 [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- gpu_architecture: Blackwell [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- module_max_ttp_c: 75 °C [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- module_max_junction_c: 115 °C [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- ai_tops: 600 TOPS [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- fp4_tflops: 1200 TFLOPS [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- fp32_tflops: 4.7 TFLOPS [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- module_family: Jetson Thor [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]
- summary_ai_perf_basis: FP4 TFLOPS [NVIDIA_Jetson_T4000_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, tensor_cores, nvdla_engines, ai_tops_basis, form_factor

QA notes:
- (info) ai_tops=600 has no printed basis (INT8/FP8/FP4, sparse/dense)

## Jetson TX2  (`nvidia-jetson-tx2`)

Summary (p.1): Pascal SoM; 1.33 TFLOPS FP16, 256 CUDA cores, dual-Denver + 4-core Cortex-A57, 8GB LPDDR4, 7.5–15W.

- power_envelope_w_min: 7.5 W [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- power_envelope_w_max: 15 W [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- memory_gb: 8 GB [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- memory_type: LPDDR4 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 59.7 GB/s [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- cpu_cores: 6 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- tensor_cores: 0 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- nvdla_engines: 0 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- gpu_cuda_cores: 256 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- gpu_architecture: Pascal [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- module_max_ttp_c: 80 °C [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- lifecycle_status: EOL [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- form_factor: 400-pin B2B (50x87mm) [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- fp32_tflops: 0.666 TFLOPS [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- module_family: Jetson TX2 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- summary_fp16: 1.33 TFLOPS FP16 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]
- summary_cpu: dual-Denver + 4-core Cortex-A57 [NVIDIA_Jetson_TX2_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): ai_tops, ai_tops_basis

## Jetson Xavier NX 16GB  (`nvidia-jetson-xavier-nx-16gb`)

Summary (p.1): Compact Volta SoM; up to 21 INT8 TOPS, 384 CUDA + 48 Tensor cores, 6-core Carmel, 16GB LPDDR4x, 10–20W.

- power_envelope_w_min: 10 W [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- power_envelope_w_max: 20 W [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- memory_gb: 16 GB [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- memory_type: LPDDR4x [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- memory_bandwidth_gbps: 59.7 GB/s [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- cpu_cores: 6 [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- tensor_cores: 48 [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- nvdla_engines: 2 [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- gpu_cuda_cores: 384 [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- gpu_architecture: Volta [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- module_max_junction_c: 90 °C [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- device_type: System-on-Module [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- form_factor: 260-pin SO-DIMM (69.6x45mm) [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- ai_tops: 21 TOPS [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- fp32_tflops: 0.845 TFLOPS [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- compute_platform: NVIDIA Jetson [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- module_family: Jetson Xavier NX [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- manufacturer: NVIDIA [derived]
- product_category: System-on-Module [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- summary_cpu: 6-core Carmel [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]
- summary_ai_perf_basis: INT8 TOPS [NVIDIA_Jetson_Xavier_NX_16GB_datasheet.pdf, p.1]

Not stated on this sheet (other System-on-Module sheets state it): lifecycle_status, ai_tops_basis

QA notes:
- (info) ai_tops=21 has no printed basis (INT8/FP8/FP4, sparse/dense); summary wording: 'INT8 TOPS'

## reComputer Industrial J2012  (`seeed-studio-recomputer-industrial-j2012`)

Summary (p.1): Seeed fanless rugged industrial edge AI computer on Jetson (Xavier NX); 2x RJ45 (PoE opt), RS232/422/485+CAN, IP40, shock 50G, -20~60C, 128GB NVMe, JetPack.

- poe: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- hdmi: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- mpcie: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- can_bus: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- m2_slot: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- m2_keys: B-key, M-key [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- sim_slot: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- usb_ports: 5 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- digital_io: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- serial_com: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- mipi_camera_inputs: 2 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- pcie_max_gen: 4 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- m2_slots: 2 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- can_ports: 1 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- ethernet_ports: 2 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- poe_ports: 1 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- mpcie_slots: 1 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- dio_channels_total: 8 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- serial_ports: 1 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- max_ethernet_gbps: 1 Gbps [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- di_channels: 4 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- do_channels: 4 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- poe_standard: 802.3af [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- power_input_v_min: 12 V [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- power_input_v_max: 24 V [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- memory_gb: 16 GB [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- onboard_storage_gb: 128 GB [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- cooling: Fanless [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- operating_temp_max_c: 60 °C [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- operating_temp_min_c: -20 °C [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- operating_temp_condition: Requires airflow [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- manufacturer: Seeed Studio [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- product_line: Seeed reComputer Industrial [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.1]
- lifecycle_status: EOL [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- sdk_support: JetPack 5.1.3 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- marketplace_listings: NVIDIA Jetson Marketplace [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- partner_programs: NVIDIA Jetson Partner Network [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- certifications: CE, FCC, KC, REACH, RoHS, UKCA [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- weight_g: 1570 g [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- ip_rating: IP40 [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- shock_rating: 50G peak acceleration (11 msec) [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- dimensions_mm: 155 × 159 × 57 mm [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- mounting_type: Desktop, DIN rail, Wall mount, VESA [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- vibration_rating: 3 Grms @ 5 ~ 500 Hz, random, 1 hr/axis [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- ai_tops: 21 TOPS [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- fp32_tflops: 0.845 TFLOPS [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- wifi_bluetooth: Yes [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- cellular: 5G [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- compute_module: Jetson Xavier NX 16GB [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- compute_platform: NVIDIA Jetson [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- module_family: Jetson Xavier NX [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- humidity_rating: 95% @ 40 °C (non-condensing) [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- product_category: Partner Edge AI System [derived]
- linked_module_id: nvidia-jetson-xavier-nx-16gb [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]
- catalog_modules_in_family: nvidia-jetson-xavier-nx-16gb [Seeed_Studio_reComputer_Industrial_J2012_datasheet.pdf, p.2]

Not stated on this sheet (other Partner Edge AI System sheets state it): application_domains, ai_tops_basis, drive_bays_2_5in, max_power_consumption_w, poe_total_budget_w, displayport, sd_card, gmsl_camera_inputs

QA notes:
- (info) ai_tops=21 has no printed basis (INT8/FP8/FP4, sparse/dense)
- (info) fanless but operating temp condition says 'Requires airflow'

## EAC-2100  (`vecow-eac-2100`)

Summary (p.1): Vecow EAC-2100 fanless edge AI system on Jetson Xavier NX (21 TOPS); 4 GMSL2 Fakra-Z, 4 GigE LAN w/ 2 PoE+, CAN, 9-50V.

- poe: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- hdmi: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- can_bus: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- m2_slot: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- m2_keys: B-key 3052, E-key 2230, M-key 2280 [Vecow_EAC_2100_datasheet.pdf, p.1]
- sim_slot: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- usb_ports: 6 [Vecow_EAC_2100_datasheet.pdf, p.1]
- sd_card: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- serial_com: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- displayport: Yes [Vecow_EAC_2100_datasheet.pdf, p.1]
- m2_slots: 3 [Vecow_EAC_2100_datasheet.pdf, p.1]
- can_ports: 1 [Vecow_EAC_2100_datasheet.pdf, p.1]
- ethernet_ports: 4 [Vecow_EAC_2100_datasheet.pdf, p.1]
- poe_ports: 2 [Vecow_EAC_2100_datasheet.pdf, p.1]
- serial_ports: 2 [Vecow_EAC_2100_datasheet.pdf, p.1]
- gmsl_camera_inputs: 4 [Vecow_EAC_2100_datasheet.pdf, p.1]
- max_ethernet_gbps: 1 Gbps [Vecow_EAC_2100_datasheet.pdf, p.1]
- poe_standard: 802.3at [Vecow_EAC_2100_datasheet.pdf, p.1]
- power_input_v_min: 9 V [Vecow_EAC_2100_datasheet.pdf, p.1]
- power_input_v_max: 50 V [Vecow_EAC_2100_datasheet.pdf, p.1]
- memory_gb: 8 GB [Vecow_EAC_2100_datasheet.pdf, p.1]
- onboard_storage_gb: 16 GB [Vecow_EAC_2100_datasheet.pdf, p.1]
- cooling: Fanless [Vecow_EAC_2100_datasheet.pdf, p.1]
- operating_temp_max_c: 65 °C [Vecow_EAC_2100_datasheet.pdf, p.1]
- operating_temp_min_c: -20 °C [Vecow_EAC_2100_datasheet.pdf, p.1]
- operating_temp_condition: Depends on power mode [Vecow_EAC_2100_datasheet.pdf, p.1]
- manufacturer: Vecow [Vecow_EAC_2100_datasheet.pdf, p.1]
- product_line: Vecow EAC-2000 [Vecow_EAC_2100_datasheet.pdf, p.1]
- lifecycle_status: Active [Vecow_EAC_2100_datasheet.pdf, p.1]
- marketplace_listings: NVIDIA Jetson Marketplace [Vecow_EAC_2100_datasheet.pdf, p.1]
- partner_programs: NVIDIA Jetson Partner Network [Vecow_EAC_2100_datasheet.pdf, p.1]
- certifications: CE, FCC, EN50155, EN50121-3-2 [Vecow_EAC_2100_datasheet.pdf, p.1]
- weight_g: 1300 g [Vecow_EAC_2100_datasheet.pdf, p.1]
- shock_rating: MIL-STD-810G, Method 516.7, Procedure I [Vecow_EAC_2100_datasheet.pdf, p.2]
- dimensions_mm: 106.2 × 150 × 62 mm [Vecow_EAC_2100_datasheet.pdf, p.2]
- mounting_type: Wall mount, DIN rail [Vecow_EAC_2100_datasheet.pdf, p.2]
- vibration_rating: MIL-STD-810G, Method 514.7, Procedure I, Category 4 [Vecow_EAC_2100_datasheet.pdf, p.2]
- application_domains: railway [Vecow_EAC_2100_datasheet.pdf, p.2]
- ai_tops: 21 TOPS [Vecow_EAC_2100_datasheet.pdf, p.2]
- fp32_tflops: 0.845 TFLOPS [Vecow_EAC_2100_datasheet.pdf, p.2]
- cellular: 5G [Vecow_EAC_2100_datasheet.pdf, p.2]
- compute_platform: NVIDIA Jetson [Vecow_EAC_2100_datasheet.pdf, p.2]
- module_family: Jetson Xavier NX [Vecow_EAC_2100_datasheet.pdf, p.2]
- humidity_rating: 5% ~ 95% non-condensing [Vecow_EAC_2100_datasheet.pdf, p.2]
- product_category: Partner Edge AI System [derived]
- catalog_modules_in_family: nvidia-jetson-xavier-nx-16gb [Vecow_EAC_2100_datasheet.pdf, p.2]

Not stated on this sheet (other Partner Edge AI System sheets state it): sdk_support, compute_module, ai_tops_basis, drive_bays_2_5in, max_power_consumption_w, poe_total_budget_w, ip_rating, digital_io, dio_channels_total, di_channels, do_channels, mpcie, mpcie_slots, pcie_max_gen, mipi_camera_inputs, wifi_bluetooth

QA notes:
- (info) memory 8 GB matches no catalog module in family 'Jetson Xavier NX' (catalog has [16] GB): likely a module variant without a datasheet here
- (info) ai_tops=21 has no printed basis (INT8/FP8/FP4, sparse/dense)
