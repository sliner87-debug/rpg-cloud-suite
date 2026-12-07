"""
rpg_action_queue_router.py
=============================================================================
FastAPI APIRouter for System RPG 3rd Iteration Action Queue & Skills Compendium.
Runs 24/7 on the Always-On Gatekeeper (antigravity-gatekeeper).

Endpoints:
- GET  /api/rpg/ui          -> Full Mobile Interface (Actions + Interactive Skills + Character + Arsenal + Citadel)
- GET  /api/rpg/skills      -> Full 10-Skill Interactive Compendium JSON
- GET  /api/rpg/sheet       -> Live Character Sheet & Inventory JSON
- POST /api/rpg/action      -> Enqueues custom player action with rolling 4-6 turns context
- GET  /api/rpg/action/{id} -> Polls status & AI response
- GET  /api/rpg/queue       -> Lists recent queue items
- POST /api/rpg/drain       -> Manually drains queue
- GET  /api/rpg/health      -> Health check of GPU, Gemini key & DB
=============================================================================
"""

import os
import sys
import json
import threading
import time
import sqlite3
from typing import Optional, Dict, Any, List
from fastapi import APIRouter, Request, HTTPException
from fastapi.responses import JSONResponse, HTMLResponse

if "/home/sline" not in sys.path:
    sys.path.insert(0, "/home/sline")
if os.path.abspath(".") not in sys.path:
    sys.path.insert(0, os.path.abspath("."))

import action_queue

try:
    from rpg_codex_views import render_classes_html, render_relics_html, render_past_lives_html, render_gpu_budget_html
except Exception:
    try:
        from backend.rpg_codex_views import render_classes_html, render_relics_html, render_past_lives_html, render_gpu_budget_html
    except Exception:
        render_classes_html = render_relics_html = render_past_lives_html = render_gpu_budget_html = None

try:
    from rpg_navigator_view import render_navigator_html
except Exception:
    try:
        from backend.rpg_navigator_view import render_navigator_html
    except Exception:
        render_navigator_html = None

router = APIRouter(prefix="/api/rpg", tags=["RPGActionQueue"])

DB_PATH = "/home/sline/system_rpg.db" if os.path.exists("/home/sline/system_rpg.db") else "system_rpg.db"
SKILLS_FILE = "/home/sline/skills_compendium.json" if os.path.exists("/home/sline/skills_compendium.json") else os.path.join(os.path.dirname(__file__), "skills_compendium.json")
CLASSES_FILE = "/home/sline/master_classes_and_progression.json" if os.path.exists("/home/sline/master_classes_and_progression.json") else os.path.join(os.path.dirname(__file__), "master_classes_and_progression.json")
PAST_LIVES_FILE = "/home/sline/past_lives_and_relics_compendium.json" if os.path.exists("/home/sline/past_lives_and_relics_compendium.json") else os.path.join(os.path.dirname(__file__), "past_lives_and_relics_compendium.json")

def load_skills_data() -> List[Dict[str, Any]]:
    candidates = [
        "/home/sline/skills_compendium.json",
        "/home/sline/system-rpg/backend/skills_compendium.json",
        os.path.join(os.getcwd(), "backend", "skills_compendium.json"),
        os.path.join(os.path.dirname(__file__), "skills_compendium.json"),
        "backend/skills_compendium.json",
        "skills_compendium.json"
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
    return []

@router.on_event("startup")
def on_startup():
    action_queue.init_action_queue_table(DB_PATH)

MOBILE_HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>System RPG // Tactical Deck & Skills Compendium</title>
  <style>
    :root {
      --bg: #070b14;
      --card-bg: #101625;
      --card-border: #1e293b;
      --accent: #00f2fe;
      --accent-glow: rgba(0, 242, 254, 0.25);
      --purple: #9d4edd;
      --purple-bg: rgba(157, 78, 221, 0.15);
      --gold: #ffd166;
      --gold-bg: rgba(255, 209, 102, 0.12);
      --text: #e2e8f0;
      --text-muted: #94a3b8;
      --success: #10b981;
      --danger: #ef4444;
      --danger-bg: rgba(239, 68, 68, 0.15);
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
    body { background-color: var(--bg); color: var(--text); padding-bottom: 75px; font-size: 14px; line-height: 1.45; }
    
    /* Top Sticky App Header */
    .top-bar {
      position: sticky; top: 0; z-index: 100;
      background: rgba(13, 17, 23, 0.95);
      backdrop-filter: blur(10px);
      border-bottom: 1px solid #1e293b;
      padding: 10px 14px;
      display: flex; justify-content: space-between; align-items: center;
    }
    .top-bar-title { font-weight: 800; font-size: 1rem; color: #f8fafc; display: flex; align-items: center; gap: 6px; }
    .top-bar-title span { color: var(--accent); }
    .badge-ai { font-size: 0.7rem; padding: 2px 7px; border-radius: 999px; background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid #10b981; font-weight: 700; }
    
    /* Bottom Navigation Bar for Mobile */
    .bottom-nav {
      position: fixed; bottom: 0; left: 0; right: 0; z-index: 100;
      background: rgba(10, 15, 26, 0.96);
      backdrop-filter: blur(12px);
      border-top: 1px solid #1e293b;
      display: grid; grid-template-columns: repeat(5, 1fr);
      padding: 6px 0 8px 0;
    }
    .nav-btn {
      background: none; border: none; color: var(--text-muted);
      display: flex; flex-direction: column; align-items: center; gap: 2px;
      font-size: 0.65rem; font-weight: 600; cursor: pointer; text-transform: uppercase;
    }
    .nav-btn .icon { font-size: 1.15rem; }
    .nav-btn.active { color: var(--accent); }
    .nav-btn.active .icon { transform: scale(1.1); }
    
    /* Container & Tab Content */
    .container { padding: 12px; max-width: 650px; margin: 0 auto; }
    .tab-pane { display: none; }
    .tab-pane.active { display: block; animation: fadeIn 0.15s ease-in; }
    @keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }
    
    /* Cards & Components */
    .card { background: var(--card-bg); border: 1px solid var(--card-border); border-radius: 12px; padding: 14px; margin-bottom: 12px; }
    .card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
    .card-title { font-size: 0.82rem; font-weight: 800; color: var(--accent); text-transform: uppercase; letter-spacing: 0.05em; display: flex; align-items: center; gap: 6px; }
    
    /* Input Styling */
    .input-instruction { font-size: 0.78rem; color: #38bdf8; background: rgba(56, 189, 248, 0.1); border: 1px solid rgba(56, 189, 248, 0.25); border-radius: 6px; padding: 8px 10px; margin-bottom: 10px; }
    textarea {
      width: 100%; min-height: 110px; background: #060911; border: 1px solid #334155;
      border-radius: 8px; color: #fff; padding: 12px; font-size: 0.95rem; resize: vertical;
      outline: none; margin-bottom: 10px; box-sizing: border-box; line-height: 1.4;
    }
    textarea:focus { border-color: var(--accent); box-shadow: 0 0 10px var(--accent-glow); }
    
    .quick-chips { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 6px; margin-bottom: 10px; }
    .chip { background: #1e293b; color: #cbd5e1; border: 1px solid #334155; border-radius: 6px; padding: 5px 9px; font-size: 0.72rem; white-space: nowrap; cursor: pointer; }
    .chip:active { background: #334155; }
    
    .btn-submit {
      width: 100%; background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
      color: white; border: none; border-radius: 8px; padding: 14px; font-size: 1rem;
      font-weight: 800; cursor: pointer; display: flex; justify-content: center; align-items: center;
      gap: 8px; box-shadow: 0 4px 14px rgba(2, 132, 199, 0.35);
    }
    .btn-submit:active { transform: scale(0.98); }
    .btn-submit:disabled { opacity: 0.5; cursor: not-allowed; }
    
    /* Stats Grids */
    .stat-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 10px; }
    .stat-grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin-bottom: 10px; }
    .stat-pill { background: rgba(0,0,0,0.3); border: 1px solid #1e293b; padding: 8px 10px; border-radius: 8px; }
    .stat-pill span { display: block; font-size: 0.68rem; color: var(--text-muted); text-transform: uppercase; font-weight: 700; }
    .stat-pill strong { font-size: 0.95rem; color: #fff; }
    
    .attr-box { background: #0c1220; border: 1px solid #1e293b; border-radius: 8px; padding: 6px 4px; text-align: center; }
    .attr-name { font-size: 0.7rem; color: var(--text-muted); font-weight: 700; margin-bottom: 2px; }
    .attr-control-row { display: flex; align-items: center; justify-content: center; gap: 3px; margin: 3px 0; }
    .attr-btn-toggle {
      background: #1e293b;
      color: #38bdf8;
      border: 1px solid #334155;
      border-radius: 4px;
      width: 22px;
      height: 24px;
      font-size: 0.85rem;
      font-weight: 900;
      line-height: 1;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 0;
      transition: all 0.15s ease;
    }
    .attr-btn-toggle:hover, .attr-btn-toggle:active {
      background: #38bdf8;
      color: #0b1120;
    }
    .attr-input {
      width: 36px;
      text-align: center;
      background: #060a12;
      border: 1px solid #334155;
      border-radius: 4px;
      color: #f8fafc;
      font-size: 0.95rem;
      font-weight: 900;
      padding: 2px 0;
      font-family: inherit;
    }
    .attr-input:focus {
      outline: none;
      border-color: #38bdf8;
      box-shadow: 0 0 6px rgba(56, 189, 248, 0.4);
    }
    .attr-val { font-size: 1.1rem; font-weight: 900; color: #f8fafc; }
    .attr-mod { font-size: 0.72rem; color: var(--accent); font-weight: 700; }
    
    /* Lists: Inventory, Runes */
    .item-row { background: #0b101d; border: 1px solid #1e293b; border-radius: 8px; padding: 10px; margin-bottom: 8px; }
    .item-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 4px; }
    .item-name { font-weight: 700; color: #e2e8f0; font-size: 0.88rem; }
    .item-slot { font-size: 0.7rem; color: var(--accent); background: rgba(0,242,254,0.1); padding: 1px 6px; border-radius: 4px; }
    .item-stats { font-size: 0.78rem; color: var(--text-muted); }
    .item-durability { font-size: 0.72rem; color: var(--gold); }
    
    .rune-badge { background: var(--purple-bg); border: 1px solid var(--purple); color: #d8b4fe; padding: 2px 7px; border-radius: 6px; font-weight: 700; font-size: 0.75rem; display: inline-block; margin-bottom: 4px; }
    
    /* Interactive Skills Menu Styling */
    .skill-card {
      background: #0b1120; border: 1px solid #1e293b; border-radius: 10px;
      margin-bottom: 10px; overflow: hidden; transition: border-color 0.2s;
    }
    .skill-header {
      padding: 12px; cursor: pointer; display: flex; justify-content: space-between;
      align-items: center; user-select: none;
    }
    .skill-title-block { display: flex; align-items: center; gap: 10px; }
    .skill-icon { font-size: 1.4rem; width: 34px; height: 34px; background: rgba(255,255,255,0.05); border-radius: 8px; display: flex; align-items: center; justify-content: center; }
    .skill-name { font-size: 0.92rem; font-weight: 800; color: #fff; }
    .skill-category-badge { font-size: 0.68rem; color: var(--accent); text-transform: uppercase; font-weight: 700; }
    .skill-toggle-arrow { font-size: 0.85rem; color: var(--text-muted); transition: transform 0.2s; }
    .skill-card.expanded { border-color: var(--accent); box-shadow: 0 0 12px rgba(0,242,254,0.12); }
    .skill-card.expanded .skill-toggle-arrow { transform: rotate(180deg); color: var(--accent); }
    
    .skill-body {
      display: none; padding: 14px; background: #080d1a; border-top: 1px solid #1e293b;
    }
    .skill-card.expanded .skill-body { display: block; animation: fadeIn 0.15s ease-in; }
    
    .skill-section-title {
      font-size: 0.75rem; font-weight: 800; color: var(--accent);
      text-transform: uppercase; letter-spacing: 0.05em; margin: 10px 0 6px 0;
    }
    .skill-desc {
      font-size: 0.83rem; color: #cbd5e1; line-height: 1.5; margin-bottom: 10px;
      background: rgba(0,0,0,0.25); padding: 10px; border-radius: 8px; border-left: 3px solid var(--purple);
    }
    
    .ability-box {
      background: #0d1424; border: 1px solid #1e293b; border-radius: 8px;
      padding: 8px 10px; margin-bottom: 6px;
    }
    .ability-name-row { display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem; font-weight: 700; color: #f1f5f9; }
    .ability-cost { font-size: 0.7rem; color: var(--gold); background: var(--gold-bg); padding: 1px 6px; border-radius: 4px; }
    .ability-effect { font-size: 0.78rem; color: #94a3b8; margin-top: 3px; }
    .ability-flavor { font-size: 0.72rem; color: #64748b; font-style: italic; margin-top: 2px; }
    
    .preset-action-btn {
      width: 100%; text-align: left; background: #131d33; border: 1px dashed #334155;
      color: #93c5fd; padding: 8px 10px; border-radius: 6px; font-size: 0.78rem;
      cursor: pointer; margin-bottom: 6px; line-height: 1.3;
    }
    .preset-action-btn:active { background: #1e293b; border-color: var(--accent); }
    
    /* Filter Bar */
    .filter-bar { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 8px; margin-bottom: 10px; }
    .filter-btn {
      background: #0f172a; border: 1px solid #1e293b; color: #94a3b8;
      border-radius: 20px; padding: 4px 10px; font-size: 0.72rem; font-weight: 700;
      white-space: nowrap; cursor: pointer; text-transform: uppercase;
    }
    .filter-btn.active { background: var(--accent); color: #000; border-color: var(--accent); }

    /* Combat Feed */
    .feed-card { background: #090e1a; border: 1px solid #1e293b; border-radius: 10px; padding: 12px; margin-bottom: 12px; }
    .feed-player-turn { color: var(--gold); font-weight: 700; font-size: 0.85rem; margin-bottom: 8px; display: flex; align-items: flex-start; gap: 6px; line-height: 1.35; }
    .feed-ai-wrapper { position: relative; margin: 8px 0; }
    .feed-ai-content { 
      white-space: pre-wrap; 
      font-family: -apple-system, BlinkMacSystemFont, monospace; 
      font-size: 0.82rem; 
      color: #cbd5e1; 
      background: rgba(0,0,0,0.35); 
      padding: 10px; 
      border-radius: 8px; 
      border: 1px solid #1e293b; 
      max-height: 340px; 
      overflow-y: auto; 
      line-height: 1.45; 
      -webkit-overflow-scrolling: touch;
      overscroll-behavior: contain;
    }
    .feed-ai-content.expanded {
      max-height: none !important;
      overflow-y: visible !important;
      border-color: #334155;
    }
    .feed-card-actions {
      display: flex;
      justify-content: flex-end;
      gap: 8px;
      margin-top: 6px;
    }
    .feed-action-btn {
      background: #131b2e;
      border: 1px solid #334155;
      color: #94a3b8;
      font-size: 0.72rem;
      padding: 5px 10px;
      border-radius: 6px;
      cursor: pointer;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }
    .feed-action-btn:hover, .feed-action-btn:active {
      background: var(--accent);
      color: #000;
      border-color: var(--accent);
    }
    .feed-footer { display: flex; justify-content: space-between; align-items: center; margin-top: 8px; font-size: 0.72rem; color: var(--text-muted); }
    
    .spinner { display: inline-block; width: 14px; height: 14px; border: 2px solid rgba(255,255,255,0.3); border-radius: 50%; border-top-color: #fff; animation: spin 0.8s linear infinite; }
    @keyframes spin { to { transform: rotate(360deg); } }
  </style>
</head>
<body>

  <!-- Top Sticky Header -->
  <div class="top-bar">
    <div class="top-bar-title">
      <span>⚡ SYSTEM RPG</span> // TACTICAL DECK
    </div>
    <div style="display:flex; align-items:center; gap:6px;">
      <a href="/api/rpg/classes" style="text-decoration:none; font-size:0.68rem; padding:2px 7px; border-radius:4px; background:#1e293b; color:#38bdf8; border:1px solid #334155; font-weight:700;">⚔️ Classes</a>
      <a href="/api/rpg/relics" style="text-decoration:none; font-size:0.68rem; padding:2px 7px; border-radius:4px; background:#1e293b; color:#c084fc; border:1px solid #334155; font-weight:700;">🔮 Relics</a>
      <a href="/api/rpg/past-lives" style="text-decoration:none; font-size:0.68rem; padding:2px 7px; border-radius:4px; background:#1e293b; color:#10b981; border:1px solid #334155; font-weight:700;">📜 Past</a>
      <a href="/api/rpg/gpu/budget" style="text-decoration:none; font-size:0.68rem; padding:2px 7px; border-radius:4px; background:#1e293b; color:#f59e0b; border:1px solid #334155; font-weight:700;">🛡️ Budget</a>
      <a href="/api/rpg/navigator" style="text-decoration:none; font-size:0.68rem; padding:2px 7px; border-radius:4px; background:#1e293b; color:#38bdf8; border:1px solid #334155; font-weight:700;">🌐 Navigator</a>
      <div id="aiEnginePill" class="badge-ai">Gemini 3.8 Flash</div>
    </div>
  </div>

  <div class="container">
    
    <!-- ==================== TAB 1: ACTION CONSOLE ==================== -->
    <div id="tab-action" class="tab-pane active">
      
      <!-- Quick Status Banner -->
      <div class="card" style="border-left: 4px solid var(--purple); background: linear-gradient(135deg, #110d24 0%, #101625 100%);">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-size:0.75rem; color:#d8b4fe; font-weight:700;">DESTABILIZING WAVE RESEED</div>
            <div style="font-size:1.05rem; font-weight:900; color:#fff;">Brett 'Banki' <span style="font-size:0.8rem; color:var(--gold);">(Level 0 // 3,100 XP)</span></div>
          </div>
          <div style="text-align:right;">
            <div style="font-size:0.7rem; color:var(--text-muted);">PREPARATION</div>
            <div style="font-size:1.1rem; font-weight:900; color:#38bdf8; font-family:monospace;">03:00:00</div>
          </div>
        </div>
      </div>

      <!-- Free-Form Action Input Card -->
      <div class="card">
        <div class="card-header">
          <div class="card-title">✍️ CUSTOM ACTION INPUT</div>
          <span style="font-size:0.72rem; color:var(--text-muted);">3 Actions Economy</span>
        </div>
        
        <div class="input-instruction">
          💡 <strong>You have total freedom:</strong> Type any customized combat action, dialogue, runic ritual, or squad command below.
        </div>

        <!-- Quick Macro Chips (Optional Shortcuts) -->
        <div class="quick-chips">
          <button class="chip" onclick="appendAction('Channel Tiwaz + Algiz into Weaver-Breaker to establish an immovable kinetic brace')">⚡ Tiwaz+Algiz</button>
          <button class="chip" onclick="appendAction('Direct Ormundr into the culverts to freeze and scout vanguard infiltrators')">🐉 Ormundr Recon</button>
          <button class="chip" onclick="appendAction('Fire a 15-round ballistic burst from Hel-Typer into the culvert mouth')">🔫 Hel-Typer Burst</button>
          <button class="chip" onclick="appendAction('Inspect Mack Anthem V-Hull barricade & calibrate rooftop Ley-Turret #1')">🚛 Fort Tuning</button>
        </div>

        <textarea id="playerActionInput" placeholder="Type ANY custom action, speech, or tactic here... e.g.
Banki raises Weaver-Breaker, channeling Thurisaz lightning into the granite gate threshold while yelling at Ormundr to cover the eastern flank!"></textarea>

        <button id="btnSubmitAction" class="btn-submit" onclick="submitCustomAction()">
          <span id="btnText">TRANSMIT CUSTOM ACTION</span>
        </button>
      </div>

      <!-- Real-Time Combat Feed & Log -->
      <div class="card">
        <div class="card-header">
          <div class="card-title">📜 COMBAT RESOLUTION FEED</div>
          <button onclick="refreshFeed(true)" style="background:none; border:none; color:var(--accent); font-size:0.75rem; cursor:pointer; font-weight:700;">↻ REFRESH</button>
        </div>
        <div id="combatFeedContainer">Loading turn history...</div>
      </div>

    </div>

    <!-- ==================== TAB 2: INTERACTIVE SKILLS COMPENDIUM ==================== -->
    <div id="tab-skills" class="tab-pane">
      
      <div class="card">
        <div class="card-header">
          <div class="card-title">📜 INTERACTIVE SKILLS MENU</div>
          <span class="rune-badge" id="skillsCountBadge">10 Masteries</span>
        </div>
        <div style="font-size:0.78rem; color:var(--text-muted); margin-bottom:10px;">
          Tap any skill to view what it does in lore & mechanics, active abilities, roll formulas, and inject presets directly into your turn!
        </div>

        <!-- Category Filters -->
        <div class="filter-bar">
          <button class="filter-btn active" onclick="filterSkills('ALL', this)">All</button>
          <button class="filter-btn" onclick="filterSkills('Occult / Runic', this)">Occult</button>
          <button class="filter-btn" onclick="filterSkills('Martial / Melee', this)">Martial</button>
          <button class="filter-btn" onclick="filterSkills('Technical / Heuristics', this)">Technical</button>
          <button class="filter-btn" onclick="filterSkills('Ballistic / Ranged', this)">Ballistic</button>
          <button class="filter-btn" onclick="filterSkills('Companion / Synergy', this)">Companion</button>
          <button class="filter-btn" onclick="filterSkills('Broadcast / Meta', this)">Broadcast</button>
        </div>

        <!-- Skills Accordion Container -->
        <div id="skillsAccordionList">Loading skills database...</div>
      </div>

    </div>

    <!-- ==================== TAB 3: CHARACTER SHEET ==================== -->
    <div id="tab-character" class="tab-pane">
      
      <div class="card">
        <div class="card-header">
          <div class="card-title">👤 HERO DOSSIER</div>
          <span class="rune-badge">PATHLESS CLASS UNLOCKED</span>
        </div>
        
        <div style="margin-bottom:12px;">
          <h2 style="font-size:1.15rem; color:#fff;" id="charName">Brett Marrus // "Jarl Banki"</h2>
          <div style="font-size:0.75rem; color:var(--text-muted);" id="charTitle">Sovereign Jarl of Sector-07882 // Level 0 Post-Rollback</div>
        </div>

        <div class="stat-grid-2">
          <div class="stat-pill">
            <span>EXPERIENCE POOL</span>
            <strong style="color:var(--gold);" id="charXp">3,100 / 4,100 (Level 5 Ready)</strong>
          </div>
          <div class="stat-pill">
            <span>UNSPENT UPGRADES</span>
            <strong style="color:#38bdf8;" id="charUnspent">8 Attr / 4 Tokens</strong>
          </div>
        </div>

        <!-- Vital Resources -->
        <div class="card-title" style="margin:14px 0 8px 0; font-size:0.75rem;">VITAL RESOURCES</div>
        <div class="stat-grid-3">
          <div class="stat-pill" style="border-left:3px solid #ef4444;">
            <span>HEALTH (HP)</span>
            <div style="display:flex; align-items:center; gap:3px; margin-top:3px;">
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('hp_current', -1)">−</button>
              <input type="text" pattern="[0-9]*" class="attr-input" id="charHpInput" value="20"
                     onchange="onVitalInputChange('hp_current', this.value)" style="width:34px; font-size:0.85rem;" />
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('hp_current', 1)">+</button>
              <span style="font-size:0.72rem; color:var(--text-muted);" id="charHpMax">/ 20</span>
            </div>
          </div>
          <div class="stat-pill" style="border-left:3px solid #10b981;">
            <span>STAMINA (STA)</span>
            <div style="display:flex; align-items:center; gap:3px; margin-top:3px;">
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('sta_current', -5)">−</button>
              <input type="text" pattern="[0-9]*" class="attr-input" id="charStaInput" value="80"
                     onchange="onVitalInputChange('sta_current', this.value)" style="width:34px; font-size:0.85rem;" />
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('sta_current', 5)">+</button>
              <span style="font-size:0.72rem; color:var(--text-muted);" id="charStaMax">/ 80</span>
            </div>
          </div>
          <div class="stat-pill" style="border-left:3px solid #3b82f6;">
            <span>MANA (MP)</span>
            <div style="display:flex; align-items:center; gap:3px; margin-top:3px;">
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('mp_current', -1)">−</button>
              <input type="text" pattern="[0-9]*" class="attr-input" id="charMpInput" value="15"
                     onchange="onVitalInputChange('mp_current', this.value)" style="width:34px; font-size:0.85rem;" />
              <button type="button" class="attr-btn-toggle" onclick="toggleVital('mp_current', 1)">+</button>
              <span style="font-size:0.72rem; color:var(--text-muted);" id="charMpMax">/ 15</span>
            </div>
          </div>
        </div>

        <!-- Core Attributes -->
        <div class="card-title" style="margin:14px 0 8px 0; font-size:0.75rem;">ATTRIBUTES (D20 MODIFIERS)</div>
        <div class="stat-grid-3" id="attrGrid">
          <!-- Populated by JS -->
        </div>

        <!-- Discrete & Continuous Skills -->
        <div class="card-title" style="margin:14px 0 8px 0; font-size:0.75rem;">DISCRETE & SOMATIC MASTERIES</div>
        <div id="skillsSummaryList">
          <!-- Populated by JS -->
        </div>
      </div>

    </div>

    <!-- ==================== TAB 4: INVENTORY & RUNES ==================== -->
    <div id="tab-inventory" class="tab-pane">
      
      <!-- Inscribed Bindrunes -->
      <div class="card">
        <div class="card-header">
          <div class="card-title">⚡ INSCRIBED BINDRUNES</div>
          <span style="font-size:0.7rem; color:var(--text-muted);">4 Active Inscriptions</span>
        </div>
        <div id="bindrunesList">
          <!-- Populated by JS -->
        </div>
      </div>

      <!-- Equipped Arsenal -->
      <div class="card">
        <div class="card-header">
          <div class="card-title">⚔️ ARSENAL & COMBAT GEAR</div>
          <span style="font-size:0.7rem; color:var(--text-muted);">Level 5 Masterwork</span>
        </div>
        <div id="equipmentList">
          <!-- Populated by JS -->
        </div>
      </div>

      <!-- Broadcast Wallet & Sponsors -->
      <div class="card">
        <div class="card-header">
          <div class="card-title">📡 BROADCAST WALLET & SPONSORS</div>
          <strong style="color:var(--gold);" id="walletBalance">58,478 BC</strong>
        </div>
        <div style="font-size:0.75rem; color:var(--text-muted); margin-bottom:8px;">
          85% PPV Royalty Split Locked (Syndicate Clerical Heist)
        </div>
        <div id="sponsorsList">
          <!-- Populated by JS -->
        </div>
      </div>

    </div>

    <!-- ==================== TAB 5: CITADEL DEFENSE ==================== -->
    <div id="tab-citadel" class="tab-pane">
      
      <div class="card">
        <div class="card-header">
          <div class="card-title">🏰 SLAG-CITADEL DEFENSE</div>
          <span style="font-size:0.7rem; color:#38bdf8;">100 Belvidere Ave</span>
        </div>
        
        <div class="stat-grid-2">
          <div class="stat-pill" style="border-left:3px solid #10b981;">
            <span>STRUCTURAL INTEGRITY</span>
            <strong id="citadelHull" style="color:#10b981;">88%</strong>
          </div>
          <div class="stat-pill" style="border-left:3px solid #3b82f6;">
            <span>LEY-WARD CAPACITOR</span>
            <strong id="citadelWard" style="color:#38bdf8;">94%</strong>
          </div>
        </div>

        <div class="stat-grid-2">
          <div class="stat-pill">
            <span>PROTECTED CIVILIANS</span>
            <strong id="citadelCivs">110 in Municipal Bunker</strong>
          </div>
          <div class="stat-pill">
            <span>ACTIVE GARRISON</span>
            <strong id="citadelGarrison">126 Defenders</strong>
          </div>
        </div>

        <div class="stat-grid-2">
          <div class="stat-pill">
            <span>SLAG-SCRAP STOCKPILE</span>
            <strong id="citadelScrap">120 Units</strong>
          </div>
          <div class="stat-pill">
            <span>RUNIC FLUX CACHE</span>
            <strong id="citadelFlux">45 Units</strong>
          </div>
        </div>

        <div class="card-title" style="margin:14px 0 8px 0; font-size:0.75rem;">3-HOUR PREPARATION PROTOCOLS</div>
        <div style="display:flex; flex-direction:column; gap:8px;">
          <div class="item-row">
            <div style="font-weight:700; color:#38bdf8; font-size:0.82rem;">Protocol Alpha: Civilian Underground Bunker Evacuation</div>
            <div style="font-size:0.75rem; color:var(--text-muted);">Moving 110 ShopRite survivors into reinforced sub-grade vault with blast doors.</div>
          </div>
          <div class="item-row">
            <div style="font-weight:700; color:#ffd166; font-size:0.82rem;">Protocol Beta: Mack Anthem V-Hull Barricade</div>
            <div style="font-size:0.75rem; color:var(--text-muted);">Positioning twin heavy rigs across Belvidere Ave to channel culvert breachers.</div>
          </div>
          <div class="item-row">
            <div style="font-weight:700; color:#9d4edd; font-size:0.82rem;">Protocol Gamma: Rooftop Ley-Turret Tuning</div>
            <div style="font-size:0.75rem; color:var(--text-muted);">Calibrating dielectric rail-lances to track subterranean acoustic signatures.</div>
          </div>
          <div class="item-row">
            <div style="font-weight:700; color:#10b981; font-size:0.82rem;">Protocol Delta: Forward Kill-Zone Staging</div>
            <div style="font-size:0.75rem; color:var(--text-muted);">Priming copper whip-cables and 40,000V grounding nets at the culvert exit.</div>
          </div>
        </div>
      </div>

    </div>

  </div>

  <!-- Bottom Mobile Navigation Bar (5 Tabs) -->
  <div class="bottom-nav">
    <button class="nav-btn active" onclick="switchTab('action', this)">
      <span class="icon">⚔️</span>
      <span>Actions</span>
    </button>
    <button class="nav-btn" onclick="switchTab('skills', this)">
      <span class="icon">📜</span>
      <span>Skills</span>
    </button>
    <button class="nav-btn" onclick="switchTab('character', this)">
      <span class="icon">👤</span>
      <span>Hero</span>
    </button>
    <button class="nav-btn" onclick="switchTab('inventory', this)">
      <span class="icon">🎒</span>
      <span>Arsenal</span>
    </button>
    <button class="nav-btn" onclick="switchTab('citadel', this)">
      <span class="icon">🏰</span>
      <span>Citadel</span>
    </button>
  </div>

  <script>
    const API_BASE = '/api/rpg';
    let pollingTimer = null;
    let allSkillsCache = [];

    function switchTab(tabName, btnEl) {
      document.querySelectorAll('.tab-pane').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('.nav-btn').forEach(el => el.classList.remove('active'));
      
      const target = document.getElementById('tab-' + tabName);
      if (target) target.classList.add('active');
      if (btnEl) btnEl.classList.add('active');
      
      if (tabName === 'skills') {
        loadSkillsCompendium();
      } else if (tabName === 'character' || tabName === 'inventory' || tabName === 'citadel') {
        loadCharacterSheet();
      }
    }

    function appendAction(snippet) {
      const box = document.getElementById('playerActionInput');
      box.value = (box.value + ' ' + snippet).trim() + ' ';
      box.focus();
    }

    function injectSkillAction(macroText) {
      const box = document.getElementById('playerActionInput');
      box.value = macroText.trim() + ' ';
      switchTab('action', document.querySelector('.bottom-nav button:nth-child(1)'));
      box.focus();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    async function checkHealth() {
      try {
        const r = await fetch(API_BASE + '/health');
        if (!r.ok) return;
        const d = await r.json();
        const pill = document.getElementById('aiEnginePill');
        if (d.spot_gpu_awake) {
          pill.innerText = 'L4 GPU (5001)';
          pill.style.color = '#38bdf8';
          pill.style.borderColor = '#38bdf8';
        } else {
          pill.innerText = 'Gemini 3.8 Flash';
          pill.style.color = '#34d399';
          pill.style.borderColor = '#10b981';
        }
      } catch(e) {}
    }

    let lastQueueFingerprint = '';
    let isUserReadingFeed = false;
    let userReadingTimer = null;
    let feedPollTimeout = null;

    function markUserReading() {
      isUserReadingFeed = true;
      if (userReadingTimer) clearTimeout(userReadingTimer);
      userReadingTimer = setTimeout(() => {
        isUserReadingFeed = false;
      }, 6000);
    }

    function toggleExpandTurn(qid) {
      const el = document.getElementById('feed-content-' + qid);
      const btn = document.getElementById('expand-btn-' + qid);
      if (!el || !btn) return;
      if (el.classList.contains('expanded')) {
        el.classList.remove('expanded');
        btn.innerHTML = '📖 Expand Full Turn';
      } else {
        el.classList.add('expanded');
        btn.innerHTML = '🔼 Collapse View';
      }
    }

    function copyTurnText(qid) {
      const el = document.getElementById('feed-content-' + qid);
      if (!el) return;
      const textToCopy = el.innerText;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(textToCopy).then(() => {
          alert('Turn text copied to clipboard!');
        }).catch(() => fallbackCopy(textToCopy));
      } else {
        fallbackCopy(textToCopy);
      }
    }

    function fallbackCopy(text) {
      const ta = document.createElement('textarea');
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand('copy');
      document.body.removeChild(ta);
      alert('Turn text copied to clipboard!');
    }

    async function refreshFeed(force = false) {
      // If user is currently touching, scrolling, or reading, skip auto-refresh
      if (isUserReadingFeed && !force) {
        return;
      }

      try {
        const r = await fetch(API_BASE + '/queue?limit=10');
        if (!r.ok) return;
        const d = await r.json();
        const container = document.getElementById('combatFeedContainer');
        if (!container) return;

        if (!d.queue || d.queue.length === 0) {
          if (lastQueueFingerprint !== 'EMPTY') {
            container.innerHTML = '<div style="color:var(--text-muted); font-style:italic; text-align:center; padding:12px;">No combat actions recorded yet. Enter Banki\'s custom turn above!</div>';
            lastQueueFingerprint = 'EMPTY';
          }
          scheduleNextPoll(d.queue);
          return;
        }

        // Fingerprint: if content, status, and length are identical, DO NOT touch the DOM!
        const newFingerprint = d.queue.map(item => `${item.queue_id}:${item.status}:${item.ai_response ? item.ai_response.length : 0}`).join(';;');
        if (newFingerprint === lastQueueFingerprint && !force) {
          // Content is identical - don't re-render! Preserves user scroll position and elements.
          scheduleNextPoll(d.queue);
          return;
        }

        // Save scroll and expansion states for each card
        const savedScrolls = {};
        const savedExpanded = {};
        document.querySelectorAll('.feed-ai-content').forEach(el => {
          const qid = el.getAttribute('data-qid');
          if (qid) {
            savedScrolls[qid] = el.scrollTop;
            if (el.classList.contains('expanded')) savedExpanded[qid] = true;
          }
        });
        const prevWinScroll = window.scrollY;

        // Render cards
        container.innerHTML = d.queue.map(item => {
          const isPending = item.status === 'QUEUED' || item.status === 'PROCESSING';
          const statusColor = item.status === 'COMPLETED' ? '#10b981' : (isPending ? '#38bdf8' : '#ef4444');
          const isExp = savedExpanded[item.queue_id] ? 'expanded' : '';
          const expBtnText = savedExpanded[item.queue_id] ? '🔼 Collapse View' : '📖 Expand Full Turn';

          return `
            <div class="feed-card" data-qid="${item.queue_id}">
              <div class="feed-player-turn">👉 ${escapeHtml(item.player_action)}</div>
              ${item.ai_response ? `
                <div class="feed-ai-wrapper">
                  <div class="feed-ai-content ${isExp}" id="feed-content-${item.queue_id}" data-qid="${item.queue_id}">${escapeHtml(item.ai_response)}</div>
                  <div class="feed-card-actions">
                    <button class="feed-action-btn" id="expand-btn-${item.queue_id}" onclick="toggleExpandTurn('${item.queue_id}')">${expBtnText}</button>
                    <button class="feed-action-btn" onclick="copyTurnText('${item.queue_id}')">📋 Copy Turn</button>
                  </div>
                </div>
              ` : ''}
              <div class="feed-footer">
                <span><strong style="color:${statusColor}">${item.status}</strong> (${item.queue_id})</span>
                <span>${item.ai_provider ? item.ai_provider : (isPending ? '<span class="spinner"></span> Resolving via Webserver AI...' : '')}</span>
              </div>
            </div>
          `;
        }).join('');

        lastQueueFingerprint = newFingerprint;

        // Restore scroll positions and bind reading detection
        document.querySelectorAll('.feed-ai-content').forEach(el => {
          const qid = el.getAttribute('data-qid');
          if (qid && savedScrolls[qid] !== undefined) {
            el.scrollTop = savedScrolls[qid];
          }
          el.addEventListener('touchstart', markUserReading, { passive: true });
          el.addEventListener('touchmove', markUserReading, { passive: true });
          el.addEventListener('scroll', markUserReading, { passive: true });
        });

        // Restore window scroll
        window.scrollTo(0, prevWinScroll);

        scheduleNextPoll(d.queue);
      } catch(e) {}
    }

    function scheduleNextPoll(queue) {
      if (feedPollTimeout) clearTimeout(feedPollTimeout);
      const hasPending = (queue || []).some(x => x.status === 'QUEUED' || x.status === 'PROCESSING');
      // If pending: poll every 3.5s. If all completed: poll very lazily (every 45s)
      const delay = hasPending ? 3500 : 45000;
      feedPollTimeout = setTimeout(() => refreshFeed(false), delay);
    }

    async function submitCustomAction() {
      const box = document.getElementById('playerActionInput');
      const actionText = box.value.trim();
      if (!actionText) {
        alert('Please type Banki\\'s action before transmitting!');
        return;
      }

      const btn = document.getElementById('btnSubmitAction');
      const btnText = document.getElementById('btnText');
      btn.disabled = true;
      btnText.innerHTML = '<span class="spinner"></span> TRANSMITTING...';

      try {
        const res = await fetch(API_BASE + '/action', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({
            campaign_id: 'jarl_banki_lv6_citadel',
            player_action: actionText,
            context_depth: 6
          })
        });

        if (!res.ok) throw new Error('HTTP ' + res.status);
        const data = await res.json();
        const qid = data.action.queue_id;
        box.value = '';

        btnText.innerHTML = '<span class="spinner"></span> RESOLVING VIA WEBSERVER AI...';
        refreshFeed(true);
        pollActionResolution(qid);
      } catch(err) {
        alert('Transmission error: ' + err.message);
        btn.disabled = false;
        btnText.innerText = 'TRANSMIT CUSTOM ACTION';
      }
    }

    function pollActionResolution(qid) {
      if (pollingTimer) clearInterval(pollingTimer);
      let attempts = 0;

      pollingTimer = setInterval(async () => {
        attempts++;
        try {
          const r = await fetch(API_BASE + '/action/' + qid);
          if (r.ok) {
            const d = await r.json();
            const st = d.action.status;
            if (st === 'COMPLETED' || st === 'FAILED' || attempts > 25) {
              clearInterval(pollingTimer);
              document.getElementById('btnSubmitAction').disabled = false;
              document.getElementById('btnText').innerText = 'TRANSMIT CUSTOM ACTION';
              refreshFeed(true);
            }
          }
        } catch(e) {}
      }, 2500);
    }

    /* ==================== INTERACTIVE SKILLS COMPENDIUM ==================== */
    async function loadSkillsCompendium() {
      if (allSkillsCache.length > 0) {
        renderSkills(allSkillsCache);
        return;
      }
      try {
        const r = await fetch(API_BASE + '/skills');
        if (!r.ok) return;
        const d = await r.json();
        allSkillsCache = d.skills || [];
        renderSkills(allSkillsCache);
      } catch(e) {
        document.getElementById('skillsAccordionList').innerHTML = '<div style="color:#ef4444; padding:10px;">Error loading skills compendium.</div>';
      }
    }

    function filterSkills(category, btnEl) {
      document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
      if (btnEl) btnEl.classList.add('active');

      if (category === 'ALL') {
        renderSkills(allSkillsCache);
      } else {
        const filtered = allSkillsCache.filter(s => s.category && s.category.toLowerCase().includes(category.toLowerCase()));
        renderSkills(filtered);
      }
    }

    function toggleSkillCard(cardId) {
      const card = document.getElementById(cardId);
      if (card) {
        card.classList.toggle('expanded');
      }
    }

    function renderSkills(skills) {
      const container = document.getElementById('skillsAccordionList');
      if (!skills || skills.length === 0) {
        container.innerHTML = '<div style="color:var(--text-muted); font-style:italic; padding:12px;">No skills matching category.</div>';
        return;
      }

      container.innerHTML = skills.map((s, idx) => {
        const cardId = 'skill-card-' + idx;
        const abilitiesHtml = (s.active_abilities || []).map(a => `
          <div class="ability-box">
            <div class="ability-name-row">
              <span>⚡ ${escapeHtml(a.name)}</span>
              <span class="ability-cost">${escapeHtml(a.ap_cost || '1 Action')}</span>
            </div>
            <div class="ability-effect">${escapeHtml(a.effect || '')}</div>
            ${a.flavor ? `<div class="ability-flavor">"${escapeHtml(a.flavor)}"</div>` : ''}
          </div>
        `).join('');

        const presetsHtml = (s.action_macro_presets || []).map(preset => `
          <button class="preset-action-btn" onclick="injectSkillAction('${escapeHtml(preset).replace(/'/g, "\\\\'")}'); event.stopPropagation();">
            👉 <strong>Use Preset:</strong> "${escapeHtml(preset)}"
          </button>
        `).join('');

        const synergiesHtml = (s.cross_class_synergies || []).map(syn => `
          <li style="margin-bottom:3px;">${escapeHtml(syn)}</li>
        `).join('');

        const passivesHtml = (s.passive_perks || []).map(p => `
          <div style="margin-bottom:4px;">
            <strong style="color:#d8b4fe;">• ${escapeHtml(p.name)}:</strong>
            <span style="color:#cbd5e1;">${escapeHtml(p.description)}</span>
          </div>
        `).join('');

        return `
          <div class="skill-card" id="${cardId}">
            <div class="skill-header" onclick="toggleSkillCard('${cardId}')">
              <div class="skill-title-block">
                <div class="skill-icon">${s.icon || 'ᛟ'}</div>
                <div>
                  <div class="skill-name">${escapeHtml(s.name)}</div>
                  <div class="skill-category-badge">${escapeHtml(s.category)} • ${escapeHtml(s.rank || 'Rank I')}</div>
                </div>
              </div>
              <div class="skill-toggle-arrow">▼</div>
            </div>

            <div class="skill-body">
              <div class="stat-grid-2" style="margin-bottom:8px;">
                <div class="stat-pill">
                  <span>KEY ATTRIBUTE</span>
                  <strong style="color:var(--accent); font-size:0.8rem;">${escapeHtml(s.key_attribute || 'INT / WIS')}</strong>
                </div>
                <div class="stat-pill">
                  <span>ACTION ECONOMY</span>
                  <strong style="color:var(--gold); font-size:0.8rem;">${escapeHtml(s.action_economy || '1 Action')}</strong>
                </div>
              </div>

              <div class="stat-pill" style="margin-bottom:10px; border-left:3px solid var(--accent);">
                <span>D20 CHECK FORMULA</span>
                <strong style="color:#f8fafc; font-family:monospace; font-size:0.82rem;">${escapeHtml(s.d20_roll_formula || '1d20 + Mod')}</strong>
              </div>

              <div class="skill-section-title">WHAT DOES THIS SKILL DO?</div>
              <div class="skill-desc">${escapeHtml(s.what_does_it_do || '')}</div>

              <div class="skill-section-title">TACTICAL ACTIVE ABILITIES</div>
              ${abilitiesHtml || '<div style="color:var(--text-muted); font-size:0.75rem;">None</div>'}

              <div class="skill-section-title">PASSIVE TRAITS</div>
              <div style="font-size:0.78rem; background:rgba(0,0,0,0.25); padding:8px; border-radius:6px; margin-bottom:10px;">
                ${passivesHtml || 'None'}
              </div>

              <div class="skill-section-title">CROSS-DISCIPLINE SYNERGIES</div>
              <ul style="font-size:0.78rem; color:#94a3b8; padding-left:16px; margin-bottom:10px;">
                ${synergiesHtml || '<li>Standard integration</li>'}
              </ul>

              <div class="skill-section-title">ONE-TAP ACTION PRESETS</div>
              ${presetsHtml || ''}
            </div>
          </div>
        `;
      }).join('');
    }

    // --- Stat Numbers Text Entry & Toggle Button Handlers ---
    function toggleAttrStat(key, delta) {
      const input = document.getElementById(`attr-input-${key}`);
      if (!input) return;
      let cur = parseInt(input.value) || 10;
      cur = Math.max(1, Math.min(99, cur + delta));
      input.value = cur;
      updateAttrModDisplay(key, cur);
      saveAttrStatChange(key, cur);
    }

    function onAttrInputChange(key, val) {
      let num = parseInt(val);
      if (isNaN(num)) num = 10;
      num = Math.max(1, Math.min(99, num));
      const input = document.getElementById(`attr-input-${key}`);
      if (input) input.value = num;
      updateAttrModDisplay(key, num);
      saveAttrStatChange(key, num);
    }

    function updateAttrModDisplay(key, val) {
      const modEl = document.getElementById(`attr-mod-${key}`);
      if (!modEl) return;
      const mod = Math.floor((val - 10) / 2);
      const sign = mod >= 0 ? '+' : '';
      modEl.innerText = `${sign}${mod}`;
    }

    let saveStatTimer = null;
    function saveAttrStatChange(key, val) {
      clearTimeout(saveStatTimer);
      saveStatTimer = setTimeout(async () => {
        try {
          await fetch(API_BASE + '/character/stats', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ attributes: { [key]: val } })
          });
        } catch (e) {
          console.error("Failed to save stat change:", e);
        }
      }, 350);
    }

    function toggleVital(field, delta) {
      let inputId = 'charHpInput';
      if (field === 'sta_current') inputId = 'charStaInput';
      if (field === 'mp_current') inputId = 'charMpInput';
      const input = document.getElementById(inputId);
      if (!input) return;
      let cur = parseInt(input.value) || 0;
      cur = Math.max(0, cur + delta);
      input.value = cur;
      saveVitalChange(field, cur);
    }

    function onVitalInputChange(field, val) {
      let num = parseInt(val);
      if (isNaN(num)) num = 0;
      num = Math.max(0, num);
      saveVitalChange(field, num);
    }

    let saveVitalTimer = null;
    function saveVitalChange(field, val) {
      clearTimeout(saveVitalTimer);
      saveVitalTimer = setTimeout(async () => {
        try {
          await fetch(API_BASE + '/character/stats', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ resources: { [field]: val } })
          });
        } catch (e) {
          console.error("Failed to save vital change:", e);
        }
      }, 350);
    }

    async function loadCharacterSheet() {
      try {
        const r = await fetch(API_BASE + '/sheet');
        if (!r.ok) return;
        const d = await r.json();
        const ch = d.character || {};
        const ws = d.world_state || {};

        // Vitals
        document.getElementById('charName').innerText = ch.name || "Brett 'Banki' Marrus";
        document.getElementById('charTitle').innerText = ch.title || "Level 0 Post-Rollback";
        document.getElementById('charXp').innerText = `${ch.xp_current || 3100} / ${ch.xp_next || 4100} (Level 5 Banked)`;
        
        const unspent = ch.unspent_upgrades || {};
        document.getElementById('charUnspent').innerText = `${unspent.attribute_points || 8} Attr / ${unspent.skill_evolution_tokens || 4} Tokens`;
        
        const res = ch.resources || {};
        const hpIn = document.getElementById('charHpInput');
        if (hpIn) hpIn.value = res.hp_current !== undefined ? res.hp_current : 20;
        const hpMx = document.getElementById('charHpMax');
        if (hpMx) hpMx.innerText = `/ ${res.hp_max || 20}`;

        const staIn = document.getElementById('charStaInput');
        if (staIn) staIn.value = res.sta_current !== undefined ? res.sta_current : 80;
        const staMx = document.getElementById('charStaMax');
        if (staMx) staMx.innerText = `/ ${res.sta_max || 80}`;

        const mpIn = document.getElementById('charMpInput');
        if (mpIn) mpIn.value = res.mp_current !== undefined ? res.mp_current : 15;
        const mpMx = document.getElementById('charMpMax');
        if (mpMx) mpMx.innerText = `/ ${res.mp_max || 15}`;

        // Attributes Grid (Editable text entry with toggle buttons)
        const attrs = ch.attributes || { STR: 12, DEX: 14, CON: 12, INT: 22, WIS: 14, CHA: 12 };
        const attrGrid = document.getElementById('attrGrid');
        attrGrid.innerHTML = Object.entries(attrs).map(([k, v]) => {
          const val = parseInt(v) || 10;
          const mod = Math.floor((val - 10) / 2);
          const sign = mod >= 0 ? '+' : '';
          return `
            <div class="attr-box" data-attr="${k}">
              <div class="attr-name">${k}</div>
              <div class="attr-control-row">
                <button type="button" class="attr-btn-toggle" onclick="toggleAttrStat('${k}', -1)">−</button>
                <input type="text" pattern="[0-9]*" class="attr-input" id="attr-input-${k}" value="${val}"
                       onchange="onAttrInputChange('${k}', this.value)"
                       onkeydown="if(event.key==='Enter') this.blur()" />
                <button type="button" class="attr-btn-toggle" onclick="toggleAttrStat('${k}', 1)">+</button>
              </div>
              <div class="attr-mod" id="attr-mod-${k}">${sign}${mod}</div>
            </div>
          `;
        }).join('');

        // Skills Summary
        const skillsSummary = document.getElementById('skillsSummaryList');
        if (ch.skills && ch.skills.length) {
          skillsSummary.innerHTML = ch.skills.slice(0, 8).map(s => `
            <div class="item-row">
              <div class="item-header">
                <span class="item-name">${s.name}</span>
                <span class="item-slot">${s.rank || 'Rank I'}</span>
              </div>
            </div>
          `).join('');
        }

        // Bindrunes
        const runesList = document.getElementById('bindrunesList');
        if (ch.bindrunes && ch.bindrunes.length) {
          runesList.innerHTML = ch.bindrunes.map(b => `
            <div class="item-row">
              <span class="rune-badge">${b.id || 'Bindrune'}</span>
              <div style="font-weight:700; color:#fff; font-size:0.85rem; margin-top:2px;">${b.name}</div>
              <div style="font-size:0.75rem; color:var(--text-muted); margin-top:4px;">${b.effect}</div>
            </div>
          `).join('');
        }

        // Equipment
        const eqList = document.getElementById('equipmentList');
        if (ch.equipment && ch.equipment.length) {
          eqList.innerHTML = ch.equipment.map(eq => `
            <div class="item-row">
              <div class="item-header">
                <span class="item-name">${eq.name}</span>
                <span class="item-durability">${eq.durability || '100/100'}</span>
              </div>
              <div class="item-slot">${eq.slot || 'Gear'}</div>
              <div class="item-stats" style="margin-top:4px;">${eq.stats || ''}</div>
            </div>
          `).join('');
        }

        // Fort Citadel
        const fort = ws.fort_citadel || {};
        document.getElementById('citadelHull').innerText = (fort.structural_integrity_pct || 88) + '%';
        document.getElementById('citadelWard').innerText = (fort.ward_capacity_pct || 94) + '%';
        document.getElementById('citadelCivs').innerText = `${fort.protected_civilians || 110} in Municipal Bunker`;
        document.getElementById('citadelGarrison').innerText = `${fort.garrison_count || 126} Defenders`;
        document.getElementById('citadelScrap').innerText = `${fort.slag_scrap || 120} Units`;
        document.getElementById('citadelFlux').innerText = `${fort.runic_flux || 45} Units`;

        // Wallet
        if (ch.broadcast && ch.broadcast.bc_wallet) {
          document.getElementById('walletBalance').innerText = ch.broadcast.bc_wallet.toLocaleString() + ' BC';
        }
      } catch(e) {}
    }

    function escapeHtml(str) {
      if (!str) return '';
      return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    checkHealth();
    refreshFeed(true);
    loadSkillsCompendium();
    loadCharacterSheet();
    setInterval(checkHealth, 20000);
  </script>
</body>
</html>
"""

@router.get("/ui", response_class=HTMLResponse)
def get_mobile_ui():
    """Returns the dedicated mobile action queue web app."""
    return HTMLResponse(content=MOBILE_HTML_PAGE, status_code=200)

@router.get("/skills")
def get_skills_endpoint():
    """Returns the full 10-skill Interactive Compendium JSON."""
    skills = load_skills_data()
    return {
        "status": "ok",
        "count": len(skills),
        "skills": skills
    }

@router.get("/classes")
def get_classes_endpoint(req: Request, format: Optional[str] = None):
    """Returns the full Master Class Catalog & Level Progression (HTML or JSON)."""
    if os.path.exists(CLASSES_FILE):
        try:
            with open(CLASSES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            accept = req.headers.get("accept", "")
            is_json = format == "json" or ("application/json" in accept and "text/html" not in accept)
            if not is_json and render_classes_html:
                return HTMLResponse(content=render_classes_html(data), status_code=200)
            return JSONResponse(content=data)
        except Exception as e:
            return JSONResponse(status_code=500, content={"status": "error", "message": f"Failed reading classes file: {e}"})
    return JSONResponse(status_code=404, content={"status": "error", "message": "Master classes compendium file not found"})

@router.get("/past-lives")
def get_past_lives_endpoint(req: Request, format: Optional[str] = None):
    """Returns the full 32 Earth Vocations and 26 Lifestyles (HTML or JSON)."""
    if os.path.exists(PAST_LIVES_FILE):
        try:
            with open(PAST_LIVES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            accept = req.headers.get("accept", "")
            is_json = format == "json" or ("application/json" in accept and "text/html" not in accept)
            if not is_json and render_past_lives_html:
                return HTMLResponse(content=render_past_lives_html(data), status_code=200)
            return JSONResponse(content={
                "status": "ok",
                "counts": data.get("counts", {}),
                "earth_vocations": data.get("earth_vocations", {}),
                "lifestyles": data.get("lifestyles", {})
            })
        except Exception as e:
            return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})
    return JSONResponse(status_code=404, content={"status": "error", "message": "Past-lives compendium not found"})

@router.get("/relics")
def get_relics_endpoint(req: Request, format: Optional[str] = None):
    """Returns the 30 Pre-Collapse Personal Relics including Gyrus the Ancient (HTML or JSON)."""
    if os.path.exists(PAST_LIVES_FILE):
        try:
            with open(PAST_LIVES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            accept = req.headers.get("accept", "")
            is_json = format == "json" or ("application/json" in accept and "text/html" not in accept)
            if not is_json and render_relics_html:
                return HTMLResponse(content=render_relics_html(data), status_code=200)
            return JSONResponse(content={
                "status": "ok",
                "count": len(data.get("pre_collapse_relics", {})),
                "relics": data.get("pre_collapse_relics", {})
            })
        except Exception as e:
            return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})
    return JSONResponse(status_code=404, content={"status": "error", "message": "Relics compendium not found"})

@router.get("/sheet")
def get_character_sheet_endpoint(campaign_id: str = "jarl_banki_lv6_citadel"):
    """Returns the current character sheet and world state from SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT character_json, world_state_json, title FROM campaigns WHERE campaign_id = ?", (campaign_id,))
    row = c.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return {
        "status": "ok",
        "title": row["title"],
        "character": json.loads(row["character_json"]),
        "world_state": json.loads(row["world_state_json"])
    }

@router.post("/character/stats")
async def api_update_character_stats(req: Request):
    """Updates attributes or vitals on the active character sheet."""
    try:
        body = await req.json()
    except Exception:
        body = {}
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT campaign_id, character_json FROM campaigns ORDER BY updated_at DESC LIMIT 1")
    row = cursor.fetchone()
    if not row:
        conn.close()
        return JSONResponse(status_code=404, content={"status": "error", "message": "No active campaign found"})
    camp_id = row["campaign_id"]
    char = json.loads(row["character_json"])
    
    if "attributes" in body and isinstance(body["attributes"], dict):
        char.setdefault("attributes", {})
        for k, v in body["attributes"].items():
            try:
                char["attributes"][str(k).upper()] = int(v)
            except Exception:
                pass
                
    if "resources" in body and isinstance(body["resources"], dict):
        char.setdefault("resources", {})
        for k, v in body["resources"].items():
            try:
                char["resources"][str(k)] = int(v)
            except Exception:
                pass
                
    with conn:
        conn.execute("UPDATE campaigns SET character_json = ?, updated_at = ? WHERE campaign_id = ?",
                     (json.dumps(char), time.time(), camp_id))
    conn.close()
    return {"status": "ok", "character": char}

@router.post("/action")
async def enqueue_action_endpoint(req: Request):
    """Enqueues an action with rolling 4-6 message context."""
    try:
        data = await req.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON body")

    campaign_id = str(data.get("campaign_id") or "jarl_banki_lv6_citadel").strip()
    player_action = str(data.get("player_action") or data.get("action") or "").strip()
    context_depth = int(data.get("context_depth") or 6)

    if not player_action:
        raise HTTPException(status_code=400, detail="player_action is required")

    result = action_queue.enqueue_rpg_action(
        campaign_id=campaign_id,
        player_action=player_action,
        context_depth=context_depth,
        db_path=DB_PATH
    )

    threading.Thread(
        target=action_queue.process_action_queue,
        kwargs={"max_items": 1, "db_path": DB_PATH},
        daemon=True
    ).start()

    return {
        "status": "ok",
        "action": result,
        "message": f"Action enqueued successfully with {result['context_turns_captured']} context turns."
    }

@router.get("/action/{queue_id}")
def get_action_endpoint(queue_id: str):
    """Returns the status and output of a queued action."""
    item = action_queue.get_action_status(queue_id, db_path=DB_PATH)
    if not item:
        raise HTTPException(status_code=404, detail=f"Action '{queue_id}' not found")
    return {
        "status": "ok",
        "action": item
    }

@router.get("/queue")
def list_queue_endpoint(campaign_id: Optional[str] = None, limit: int = 15):
    """Lists actions in the queue."""
    items = action_queue.list_action_queue(campaign_id=campaign_id, limit=limit, db_path=DB_PATH)
    return {
        "status": "ok",
        "count": len(items),
        "queue": items
    }

@router.post("/drain")
def drain_queue_endpoint(max_items: int = 5):
    """Manually triggers queue processing."""
    drained = action_queue.process_action_queue(max_items=max_items, db_path=DB_PATH)
    return {
        "status": "ok",
        "drained_count": drained
    }

@router.get("/health")
def health_endpoint():
    """Health check for AI engines, queue status, and GPU budget circuit breaker."""
    gpu_up = action_queue.is_spot_gpu_awake()
    gemini_key = action_queue.get_webserver_gemini_key()
    items = action_queue.list_action_queue(limit=10, db_path=DB_PATH)
    pending_count = sum(1 for x in items if x.get("status") == "QUEUED")
    
    budget_info = {}
    try:
        import gpu_budget_circuit_breaker
        budget_info = gpu_budget_circuit_breaker.get_budget_status()
    except Exception:
        try:
            from backend import gpu_budget_circuit_breaker
            budget_info = gpu_budget_circuit_breaker.get_budget_status()
        except Exception:
            pass
    
    return {
        "status": "ok",
        "spot_gpu_awake": gpu_up,
        "webserver_gemini_ready": bool(gemini_key),
        "active_ai_strategy": "KOBOLD_L4_GPU" if gpu_up else ("WEBSERVER_GEMINI_3.8_FLASH" if gemini_key else "OFFLINE"),
        "pending_actions_count": pending_count,
        "db_path": DB_PATH,
        "budget": budget_info
    }

@router.get("/gpu/budget")
def rpg_gpu_budget_endpoint(req: Request, format: Optional[str] = None):
    """Returns real-time GPU runtime ledger, 4-hour daily cap, and lock status (HTML or JSON)."""
    try:
        import gpu_budget_circuit_breaker
        status_data = gpu_budget_circuit_breaker.get_budget_status()
    except Exception:
        try:
            from backend import gpu_budget_circuit_breaker
            status_data = gpu_budget_circuit_breaker.get_budget_status()
        except Exception as e:
            status_data = {"status": "error", "message": str(e)}

    accept = req.headers.get("accept", "")
    is_json = format == "json" or ("application/json" in accept and "text/html" not in accept)
    if not is_json and render_gpu_budget_html:
        return HTMLResponse(content=render_gpu_budget_html(status_data), status_code=200)
    return JSONResponse(content=status_data)

@router.post("/gpu/triple-verify")
async def rpg_triple_verify_endpoint(req: Request):
    """Processes Triple-Verification protocol to bypass 4-hour limit and wake GPU."""
    try:
        body = await req.json()
    except Exception:
        body = {}
    ack = bool(body.get("acknowledge_cost", False))
    ext = float(body.get("extension_hours", 1.0))
    pwd = str(body.get("password", ""))
    
    try:
        import gpu_budget_circuit_breaker
    except Exception:
        from backend import gpu_budget_circuit_breaker

    ok, msg = gpu_budget_circuit_breaker.verify_and_unlock(ack, ext, pwd)
    if not ok:
        return JSONResponse(status_code=403, content={"status": "error", "message": msg})

    if body.get("wake_now", True):
        import subprocess
        subprocess.Popen(["gcloud", "compute", "instances", "start", "fractured-reality-host", "--zone=us-west1-a", "--project=the-fractured-reality", "--quiet"])
        return {"status": "ok", "message": f"{msg} Spot GPU worker starting up..."}
        
    return {"status": "ok", "message": msg}

@router.get("/navigator")
@router.get("/hub")
def rpg_navigator_endpoint(req: Request, format: Optional[str] = None):
    """Returns the interactive Master Service, Port, and Connector Navigator (HTML or JSON)."""
    telemetry = health_endpoint()
    accept = req.headers.get("accept", "")
    is_json = format == "json" or ("application/json" in accept and "text/html" not in accept)
    if not is_json and render_navigator_html:
        return HTMLResponse(content=render_navigator_html(telemetry), status_code=200)
    return JSONResponse(content={
        "status": "ok",
        "telemetry": telemetry,
        "services_count": 18,
        "categories": ["rpg", "ai", "gis", "surveillance", "connectors"]
    })



# =============================================================================
# PATHLESS CLASS LEVEL-UP & PROBABILISTIC SKILL FUSION ENDPOINTS
# =============================================================================
@router.get("/pathless/options")
def get_pathless_options():
    """Returns the full modular level-up options for the Pathless class with brief descriptions."""
    try:
        from backend import pathless_progression_engine as ppe
    except ImportError:
        import pathless_progression_engine as ppe

    return {
        "status": "ok",
        "active_techniques": [
            {
                "id": k,
                "sphere": v["sphere"],
                "name": v["name"],
                "cost": v["cost"],
                "brief": v["brief"],
                "dropdown_label": f"[{v['sphere']}] {v['name']} ({v['cost']}) — {v['brief'].split('—')[-1].strip()}"
            }
            for k, v in ppe.PATHLESS_ACTIVE_DRAFT_POOL.items()
        ],
        "passive_nodes": [
            {
                "id": k,
                "sphere": v["sphere"],
                "name": v["name"],
                "brief": v["brief"],
                "dropdown_label": f"[{v['sphere']}] {v['name']} — {v['brief'].split('—')[-1].strip()}"
            }
            for k, v in ppe.PATHLESS_PASSIVE_DRAFT_POOL.items()
        ],
        "vitals_allocation_rules": {
            "budget_points": 10,
            "hp_per_point": 10,
            "sta_per_point": 5,
            "mp_psi_per_point": 5,
            "attribute_surge_interval": 4
        }
    }

@router.post("/pathless/level-up")
async def api_pathless_level_up(req: Request):
    """Executes a modular level-up advancement for a Pathless character."""
    try:
        body = await req.json()
    except Exception:
        body = {}
    try:
        from backend import pathless_progression_engine as ppe
    except ImportError:
        import pathless_progression_engine as ppe

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT campaign_id, character_json FROM campaigns ORDER BY updated_at DESC LIMIT 1")
    row = cursor.fetchone()
    if not row:
        conn.close()
        return JSONResponse(status_code=404, content={"status": "error", "message": "No active campaign found"})
    
    camp_id = row["campaign_id"]
    char = json.loads(row["character_json"])
    
    act_id = body.get("active_id", "war_cleaving_guillotine")
    pas_id = body.get("passive_id", "pas_war_juggernaut_plating")
    hp_pts = int(body.get("hp_points", 4))
    sta_pts = int(body.get("sta_points", 3))
    mp_pts = int(body.get("mp_points", 3))
    attr_s = body.get("attr_surge")
    
    try:
        res = ppe.execute_pathless_level_up(
            char, act_id, pas_id, hp_pts, sta_pts, mp_pts, attr_s
        )
        with conn:
            conn.execute("UPDATE campaigns SET character_json = ?, updated_at = ? WHERE campaign_id = ?",
                         (json.dumps(char), time.time(), camp_id))
        conn.close()
        return {"status": "ok", "advancement": res, "character": char}
    except Exception as e:
        conn.close()
        return JSONResponse(status_code=400, content={"status": "error", "message": str(e)})

@router.post("/skills/fuse")
async def api_fuse_skills(req: Request):
    """Executes probabilistic skill fusion with % chance of success/mutation."""
    try:
        body = await req.json()
    except Exception:
        body = {}
    try:
        from backend import pathless_progression_engine as ppe
    except ImportError:
        import pathless_progression_engine as ppe

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT campaign_id, character_json FROM campaigns ORDER BY updated_at DESC LIMIT 1")
    row = cursor.fetchone()
    if not row:
        conn.close()
        return JSONResponse(status_code=404, content={"status": "error", "message": "No active campaign found"})
    
    camp_id = row["campaign_id"]
    char = json.loads(row["character_json"])
    
    sk_a = body.get("skill_a", "")
    sk_b = body.get("skill_b", "")
    f_name = body.get("custom_name")
    karrick = bool(body.get("karrick_override", False))
    
    try:
        res = ppe.execute_skill_fusion(char, sk_a, sk_b, f_name, karrick_override=karrick)
        if res.get("success"):
            with conn:
                conn.execute("UPDATE campaigns SET character_json = ?, updated_at = ? WHERE campaign_id = ?",
                             (json.dumps(char), time.time(), camp_id))
        conn.close()
        return {"status": "ok", "fusion_result": res}
    except Exception as e:
        conn.close()
        return JSONResponse(status_code=400, content={"status": "error", "message": str(e)})

@router.get("/skills/fuse/chance")
def api_fuse_chance(skill_a: str = "", skill_b: str = ""):
    """Calculates the real-time % chance of skill fusion success."""
    try:
        from backend import pathless_progression_engine as ppe
    except ImportError:
        import pathless_progression_engine as ppe

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT character_json FROM campaigns ORDER BY updated_at DESC LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    char = json.loads(row["character_json"]) if row else {}
    chance_data = ppe.calculate_fusion_chance(char, skill_a, skill_b)
    return {"status": "ok", "chance_data": chance_data}

@router.post("/agent-help/chat")
async def rpg_agent_help_chat(req: Request):
    """Interactive Chatbot endpoint for the Agent Help System on the live dashboard."""
    try:
        body = await req.json()
    except Exception:
        body = {}
    user_msg = str(body.get("message", "")).strip()
    history = body.get("history", [])
    if not user_msg:
        return JSONResponse(status_code=400, content={"status": "error", "message": "Message required"})

    system_prompt = (
        "You are the 'Agent Help System', an expert engineering, tactical, and operational AI assistant "
        "running directly on the Antigravity Cloud Webserver (136.87.179.80). "
        "You provide instant, expert guidance on: "
        "1. All 18 ports, pages, and connectors (Action Queue :80, Open WebUI :8030, KoboldCpp :5001, SDXL :5002, "
        "GIS Maps /maps, Bindrune Forge /bindrune, and AnythingLLM /anythingllm). "
        "2. System RPG game mechanics, character sheets, classes, relics (like Gyrus the Ancient), and vocations. "
        "3. Spot L4 GPU Budget circuit breaker policy (4.0h daily limit, 20m idle sleep, Triple-Verification override). "
        "4. The 4-Tier Defensive Counter-Surveillance & OSINT suite (Kismet AirTag sweep, GQRX spectrum analysis, "
        "Frigate NVR vision, and legal SHA-256 evidence vault). "
        "Be direct, precise, articulate, and helpful. Use clean markdown formatting."
    )

    msgs = []
    for h in history[-6:]:
        role = "assistant" if h.get("role") in ("assistant", "agent", "bot") else "user"
        msgs.append({"role": role, "content": h.get("content", "")})
    msgs.append({"role": "user", "content": user_msg})

    try:
        if action_queue.is_spot_gpu_awake():
            reply = action_queue.resolve_with_kobold_gpu(msgs, system_prompt)
            engine = "KOBOLD_L4_GPU"
        else:
            gem_key = action_queue.get_webserver_gemini_key()
            reply = action_queue.resolve_with_webserver_gemini(msgs, system_prompt, gem_key)
            engine = "WEBSERVER_GEMINI_3.8_FLASH"
        return {"status": "ok", "reply": reply, "engine": engine}
    except Exception as e:
        return JSONResponse(status_code=500, content={"status": "error", "message": str(e)})

def start_rpg_action_drainer():
    """Starts a persistent background thread draining the RPG queue."""
    def _worker():
        while True:
            try:
                action_queue.process_action_queue(max_items=2, db_path=DB_PATH)
            except Exception:
                pass
            time.sleep(6)

    t = threading.Thread(target=_worker, daemon=True)
    t.start()
    return t
