# [System] RPG — The Third System: Unified Cardinal-Crucible Engine
**Sector-07882 (Washington, NJ) Persistent TTRPG & AI Simulation Architecture**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.38+-FF4B4B.svg)](https://streamlit.io/)
[![Hardware](https://img.shields.io/badge/GPU-NVIDIA%20L4%2024GB-76B900.svg)](https://www.nvidia.com/en-us/data-center/l4/)

---

## 🚀 Webserver AI Models, Context Tokens & Telemetry Usage

### 1. Dedicated Cloud & Edge Hardware Specs
- **Host Instance:** `fractured-reality-host` (`g2-standard-4` GCP Spot VM, `us-west1-a`, External IP: `136.67.107.14`)
- **Primary GPU:** NVIDIA L4 Tensor Core GPU (`24,576 MiB` / `24 GB` GDDR6 VRAM, `23,034 MiB` allocatable)
- **VRAM Utilization:** `16,764 MiB` active / `72.8%` allocated (`5,802 MiB` free headroom for image/speculative generation)
- **Host RAM & CPU:** `15.62 GB` System RAM, 4 vCPUs (Intel Xeon / AMD EPYC)
- **Zero-Cost Inference:** **`$0.00` API cost** utilizing local GPU KoboldCpp Daemons with zero-data-loss Spot preemption watchdog (`spot_watchdog.py`).

### 2. Deployed Model Arsenal & Multi-AI Routing
The system utilizes a hybrid local-L4 and cloud-tier architecture orchestrated via [`backend/ai_router.py`](backend/ai_router.py):

| Service Port | Model Name | Architecture / Quantization | Role in System RPG |
|---|---|---|---|
| **Port 5001** | `TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf` | 24B Parameter Dense LLM (`--gpulayers 99 --flashattention --quantkv 2`) | Primary GM & Narrative Engine, 4-Block Turn Resolution |
| **Port 5001 (Alt)** | `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf` | 30B MoE (Active 3B Parameters) | High-throughput dialogue and tactical NPC simulation |
| **Port 5001 (Alt)** | `DeepSeek-R1-Distill-Qwen-32B-abliterated-IQ4_XS.gguf` | 32B Reasoning Distill | Deep tactical planning, dungeon puzzle logic, M1–M4 audits |
| **Port 5001 (Alt)** | `gemma-3-27b-it-abliterated-q4_k_m.gguf` | 27B Instruction-tuned dense model | Class balance checks and mechanical math validation |
| **Port 5002** | `CyberRealisticPony_V18.0_F16.safetensors` | SDXL Checkpoint (`2.6 GB` VRAM footprint) | Broadcast & Tactical Visualizer, Scene Illustration |
| **Cloud Tier** | `gemini-3.1-pro-preview` / `gemini-2.5-flash` | Multimodal Large Foundation Model | High-altitude worldbook indexing, 1M token context funneling |

*Hot-swap model switching is managed locally via `swap-model.sh` and `/api/model/switch` endpoints in under 47 seconds.*

---

## 🧠 Context Token Budgeting & Architecture

The context pipeline is compiled through a strict 5-layer budget system defined in [`backend/context_engine.py`](backend/context_engine.py):

```mermaid
flowchart TD
    A["Total Configured Max Context Window: 65,536 Tokens (64K KV-Quant)"] --> B["Layer 1: 0-Token Dormant Keyword Scanner\n(Presets Worldbook, 0 overhead until matched)"]
    A --> C["Layer 2: Tri-System State Slice\n([System] vs [System] vs [System] - 250-400 tokens)"]
    A --> D["Layer 3: Sliding Chat History & HUD Strip\n(Stale telemetry pruned, rolling narrative preserved)"]
    A --> E["Layer 4: @Depth 1 Author's Note Injection\n(2nd-person GM tone, tactical beats, threat telegraph)"]
    A --> F["Layer 5: Episodic Memory Chronicle & Off-Scenario Plots\n(Citadel progression, NPC background agendas)"]
```

### Context Usage Telemetry Log
- **Configured Maximum Context Window:** **`65,536` tokens** (`64K` KV-quantized context with FlashAttention)
- **Audit Pass #1 Context Usage:** `247` prompt tokens + `398` completion tokens = **`645` total tokens** (`0.98%` context utilization)
- **Audit Pass #2 (Log & Manifest Digest) Context Usage:** `9,154` prompt tokens + `900` completion tokens = **`10,054` total tokens** (`15.34%` context utilization, `92.46s` local L4 execution)
- **Cumulative Session Webserver AI Usage:** **`10,699` / `65,536` tokens (`16.33%` context utilization, `$0.00` API cost)**
- **Average Inference Latency:** `38-52 ms/token` on NVIDIA L4 with FlashAttention enabled.

---

## ⚔️ Game Mechanics & Engine Overview

1. **3-Action Economy:** Action points for moves, abilities, and quick reactions.
2. **Tri-System Dynamic State Machine:** Balancing Syndicate authority, Yggdrasil nature-mesh, and Glitch_3r0r reality fissures.
3. **Priority #2 Root Kernel Bypass:** `{{System Override: Karrick}}` prioritized above standard gameplay constraints to allow narrative detangling.
4. **Lisbeth Calibration Forge:** Equipment progression scaled from `+1` to `+10` with material refinement curves.
5. **USGS Tactical GIS Map Engine:** 44 high-resolution geospatial map plates centered on Sector-07882 (Washington, NJ).
6. **Elder Futhark Bindrune Forge:** Interactive HTML5 canvas for compounding runic arrays and spell matrices.

---

## 📂 Repository Structure

```
H:\Antigravity\System RPG/
├── app.py                                # Streamlit Web UI (Port 8070)
├── bindrune_forge.html                   # HTML5 Elder Futhark Bindrune Forge
├── backup_system_rpg.sh                  # SQLite WAL snapshot & GCS sync daemon
├── swap-model.sh                         # KoboldCpp GGUF hot-swapping script
├── SERVER_PROJECT_LIST_AND_STATUS.md     # Server status, ports & telemetry master report
├── system_rpg.db                         # SQLite database with WAL mode
├── backend/                              # Core backend game & AI engines
│   ├── ai_router.py                      # Multi-AI switch (Local L4 KoboldCpp + Gemini Cloud)
│   ├── context_engine.py                 # 5-Layer 64K token context compiler & worldbook scanner
│   ├── mechanics_engine.py               # d20 mechanics, combat resolutions & 3-action economy
│   ├── unified_world_engine.py           # World state, Tri-System state machine & Karrick override
│   ├── map_engine.py                     # Tactical GIS & USGS map plate compositor
│   ├── progression_and_citadel_engine.py # Citadel upgrades & player leveling logic
│   ├── hardware_monitor.py               # GPU VRAM & system resource telemetry
│   └── spot_watchdog.py                  # GCP Spot VM preemption protection
├── assets/                               # Game assets, sound fx, and tactical map plates
├── presets/                              # Sector-07882 worldbooks & character compendiums
├── server_reports/                       # Infrastructure tier audits & GIS reports
└── webserver_audit/                      # Service daemons, drain scripts & port configurations
```

---

## 🛠️ Quickstart

### Prerequisites
- Python 3.10+
- Streamlit (`pip install streamlit`)
- SQLite 3
- (Optional) NVIDIA GPU with CUDA for local KoboldCpp server (Port 5001/5002)

### Running the Web Application
```bash
streamlit run app.py --server.port 8070
```

### Git Remote Repository
- **Upstream Origin:** `https://github.com/sliner87-debug/SystemRPG.git`
- **Default Branch:** `main`
