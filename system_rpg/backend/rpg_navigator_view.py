"""
rpg_navigator_view.py
=============================================================================
Interactive Master Network, Service & Surveillance Navigator for System RPG & Cloud Web Studio.
Lists every single page, port, and connector, live status, and architectural options.
Includes the revised implementation roadmap for the 4-Tier Counter-Surveillance Suite.
=============================================================================
"""

import json

def render_navigator_html(telemetry: dict = None) -> str:
    telemetry = telemetry or {}
    gpu_up = telemetry.get("spot_gpu_awake", False)
    budget = telemetry.get("budget", {})
    used_h = budget.get("used_hours", 0.0)
    cap_h = budget.get("cap_hours", 4.0)
    locked = budget.get("is_hard_locked", False)
    
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
  <title>System RPG // Master Network & Service Navigator</title>
  <style>
    :root {
      --bg: #050811;
      --card-bg: #090e1a;
      --card-hover: #0f172a;
      --accent: #38bdf8;
      --gold: #f59e0b;
      --purple: #a855f7;
      --green: #10b981;
      --red: #ef4444;
      --text: #f8fafc;
      --text-muted: #94a3b8;
      --border: #1e293b;
      --border-bright: #334155;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg); color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      line-height: 1.5; padding-bottom: 80px; -webkit-font-smoothing: antialiased;
    }
    .container { max-width: 1100px; margin: 0 auto; padding: 14px; }
    
    /* Top Nav Slider */
    .top-nav {
      display: flex; justify-content: space-between; align-items: center;
      background: #020408; border-bottom: 1px solid var(--border);
      padding: 8px 16px; position: sticky; top: 0; z-index: 100;
      gap: 12px;
    }
    .nav-title { font-size: 0.95rem; font-weight: 800; color: #fff; display: flex; align-items: center; gap: 8px; flex-shrink: 0; }
    .nav-slider-wrap {
      display: flex; flex-direction: column; min-width: 0; flex: 1; max-width: 650px; gap: 2px;
    }
    .nav-slider-row {
      display: flex; align-items: center; gap: 6px; min-width: 0; width: 100%;
    }
    .nav-links {
      display: flex; gap: 8px; flex-wrap: nowrap; overflow-x: auto; scroll-behavior: smooth;
      scrollbar-width: none; -ms-overflow-style: none; -webkit-overflow-scrolling: touch;
      padding: 2px 0; flex: 1; min-width: 0; cursor: grab;
    }
    .nav-links::-webkit-scrollbar { display: none; }
    .nav-links .nav-btn { flex-shrink: 0; white-space: nowrap; }
    .nav-slide-arrow {
      background: #131b2e; border: 1px solid var(--border-bright); color: var(--accent);
      border-radius: 6px; width: 22px; height: 26px; display: inline-flex;
      align-items: center; justify-content: center; cursor: pointer; font-size: 10px;
      flex-shrink: 0; transition: all 0.2s;
    }
    .nav-slide-arrow:hover { background: var(--accent); color: #000; }
    .nav-range-track {
      width: 100%; height: 5px; display: flex; align-items: center; padding: 0 26px;
    }
    .nav-range-input {
      -webkit-appearance: none; appearance: none; width: 100%; height: 3px;
      background: rgba(56, 189, 248, 0.2); border-radius: 2px; outline: none; cursor: pointer;
      transition: background 0.2s;
    }
    .nav-range-input:hover { background: rgba(56, 189, 248, 0.4); }
    .nav-range-input::-webkit-slider-thumb {
      -webkit-appearance: none; appearance: none; width: 26px; height: 7px;
      background: linear-gradient(90deg, #38bdf8 0%, #a371f7 100%);
      border-radius: 3px; cursor: pointer; box-shadow: 0 0 6px rgba(56, 189, 248, 0.8);
    }
    .nav-range-input::-moz-range-thumb {
      width: 26px; height: 7px;
      background: linear-gradient(90deg, #38bdf8 0%, #a371f7 100%);
      border-radius: 3px; cursor: pointer; border: none; box-shadow: 0 0 6px rgba(56, 189, 248, 0.8);
    }
    .nav-btn {
      background: #131b2e; border: 1px solid var(--border-bright); color: var(--accent);
      text-decoration: none; font-size: 0.75rem; padding: 4px 10px; border-radius: 6px; font-weight: 700;
      display: inline-flex; align-items: center; gap: 4px; transition: all 0.2s;
    }
    .nav-btn:hover { background: var(--accent); color: #000; }
    .nav-btn.gold { color: var(--gold); }
    .nav-btn.gold:hover { background: var(--gold); color: #000; }
    .nav-btn.purple { color: #d8b4fe; }
    .nav-btn.purple:hover { background: var(--purple); color: #000; }
    .nav-btn.green { color: #34d399; }
    .nav-btn.green:hover { background: var(--green); color: #000; }

    /* Hero */
    .hero {
      background: linear-gradient(135deg, #10172a 0%, #090e1a 100%);
      border: 1px solid var(--border-bright); border-radius: 12px;
      padding: 20px; margin-bottom: 20px; box-shadow: 0 4px 25px rgba(0,0,0,0.5);
    }
    .hero-title { font-size: 1.4rem; font-weight: 900; color: #fff; margin-bottom: 6px; }
    .hero-sub { font-size: 0.82rem; color: var(--text-muted); line-height: 1.5; margin-bottom: 14px; }
    .hud-bar { display: flex; gap: 8px; flex-wrap: wrap; }
    .hud-pill {
      background: #020408; border: 1px solid var(--border); padding: 4px 10px; border-radius: 6px;
      font-size: 0.75rem; font-weight: 700; display: inline-flex; align-items: center; gap: 6px;
    }

    /* Filter & Search Bar */
    .controls-bar {
      display: flex; gap: 10px; margin-bottom: 16px; flex-wrap: wrap; align-items: center;
    }
    .search-input {
      flex: 1; min-width: 240px; background: #090e1a; border: 1px solid var(--border-bright);
      border-radius: 8px; color: #fff; padding: 10px 14px; font-size: 0.85rem; font-family: monospace;
    }
    .filter-chips { display: flex; gap: 6px; flex-wrap: wrap; }
    .chip {
      background: #131b2e; border: 1px solid var(--border); color: var(--text-muted);
      padding: 6px 12px; border-radius: 20px; font-size: 0.72rem; font-weight: 700; cursor: pointer;
      transition: all 0.2s; user-select: none;
    }
    .chip:hover { border-color: var(--accent); color: #fff; }
    .chip.active { background: var(--accent); color: #020408; border-color: var(--accent); }

    /* Section Cards Grid */
    .section-title {
      font-size: 1.1rem; font-weight: 800; color: #fff; margin: 24px 0 12px 0;
      display: flex; align-items: center; justify-content: space-between; border-bottom: 1px solid var(--border);
      padding-bottom: 8px;
    }
    .section-title span { font-size: 0.75rem; color: var(--text-muted); font-weight: normal; }

    .items-grid {
      display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 14px; margin-bottom: 24px;
    }
    .item-card {
      background: var(--card-bg); border: 1px solid var(--border); border-radius: 10px; padding: 14px;
      display: flex; flex-direction: column; justify-content: space-between; transition: all 0.2s; position: relative;
    }
    .item-card:hover { border-color: var(--border-bright); background: var(--card-hover); transform: translateY(-2px); }
    
    .card-top { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 8px; }
    .card-title { font-size: 0.95rem; font-weight: 800; color: #fff; display: flex; align-items: center; gap: 6px; }
    .card-port {
      background: #020408; border: 1px solid var(--border-bright); color: var(--gold);
      font-size: 0.7rem; font-weight: 800; padding: 2px 7px; border-radius: 4px; font-family: monospace;
    }
    .card-status {
      font-size: 0.68rem; font-weight: 800; padding: 2px 6px; border-radius: 4px; display: inline-flex;
      align-items: center; gap: 4px; text-transform: uppercase; margin-bottom: 8px;
    }
    .st-active { background: rgba(16,185,129,0.15); color: #10b981; border: 1px solid rgba(16,185,129,0.3); }
    .st-standby { background: rgba(56,189,248,0.15); color: #38bdf8; border: 1px solid rgba(56,189,248,0.3); }
    .st-planned { background: rgba(168,85,247,0.15); color: #c084fc; border: 1px solid rgba(168,85,247,0.3); }
    .st-auth { background: rgba(245,158,11,0.15); color: #f59e0b; border: 1px solid rgba(245,158,11,0.3); }

    .card-desc { font-size: 0.78rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 12px; flex: 1; }
    .card-options { background: #050811; border: 1px solid rgba(255,255,255,0.05); border-radius: 6px; padding: 8px; margin-bottom: 12px; font-size: 0.72rem; }
    .card-options-title { font-weight: 800; color: #cbd5e1; margin-bottom: 4px; text-transform: uppercase; font-size: 0.65rem; }
    .card-options ul { padding-left: 14px; color: #94a3b8; }
    .card-options li { margin-bottom: 2px; }

    .card-actions { display: flex; gap: 6px; }
    .btn-launch {
      flex: 1; background: #131b2e; border: 1px solid var(--border-bright); color: var(--accent);
      text-decoration: none; text-align: center; font-size: 0.75rem; font-weight: 700; padding: 6px 10px;
      border-radius: 6px; transition: all 0.2s;
    }
    .btn-launch:hover { background: var(--accent); color: #020408; }
    .btn-launch.primary { background: #1e3a8a; border-color: #3b82f6; color: #fff; }
    .btn-launch.primary:hover { background: #3b82f6; }

    /* Interactive Options Section */
    .decision-matrix-card {
      background: #090e1a; border: 1px solid #7c3aed; border-radius: 12px; padding: 18px; margin-bottom: 24px;
    }
    .decision-title { font-size: 1.1rem; font-weight: 800; color: #c084fc; margin-bottom: 8px; }
    .decision-sub { font-size: 0.8rem; color: var(--text-muted); margin-bottom: 14px; }
    .options-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 12px; }
    .option-box {
      background: #050811; border: 1px solid var(--border); border-radius: 8px; padding: 12px; cursor: pointer;
      transition: all 0.2s;
    }
    .option-box:hover { border-color: var(--accent); }
    .option-box.selected { border-color: var(--green); background: rgba(16,185,129,0.05); }
    .opt-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px; }
    .opt-name { font-weight: 800; font-size: 0.85rem; color: #fff; }
    .opt-price { font-size: 0.75rem; font-weight: 800; color: var(--gold); }
    .opt-desc { font-size: 0.74rem; color: var(--text-muted); line-height: 1.3; }

    /* Agent Help System Floating Widget & Drawer */
    .agent-help-float-btn {
      position: fixed; bottom: 20px; right: 20px; z-index: 999;
      background: linear-gradient(135deg, #7c3aed 0%, #2563eb 100%);
      color: #fff; border: 1px solid rgba(255,255,255,0.2); border-radius: 30px;
      padding: 12px 20px; font-weight: 800; font-size: 0.9rem; cursor: pointer;
      box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4); display: flex; align-items: center; gap: 8px;
      transition: all 0.2s ease;
    }
    .agent-help-float-btn:hover { transform: scale(1.04); box-shadow: 0 8px 25px rgba(124, 58, 237, 0.6); }
    .pulse-dot {
      width: 9px; height: 9px; background: #10b981; border-radius: 50%; display: inline-block;
      box-shadow: 0 0 8px #10b981; animation: pulse 2s infinite;
    }
    @keyframes pulse { 0% { opacity: 0.4; } 50% { opacity: 1; } 100% { opacity: 0.4; } }

    .agent-help-drawer {
      display: none; position: fixed; bottom: 80px; right: 20px; z-index: 1000;
      width: 420px; max-width: calc(100vw - 40px); height: 560px; max-height: calc(100vh - 120px);
      background: #090e1a; border: 1px solid #7c3aed; border-radius: 14px;
      box-shadow: 0 10px 40px rgba(0,0,0,0.8); flex-direction: column; overflow: hidden;
    }
    .agent-help-header {
      background: linear-gradient(135deg, #1e1138 0%, #0d1527 100%);
      border-bottom: 1px solid rgba(124, 58, 237, 0.3); padding: 12px 16px;
      display: flex; justify-content: space-between; align-items: center;
    }
    .agent-help-title { display: flex; align-items: center; gap: 10px; }
    .agent-help-title strong { font-size: 0.95rem; color: #fff; }
    .agent-help-sub { font-size: 0.7rem; color: #94a3b8; display: flex; align-items: center; gap: 4px; }
    .online-indicator { color: #10b981; font-size: 0.8rem; }
    .agent-help-close-btn {
      background: transparent; border: none; color: #94a3b8; font-size: 1.1rem;
      cursor: pointer; padding: 4px 8px; border-radius: 4px;
    }
    .agent-help-close-btn:hover { color: #fff; background: rgba(255,255,255,0.1); }

    .agent-help-chips {
      display: flex; gap: 6px; padding: 10px 14px; background: #050811; border-bottom: 1px solid var(--border);
      overflow-x: auto; white-space: nowrap; -webkit-overflow-scrolling: touch;
    }
    .help-chip {
      background: #131b2e; border: 1px solid var(--border-bright); color: var(--accent);
      font-size: 0.7rem; font-weight: 700; padding: 4px 10px; border-radius: 12px; cursor: pointer; flex-shrink: 0;
    }
    .help-chip:hover { background: var(--accent); color: #020408; }

    .agent-help-transcript {
      flex: 1; padding: 14px; overflow-y: auto; display: flex; flex-direction: column; gap: 12px;
      background: #060913; font-size: 0.82rem;
    }
    .chat-bubble { max-width: 88%; padding: 10px 14px; border-radius: 10px; line-height: 1.45; word-wrap: break-word; }
    .chat-bubble.agent {
      background: #131b2e; border: 1px solid var(--border-bright); color: #f1f5f9; align-self: flex-start;
      border-bottom-left-radius: 2px;
    }
    .chat-bubble.agent strong.sender { color: #c084fc; display: block; font-size: 0.72rem; margin-bottom: 4px; text-transform: uppercase; }
    .chat-bubble.user {
      background: #2563eb; color: #fff; align-self: flex-end; border-bottom-right-radius: 2px;
    }
    .chat-bubble pre { background: #020408; padding: 6px 10px; border-radius: 6px; overflow-x: auto; margin: 6px 0; font-size: 0.75rem; }
    .chat-bubble code { font-family: monospace; color: #38bdf8; }

    .agent-help-input-bar {
      display: flex; gap: 8px; padding: 10px 14px; background: #090e1a; border-top: 1px solid var(--border);
    }
    .agent-help-input-bar input {
      flex: 1; background: #050811; border: 1px solid var(--border-bright); border-radius: 6px;
      padding: 10px 12px; font-size: 0.85rem; color: #fff; font-family: inherit;
    }
    .agent-help-input-bar input:focus { outline: none; border-color: #7c3aed; }
    .agent-help-input-bar button {
      background: #7c3aed; color: #fff; border: none; border-radius: 6px; padding: 0 16px;
      font-weight: 700; font-size: 0.85rem; cursor: pointer; transition: all 0.2s;
    }
    .agent-help-input-bar button:hover { background: #9333ea; }

  </style>
</head>
<body>
  <!-- Top Navigation with Slider -->
  <div class="top-nav">
    <div class="nav-title">🌐 System RPG // Master Network Navigator</div>
    <div class="nav-slider-wrap">
      <div class="nav-slider-row">
        <button class="nav-slide-arrow" onclick="slideNavLinks(-160)" title="Slide Left"><i class="fa-solid fa-chevron-left"></i></button>
        <div class="nav-links" id="topNavLinks">
          <a href="/api/rpg/ui" class="nav-btn gold">📱 Tactical Deck</a>
          <a href="/api/rpg/classes" class="nav-btn">⚔️ Classes</a>
          <a href="/api/rpg/relics" class="nav-btn purple">🔮 Relics</a>
          <a href="/api/rpg/past-lives" class="nav-btn">📜 Past-Lives</a>
          <a href="/api/rpg/pathless/options" class="nav-btn purple">🌌 Pathless Forge</a>
          <a href="/api/rpg/gpu/budget" class="nav-btn green">🛡️ GPU Budget</a>
          <a href="/store" class="nav-btn gold" target="_blank">🏛️ Store</a>
          <a href="/map" class="nav-btn" target="_blank">🗺️ Map</a>
          <a href="/game" class="nav-btn" target="_blank">🎮 Game</a>
          <a href="/maps" class="nav-btn" target="_blank">📡 974 Plates</a>
          <a href="/api/rpg/navigator?format=json" class="nav-btn" target="_blank">Raw JSON</a>
        </div>
        <button class="nav-slide-arrow" onclick="slideNavLinks(160)" title="Slide Right"><i class="fa-solid fa-chevron-right"></i></button>
      </div>
      <div class="nav-range-track" title="Slide Top Navigation Bar">
        <input type="range" id="navRangeInput" min="0" max="100" value="0" step="1" oninput="onNavRangeInput(this.value)" class="nav-range-input" aria-label="Top Navigation Bar Slider">
      </div>
    </div>
  </div>

  <div class="container">
    <!-- Hero Banner -->
    <div class="hero">
      <div class="hero-title">⚡ Master Service Catalog & Network Topology</div>
      <div class="hero-sub">
        Comprehensive interactive registry of every live web page, listening port, and backend bridge across 
        <strong>antigravity-gatekeeper (136.87.179.80)</strong> and the <strong>fractured-reality-host GPU instance</strong>. 
        Includes the upcoming 4-tier Counter-Surveillance, RF spectrum, and OSINT evidence suite.
      </div>
      <div class="hud-bar">
        <div class="hud-pill"><span style="color:#10b981;">●</span> Gatekeeper IP: 136.87.179.80</div>
        <div class="hud-pill"><span style="color:#38bdf8;">●</span> Spot GPU Quota: 2x L4 (24GB VRAM each)</div>
        <div class="hud-pill"><span style="color:#f59e0b;">●</span> Budget Cap: __USED_H__ / __CAP_H__ hrs used</div>
        <div class="hud-pill"><span style="color:#c084fc;">●</span> Inactivity Sleep: 20 mins</div>
      </div>
    </div>

    <!-- Architectural Choices / Options -->
    <div class="decision-matrix-card">
      <div class="decision-title">🎯 Architecture & Cloud Deployment Options</div>
      <div class="decision-sub">Current active tier is highlighted. Click any configuration to review budget and capabilities.</div>
      <div class="options-grid">
        <div class="option-box selected" onclick="selectTier(this, 'opt1')">
          <div class="opt-header">
            <span class="opt-name">Option 1: Spot Wake-on-Demand (ACTIVE)</span>
            <span class="opt-price">~$19 - $35 / mo</span>
          </div>
          <div class="opt-desc">
            • 1x Spot L4 GPU with 20m idle sleep & 4h daily hard cap.<br>
            • Triple-Verification required to bypass.<br>
            • Maximum cost efficiency; falls back to Gemini 3.8 Flash when asleep.
          </div>
        </div>

        <div class="option-box" onclick="selectTier(this, 'opt2')">
          <div class="opt-header">
            <span class="opt-name">Option 2: Dedicated 24/7 Always-On RPG</span>
            <span class="opt-price">~$153 - $170 / mo</span>
          </div>
          <div class="opt-desc">
            • 1x Spot L4 GPU running 24/7 continuously with auto-restart.<br>
            • Zero wake latency on phone turns.<br>
            • Continuous living world simulation ticks every 10 minutes while offline.
          </div>
        </div>

        <div class="option-box" onclick="selectTier(this, 'opt3')">
          <div class="opt-header">
            <span class="opt-name">Option 3: Dual-Worker Split (RPG + OSINT)</span>
            <span class="opt-price">~$40 - $70 / mo</span>
          </div>
          <div class="opt-desc">
            • Worker A: Dedicated System RPG on-demand.<br>
            • Worker B: Dedicated AnythingLLM, KDP & Counter-Surveillance OSINT.<br>
            • Complete isolation; heavy document tasks never lock the game feed.
          </div>
        </div>
      </div>
    </div>

    <!-- Surveillance Suite Options -->
    <div class="decision-matrix-card" style="border-color:#38bdf8;">
      <div class="decision-title" style="color:#38bdf8;">🛰️ Counter-Surveillance & OSINT Implementation Roadmap</div>
      <div class="decision-sub">4-Tier Legal & Defensive Counter-Surveillance Suite (Integrated into Fractured Reality / Sector-07882):</div>
      <div class="options-grid">
        <div class="option-box" onclick="selectSurv(this, 'surv1')">
          <div class="opt-header">
            <span class="opt-name">Tier 1: Free Detection Sweep</span>
            <span class="opt-price">$0.00 / mo</span>
          </div>
          <div class="opt-desc">
            • Kismet cloud scanner for rogue Wi-Fi, BLE & AirTags.<br>
            • Daily automated AirTag Sweep PDF & CSV export.<br>
            • Open WebUI Qwen3-30B agent queries: "Who has been near my house?"
          </div>
        </div>

        <div class="option-box" onclick="selectSurv(this, 'surv2')">
          <div class="opt-header">
            <span class="opt-name">Tier 2: Low-Cost Active Lab</span>
            <span class="opt-price">~$50 - $200 hardware</span>
          </div>
          <div class="opt-desc">
            • HackRF / RTL-SDR spectrum analyzer on Port 8073.<br>
            • Spleeter AI acoustic stem separation (ambient voice vs tracker beeps).<br>
            • Interactive GPS AirTag movement path tracking on Mapbox.
          </div>
        </div>

        <div class="option-box" onclick="selectSurv(this, 'surv3')">
          <div class="opt-header">
            <span class="opt-name">Tier 3: Mid-Cost AI Vision NVR</span>
            <span class="opt-price">~$350+ Jetson / L4</span>
          </div>
          <div class="opt-desc">
            • 4K ONVIF IP camera feed on Port 8554 / 5000.<br>
            • Qwen3.8-27B-Vision + SDXL ControlNet license plate & person detection.<br>
            • Live tactical overlay in Cardinal System War GIS arena.
          </div>
        </div>

        <div class="option-box" onclick="selectSurv(this, 'surv4')">
          <div class="opt-header">
            <span class="opt-name">Tier 4: Enterprise Court-Admissible</span>
            <span class="opt-price">Legal Grade</span>
          </div>
          <div class="opt-desc">
            • Cryptographic SHA-256 chain-of-custody vault.<br>
            • Automated timestamped forensic evidence dossiers for court.<br>
            • Full California BIPA & Wiretap Act compliance tagging.
          </div>
        </div>
      </div>
    </div>

    <!-- Search & Filter Controls -->
    <div class="controls-bar">
      <input type="text" id="navSearch" class="search-input" placeholder="Search pages, ports, endpoints, or keywords (e.g., 5001, budget, airtag, maps)..." oninput="filterNav()">
      <div class="filter-chips">
        <div class="chip active" onclick="setFilter('all', this)">ALL (18)</div>
        <div class="chip" onclick="setFilter('rpg', this)">⚔️ RPG & TTRPG (6)</div>
        <div class="chip" onclick="setFilter('ai', this)">🤖 AI & LLMs (5)</div>
        <div class="chip" onclick="setFilter('gis', this)">🗺️ GIS & Maps (4)</div>
        <div class="chip" onclick="setFilter('surv', this)">🛰️ Surveillance (4)</div>
        <div class="chip" onclick="setFilter('conn', this)">🔌 Connectors (4)</div>
      </div>
    </div>

    <!-- Section 1: System RPG Live Pages -->
    <div class="section-title">
      ⚔️ Live RPG Tactical Deck & Compendiums
      <span>Core Gameplay & Character Sheets</span>
    </div>
    <div class="items-grid">
      <!-- Item 1 -->
      <div class="item-card" data-cat="rpg" data-kw="action queue combat tactical deck mobile 80 ui rpg">
        <div>
          <div class="card-top">
            <div class="card-title">📱 Mobile Tactical Action Queue</div>
            <div class="card-port">:80 /api/rpg/ui</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Primary mobile combat feed, action dispatcher, real-time SSE turn stream, character stats, inventory, and Citadel garrison command deck.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Submit player tactical turns (voice or text)</li>
              <li>Toggle between Action Feed, Skills, Inventory, & Citadel</li>
              <li>Auto-routes to GPU KoboldCpp (when awake) or Gemini Flash</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/ui" class="btn-launch primary" target="_blank">Launch Tactical Deck</a>
        </div>
      </div>

      <!-- Item 2 -->
      <div class="item-card" data-cat="rpg" data-kw="classes archetypes progression table matrix level pathless warrior mage">
        <div>
          <div class="card-top">
            <div class="card-title">⚔️ Master Classes & Progression</div>
            <div class="card-port">:80 /api/rpg/classes</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Universal Level Progression Matrix (Levels 0–10 HP, MP, STA, Feats), 9 Base Classes (including Pathless), and 27 Advanced Archetypes.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Filter by Archetype (Runesmith, Paladin, Psionic, etc.)</li>
              <li>Inspect stat point scaling and core mechanical abilities</li>
              <li>Dual mode: Interactive HTML or raw JSON (?format=json)</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/classes" class="btn-launch" target="_blank">Open Classes Codex</a>
          <a href="/api/rpg/classes?format=json" class="btn-launch" target="_blank">JSON</a>
        </div>
      </div>

      <!-- Item 2.5: Pathless Level-Up Forge & Skill Fusion -->
      <div class="item-card" data-cat="rpg" data-kw="pathless level up fusion forge skills menu draft chance">
        <div>
          <div class="card-top">
            <div class="card-title">🌌 Pathless Level-Up Forge & Skill Fusion Matrix</div>
            <div class="card-port">:80 /api/rpg/pathless/options</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Dropdown-driven Pathless class level-up interface (34 active abilities & 34 passives across 8 spheres) and probabilistic Skill Fusion engine with % chance of mutation, pity token system, and zero skill loss on failure.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>1-Click Level-Up: Select Active & Passive with brief descriptions directly in dropdowns</li>
              <li>Probabilistic Skill Fusion: Base 65% + Mastery (+20%) + Synergy (+15%) + Pity (+15%)</li>
              <li>Safe Failure Protocol: Base skills never destroyed; failure awards +1 Unstable Glitch Residue</li>
              <li>REST API Endpoints: /api/rpg/pathless/level-up, /api/rpg/skills/fuse, /api/rpg/skills/fuse/chance</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/pathless/options" class="btn-launch" target="_blank">View Draft Pool (JSON)</a>
          <a href="/api/rpg/skills/fuse/chance?skill_a=Cleaving%20Guillotine&skill_b=Thermal%20Inversion%20Beam" class="btn-launch" target="_blank">Test Fusion % Chance</a>
        </div>
      </div>

      <!-- Item 3 -->
      <div class="item-card" data-cat="rpg" data-kw="relics pre-collapse elder brain gyrus artifacts items">
        <div>
          <div class="card-top">
            <div class="card-title">🔮 Pre-Collapse Relics Catalog</div>
            <div class="card-port">:80 /api/rpg/relics</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Spotlight illuminated card for "Gyrus the Ancient" (Miniature Patchwork Elder Brain Prototype with 7 donor lobes) plus 30 Pre-Collapse relics.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Live search across rarity, category, and psionic resonance</li>
              <li>Inspect telepathic oracle diagnostics and mind-spike stats</li>
              <li>Dual mode: Interactive HTML or raw JSON (?format=json)</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/relics" class="btn-launch" target="_blank">Open Relics Catalog</a>
          <a href="/api/rpg/relics?format=json" class="btn-launch" target="_blank">JSON</a>
        </div>
      </div>

      <!-- Item 4 -->
      <div class="item-card" data-cat="rpg" data-kw="past lives vocations lifestyles earth jobs feats skills">
        <div>
          <div class="card-top">
            <div class="card-title">📜 Past-Lives & Lifestyles</div>
            <div class="card-port">:80 /api/rpg/past-lives</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Dual-tab compendium of 32 Earth Vocations and 26 Lifestyles, detailing starting feats, stat bonuses, and intrinsic perks.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Switch tabs between Vocations and Lifestyles</li>
              <li>Search by keyword (e.g. Lineman, Engineer, Hacker)</li>
              <li>Dual mode: Interactive HTML or raw JSON (?format=json)</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/past-lives" class="btn-launch" target="_blank">Open Past-Lives</a>
          <a href="/api/rpg/past-lives?format=json" class="btn-launch" target="_blank">JSON</a>
        </div>
      </div>

      <!-- Item 5 -->
      <div class="item-card" data-cat="rpg" data-kw="budget circuit breaker gpu runtime limit hours spot triple verification">
        <div>
          <div class="card-top">
            <div class="card-title">🛡️ GPU Budget & Circuit Breaker</div>
            <div class="card-port">:80 /api/rpg/gpu/budget</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Real-time daily usage HUD (4.0h hard cap), 20-min idle auto-sleep timer, and Triple-Verification override form.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Live visual progress dial updated every 5s</li>
              <li>Submit Triple-Verification (+1h, +2h, +3h, +4h extension)</li>
              <li>One-click "Put GPU to Sleep" button ($0.00/hr)</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/api/rpg/gpu/budget" class="btn-launch" target="_blank">Open Budget HUD</a>
          <a href="/api/rpg/gpu/budget?format=json" class="btn-launch" target="_blank">JSON</a>
        </div>
      </div>

      <!-- Item 6 -->
      <div class="item-card" data-cat="rpg" data-kw="cardinal system war war portal 8060 ttrpg territory">
        <div>
          <div class="card-top">
            <div class="card-title">⚔️ Cardinal System War Portal</div>
            <div class="card-port">:8060 /war</div>
          </div>
          <div class="card-status st-active">● Active / Streamlit</div>
          <div class="card-desc">
            Faction war room and territory engine for Sector-07882. Tracks ley-lines, Spire control, and resource harvesting.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Direct port :8060 or reverse-proxied /war</li>
              <li>Tracks 5-minute tactical turn ticks</li>
              <li>Syncs state into /home/sline/cardinal-system-war/system_rpg.db</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/war" class="btn-launch" target="_blank">Open War Portal</a>
        </div>
      </div>
    </div>

    <!-- Section 2: AI & LLM Studios -->
    <div class="section-title">
      🤖 AI Studios, LLM Inference & Generation
      <span>Local L4 GPU & Cloud Funnel</span>
    </div>
    <div class="items-grid">
      <!-- Item 7 -->
      <div class="item-card" data-cat="ai" data-kw="studio web gui antigravity 80 terminal file explorer">
        <div>
          <div class="card-top">
            <div class="card-title">🖥️ Antigravity 2.0 Web Studio</div>
            <div class="card-port">:80 /</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Primary cloud web interface with 12-model switcher, live server telemetry, interactive terminal, and file editor.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Switch between local L4 models and Gemini 3.8/4.0 models</li>
              <li>Direct web terminal for running bash scripts</li>
              <li>Wake VM & Sleep VM buttons with budget interlock</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/" class="btn-launch primary" target="_blank">Open Studio</a>
        </div>
      </div>

      <!-- Item 8 -->
      <div class="item-card" data-cat="ai" data-kw="anythingllm portal kdp pipeline terravault 80">
        <div>
          <div class="card-top">
            <div class="card-title">🏢 AnythingLLM Cloud Portal</div>
            <div class="card-port">:80 /anythingllm</div>
          </div>
          <div class="card-status st-active">● Active / Embedded</div>
          <div class="card-desc">
            RAG document workspace hosting the KDP Cole Series novel generator, GIS mapping dossiers, and multi-workspace chat.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Workspaces: KDP Pipeline, TerraVault GIS, Fractured Reality</li>
              <li>Vector embeddings search over uploaded manuscripts & PDFs</li>
              <li>Integrated with 1M Gemini Cloud Funnel</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/anythingllm" class="btn-launch" target="_blank">Open AnythingLLM</a>
        </div>
      </div>

      <!-- Item 9 -->
      <div class="item-card" data-cat="ai" data-kw="open webui 8030 chat agent models">
        <div>
          <div class="card-top">
            <div class="card-title">💬 Open WebUI Portal</div>
            <div class="card-port">:8030 /</div>
          </div>
          <div class="card-status st-active">● Active (Daemon)</div>
          <div class="card-desc">
            Dedicated chat UI for local models and agents. Direct access on port 8030.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Direct multi-turn chat with uncensored model presets</li>
              <li>Integrated tool calling and web browsing capabilities</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="http://136.87.179.80:8030/" class="btn-launch" target="_blank">Open WebUI (:8030)</a>
        </div>
      </div>

      <!-- Item 10 -->
      <div class="item-card" data-cat="ai" data-kw="koboldcpp 5001 v1 gpu l4 qwen mythos">
        <div>
          <div class="card-top">
            <div class="card-title">⚡ KoboldCpp L4 GPU Engine</div>
            <div class="card-port">:5001 /v1</div>
          </div>
          <div class="card-status st-standby">● Spot Wake-on-Demand (~$0.21/hr)</div>
          <div class="card-desc">
            Direct OpenAI-compatible API serving Huihui-Qwen3-30B-A3B and Qwythos-9B-Claude on 24GB VRAM.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Base URL: http://136.87.179.80/v1 or http://10.138.0.3:5001/v1</li>
              <li>High-speed token generation with 64K context</li>
              <li>Auto-shutdown after 20 minutes of 0% GPU load</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/v1/models" class="btn-launch" target="_blank">API Models List</a>
        </div>
      </div>

      <!-- Item 11 -->
      <div class="item-card" data-cat="ai" data-kw="sdxl image generation 5002 7860 diffusion">
        <div>
          <div class="card-top">
            <div class="card-title">🎨 SDXL Turbo & ComfyUI</div>
            <div class="card-port">:5002 & :7860</div>
          </div>
          <div class="card-status st-standby">● Standby (GPU Host)</div>
          <div class="card-desc">
            High-speed image generation server for generating character portraits, map plates, and coloring books.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Port 5002: Fast REST API for programmatic image calls</li>
              <li>Port 7860: Full visual Gradio / WebUI interface</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <button class="btn-launch" onclick="alert('Starts automatically whenever fractured-reality-host is awake.')">Standby on GPU Host</button>
        </div>
      </div>
    </div>

    <!-- Section 3: GIS & Cartography -->
    <div class="section-title">
      🗺️ TerraVault Cartography & Tactical Maps
      <span>0-500 Mile Spatial Datasets</span>
    </div>
    <div class="items-grid">
      <!-- Item 12 -->
      <div class="item-card" data-cat="gis" data-kw="maps gis portal terravault 0 500 mile warren county">
        <div>
          <div class="card-top">
            <div class="card-title">🗺️ Multi-Layer GIS Map Portal</div>
            <div class="card-port">:80 /maps & /map</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            0–500 Mile multi-ring tactical GIS viewer with 974 plates, 14 sensor series, and layer mixer around Washington, NJ (Sector-07882).
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Toggle High-Res 15cm Ortho, LiDAR, & Subterranean Ruin layers</li>
              <li>Dossier viewer for surveyed tactical locations</li>
              <li>Mobile-safe light viewer available at /map</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/maps" class="btn-launch primary" target="_blank">Open Master Maps</a>
          <a href="/map" class="btn-launch" target="_blank">Mobile /map</a>
        </div>
      </div>

      <!-- Item 13 -->
      <div class="item-card" data-cat="gis" data-kw="terravault storefront whop 12 sku cartographic">
        <div>
          <div class="card-top">
            <div class="card-title">🛒 TerraVault Storefront</div>
            <div class="card-port">:80 /terravault</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Official cartographic landing page featuring X-Ray map comparator, Whop SKU bundles, and commercial map products.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Interactive X-Ray comparison slider</li>
              <li>Public host routing via 136.87.179.80.sslip.io</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/terravault" class="btn-launch" target="_blank">Open Storefront</a>
        </div>
      </div>

      <!-- Item 14 -->
      <div class="item-card" data-cat="gis" data-kw="bindrune forge sigil rune crafting futhark">
        <div>
          <div class="card-top">
            <div class="card-title">⚡ Bindrune Forge Crafter</div>
            <div class="card-port">:80 /bindrune</div>
          </div>
          <div class="card-status st-active">● Active (24/7 Always-On)</div>
          <div class="card-desc">
            Interactive runic crafter for binding Elder Futhark runes into magical sigils and tactical weapons.
          </div>
          <div class="card-options">
            <div class="card-options-title">Available Actions & Options</div>
            <ul>
              <li>Inscribe bindrunes with Elder Futhark rules</li>
              <li>Integrates with Jarl Banki's Runology skill tree</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <a href="/bindrune" class="btn-launch" target="_blank">Open Bindrune Forge</a>
        </div>
      </div>
    </div>

    <!-- Section 4: Upcoming Counter-Surveillance & OSINT -->
    <div class="section-title">
      🛰️ Upcoming Counter-Surveillance & OSINT Suite
      <span>Defensive Signals, Beacons & Legal-Admissible Vault</span>
    </div>
    <div class="items-grid">
      <!-- Item 15 -->
      <div class="item-card" data-cat="surv" data-kw="kismet airtag ble wifi scanner 2501 rf beacon tracker">
        <div>
          <div class="card-top">
            <div class="card-title">📡 Kismet Wireless & AirTag Sensor</div>
            <div class="card-port">:2501 /kismet</div>
          </div>
          <div class="card-status st-planned">● Planned (Tier 1-2 Suite)</div>
          <div class="card-desc">
            Detects unknown Apple AirTags, rogue BLE beacons, hidden SSIDs, and unauthorized MAC probes around the physical residence/Citadel.
          </div>
          <div class="card-options">
            <div class="card-options-title">Planned Features & Options</div>
            <ul>
              <li>Daily automated AirTag sweep CSV and PDF report</li>
              <li>Real-time alert when unfamiliar beacon dwells >10 mins</li>
              <li>Integrated with Open WebUI counter-surveillance agent</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <button class="btn-launch" onclick="alert('Planned for Tier 1 Counter-Ops roll-out.')">View Tier 1 Spec</button>
        </div>
      </div>

      <!-- Item 16 -->
      <div class="item-card" data-cat="surv" data-kw="sdr gqrx hackrf rtl-sdr 8073 radio spectrum analyzer rf">
        <div>
          <div class="card-top">
            <div class="card-title">📻 GQRX & WebSDR Spectrum Monitor</div>
            <div class="card-port">:8073 /sdr</div>
          </div>
          <div class="card-status st-planned">● Planned (Tier 2 Suite)</div>
          <div class="card-desc">
            Live 2.4/5 GHz radio frequency waterfall and audio interceptor using USB SDR (HackRF / RTL-SDR v4).
          </div>
          <div class="card-options">
            <div class="card-options-title">Planned Features & Options</div>
            <ul>
              <li>Identifies localized RF anomalies, transmitters, and drones</li>
              <li>Spleeter AI audio stem separation (voice vs electronic pulses)</li>
              <li>Displays real-time spectrum waterfalls directly in browser</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <button class="btn-launch" onclick="alert('Planned for Tier 2 Counter-Ops roll-out.')">View Tier 2 Spec</button>
        </div>
      </div>

      <!-- Item 17 -->
      <div class="item-card" data-cat="surv" data-kw="frigate nvr vision 8554 5000 camera license plate rtsp">
        <div>
          <div class="card-top">
            <div class="card-title">👁️ Frigate Vision NVR & Perimeter</div>
            <div class="card-port">:8554 & :5000</div>
          </div>
          <div class="card-status st-planned">● Planned (Tier 3 Suite)</div>
          <div class="card-desc">
            Real-time IP camera video ingestion with Qwen-Vision & SDXL license plate recognition (ALPR) and person tracking.
          </div>
          <div class="card-options">
            <div class="card-options-title">Planned Features & Options</div>
            <ul>
              <li>24-hour perimeter log with automated event clips</li>
              <li>Automated vehicle and license plate classification</li>
              <li>Projects live tactical markers onto Cardinal System War GIS</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <button class="btn-launch" onclick="alert('Planned for Tier 3 Counter-Ops roll-out.')">View Tier 3 Spec</button>
        </div>
      </div>

      <!-- Item 18 -->
      <div class="item-card" data-cat="surv" data-kw="chain of custody vault sha256 evidence legal bipa gdpr">
        <div>
          <div class="card-top">
            <div class="card-title">⚖️ Legal Evidence & SHA-256 Vault</div>
            <div class="card-port">:80 /api/evidence</div>
          </div>
          <div class="card-status st-planned">● Planned (Tier 4 Legal Grade)</div>
          <div class="card-desc">
            Cryptographic evidence locker that tags every log, audio recording, and camera frame with immutable SHA-256 hashes for court admissibility.
          </div>
          <div class="card-options">
            <div class="card-options-title">Planned Features & Options</div>
            <ul>
              <li>California BIPA & Wiretap Act compliance certificate stamping</li>
              <li>Generates court-ready PDF evidence binders with AI audit trails</li>
              <li>Immutable audit log with model inference verification timestamps</li>
            </ul>
          </div>
        </div>
        <div class="card-actions">
          <button class="btn-launch" onclick="alert('Planned for Tier 4 Legal-Admissible suite.')">View Tier 4 Spec</button>
        </div>
      </div>
    </div>

    <!-- Section 5: Core Connectors & Bridges -->
    <div class="section-title">
      🔌 Backend Bridges & System Connectors
      <span>Inter-Process Infrastructure</span>
    </div>
    <div class="items-grid">
      <div class="item-card" data-cat="conn" data-kw="funnel connector gemini cloud 1m burst token">
        <div>
          <div class="card-top">
            <div class="card-title">🌉 Gemini 1M Cloud Funnel Bridge</div>
            <div class="card-port">Internal Socket</div>
          </div>
          <div class="card-status st-active">● Active</div>
          <div class="card-desc">
            Connects AnythingLLM and System RPG to Google Gemini 3.8/4.0 Flash for 1,000,000 token context window bursts without spending agent tokens.
          </div>
        </div>
      </div>

      <div class="item-card" data-cat="conn" data-kw="sqlite wal sse stream events 80">
        <div>
          <div class="card-top">
            <div class="card-title">⚡ SQLite WAL Event Stream (/events)</div>
            <div class="card-port">:80 /api/rpg/events</div>
          </div>
          <div class="card-status st-active">● Active</div>
          <div class="card-desc">
            Zero-latency Server-Sent Events (SSE) pipe pushing real-time combat actions and turn results to mobile browser tabs.
          </div>
        </div>
      </div>

      <div class="item-card" data-cat="conn" data-kw="spot preemption watchdog acpi gcp">
        <div>
          <div class="card-top">
            <div class="card-title">🐕 Spot Preemption Watchdog</div>
            <div class="card-port">Daemon Service</div>
          </div>
          <div class="card-status st-active">● Active</div>
          <div class="card-desc">
            Monitors GCP Metadata server for 30s preemption notice; saves SQLite database safely and auto-restarts spot instance.
          </div>
        </div>
      </div>

      <div class="item-card" data-cat="conn" data-kw="wake queue drainer fifo 0 dollar spend">
        <div>
          <div class="card-top">
            <div class="card-title">📥 GPU Wake Queue Drainer</div>
            <div class="card-port">Daemon Service</div>
          </div>
          <div class="card-status st-active">● Active</div>
          <div class="card-desc">
            Enqueues user tasks while GPU is asleep at $0.00/hr, automatically executing them in FIFO order the instant the GPU wakes up.
          </div>
        </div>
      </div>
    </div>
  </div>

  <script>
  // Top Nav Slider Engine
  function slideNavLinks(delta) {
    const el = document.getElementById('topNavLinks');
    if (el) el.scrollBy({ left: delta, behavior: 'smooth' });
  }
  function onNavRangeInput(val) {
    const el = document.getElementById('topNavLinks');
    if (!el) return;
    const maxScroll = el.scrollWidth - el.clientWidth;
    if (maxScroll > 0) el.scrollLeft = (Number(val) / 100) * maxScroll;
  }
  function syncNavRange() {
    const el = document.getElementById('topNavLinks');
    const rng = document.getElementById('navRangeInput');
    if (!el || !rng) return;
    const maxScroll = el.scrollWidth - el.clientWidth;
    if (maxScroll > 0) {
      rng.value = Math.round((el.scrollLeft / maxScroll) * 100);
      rng.style.opacity = '1';
    } else {
      rng.value = 0;
      rng.style.opacity = '0.35';
    }
  }
  window.addEventListener('DOMContentLoaded', () => {
    const topNavLinks = document.getElementById('topNavLinks');
    if (topNavLinks) {
      topNavLinks.addEventListener('scroll', syncNavRange, { passive: true });
      window.addEventListener('resize', syncNavRange, { passive: true });
      topNavLinks.addEventListener('wheel', (e) => {
        if (e.deltaY !== 0 && !e.deltaX) {
          e.preventDefault();
          topNavLinks.scrollLeft += e.deltaY;
        }
      }, { passive: false });
      setTimeout(syncNavRange, 300);
    }
  });

    let activeFilter = 'all';

    function setFilter(cat, el) {
      activeFilter = cat;
      document.querySelectorAll('.chip').forEach(c => c.classList.remove('active'));
      el.classList.add('active');
      filterNav();
    }

    function filterNav() {
      const q = document.getElementById('navSearch').value.toLowerCase().trim();
      const cards = document.querySelectorAll('.item-card');
      
      cards.forEach(card => {
        const cat = card.getAttribute('data-cat') || '';
        const kw = card.getAttribute('data-kw') || '';
        const text = card.innerText.toLowerCase();

        const matchCat = (activeFilter === 'all') || (cat === activeFilter);
        const matchSearch = (!q) || (text.indexOf(q) !== -1) || (kw.indexOf(q) !== -1);

        if (matchCat && matchSearch) {
          card.style.display = 'flex';
        } else {
          card.style.display = 'none';
        }
      });
    }

    function selectTier(el, opt) {
      document.querySelectorAll('.option-box').forEach(b => b.classList.remove('selected'));
      el.classList.add('selected');
    }

    function selectSurv(el, opt) {
      document.querySelectorAll('.decision-matrix-card:nth-of-type(2) .option-box').forEach(b => b.classList.remove('selected'));
      el.classList.add('selected');
    }

    // Agent Help System Logic
    let agentHelpHistory = [];

    function toggleAgentHelp() {
      const d = document.getElementById('agentHelpDrawer');
      if (d.style.display === 'flex') {
        d.style.display = 'none';
      } else {
        d.style.display = 'flex';
        document.getElementById('agentHelpInput').focus();
      }
    }

    function askQuickPrompt(txt) {
      document.getElementById('agentHelpInput').value = txt;
      sendAgentHelp();
    }

    function handleAgentKey(e) {
      if (e.key === 'Enter') {
        sendAgentHelp();
      }
    }

    async function sendAgentHelp() {
      const inp = document.getElementById('agentHelpInput');
      const msg = inp.value.trim();
      if (!msg) return;

      const transcript = document.getElementById('agentHelpTranscript');
      
      // Render User Bubble
      const userBubble = document.createElement('div');
      userBubble.className = 'chat-bubble user';
      userBubble.innerText = msg;
      transcript.appendChild(userBubble);
      inp.value = '';
      inp.disabled = true;
      document.getElementById('agentHelpSendBtn').disabled = true;

      // Render Temporary Agent Typing Bubble
      const typingBubble = document.createElement('div');
      typingBubble.className = 'chat-bubble agent';
      typingBubble.innerHTML = '<strong class="sender">Agent Help System</strong><em>Thinking with webserver AI...</em>';
      transcript.appendChild(typingBubble);
      transcript.scrollTop = transcript.scrollHeight;

      try {
        const res = await fetch('/api/rpg/agent-help/chat', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({
            message: msg,
            history: agentHelpHistory
          })
        });
        const data = await res.json();
        if (res.ok && data.status === 'ok') {
          typingBubble.innerHTML = '<strong class="sender">Agent Help System (' + (data.engine || 'AI') + ')</strong>' + formatMarkdown(data.reply);
          agentHelpHistory.push({role: 'user', content: msg});
          agentHelpHistory.push({role: 'assistant', content: data.reply});
        } else {
          typingBubble.innerHTML = '<strong class="sender">Agent Help System</strong>❌ Error: ' + (data.message || 'Failed to generate response.');
        }
      } catch(err) {
        typingBubble.innerHTML = '<strong class="sender">Agent Help System</strong>❌ Network Error: ' + err.message;
      } finally {
        inp.disabled = false;
        document.getElementById('agentHelpSendBtn').disabled = false;
        inp.focus();
        transcript.scrollTop = transcript.scrollHeight;
      }
    }

    function formatMarkdown(txt) {
      if (!txt) return '';
      let escaped = txt
        .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g, '<em>$1</em>')
        .replace(/`([^`]+)`/g, '<code>$1</code>')
        .replace(/\n/g, '<br>');
      return escaped;
    }

  </script>

  <!-- Agent Help System Floating Button -->
  <button class="agent-help-float-btn" onclick="toggleAgentHelp()">
    🤖 Agent Help System <span class="pulse-dot"></span>
  </button>

  <!-- Agent Help System Drawer / Modal -->
  <div id="agentHelpDrawer" class="agent-help-drawer">
    <div class="agent-help-header">
      <div class="agent-help-title">
        <span style="font-size:1.3rem;">🤖</span>
        <div>
          <strong>Agent Help System</strong>
          <div class="agent-help-sub"><span class="online-indicator">●</span> Webserver AI Assistant (136.87.179.80)</div>
        </div>
      </div>
      <button class="agent-help-close-btn" onclick="toggleAgentHelp()">✕</button>
    </div>

    <!-- Quick Suggested Prompts -->
    <div class="agent-help-chips">
      <button class="help-chip" onclick="askQuickPrompt('Explain how the Spot L4 GPU 4-hour budget and triple verification work.')">🛡️ 4h Budget Help</button>
      <button class="help-chip" onclick="askQuickPrompt('What is the 4-Tier Counter-Surveillance roadmap and how do I deploy Tier 1?')">🛰️ Surveillance Setup</button>
      <button class="help-chip" onclick="askQuickPrompt('List all active ports and what each one does.')">🔌 Ports Guide</button>
      <button class="help-chip" onclick="askQuickPrompt('How do I choose or change my System RPG class and relics?')">⚔️ RPG Guide</button>
    </div>

    <!-- Transcript Area -->
    <div id="agentHelpTranscript" class="agent-help-transcript">
      <div class="chat-bubble agent">
        <strong class="sender">Agent Help System</strong>
        Welcome to the <strong>Agent Help System</strong>. I am your live webserver assistant.<br><br>
        Ask me anything about system ports, tactical RPG mechanics, GPU budget circuit breakers, or setting up the defensive surveillance suite!
      </div>
    </div>

    <!-- Input Bar -->
    <div class="agent-help-input-bar">
      <input type="text" id="agentHelpInput" placeholder="Ask Agent Help System..." onkeydown="handleAgentKey(event)">
      <button id="agentHelpSendBtn" onclick="sendAgentHelp()">Send</button>
    </div>
  </div>

</body>
</html>
"""
    return (html
        .replace("__USED_H__", f"{used_h:.1f}")
        .replace("__CAP_H__", f"{cap_h:.1f}")
    )
