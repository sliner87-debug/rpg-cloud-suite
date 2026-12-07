"""
rpg_codex_views.py
=============================================================================
HTML View Renderers for System RPG Codex Endpoints:
- /api/rpg/classes (Master Classes & Progression Table)
- /api/rpg/relics (30 Pre-Collapse Personal Relics + Gyrus the Ancient)
- /api/rpg/past-lives (32 Earth Vocations & 26 Lifestyles)
=============================================================================
"""

import html

COMMON_CSS = """
  :root {
    --bg-primary: #050811;
    --bg-card: #090e1a;
    --bg-card-hover: #0f172a;
    --accent: #38bdf8;
    --accent-glow: rgba(56, 189, 248, 0.25);
    --gold: #f59e0b;
    --gold-glow: rgba(245, 158, 11, 0.2);
    --purple: #a855f7;
    --purple-glow: rgba(168, 85, 247, 0.25);
    --green: #10b981;
    --red: #ef4444;
    --text-primary: #f8fafc;
    --text-muted: #94a3b8;
    --border: #1e293b;
    --border-highlight: #334155;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    background: var(--bg-primary);
    color: var(--text-primary);
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    line-height: 1.5;
    padding-bottom: 60px;
    -webkit-font-smoothing: antialiased;
  }
  .container { max-width: 1000px; margin: 0 auto; padding: 14px; }
  
  /* Top Nav & Header */
  .top-nav {
    display: flex; justify-content: space-between; align-items: center;
    background: #020408; border-bottom: 1px solid var(--border);
    padding: 10px 16px; position: sticky; top: 0; z-index: 100;
  }
  .nav-title { font-size: 0.95rem; font-weight: 800; color: #fff; display: flex; align-items: center; gap: 6px; }
  .nav-links { display: flex; gap: 8px; flex-wrap: wrap; }
  .nav-btn {
    background: #131b2e; border: 1px solid var(--border-highlight); color: var(--accent);
    text-decoration: none; font-size: 0.75rem; padding: 4px 10px; border-radius: 6px; font-weight: 700;
    display: inline-flex; align-items: center; gap: 4px; transition: all 0.2s;
  }
  .nav-btn:hover, .nav-btn:active { background: var(--accent); color: #000; }
  .nav-btn.gold { color: var(--gold); }
  .nav-btn.gold:hover, .nav-btn.gold:active { background: var(--gold); color: #000; }
  .nav-btn.purple { color: #d8b4fe; }
  .nav-btn.purple:hover, .nav-btn.purple:active { background: var(--purple); color: #000; }

  /* Hero Header */
  .hero-banner {
    background: linear-gradient(135deg, #110d24 0%, #0d1527 100%);
    border: 1px solid #2e1065; border-radius: 12px; padding: 18px; margin-bottom: 16px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.5);
  }
  .hero-title { font-size: 1.35rem; font-weight: 900; color: #fff; margin-bottom: 6px; }
  .hero-subtitle { font-size: 0.8rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 10px; }
  .badge-bar { display: flex; gap: 6px; flex-wrap: wrap; }
  .badge {
    background: rgba(255,255,255,0.06); border: 1px solid var(--border-highlight);
    padding: 3px 8px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; text-transform: uppercase;
  }
  .badge.cyan { color: var(--accent); border-color: rgba(56,189,248,0.4); }
  .badge.gold { color: var(--gold); border-color: rgba(245,158,11,0.4); }
  .badge.purple { color: #c084fc; border-color: rgba(168,85,247,0.4); }
  .badge.green { color: var(--green); border-color: rgba(16,185,129,0.4); }

  /* Controls & Search Bar */
  .controls-bar {
    display: flex; gap: 8px; margin-bottom: 16px; flex-wrap: wrap;
  }
  .search-box {
    flex: 1; min-width: 200px; background: #0b1120; border: 1px solid var(--border-highlight);
    border-radius: 8px; color: #fff; padding: 8px 12px; font-size: 0.85rem; outline: none;
  }
  .search-box:focus { border-color: var(--accent); box-shadow: 0 0 10px var(--accent-glow); }
  .filter-chips { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 4px; width: 100%; }
  .chip-btn {
    background: #090e1a; border: 1px solid var(--border); color: var(--text-muted);
    padding: 4px 10px; border-radius: 6px; font-size: 0.72rem; font-weight: 700; cursor: pointer; white-space: nowrap;
  }
  .chip-btn.active, .chip-btn:hover { background: var(--accent); color: #000; border-color: var(--accent); }

  /* Cards & Grids */
  .card {
    background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px;
    padding: 14px; margin-bottom: 14px; transition: border-color 0.2s;
  }
  .card:hover { border-color: var(--border-highlight); }
  .card-header { display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 10px; gap: 8px; }
  .card-title { font-size: 1.05rem; font-weight: 800; color: #fff; }
  .card-sub { font-size: 0.75rem; color: var(--text-muted); margin-top: 2px; }

  /* Stat Pills */
  .stat-grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin-bottom: 10px; }
  .stat-grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px; margin-bottom: 10px; }
  .stat-pill {
    background: rgba(0,0,0,0.3); border: 1px solid var(--border); border-radius: 6px;
    padding: 6px 10px; font-size: 0.75rem;
  }
  .stat-pill span { display: block; font-size: 0.65rem; color: var(--text-muted); font-weight: 700; text-transform: uppercase; }
  .stat-pill strong { font-size: 0.85rem; color: #fff; }

  /* Ability & Detail Boxes */
  .detail-box {
    background: rgba(0,0,0,0.35); border: 1px solid #1e293b; border-radius: 8px;
    padding: 10px; margin: 8px 0; font-size: 0.8rem; line-height: 1.45;
  }
  .detail-box strong { color: var(--accent); }
  .detail-box.passive { border-left: 3px solid var(--gold); }
  .detail-box.active-tech { border-left: 3px solid var(--accent); }
  .detail-box.defense { border-left: 3px solid var(--green); }
  .detail-box.archetype { border-left: 3px solid var(--purple); background: rgba(168,85,247,0.06); }

  /* Tables */
  .table-responsive { width: 100%; overflow-x: auto; margin-bottom: 16px; border-radius: 8px; border: 1px solid var(--border); }
  table { width: 100%; border-collapse: collapse; font-size: 0.78rem; text-align: left; }
  th { background: #0d1527; color: var(--accent); padding: 8px 10px; font-weight: 800; border-bottom: 1px solid var(--border-highlight); white-space: nowrap; }
  td { padding: 8px 10px; border-bottom: 1px solid var(--border); vertical-align: top; }
  tr:nth-child(even) td { background: rgba(255,255,255,0.015); }
  tr:hover td { background: rgba(56,189,248,0.05); }

  /* Gyrus Spotlight Card */
  .gyrus-card {
    background: linear-gradient(135deg, #1c0e3a 0%, #0d1b2a 100%);
    border: 2px solid #a855f7; border-radius: 14px; padding: 18px; margin-bottom: 20px;
    box-shadow: 0 0 25px rgba(168,85,247,0.3); position: relative; overflow: hidden;
  }
  .donor-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 8px; margin-top: 10px; }
  .donor-pill {
    background: rgba(0,0,0,0.4); border: 1px solid rgba(168,85,247,0.3); border-radius: 6px;
    padding: 8px; font-size: 0.75rem; line-height: 1.35;
  }
  .donor-title { font-weight: 800; color: #e9d5ff; margin-bottom: 2px; }
"""

def escape(val) -> str:
    if val is None:
        return ""
    return html.escape(str(val))


def render_classes_html(data: dict) -> str:
    """Renders Master Classes & Level Progression Codex."""
    classes = data.get("classes", {})
    prog_table = data.get("progression_table", [])
    
    # Progression Table Rows
    table_rows = []
    for p in prog_table:
        lvl = p.get("level", 0)
        title = p.get("title", "")
        xp_req = f"{p.get('xp_required', 0):,} XP"
        vitals = f"+{p.get('base_hp_gain', 0)} HP / +{p.get('base_sta_gain', 0)} STA / +{p.get('base_mp_gain', 0)} MP" if p.get('base_hp_gain') else "Baseline Array"
        attrs = f"+{p.get('attr_points', 0)}"
        tokens = f"+{p.get('skill_tokens', 0)}"
        feats = "<ul style='margin-left:14px; margin-top:2px;'>" + "".join([f"<li>{escape(f)}</li>" for f in p.get("milestone_features", [])]) + "</ul>"
        
        table_rows.append(f"""
          <tr>
            <td><strong style="color:var(--gold);">Lvl {lvl}</strong></td>
            <td><strong>{escape(title)}</strong></td>
            <td><code>{xp_req}</code></td>
            <td><span style="color:#38bdf8;">{vitals}</span></td>
            <td><strong style="color:#a855f7;">{attrs}</strong></td>
            <td><strong style="color:var(--green);">{tokens}</strong></td>
            <td>{feats}</td>
          </tr>
        """)
    table_html = "".join(table_rows)

    # Class Cards
    class_cards = []
    for ckey, c in classes.items():
        title = c.get("full_title") or c.get("title") or ckey
        pattrs = ", ".join(c.get("primary_attrs", []))
        role = c.get("thematic_role", "")
        hp_m = f"{c.get('hp_mod', 1.0):.2f}x"
        sta_m = f"{c.get('sta_mod', 1.0):.2f}x"
        mp_m = f"{c.get('mp_mod', 1.0):.2f}x"
        
        pass_title = c.get("passive", "Innate Passive")
        pass_det = c.get("passive_detail", "")
        
        act_key = c.get("active_ability", "")
        act_info = c.get("ability_details", {}).get(act_key, {})
        act_cost = ", ".join([f"{k.upper()}: {v}" for k, v in act_info.get("cost", {}).items()]) if act_info else ""
        act_dmg = act_info.get("damage", "N/A") if act_info else ""
        act_eff = act_info.get("effect", "") if act_info else ""
        
        react_key = c.get("defensive_reaction", "")
        react_info = c.get("ability_details", {}).get(react_key, {})
        react_cost = ", ".join([f"{k.upper()}: {v}" for k, v in react_info.get("cost", {}).items()]) if react_info else ""
        react_eff = react_info.get("effect", "") if react_info else ""

        arch_html = []
        for akey, a in c.get("archetypes", {}).items():
            atitle = a.get("title") or a.get("name") or akey
            adesc = a.get("description", "")
            apass = a.get("passive", "")
            aperk = a.get("perk", "")
            abias = ", ".join([f"+{v} {k}" for k, v in a.get("stat_bias", {}).items()])
            arch_html.append(f"""
              <div class="detail-box archetype">
                <div style="font-weight:800; color:#e9d5ff; font-size:0.85rem;">◈ {escape(atitle)}</div>
                <div style="font-size:0.75rem; color:var(--text-muted); margin-bottom:4px;">{escape(adesc)}</div>
                <div><strong style="color:var(--gold);">Passive:</strong> {escape(apass)}</div>
                <div><strong style="color:#38bdf8;">Unique Perk:</strong> {escape(aperk)}</div>
                <div style="font-size:0.7rem; color:#cbd5e1; margin-top:2px;"><strong>Stat Bias:</strong> <code>{escape(abias)}</code></div>
              </div>
            """)
        arch_block = "".join(arch_html) if arch_html else "<div style='font-style:italic; font-size:0.75rem; color:var(--text-muted);'>Adaptive archetypes synthesized at runtime via Pathless doctrine.</div>"

        class_cards.append(f"""
          <div class="card class-card" data-class="{escape(ckey)}">
            <div class="card-header">
              <div>
                <div class="card-title">⚔️ {escape(title)}</div>
                <div class="card-sub">Primary Attributes: <strong style="color:var(--gold);">{escape(pattrs)}</strong></div>
              </div>
              <span class="badge cyan">{escape(ckey)}</span>
            </div>

            <p style="font-size:0.8rem; color:#cbd5e1; margin-bottom:10px;">{escape(role)}</p>

            <div class="stat-grid-3">
              <div class="stat-pill"><span>HP SCALING</span><strong style="color:#ef4444;">{hp_m}</strong></div>
              <div class="stat-pill"><span>STA SCALING</span><strong style="color:var(--gold);">{sta_m}</strong></div>
              <div class="stat-pill"><span>MP SCALING</span><strong style="color:#38bdf8;">{mp_m}</strong></div>
            </div>

            <div class="detail-box passive">
              <strong>Core Passive // {escape(pass_title)}:</strong>
              <div style="margin-top:2px;">{escape(pass_det)}</div>
            </div>

            <div class="detail-box active-tech">
              <strong>Signature Active // {escape(act_key)}:</strong>
              <div style="font-size:0.72rem; color:var(--text-muted); margin-top:2px;">Cost: <code>{escape(act_cost)}</code> | Dmg: <code>{escape(act_dmg)}</code></div>
              <div style="margin-top:3px;">{escape(act_eff)}</div>
            </div>

            <div class="detail-box defense">
              <strong>Defensive Reaction // {escape(react_key)}:</strong>
              <div style="font-size:0.72rem; color:var(--text-muted); margin-top:2px;">Cost: <code>{escape(react_cost)}</code></div>
              <div style="margin-top:3px;">{escape(react_eff)}</div>
            </div>

            <div style="margin-top:12px;">
              <div style="font-size:0.8rem; font-weight:800; color:#d8b4fe; margin-bottom:6px;">SPECIALIZED ARCHETYPES (LEVEL 3 AWAKENING):</div>
              {arch_block}
            </div>
          </div>
        """)
    classes_html = "".join(class_cards)

    page_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>System RPG // Master Classes & Level Progression</title>
  <style>__COMMON_CSS__</style>
</head>
<body>

  <div class="top-nav">
    <div class="nav-title">⚡ <span>SYSTEM RPG</span> // CLASSES</div>
    <div class="nav-links">
      <a href="/api/rpg/ui" class="nav-btn gold">📱 Tactical Deck</a>
      <a href="/api/rpg/relics" class="nav-btn purple">🔮 Relics</a>
      <a href="/api/rpg/past-lives" class="nav-btn">📜 Past-Lives</a>
      <a href="/api/rpg/gpu/budget" class="nav-btn" style="color:#10b981; border-color:#10b981;">🛡️ GPU Budget</a>
      <a href="/api/rpg/navigator" class="nav-btn" style="color:#38bdf8; border-color:#38bdf8;">🌐 Navigator</a>
      <a href="/api/rpg/classes?format=json" class="nav-btn" target="_blank">Raw JSON</a>
    </div>
  </div>

  <div class="container">
    
    <div class="hero-banner">
      <div class="hero-title">⚔️ MASTER CLASS & LEVEL PROGRESSION CODEX</div>
      <div class="hero-subtitle">
        Authoritative reference catalog for all 9 recognized base classes, 27 specialized archetypes, and the universal Level 0 through Level 10 progression matrix following the Worldwide Detangling Wave.
      </div>
      <div class="badge-bar">
        <span class="badge cyan">CSW-v4.2.0</span>
        <span class="badge gold">9 Base Classes</span>
        <span class="badge purple">27 Archetypes</span>
        <span class="badge green">Levels 0–10 Progression</span>
      </div>
    </div>

    <div class="card">
      <div class="card-header">
        <div>
          <div class="card-title">📈 UNIVERSAL LEVEL PROGRESSION MATRIX (LEVELS 0–10)</div>
          <div class="card-sub">Standardized experience thresholds, vital scaling curves, and milestone breakthrough perks</div>
        </div>
      </div>
      <div class="table-responsive">
        <table>
          <thead>
            <tr>
              <th>Level</th>
              <th>Status / Title</th>
              <th>XP Req</th>
              <th>Vitals Gain</th>
              <th>Attr</th>
              <th>Tokens</th>
              <th>Milestone Breakthroughs</th>
            </tr>
          </thead>
          <tbody>
            __TABLE_HTML__
          </tbody>
        </table>
      </div>
    </div>

    <div style="margin: 20px 0 10px 0;">
      <h2 style="font-size:1.15rem; color:#fff; font-weight:900;">🛡️ 9 CORE BASE CLASSES & 27 ARCHETYPES</h2>
      <div style="font-size:0.75rem; color:var(--text-muted); margin-bottom:10px;">
        Filter by class or search any ability, passive, or weapon synergy below.
      </div>
    </div>

    <div class="controls-bar">
      <input type="text" id="classSearch" class="search-box" placeholder="🔍 Search class, ability, passive, or archetype..." onkeyup="filterClassCards()">
      <div class="filter-chips">
        <button class="chip-btn active" onclick="filterClassChip('ALL', this)">All</button>
        <button class="chip-btn" onclick="filterClassChip('PATHLESS', this)">Pathless</button>
        <button class="chip-btn" onclick="filterClassChip('WARRIOR', this)">Warrior</button>
        <button class="chip-btn" onclick="filterClassChip('MAGE', this)">Mage</button>
        <button class="chip-btn" onclick="filterClassChip('ROGUE', this)">Rogue</button>
        <button class="chip-btn" onclick="filterClassChip('CLERIC', this)">Cleric</button>
        <button class="chip-btn" onclick="filterClassChip('RUNESMITH', this)">Runesmith</button>
        <button class="chip-btn" onclick="filterClassChip('RANGER', this)">Ranger</button>
        <button class="chip-btn" onclick="filterClassChip('PALADIN', this)">Paladin</button>
        <button class="chip-btn" onclick="filterClassChip('PSIONIC', this)">Psionic</button>
      </div>
    </div>

    <div id="classesContainer">
      __CLASSES_HTML__
    </div>

  </div>

  <script>
    var activeFilter = 'ALL';
    function filterClassChip(cls, btn) {
      activeFilter = cls;
      var buttons = document.querySelectorAll('.filter-chips .chip-btn');
      for (var i = 0; i < buttons.length; i++) {
        buttons[i].classList.remove('active');
      }
      btn.classList.add('active');
      filterClassCards();
    }

    function filterClassCards() {
      var q = document.getElementById('classSearch').value.toLowerCase().trim();
      var cards = document.querySelectorAll('.class-card');
      for (var i = 0; i < cards.length; i++) {
        var card = cards[i];
        var cKey = card.getAttribute('data-class');
        var text = card.innerText.toLowerCase();
        var matchesChip = (activeFilter === 'ALL' || cKey === activeFilter);
        var matchesQuery = !q || text.indexOf(q) !== -1;
        if (matchesChip && matchesQuery) {
          card.style.display = 'block';
        } else {
          card.style.display = 'none';
        }
      }
    }
  </script>
</body>
</html>
"""
    return page_template.replace("__COMMON_CSS__", COMMON_CSS).replace("__TABLE_HTML__", table_html).replace("__CLASSES_HTML__", classes_html)


def render_relics_html(data: dict) -> str:
    """Renders Pre-Collapse Personal Relics Catalog (including Gyrus the Ancient)."""
    relics = data.get("pre_collapse_relics", {})
    gyrus = relics.get("elder_brain_jar", {})
    
    other_cards = []
    for rk, r in relics.items():
        if rk == "elder_brain_jar":
            continue
        rname = r.get("name", rk)
        rarity = r.get("rarity", "Uncommon")
        cat = r.get("category", "General Relic")
        desc = r.get("desc", "")
        mech = r.get("mechanics", "")
        dur = f"{r.get('durability', 100)}/{r.get('max_durability', 100)}"
        
        rarity_color = "#38bdf8" if "uncommon" in rarity.lower() else ("#f59e0b" if "rare" in rarity.lower() else "#c084fc")

        other_cards.append(f"""
          <div class="card relic-card" data-rarity="{escape(rarity.lower())}">
            <div class="card-header">
              <div>
                <div class="card-title">🎒 {escape(rname)}</div>
                <div class="card-sub">{escape(cat)} | Durability: <code>{dur}</code></div>
              </div>
              <span class="badge" style="color:{rarity_color}; border-color:{rarity_color};">{escape(rarity)}</span>
            </div>
            <p style="font-size:0.8rem; color:#cbd5e1; margin-bottom:8px; font-style:italic;">{escape(desc)}</p>
            <div class="detail-box active-tech" style="font-size:0.78rem;">
              <strong>System Utility & Mechanics:</strong>
              <div style="margin-top:2px;">{escape(mech)}</div>
            </div>
          </div>
        """)
    other_html = "".join(other_cards)

    page_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>System RPG // Pre-Collapse Personal Relics</title>
  <style>__COMMON_CSS__</style>
</head>
<body>

  <div class="top-nav">
    <div class="nav-title">🔮 <span>SYSTEM RPG</span> // RELICS</div>
    <div class="nav-links">
      <a href="/api/rpg/ui" class="nav-btn gold">📱 Tactical Deck</a>
      <a href="/api/rpg/classes" class="nav-btn cyan">⚔️ Classes</a>
      <a href="/api/rpg/past-lives" class="nav-btn">📜 Past-Lives</a>
      <a href="/api/rpg/gpu/budget" class="nav-btn" style="color:#10b981; border-color:#10b981;">🛡️ GPU Budget</a>
      <a href="/api/rpg/navigator" class="nav-btn" style="color:#38bdf8; border-color:#38bdf8;">🌐 Navigator</a>
      <a href="/api/rpg/relics?format=json" class="nav-btn" target="_blank">Raw JSON</a>
    </div>
  </div>

  <div class="container">
    
    <div class="hero-banner" style="background: linear-gradient(135deg, #2e0854 0%, #0d1527 100%);">
      <div class="hero-title">🔮 PRE-COLLAPSE PERSONAL RELICS CATALOG</div>
      <div class="hero-subtitle">
        Physical, psychological, and anomalous artifacts carried across the dimensional threshold from pre-collapse Earth. Featuring sentimental mortal anchors and the mythic 7-donor surgical patchwork Elder Brain.
      </div>
      <div class="badge-bar">
        <span class="badge purple">30 Canonical Relics</span>
        <span class="badge gold">1 Mythic Sentient Artifact</span>
        <span class="badge cyan">Psychological Anchors</span>
      </div>
    </div>

    <!-- Spotlight: Gyrus the Ancient -->
    <div class="gyrus-card">
      <div class="card-header">
        <div>
          <div class="card-title" style="color:#f3e8ff; font-size:1.25rem;">🧠 MINIATURE ELDER BRAIN PROTOTYPE ("GYRUS THE ANCIENT")</div>
          <div class="card-sub" style="color:#d8b4fe;">Sentient 7-Donor Patchwork Symbiote & System Sage | Durability: 100/100</div>
        </div>
        <span class="badge gold" style="font-size:0.75rem;">MYTHIC / LIVING RELIC</span>
      </div>

      <div style="font-size:0.82rem; color:#e2e8f0; line-height:1.45; margin:10px 0;">
        __GYRUS_DESC__
      </div>

      <div class="detail-box active-tech" style="border-left-color:#a855f7; background:rgba(0,0,0,0.45); margin-bottom:12px;">
        <strong style="color:#d8b4fe;">Core Mechanical Protocols:</strong>
        <div style="margin-top:3px; font-size:0.78rem;">__GYRUS_MECH__</div>
      </div>

      <div style="font-size:0.8rem; font-weight:800; color:#d8b4fe; margin-bottom:6px;">THE SEVEN DONOR PERSONALITIES (BLEED-THROUGH MATRIX):</div>
      <div class="donor-grid">
        <div class="donor-pill">
          <div class="donor-title">1. Ulitharid Frontal Lobe</div>
          <div style="color:var(--text-muted);">Dominant Overmind ego. Arrogant telepathic commentary; calls party "my ambulatory meat-chassis."</div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">2. Mortal Arch-Scholar Crown</div>
          <div style="color:var(--text-muted);">Pedantic Latin corrections and grammar lectures mid-battle. Historical trivia buff.</div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">3. Draconic Emerald-Amber Lobe</div>
          <div style="color:var(--text-muted);">Compulsive hoarding and greed. Retinal pings on hidden gold, gems, and rare alloys.</div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">4. Fiendish Magma-Veined Lobe</div>
          <div style="color:var(--text-muted);">Ruthless legalistic contract loopholes. Exploits Syndicate terms and trade agreements.</div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">5. Myconid Porous Cyan Lobe</div>
          <div style="color:var(--text-muted);">Subterranean fungal radar. Detects underground caverns, aquifers, and spores.</div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">6. Central Amethyst Docent Crystal</div>
          <div style="color:var(--text-muted);">Monotone artificial hazard warnings: <em>"Structural breach imminent in sector four."</em></div>
        </div>
        <div class="donor-pill">
          <div class="donor-title">7. Striated Gold Duelist Cerebellum</div>
          <div style="color:var(--text-muted);">Phantom-limb motor misfires. Randomly demands Banki drop his axe for a rapier parry.</div>
        </div>
      </div>

      <div class="detail-box defense" style="margin-top:12px; border-left-color:var(--gold);">
        <strong style="color:var(--gold);">🎭 The 1-in-10 Round Stage Act:</strong>
        <div style="font-size:0.75rem; color:#cbd5e1; margin-top:2px;">
          Every 10 rounds of combat (or ~20% random tick), Gyrus's motor cortices misfire. He attempts a grandiose physical flourish (drawing an imaginary saber, executing a stage bow, or lunging at an enemy) that splashes nutrient brine inside his brass cylinder while swearing in Qualith with zero displacement.
        </div>
      </div>
    </div>

    <!-- Other Relics Section -->
    <div style="margin: 20px 0 10px 0;">
      <h2 style="font-size:1.15rem; color:#fff; font-weight:900;">🎒 29 PRE-COLLAPSE PERSONAL ARTIFACTS</h2>
      <div style="font-size:0.75rem; color:var(--text-muted); margin-bottom:10px;">
        Search or filter relics carried across from pre-collapse Earth.
      </div>
    </div>

    <div class="controls-bar">
      <input type="text" id="relicSearch" class="search-box" placeholder="🔍 Search relic name, category, or utility..." onkeyup="filterRelics()">
    </div>

    <div id="relicsList">
      __OTHER_HTML__
    </div>

  </div>

  <script>
    function filterRelics() {
      var q = document.getElementById('relicSearch').value.toLowerCase().trim();
      var cards = document.querySelectorAll('.relic-card');
      for (var i = 0; i < cards.length; i++) {
        var text = cards[i].innerText.toLowerCase();
        cards[i].style.display = (!q || text.indexOf(q) !== -1) ? 'block' : 'none';
      }
    }
  </script>
</body>
</html>
"""
    return page_template.replace("__COMMON_CSS__", COMMON_CSS).replace("__GYRUS_DESC__", escape(gyrus.get("desc", ""))).replace("__GYRUS_MECH__", escape(gyrus.get("mechanics", ""))).replace("__OTHER_HTML__", other_html)


def render_past_lives_html(data: dict) -> str:
    """Renders Pre-Collapse Past-Lives Catalog (32 Vocations & 26 Lifestyles)."""
    vocations = data.get("earth_vocations", {})
    lifestyles = data.get("lifestyles", {})
    
    voc_cards = []
    for vk, v in vocations.items():
        vtitle = v.get("title", vk)
        vdesc = v.get("description", "")
        perk = v.get("innate_perk", "")
        stats = ", ".join([f"+{val} {k}" for k, val in v.get("stat_recommendations", {}).items() if val > 0])
        
        skills_html = []
        for sk, s in v.get("skills", {}).items():
            skills_html.append(f"<li><strong>{escape(sk)}</strong> (Mastery {s.get('mastery')}% // {s.get('tier')}): {escape(s.get('description'))}</li>")
        skills_block = "<ul style='margin-left:16px; font-size:0.75rem; color:#cbd5e1; margin-top:4px;'>" + "".join(skills_html) + "</ul>"

        voc_cards.append(f"""
          <div class="card voc-card" data-key="{escape(vk)}">
            <div class="card-header">
              <div>
                <div class="card-title">🛠️ {escape(vtitle)}</div>
                <div class="card-sub">Stat Alignment: <strong style="color:var(--gold);">{escape(stats)}</strong></div>
              </div>
              <span class="badge cyan">Vocation</span>
            </div>
            <p style="font-size:0.8rem; color:#cbd5e1; margin-bottom:8px;">{escape(vdesc)}</p>
            <div class="detail-box passive">
              <strong>Innate Perk:</strong> {escape(perk)}
            </div>
            <div style="font-size:0.75rem; font-weight:700; color:var(--accent); margin-top:8px;">Starting System Skills:</div>
            {skills_block}
          </div>
        """)
    voc_html = "".join(voc_cards)

    life_cards = []
    for lk, l in lifestyles.items():
        ltitle = l.get("title", lk)
        ldesc = l.get("desc", "")
        feat = l.get("starting_feat", "Innate Trait")
        feat_desc = l.get("feat_desc", l.get("innate_ability", "N/A"))
        pts = ", ".join([f"+{v} {k}" for k, v in l.get("points", {}).items() if v > 0])
        skills = ", ".join([f"{k} (+{v}%)" for k, v in l.get("skill_bonuses", {}).items()]) if l.get("skill_bonuses") else "None"

        life_cards.append(f"""
          <div class="card life-card" data-key="{escape(lk)}">
            <div class="card-header">
              <div>
                <div class="card-title">{escape(ltitle)}</div>
                <div class="card-sub">Attribute Bias: <strong style="color:#a855f7;">{escape(pts)}</strong></div>
              </div>
              <span class="badge purple">Lifestyle</span>
            </div>
            <p style="font-size:0.8rem; color:#cbd5e1; margin-bottom:8px;">{escape(ldesc)}</p>
            <div class="detail-box active-tech" style="border-left-color:var(--purple);">
              <strong style="color:#d8b4fe;">Starting Feat // {escape(feat)}:</strong>
              <div style="margin-top:2px;">{escape(feat_desc)}</div>
            </div>
            <div style="font-size:0.72rem; color:var(--text-muted); margin-top:4px;">
              <strong>Skill Bonuses:</strong> <code>{escape(skills)}</code>
            </div>
          </div>
        """)
    life_html = "".join(life_cards)

    page_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
  <title>System RPG // Pre-Collapse Past-Lives</title>
  <style>__COMMON_CSS__</style>
</head>
<body>

  <div class="top-nav">
    <div class="nav-title">📜 <span>SYSTEM RPG</span> // PAST-LIVES</div>
    <div class="nav-links">
      <a href="/api/rpg/ui" class="nav-btn gold">📱 Tactical Deck</a>
      <a href="/api/rpg/classes" class="nav-btn cyan">⚔️ Classes</a>
      <a href="/api/rpg/relics" class="nav-btn purple">🔮 Relics</a>
      <a href="/api/rpg/gpu/budget" class="nav-btn" style="color:#10b981; border-color:#10b981;">🛡️ GPU Budget</a>
      <a href="/api/rpg/navigator" class="nav-btn" style="color:#38bdf8; border-color:#38bdf8;">🌐 Navigator</a>
      <a href="/api/rpg/past-lives?format=json" class="nav-btn" target="_blank">Raw JSON</a>
    </div>
  </div>

  <div class="container">
    
    <div class="hero-banner" style="background: linear-gradient(135deg, #0f2b1d 0%, #0d1527 100%); border-color:#065f46;">
      <div class="hero-title">📜 PRE-COLLAPSE PAST-LIVES CODEX</div>
      <div class="hero-subtitle">
        Somatic memory disciplines carried over from pre-collapse Earth. Covers 32 professional vocations providing starting skills and passives, and 26 physical lifestyle profiles.
      </div>
      <div class="badge-bar">
        <span class="badge green">32 Earth Vocations</span>
        <span class="badge purple">26 Lifestyles</span>
        <span class="badge gold">58 Total Somatic Memory Profiles</span>
      </div>
    </div>

    <div class="controls-bar">
      <input type="text" id="pastSearch" class="search-box" placeholder="🔍 Search vocation, lifestyle, skill, or perk..." onkeyup="filterPastLives()">
      <div class="filter-chips">
        <button class="chip-btn active" id="tabBtnVoc" onclick="switchPastTab('vocations')">🛠️ 32 Earth Vocations</button>
        <button class="chip-btn" id="tabBtnLife" onclick="switchPastTab('lifestyles')">🏃 26 Lifestyles</button>
      </div>
    </div>

    <div id="sectionVocations">
      __VOC_HTML__
    </div>

    <div id="sectionLifestyles" style="display:none;">
      __LIFE_HTML__
    </div>

  </div>

  <script>
    var currentTab = 'vocations';
    function switchPastTab(tab) {
      currentTab = tab;
      if (tab === 'vocations') {
        document.getElementById('sectionVocations').style.display = 'block';
        document.getElementById('sectionLifestyles').style.display = 'none';
        document.getElementById('tabBtnVoc').classList.add('active');
        document.getElementById('tabBtnLife').classList.remove('active');
      } else {
        document.getElementById('sectionVocations').style.display = 'none';
        document.getElementById('sectionLifestyles').style.display = 'block';
        document.getElementById('tabBtnVoc').classList.remove('active');
        document.getElementById('tabBtnLife').classList.add('active');
      }
      filterPastLives();
    }

    function filterPastLives() {
      var q = document.getElementById('pastSearch').value.toLowerCase().trim();
      var activeSection = currentTab === 'vocations' ? document.getElementById('sectionVocations') : document.getElementById('sectionLifestyles');
      var cards = activeSection.querySelectorAll('.card');
      for (var i = 0; i < cards.length; i++) {
        var text = cards[i].innerText.toLowerCase();
        cards[i].style.display = (!q || text.indexOf(q) !== -1) ? 'block' : 'none';
      }
    }
  </script>
</body>
</html>
"""
    return page_template.replace("__COMMON_CSS__", COMMON_CSS).replace("__VOC_HTML__", voc_html).replace("__LIFE_HTML__", life_html)



def render_gpu_budget_html(data: dict) -> str:
    """Renders an interactive Cyber-Occult GPU Circuit Breaker & Budget Dashboard."""
    used_h = data.get("used_hours", 0.0)
    cap_h = data.get("cap_hours", 4.0)
    rem_h = data.get("remaining_hours", 4.0)
    pct = data.get("percent_used", 0.0)
    locked = data.get("is_hard_locked", False)
    state = data.get("last_vm_state", "TERMINATED").upper()
    idle_m = data.get("idle_timeout_minutes", 20)
    today = data.get("date", "")
    ext_cnt = data.get("extensions_count", 0)
    
    # Calculate estimated spend today (~$0.21/hr Spot)
    spend_est = round(used_h * 0.21, 2)
    
    bar_color = "var(--green)"
    if pct >= 75:
        bar_color = "var(--gold)"
    if pct >= 95 or locked:
        bar_color = "var(--red)"
        
    state_badge = '<span class="badge" style="background:#1e293b; color:#94a3b8; border:1px solid #334155;">⚪ ASLEEP ($0.00/hr)</span>'
    if state == "RUNNING":
        state_badge = '<span class="badge" style="background:rgba(16,185,129,0.2); color:#10b981; border:1px solid #10b981;">🟢 RUNNING (Spot ~$0.21/hr)</span>'
    elif "STOPPING" in state:
        state_badge = '<span class="badge" style="background:rgba(245,158,11,0.2); color:#f59e0b; border:1px solid #f59e0b;">🟡 SHUTTING DOWN...</span>'

    lock_badge = '<span class="badge" style="background:rgba(16,185,129,0.2); color:#10b981; border:1px solid #10b981;">🛡️ UNLOCKED (Armed)</span>'
    if locked:
        lock_badge = '<span class="badge" style="background:rgba(239,68,68,0.2); color:#ef4444; border:1px solid #ef4444; animation: pulse 1.5s infinite;">🚨 CIRCUIT BREAKER LOCKED</span>'

    page_template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
  <title>System RPG // GPU Budget & Hard-Cap Circuit Breaker</title>
  <style>
__COMMON_CSS__
    .stat-dial-box {
      background: #090e1a; border: 1px solid var(--border); border-radius: 12px;
      padding: 20px; text-align: center; margin-bottom: 20px; position: relative; overflow: hidden;
    }
    .dial-title { font-size: 0.85rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase; letter-spacing: 1px; }
    .dial-number { font-size: 2.8rem; font-weight: 900; color: #fff; margin: 8px 0; font-family: monospace; }
    .dial-number span { font-size: 1.4rem; color: var(--accent); }
    .progress-track {
      background: #1e293b; height: 16px; border-radius: 8px; overflow: hidden; margin: 12px 0 8px 0; position: relative;
    }
    .progress-fill {
      height: 100%; border-radius: 8px; transition: width 0.5s ease;
    }
    .progress-labels { display: flex; justify-content: space-between; font-size: 0.75rem; color: var(--text-muted); font-weight: 700; }

    .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 20px; }
    @media(max-width: 650px) { .grid-2 { grid-template-columns: 1fr; } }

    .telemetry-card {
      background: #090e1a; border: 1px solid var(--border); border-radius: 10px; padding: 16px;
    }
    .telemetry-row { display: flex; justify-content: space-between; align-items: center; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); font-size: 0.85rem; }
    .telemetry-row:last-child { border-bottom: none; }
    .telemetry-label { color: var(--text-muted); font-weight: 600; }
    .telemetry-val { color: #fff; font-weight: 700; font-family: monospace; }

    .verify-box {
      background: linear-gradient(135deg, #171026 0%, #0d1527 100%);
      border: 1px solid #7c3aed; border-radius: 12px; padding: 20px; margin-bottom: 20px;
    }
    .verify-title { font-size: 1.15rem; font-weight: 800; color: #c084fc; display: flex; align-items: center; gap: 8px; margin-bottom: 12px; }
    .verify-step { background: rgba(0,0,0,0.3); border: 1px solid rgba(124, 58, 237, 0.3); border-radius: 8px; padding: 12px; margin-bottom: 12px; }
    .verify-step-label { font-size: 0.75rem; font-weight: 800; color: var(--gold); text-transform: uppercase; margin-bottom: 6px; }
    .checkbox-label { display: flex; align-items: flex-start; gap: 8px; font-size: 0.82rem; color: #f8fafc; cursor: pointer; }
    .checkbox-label input { margin-top: 3px; transform: scale(1.2); }
    .form-control {
      width: 100%; background: #050811; border: 1px solid #334155; border-radius: 6px; color: #fff;
      padding: 10px; font-size: 0.9rem; font-family: monospace;
    }
    .btn-action {
      background: #7c3aed; color: #fff; border: none; border-radius: 6px; padding: 12px 18px;
      font-weight: 800; font-size: 0.9rem; cursor: pointer; transition: all 0.2s; display: inline-flex;
      align-items: center; justify-content: center; gap: 6px; width: 100%;
    }
    .btn-action:hover { background: #9333ea; }
    .btn-sleep {
      background: #334155; color: #cbd5e1; border: none; border-radius: 6px; padding: 10px 16px;
      font-weight: 700; font-size: 0.85rem; cursor: pointer; width: 100%; margin-top: 8px;
    }
    .btn-sleep:hover { background: #475569; color: #fff; }
    #actionStatusMsg {
      display: none; padding: 12px; border-radius: 8px; margin-top: 12px; font-size: 0.85rem; font-weight: 600;
    }
  </style>
</head>
<body>
  <div class="top-nav">
    <div class="nav-title">🛡️ GPU Budget & Circuit Breaker</div>
    <div class="nav-links">
      <a href="/api/rpg/ui" class="nav-btn gold">📱 Tactical Deck</a>
      <a href="/api/rpg/classes" class="nav-btn">⚔️ Classes</a>
      <a href="/api/rpg/relics" class="nav-btn purple">🔮 Relics</a>
      <a href="/api/rpg/past-lives" class="nav-btn">📜 Past-Lives</a>
      <a href="/api/rpg/navigator" class="nav-btn" style="color:#38bdf8; border-color:#38bdf8;">🌐 Navigator</a>
      <a href="/api/rpg/gpu/budget?format=json" class="nav-btn" target="_blank">Raw JSON</a>
    </div>
  </div>

  <div class="container">
    <div class="hero-banner">
      <div class="hero-title">⚡ Spot GPU Runtime Interlock & Budget Monitor</div>
      <div class="hero-subtitle">
        Real-time quota tracking for <strong>NVIDIA L4 GPU (24GB VRAM)</strong> on Google Cloud Spot Tier. Automatically limits daily spend to <strong>__CAP_H__ Hours/day</strong> with a 20-minute idle auto-shutdown.
      </div>
      <div class="badge-bar">
        __STATE_BADGE__
        __LOCK_BADGE__
        <span class="badge" style="background:#1e293b; color:#38bdf8; border:1px solid #38bdf8;">Rate: ~$0.21 / hr (Spot 70% Off)</span>
        <span class="badge" style="background:#1e293b; color:#cbd5e1; border:1px solid #334155;">Idle Sleep: __IDLE_M__ mins</span>
      </div>
    </div>

    <!-- Main Dial / Progress Card -->
    <div class="stat-dial-box">
      <div class="dial-title">Daily Active Runtime Ledger (__TODAY__)</div>
      <div class="dial-number" id="dialDisplay">__USED_H__ <span>/ __CAP_H__ hrs</span></div>
      <div class="progress-track">
        <div class="progress-fill" id="progressBar" style="width: __PCT__%; background: __BAR_COLOR__;"></div>
      </div>
      <div class="progress-labels">
        <span>0.0 hrs</span>
        <span id="remainingLabel" style="color:var(--accent);">__REM_H__ hrs remaining today</span>
        <span>__CAP_H__ hrs Max</span>
      </div>
    </div>

    <!-- Telemetry & Policy Cards -->
    <div class="grid-2">
      <div class="telemetry-card">
        <h4 style="color:#fff; font-size:0.95rem; margin-bottom:12px; display:flex; align-items:center; gap:6px;">
          📊 Cloud Compute Telemetry
        </h4>
        <div class="telemetry-row">
          <span class="telemetry-label">GCP Target Instance</span>
          <span class="telemetry-val">fractured-reality-host</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Datacenter Zone</span>
          <span class="telemetry-val">us-west1-a (Oregon)</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Accelerator Hardware</span>
          <span class="telemetry-val">1x NVIDIA L4 (24GB VRAM)</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Provisioning Model</span>
          <span class="telemetry-val" style="color:#38bdf8;">SPOT / PREEMPTIBLE</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Current Status</span>
          <span class="telemetry-val" id="vmStateVal">__STATE__</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Estimated Spend Today</span>
          <span class="telemetry-val" style="color:var(--green);">$__SPEND_EST__ USD</span>
        </div>
      </div>

      <div class="telemetry-card">
        <h4 style="color:#fff; font-size:0.95rem; margin-bottom:12px; display:flex; align-items:center; gap:6px;">
          🔒 Budget Circuit Breaker Policy
        </h4>
        <div class="telemetry-row">
          <span class="telemetry-label">Daily Hard Cap</span>
          <span class="telemetry-val">__CAP_H__ Hours (14,400s)</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Inactivity Auto-Sleep</span>
          <span class="telemetry-val">__IDLE_M__ Minutes</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Hard Lockout Trigger</span>
          <span class="telemetry-val" style="color:var(--red);">Immediate Auto-Shutdown</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Daily Reset Time</span>
          <span class="telemetry-val">00:00:00 UTC (Nightly)</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Extensions Granted</span>
          <span class="telemetry-val" id="extCountVal">__EXT_CNT__</span>
        </div>
        <div class="telemetry-row">
          <span class="telemetry-label">Fallback AI Engine</span>
          <span class="telemetry-val" style="color:#34d399;">Webserver Gemini 3.8 Flash</span>
        </div>
      </div>
    </div>

    <!-- Triple-Verification Protocol Card -->
    <div class="verify-box">
      <div class="verify-title">
        🔑 Triple-Verification Protocol & Spot GPU Controller
      </div>
      <p style="font-size:0.8rem; color:var(--text-muted); margin-bottom:16px;">
        When the 4-hour daily budget cap is reached or if you need to pre-authorize additional computing time, complete the 3 steps below to unlock and spin up the L4 GPU worker.
      </p>

      <form id="tripleVerifyForm" onsubmit="submitTripleVerify(event)">
        <!-- Step 1 -->
        <div class="verify-step">
          <div class="verify-step-label">Step 1: Cost & Overage Acknowledgment</div>
          <label class="checkbox-label">
            <input type="checkbox" id="checkAck" required>
            <span>I explicitly acknowledge that this action authorizes active Google Cloud Spot GPU billing (~$0.21/hour) beyond the daily 4.0-hour baseline cap.</span>
          </label>
        </div>

        <!-- Step 2 -->
        <div class="verify-step">
          <div class="verify-step-label">Step 2: Bounded Extension Duration</div>
          <select class="form-control" id="selectExtension">
            <option value="1.0">+1.0 Hour (+$0.21 est. spend)</option>
            <option value="2.0">+2.0 Hours (+$0.42 est. spend)</option>
            <option value="3.0">+3.0 Hours (+$0.63 est. spend)</option>
            <option value="4.0">+4.0 Hours (+$0.84 est. spend)</option>
          </select>
        </div>

        <!-- Step 3 -->
        <div class="verify-step">
          <div class="verify-step-label">Step 3: Master Admin Password</div>
          <input type="password" class="form-control" id="inputPassword" placeholder="Enter Admin Verification Password..." required>
        </div>

        <button type="submit" class="btn-action" id="btnSubmitVerify">
          🔓 Authorize Triple-Verification & Wake Spot GPU
        </button>
      </form>

      <button type="button" class="btn-sleep" onclick="putGpuToSleep()">
        💤 Put GPU Worker to Sleep Now ($0.00/hr)
      </button>

      <div id="actionStatusMsg"></div>
    </div>
  </div>

  <script>
    async function submitTripleVerify(e) {
      e.preventDefault();
      const btn = document.getElementById('btnSubmitVerify');
      const msgBox = document.getElementById('actionStatusMsg');
      const ack = document.getElementById('checkAck').checked;
      const ext = parseFloat(document.getElementById('selectExtension').value);
      const pwd = document.getElementById('inputPassword').value;

      btn.disabled = true;
      btn.innerText = '⏳ Verifying & Launching...';
      msgBox.style.display = 'block';
      msgBox.style.background = '#1e293b';
      msgBox.style.color = '#38bdf8';
      msgBox.innerText = 'Submitting Triple-Verification Protocol to Gatekeeper...';

      try {
        const res = await fetch('/api/rpg/gpu/triple-verify', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({
            acknowledge_cost: ack,
            extension_hours: ext,
            password: pwd,
            wake_now: true
          })
        });
        const data = await res.json();
        if (res.ok && data.status === 'ok') {
          msgBox.style.background = 'rgba(16,185,129,0.2)';
          msgBox.style.color = '#10b981';
          msgBox.style.border = '1px solid #10b981';
          msgBox.innerText = '✅ ' + data.message;
          document.getElementById('inputPassword').value = '';
          setTimeout(pollBudget, 1500);
        } else {
          msgBox.style.background = 'rgba(239,68,68,0.2)';
          msgBox.style.color = '#ef4444';
          msgBox.style.border = '1px solid #ef4444';
          msgBox.innerText = '❌ Verification Failed: ' + (data.message || 'Unauthorized');
        }
      } catch(err) {
        msgBox.style.background = 'rgba(239,68,68,0.2)';
        msgBox.style.color = '#ef4444';
        msgBox.innerText = '❌ Network error: ' + err.message;
      } finally {
        btn.disabled = false;
        btn.innerText = '🔓 Authorize Triple-Verification & Wake Spot GPU';
      }
    }

    async function putGpuToSleep() {
      const ok = confirm("Put the Spot GPU Worker to sleep now?\\n\\nStops hourly compute billing immediately ($0.00/hr).");
      if (!ok) return;
      const msgBox = document.getElementById('actionStatusMsg');
      msgBox.style.display = 'block';
      msgBox.style.background = '#1e293b';
      msgBox.style.color = '#cbd5e1';
      msgBox.innerText = 'Issuing instance stop to fractured-reality-host...';
      try {
        const res = await fetch('/api/gpu-worker/power', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({action: 'sleep'})
        });
        const d = await res.json();
        msgBox.innerText = '⏸️ ' + (d.message || 'GPU powered down.');
        setTimeout(pollBudget, 2000);
      } catch(e) {
        msgBox.innerText = 'Error putting GPU to sleep: ' + e.message;
      }
    }

    async function pollBudget() {
      try {
        const r = await fetch('/api/rpg/gpu/budget?format=json');
        if (!r.ok) return;
        const d = await r.json();
        document.getElementById('dialDisplay').innerHTML = d.used_hours + ' <span>/ ' + d.cap_hours + ' hrs</span>';
        document.getElementById('remainingLabel').innerText = d.remaining_hours + ' hrs remaining today';
        const bar = document.getElementById('progressBar');
        bar.style.width = Math.min(100, d.percent_used) + '%';
        if (d.percent_used >= 75) bar.style.background = 'var(--gold)';
        if (d.percent_used >= 95 || d.is_hard_locked) bar.style.background = 'var(--red)';
        if (d.last_vm_state) document.getElementById('vmStateVal').innerText = d.last_vm_state;
        if (d.extensions_count !== undefined) document.getElementById('extCountVal').innerText = d.extensions_count;
      } catch(e) {}
    }

    setInterval(pollBudget, 5000);
  </script>
</body>
</html>
"""
    return (page_template
        .replace("__COMMON_CSS__", COMMON_CSS)
        .replace("__USED_H__", f"{used_h:.1f}")
        .replace("__CAP_H__", f"{cap_h:.1f}")
        .replace("__REM_H__", f"{rem_h:.1f}")
        .replace("__PCT__", f"{min(100.0, pct):.1f}")
        .replace("__BAR_COLOR__", bar_color)
        .replace("__STATE_BADGE__", state_badge)
        .replace("__LOCK_BADGE__", lock_badge)
        .replace("__STATE__", state)
        .replace("__IDLE_M__", str(idle_m))
        .replace("__TODAY__", today)
        .replace("__EXT_CNT__", str(ext_cnt))
        .replace("__SPEND_EST__", f"{spend_est:.2f}")
    )
