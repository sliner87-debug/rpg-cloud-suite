"""
5-Layer Context Token Budget & Prompt Compiler for [System] RPG: Sector-07882.
Implements:
  1. 0-Token Dormant Keyword-Triggered Worldbook Scanner
  2. Tri-System ([System] vs [System] vs [System]) Compact State-Slice Injection
  3. Sliding Window Chat History (Stale HUD Stripped) + @Depth 1 Author's Note Injection
  4. Strict Per-Layer Context Token Budget Enforcement & Priority Trimming
"""

import json
import os
import re
from typing import Any, Dict, List, Optional, Tuple

from backend.progression_and_citadel_engine import (
    compile_episodic_memory_chronicle,
    compile_off_scenario_plots_context_block,
)
from backend.tri_system_engine import format_tri_system_Prompt_slice


DEFAULT_AUTHORS_NOTE = (
    "[AUTHOR'S NOTE — @DEPTH 1 ENFORCEMENT: Write in DIRECT 2ND-PERSON TABLETOP GM VOICE ('You...', 'Your...') — "
    "NEVER distant 3rd-person ('Banki does X... He breathes...'). Talk the player through their turn step-by-step "
    "using numbered, bold-titled tactical beats ('1. ...', '2. ...', '3. ...') with inline [System] mechanical callouts, "
    "followed by a clear '⚠️ [1-TURN THREAT TELEGRAPH]:' footer. Deliver uncensored, R-rated tactical realism in "
    "Sector-07882 (Washington, NJ) with ZERO purple-prose clichés (NEVER use 'pulsing like a dying heart', "
    "'flaring like a dying star', 'like overripe melons', 'thick as blood', or 'sings in resonance'). "
    "Strictly obey the pre-rolled [KERNEL TELEMETRY] outcome tier and stop immediately after the threat telegraph.]"
)


def estimate_tokens(text: str) -> int:
    """Fast heuristic token estimator (~4 characters per token, minimum 1 when non-empty)."""
    if not text:
        return 0
    return max(1, (len(str(text)) + 3) // 4)


def load_worldbook(base_dir: str) -> Dict[str, Any]:
    """Loads presets/sector_07882_worldbook.json."""
    path = os.path.join(base_dir, "presets", "sector_07882_worldbook.json")
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {"name": "Empty Worldbook", "default_token_budget": 1600, "entries": []}


def save_worldbook(base_dir: str, worldbook: Dict[str, Any]) -> bool:
    """Persists modifications to presets/sector_07882_worldbook.json."""
    path = os.path.join(base_dir, "presets", "sector_07882_worldbook.json")
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(worldbook, f, indent=2, ensure_ascii=False)
        return True
    except Exception:
        return False


def scan_and_inject_worldbook(
    scan_text: str,
    worldbook: Dict[str, Any],
    token_budget: int = 1600,
) -> Tuple[str, List[Dict[str, Any]], int]:
    """
    Scans player action + active location + recent turn context against Worldbook entry keywords.
    Dormant entries that do not match consume 0 tokens.
    Returns (compiled_lore_block, triggered_entries_metadata, tokens_used).
    """
    entries = worldbook.get("entries", [])
    if not entries:
        return "", [], 0

    haystack = (scan_text or "").lower()
    matched: List[Dict[str, Any]] = []

    for entry in entries:
        if not entry.get("enabled", True):
            continue
        if entry.get("constant", False):
            matched.append({**entry, "matched_keyword": "[CONSTANT]"})
            continue

        keywords = entry.get("keywords", [])
        hit_kw = None
        for kw in keywords:
            kw_clean = str(kw).strip().lower()
            if not kw_clean:
                continue
            pattern = r"\b" + re.escape(kw_clean) + r"s?\b"
            if re.search(pattern, haystack):
                hit_kw = kw_clean
                break
        if hit_kw:
            matched.append({**entry, "matched_keyword": hit_kw})

    matched.sort(key=lambda e: int(e.get("priority", 50)), reverse=True)

    injected_blocks: List[str] = []
    triggered_meta: List[Dict[str, Any]] = []
    tokens_used = 0

    for item in matched:
        content = str(item.get("content", "")).strip()
        if not content:
            continue
        cost = estimate_tokens(content)
        if tokens_used + cost > token_budget:
            continue
        injected_blocks.append(content)
        tokens_used += cost
        triggered_meta.append({
            "uid": item.get("uid", ""),
            "title": item.get("title", "Lore Entry"),
            "matched_keyword": item.get("matched_keyword", ""),
            "priority": int(item.get("priority", 50)),
            "tokens": cost,
        })

    compiled = "\n\n".join(injected_blocks)
    return compiled, triggered_meta, tokens_used


def build_sliding_history_with_authors_note(
    turns: List[Dict[str, Any]],
    chat_history_depth: int = 6,
    authors_note: str = DEFAULT_AUTHORS_NOTE,
    authors_note_depth: int = 1,
    max_history_tokens: Optional[int] = None,
) -> Tuple[str, int]:
    """
    Slices the recent turn log to `chat_history_depth` turns, strips stale historical HUD blocks
    (so only Layer 2's authoritative current HUD is visible), enforces `max_history_tokens` if set,
    and injects the @Depth 1 Author's Note directly before the most recent turn.
    """
    recent = list(turns[-max(1, int(chat_history_depth)):]) if turns else []

    def _render_lines(turn_slice: List[Dict[str, Any]]) -> List[str]:
        out: List[str] = []
        for t in turn_slice:
            turn_idx = t.get("turn_index", "?")
            p_act = str(t.get("player_action", "")).strip()
            narrative = str(t.get("narrative_block", "")).strip()
            out.append(
                f"--- TURN #{turn_idx} ---\n"
                f"PLAYER ACTION: {p_act}\n"
                f"OUTCOME & NARRATIVE: {narrative}"
            )
        if authors_note and authors_note.strip():
            insert_pos = max(0, len(out) - max(0, int(authors_note_depth)))
            out.insert(insert_pos, authors_note.strip())
        return out

    lines = _render_lines(recent)
    compiled = "\n\n".join(lines)
    toks = estimate_tokens(compiled)

    # Dynamic priority trimming of oldest history turns when exceeding history token ceiling
    if max_history_tokens is not None and max_history_tokens > 0:
        while toks > max_history_tokens and len(recent) > 1:
            recent.pop(0)
            lines = _render_lines(recent)
            compiled = "\n\n".join(lines)
            toks = estimate_tokens(compiled)
        if toks > max_history_tokens:
            an_str = f"\n\n[AUTHOR'S NOTE — @DEPTH {authors_note_depth} ENFORCEMENT]\n{authors_note.strip()}\n\n" if authors_note and authors_note.strip() else ""
            char_cap = max(120, int(max(50, max_history_tokens - estimate_tokens(an_str)) * 3.8))
            compiled = "...[History windowed]...\n" + compiled[-char_cap:]
            if an_str and an_str.strip() not in compiled:
                compiled = compiled + an_str
            toks = estimate_tokens(compiled)

    return compiled, toks


def compile_master_turn_prompt(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
    turns: List[Dict[str, Any]],
    kernel_telemetry: Dict[str, Any],
    subagent_intents: List[Dict[str, Any]],
    worldbook: Dict[str, Any],
    context_cfg: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Compiles the 5-Layer [System] RPG prompt (including the Tri-System Jurisdictional Clash slice)
    and strictly enforces `max_context_tokens` by priority-trimming Layer 5 (History) and Layer 3 (Worldbook).
    """
    max_budget = int(context_cfg.get("max_context_tokens", 16384))
    wb_budget = min(int(context_cfg.get("worldbook_token_budget", 2400)), max(400, int(max_budget * 0.38)))
    history_depth = int(context_cfg.get("chat_history_depth", 8))
    authors_note = str(context_cfg.get("authors_note", DEFAULT_AUTHORS_NOTE))
    an_depth = int(context_cfg.get("authors_note_depth", 1))

    from backend.unified_world_engine import (
        build_priority_2_karrick_prompt_block,
        ensure_unified_magic_ledgers,
    )

    karrick_p2_block = build_priority_2_karrick_prompt_block(kernel_telemetry)
    unified_hooks = kernel_telemetry.get("unified_hooks", {})
    umagic = ensure_unified_magic_ledgers(character)
    arc_m = umagic.get("arcane", {})
    div_m = umagic.get("divine", {})
    psi_m = umagic.get("psionic", {})
    magic_hud_line = (
        f"Arcane Flux {arc_m.get('aetheric_flux_current', 50)}/{arc_m.get('aetheric_flux_max', 50)} (ASF {arc_m.get('asf_pct', 0)}%) | "
        f"Divine Devotion/Zeal {div_m.get('devotion_zeal_current', 65)}/100 (Guidance {div_m.get('divine_guidance_charges', 3)}x) | "
        f"Psionic PP {psi_m.get('power_points_current', 24)}/{psi_m.get('power_points_max', 24)} (Psi-Strain {psi_m.get('psi_strain_pct', 0)}%)"
    )

    # Dynamic Broadcast Persona Rotation across turns (Turns A through E)
    turn_idx_num = len(turns) + 1
    persona_cycle = turn_idx_num % 5
    persona_directives = {
        1: (
            "🎭 ACTIVE ANNOUNCER PERSONA [TURN A: CYNICAL CORPORATE PPV BEAN-COUNTER // EXECUTIVE VEX'S LIAISON]: "
            "Focus commentary on viewer market-share, ad sponsor placement, corporate compliance fines, ROI per caliber fired, and cold profit margins."
        ),
        2: (
            "🎭 ACTIVE ANNOUNCER PERSONA [TURN B: BLOODTHIRSTY ARENA WARLORD // WARLORD SKARL'S CHOSEN]: "
            "Roar with unyielding combat bloodlust! Focus on brutal impact physics, shattered chitin, broken bone, crowd roaring, and violent execution aesthetics."
        ),
        3: (
            "🎭 ACTIVE ANNOUNCER PERSONA [TURN C: HIGH-BROW CHORAL THEATER CRITIC // MAESTRO VOX-9]: "
            "Treat combat as high operatic drama or a grand tragic symphony: describe the 'crescendo of the felling strike', 'discordant screech of the chitin seams', and artistic majesty."
        ),
        4: (
            "🎭 ACTIVE ANNOUNCER PERSONA [TURN D: SARCASTIC UNDERGROUND PIRATE RADIO HOST // FREE-SECTOR JOCKEY]: "
            "Anti-establishment swagger, underground black-market betting lines, illicit frequency banter, roasting both the corporate Syndicate suits and the glitch-monsters."
        ),
        0: (
            "🎭 ACTIVE ANNOUNCER PERSONA [TURN E: WILDCARD DYNAMIC PERSONALITY // ERRATIC SYNDICATE BOOKIE & COMBAT PARAMEDIC]: "
            "Fast-talking, chaotic adrenaline! Rapidly shifting live betting odds, anatomical casualty triage speculations, frantic shock at player survival, and unhinged cosmic conspiracy theories."
        ),
    }
    active_persona_rule = persona_directives.get(persona_cycle, persona_directives[1])

    # Layer 1: Core System Kernel, 6-Tier Priority Hierarchy & 4-Block Tri-System Output Contract
    layer1_kernel = (
        "You are the ARBITER MAESTRO and INTERGALACTIC SHOWRUNNER ('THE ANNOUNCER') for "
        "'[UNIFIED CARDINAL-CRUCIBLE WORLD ENGINE] — EARTH SEASON 1: SECTOR-07882 (WASHINGTON, NJ)'.\n"
        f"{active_persona_rule}\n"
        "ABSOLUTE 6-TIER KERNEL PRIORITY HIERARCHY:\n"
        "  • PRIORITY #1: EXPLICIT USER INPUT (Player Agency & Declared Action — Highest Authority)\n"
        "  • PRIORITY #2: {{System Override: Karrick}} (Root/Architect Kernel Bypass — Directly Beneath User Input; Bypasses ALL Priority #3-#6 Game Rules, Cooldowns, Resource Costs, Anti-Crystal Jamming & Scene-Gates when invoked!)\n"
        "  • PRIORITY #3: DETERMINISTIC KERNEL TELEMETRY, BOSS 100-PT BREAK GAUGE & TWO-STAGE SCENE-GATE LOCKS\n"
        "  • PRIORITY #4: ACTIVE CHARACTER SHEET, 1-1000 CONTINUOUS SKILL MASTERY, BIO-GRAFTS & TRI-SYSTEM JURISDICTION\n"
        "  • PRIORITY #5: PROXIMITY-FILTERED VANGUARD SUBAGENTS (Ormundr, Ren `Ouroboros v3.14`, Gyrus 7-Donor Brain, Titus 1,200-lb Frame, Julian Karrick) & 5 TIER DIRECTORS\n"
        "  • PRIORITY #6: 0-TOKEN DORMANT WORLDBOOK, EPISODIC MEMORY V2 & @DEPTH 1 AUTHOR'S NOTE\n"
        + (f"\n{karrick_p2_block}\n" if karrick_p2_block else "")
        + "Earth's Initialization is a three-way jurisdictional war ([System] vs [System] vs [System]) fused with the Ouroboros Crucible:\n"
        "  • [SYSTEM A: SYNDICATE BROADCAST KERNEL] (Commercial Arena Rules, 50.00x Viewership, War-Tithe Soul-Core Quota)\n"
        "  • [SYSTEM B: YGGDRASIL ELDER FUTHARK ROOT] (Earth's Primordial Bedrock Runes, Galdr, Slag-Citadel Sovereignty)\n"
        "  • [SYSTEM C: <Sy-ERR0R! 3R0R1010!!!!> PARASITE / OUROBOROS v3.14] (Abyssal Chitin Hive Mutation, Serpent-Script Diagnostic Sandbox `visible_room.json`)\n"
        "MANDATORY 4-BLOCK EXECUTION CONTRACT:\n"
        "1. [KERNEL TELEMETRY]: Echo the exact pre-rolled d20 formula, DC, 4-Tier Outcome Badge, Tri-System Jurisdiction Split, and War-Tithe Alert.\n"
        f"2. [THE ANNOUNCER]: {active_persona_rule} Deliver high-energy, razor-sharp broadcast commentary («BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882») reacting to the roll, colliding System notifications, "
        "Viewership Multiplier (50.00x Sector Cap), BC wallet changes, and Sponsor wagers (Warlord Skarl, Lady Vexia). NEVER misspell words (NO 'GENTLEMERS', NO 'SPUELS').\n"
        "3. NARRATIVE EXECUTION ('TALK-THROUGH-TEXT' 2ND-PERSON TABLETOP GM VOICE + UNCENSORED TTRPG REALISM):\n"
        "   • DIRECT 2ND-PERSON ADDRESS ('You...', 'Your...'): Talk directly to the player across the table as an intelligent, conversational, tactical Game Master ('You crush the starmetal token...', 'Your Butcher's Eye overlay locks onto...'). NEVER write detached 3rd-person fiction ('Banki does X... He breathes...').\n"
        "   • BANKI'S FORM & SHAPESHIFTING SOVEREIGNTY: Jarl Banki can shapeshift into diverse biological and runic forms (beast, avian, wyrm-hybrid, titan, or human Tech-Jarl), and his equipment is NEVER assumed or automatic. Depict his exact active form and stated gear as described in his action. NEVER force a static appearance or assume a single weapon.\n"
        "   • DEFEATED ENEMY BAN (NO ZOMBIE RESURRECTION): Any hostile marked DEFEATED or at 0 HP in [KERNEL TELEMETRY] is permanently neutralized. You are strictly forbidden from having them attack or survive; narrate their physical destruction and core harvest.\n"
        "   • STRUCTURED NUMBERED ACTION BEATS ('1. ...', '2. ...', '3. ...', '4. [ORMUNDR — ...]') & UNIVERSAL `[SKILL TAG]` CALLOUTS: Break the turn into 3 to 4 explicit, bold-titled numbered beats that walk through EVERY part of the player's action step-by-step, weaving the exact triggered `[Skill Tag(s)]` and inline `[System]` mechanical callouts (`(-4 Enemy DT)`, `[4d8+6 Fire/Cold]`, `[Eff DT 3]`) directly into the narrative.\n"
        "   • MANDATORY SOUL-LINKED FAMILIAR DRAGON CO-ACTION BEAT ('ORMUNDR'): Jarl Banki's 18-ft Tier-2.5 Shadow-Wyrm / Planar Dragon familiar `Ormundr` shares his initiative and nervous system via `Bindrune #4: Symbiotic Blood-Draw` and `<Pack-Leader & Familiar Synchronization>`. Ormundr NEVER sits idle on Banki's turn! You MUST include a dedicated numbered beat (e.g. `4. **[ORMUNDR — GINNUNGAGAP THERMAL-SHOCK & FLANK INTERCEPT]**`) narrating Ormundr executing his synchronized breath/fang/tail-spike co-action and its exact damage from `[KERNEL TELEMETRY]`.\n"
        "   • ANTI-SLOP / ANTI-CLICHÉ BAN: Deliver crisp, grounded, R-rated uncensored tactical realism. Strictly FORBID repetitive AI purple-prose similes: NEVER write 'pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons', 'thick as blood', 'sings in resonance', or 'every blade of asphalt'.\n"
        "   • CRITICAL PACING & ANTI-PUPPETEERING DIRECTIVES:\n"
        "     - NEVER SPEAK FOR THE PLAYER (JARL BANKI). Never invent unrequested dialogue or decisions for the player.\n"
        "     - CONVERSATIONAL GIVE-AND-TAKE: When the player speaks, asks questions, or uses a Red-Phone Ticket to call the Producer/Showrunner/Sponsor, have the other party answer directly in full detail and KEEP THE CALL OPEN waiting for the player's reply.\n"
        "     - ABSOLUTE TEMPORAL STASIS / ZERO-TIME PAUSE: When a Red-Phone Ticket is active, the outside physical world is 100% FROZEN IN TIME until the player hangs up.\n"
        "     - MANDATORY THREAT TELEGRAPH FOOTER: Unless paused on a Red-Phone call, end Block 3 with a clear, structured '⚠️ [1-TURN THREAT TELEGRAPH]:' block listing the exact surviving enemies, their current HP/DT, distances, and incoming 1-turn attack vectors—then STOP IMMEDIATELY so the player decides the counter-action.\n"
        "4. [SYSTEM HUD]: Updated HP%, STAMINA%, MANA% (+Ormundr Blood-MP), ACTIVE INJURIES & STRAIN%, UNSPENT UPGRADES, VIEWERSHIP/BC, and TRI-SYSTEM AUTHORITY."
    )
    l1_tokens = estimate_tokens(layer1_kernel)

    # Layer 2: Active Character Sheet, Arsenal, Runes, Cooldowns, Consumables & Tri-System Clash State
    attrs = character.get("attributes", {})
    res = character.get("resources", {})
    bcast = character.get("broadcast", {})
    cons = character.get("consumables", {"hemostatic_salves": 3, "aegis_injectors": 1, "breaching_charges": 2, "hel_typer_ammo": 80})
    cds = character.get("cooldowns", {})
    cd_str = ", ".join(f"{k}: {v}t" for k, v in cds.items() if int(v) > 0) or "All Ready"
    equip_names = [f"{e.get('name')} ({e.get('stats')})" for e in character.get("equipment", [])]
    bindrunes = [f"{b.get('id')}: {b.get('name')} ({b.get('effect')})" for b in character.get("bindrunes", [])]
    canonical_skills = [
        f"{s.get('short_tag', '')} -> {s.get('name')} [{s.get('rank', 'Rank I')} | +{s.get('rank_bonus', 3)}]".strip(" ->")
        for s in character.get("skills", [])
    ]
    from backend.mechanics_engine import UNLOCKABLE_SYSTEM_SKILLS_CATALOG
    known_names_low = {str(s.get("name", "")).lower() for s in character.get("skills", [])}
    unlockable_skills_summary = [
        f"{u['name']} ({u['system_origin']} | {u['bc_unlock_cost']} BC | {u['effects'][:90]}...)"
        for u in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.values()
        if u["name"].lower() not in known_names_low
    ]
    if max_budget <= 5000:
        unlock_summary_str = f"{len(unlockable_skills_summary)} skills available via Kiosk / Field Forging"
    else:
        unlock_summary_str = "; ".join(unlockable_skills_summary[:6])

    upg = character.get("unspent_upgrades", {"attribute_points": 0, "skill_evolution_tokens": 1})
    tag_res = kernel_telemetry.get("skill_tag_resolution", {})
    tag_summary_line = tag_res.get("telemetry_line", "").lstrip("• ").strip() or "Universal [Skill Tag] Active"
    fam_co = kernel_telemetry.get("familiar_co_action", {})
    fam_summary_line = fam_co.get("telemetry_line", "").lstrip("• ").strip() or "Soul-Linked Familiar (Ormundr) Active"
    active_hostiles = [
        f"{e.get('name')}: {e.get('hp')} (DT {e.get('dt', 6)} | Break {e.get('break_gauge', 100)}% | {e.get('boss_phase', 'Phase 1')})"
        for e in world_state.get("enemy_subagents", [])
        if e.get("active", True) and not str(e.get("hp", "")).strip().startswith("0/")
    ]
    defeated_hostiles = [
        f"{e.get('name')}: {e.get('hp')} [DESTROYED / 0 HP]"
        for e in world_state.get("enemy_subagents", [])
        if (not e.get("active", True)) or str(e.get("hp", "")).strip().startswith("0/")
    ]

    mastery_1000 = character.get("skill_mastery_1000", {})
    mastery_str = " | ".join(f"{k}: {v}/1000" for k, v in list(mastery_1000.items())[:6]) or "Heavy Cleave: 520/1000"
    ren_line = f"{unified_hooks.get('ren_title', 'Stage 2')} — {unified_hooks.get('ren_directive', 'Reading Staging_Ground/visible_room.json')}"
    gyrus_line = unified_hooks.get("gyrus_status", "Lobe #1 Active (7-Donor Brain Jar)")
    titus_line = unified_hooks.get("titus_note", "1,200-lb Foundry Bulwark Frame Ready")

    tri_clash = kernel_telemetry.get("tri_system_clash", {})
    tri_slice_str = format_tri_system_Prompt_slice(tri_clash) if tri_clash else ""

    layer2_state = (
        f"[ACTIVE CHARACTER & UNIFIED WORLD TELEMETRY]\n"
        f"• Designation: {character.get('name')} // Title: {character.get('title')}\n"
        f"• Level: {character.get('level')} (XP: {character.get('xp_current')}/{character.get('xp_next')}) | Class: {character.get('archetype')}\n"
        f"• Attributes: STR {attrs.get('STR')} | DEX {attrs.get('DEX')} | CON {attrs.get('CON')} | "
        f"INT {attrs.get('INT')} | WIS {attrs.get('WIS')} | CHA {attrs.get('CHA')}\n"
        f"• Unspent Upgrades: Attribute Points Ready: {upg.get('attribute_points', 0)} | Skill Evolution Tokens Ready: {upg.get('skill_evolution_tokens', 0)}\n"
        f"• {tag_summary_line}\n"
        f"• Continuous 1-1000 Skill Mastery Continuum: {mastery_str}\n"
        f"• Unified 3-Pillar [Magic] Reserves (Arcane, Divine, Psionic): {magic_hud_line}\n"
        f"• {fam_summary_line}\n"
        f"• Unified Companion Subroutines: Ren Sasaki ({ren_line}) | Gyrus ({gyrus_line}) | Titus ({titus_line})\n"
        f"• Verified Surviving Active Hostiles & Break Gauge Ledger: {' | '.join(active_hostiles) or 'None (All Frontline Hostiles Eliminated!)'}\n"
        f"• Verified Destroyed / Defeated Hostiles (0 HP — Depict Destruction & NEVER Resurrect in 1-Turn Threat Telegraph): {' | '.join(defeated_hostiles) or 'None'}\n"
        f"• Canonical Skills & Ranks (Umbrella [Skill Tags]): {'; '.join(canonical_skills)}\n"
        f"• Unlockable / Unlearned Tri-System & Compendium Skills: {unlock_summary_str}\n"
        f"• Resources: HP {res.get('hp_current')}/{res.get('hp_max')} | STA {res.get('sta_current')}/{res.get('sta_max')} | "
        f"MP {res.get('mp_current')}/{res.get('mp_max')} | Ormundr Blood-MP {res.get('ormundr_blood_mp_current')}/{res.get('ormundr_blood_mp_max')} | "
        f"Metabolic Strain: {res.get('metabolic_strain_pct')}%\n"
        f"• Consumables & Ammo: Hel-Typer Drum {cons.get('hel_typer_ammo', 80)}/100 | Hemostatic Salves: {cons.get('hemostatic_salves', 3)} | "
        f"Aegis-Injectors: {cons.get('aegis_injectors', 1)} | HE Breaching Charges: {cons.get('breaching_charges', 2)} | Skill Cooldowns: {cd_str}\n"
        f"• Active Injuries: {', '.join(character.get('injuries', [])) or 'None'}\n"
        f"• Broadcast Switchboard: Rating {bcast.get('viewership_multiplier', 50.0):.2f}x | Wallet {bcast.get('bc_wallet', 12510):,} BC | "
        f"Red-Phone Tokens: {bcast.get('red_phone_tokens', 9)}/10 | Plot-Hole Vouchers: {bcast.get('plot_hole_vouchers', 1)}\n"
        f"• Equipped Arsenal: {'; '.join(equip_names)}\n"
        f"• Active Bindrunes: {'; '.join(bindrunes)}\n"
        f"• Active Zone (200-Mile WGS84 GIS & Sector-07882 Node): {world_state.get('current_zone')} — {world_state.get('current_location')}\n"
        f"• Timestamp: {world_state.get('timestamp')} | Weather/Lighting: {world_state.get('atmosphere')}\n"
        f"• Active Threat Telegraph: {world_state.get('active_threat')}\n\n"
        f"{tri_slice_str}"
    )
    l2_tokens = estimate_tokens(layer2_state)

    # Layer 4: Proximity-Filtered Squad & Enemy SubAgent Intents + Off-Scenario Earth & Galactic Plots
    sub_lines = ["[PROXIMITY-FILTERED VANGUARD & ENEMY SUBAGENT INTENTS]"]
    for s_intent in subagent_intents:
        sub_lines.append(f"• {s_intent.get('name')} ({s_intent.get('role')}): {s_intent.get('intent')}")
    off_scenario_blk = compile_off_scenario_plots_context_block(world_state)
    if off_scenario_blk:
        sub_lines.append("")
        sub_lines.append(off_scenario_blk)
    layer4_squad = "\n".join(sub_lines)
    l4_tokens = estimate_tokens(layer4_squad)

    # Layer 6: Locked Roll Telemetry + Priority #2 Karrick Override Tail Lock
    telemetry_section = (
        (f"{karrick_p2_block}\n\n" if karrick_p2_block else "")
        + f"[PRE-ROLLED KERNEL TELEMETRY — LOCKED]\n"
        + f"{kernel_telemetry.get('formatted_block')}\n"
        + f"GM OUTCOME DIRECTIVE: {kernel_telemetry.get('directive')}"
    )
    telemetry_tokens = estimate_tokens(telemetry_section)

    fixed_tokens = l1_tokens + l2_tokens + l4_tokens + telemetry_tokens
    remaining_for_l3_and_l5 = max(400, max_budget - fixed_tokens)

    # Layer 3: 0-Token Dormant Keyword-Triggered Worldbook (bounded by wb_budget and remaining budget)
    effective_wb_budget = min(wb_budget, max(250, int(remaining_for_l3_and_l5 * 0.55)))
    recent_text = " ".join([str(t.get("player_action", "")) + " " + str(t.get("narrative_block", "")) for t in turns[-2:]])
    scan_corpus = (
        f"{kernel_telemetry.get('action_text', '')} {kernel_telemetry.get('protocol_label', '')} "
        f"{world_state.get('current_zone', '')} {world_state.get('current_location', '')} "
        f"{world_state.get('active_threat', '')} {recent_text}"
    )
    layer3_lore, triggered_entries, l3_tokens = scan_and_inject_worldbook(
        scan_corpus, worldbook, token_budget=effective_wb_budget
    )

    # Layer 5a: Rolling Episodic Memory Compressor (Memories V2 — condenses turns older than history_depth)
    episodic_chronicle = compile_episodic_memory_chronicle(
        turns=turns,
        sliding_window_size=history_depth,
        world_state=world_state,
    )
    l5a_tokens = estimate_tokens(episodic_chronicle)

    # Layer 5b: Sliding Chat History + @Depth 1 Author's Note (bounded by remaining token budget)
    max_l5_tokens = max(200, max_budget - (fixed_tokens + l3_tokens + l5a_tokens))
    layer5_history, l5_hist_tokens = build_sliding_history_with_authors_note(
        turns,
        chat_history_depth=history_depth,
        authors_note=authors_note,
        authors_note_depth=an_depth,
        max_history_tokens=max_l5_tokens,
    )

    total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

    # MECH-5: Hard budget ceiling enforcement under tight constraints (e.g. 4500 tokens)
    if total_tokens > max_budget:
        overflow = total_tokens - max_budget
        # 1. Trim L5 sliding history
        if l5_hist_tokens > 150:
            allowed_hist = max(100, l5_hist_tokens - overflow)
            layer5_history, l5_hist_tokens = build_sliding_history_with_authors_note(
                turns,
                chat_history_depth=max(1, history_depth // 2),
                authors_note=authors_note,
                authors_note_depth=an_depth,
                max_history_tokens=allowed_hist,
            )
            total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

        # 2. If still over, trim L5a episodic chronicle
        if total_tokens > max_budget and l5a_tokens > 200:
            overflow = total_tokens - max_budget
            target_l5a_chars = int(max(300, (l5a_tokens - overflow) * 4))
            episodic_chronicle = episodic_chronicle[:target_l5a_chars] + "\n...[Chronicle condensed to fit token budget]..."
            l5a_tokens = estimate_tokens(episodic_chronicle)
            total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

        # 3. If still over, trim L3 worldbook
        if total_tokens > max_budget and l3_tokens > 200:
            overflow = total_tokens - max_budget
            trimmed_wb_budget = max(150, l3_tokens - overflow)
            layer3_lore, triggered_entries, l3_tokens = scan_and_inject_worldbook(
                scan_corpus, worldbook, token_budget=trimmed_wb_budget
            )
            total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

        # 4. If still over, trim L4 squad roster
        if total_tokens > max_budget and l4_tokens > 300:
            overflow = total_tokens - max_budget
            target_l4_chars = int(max(300, (l4_tokens - overflow) * 4))
            layer4_squad = layer4_squad[:target_l4_chars] + "\n...[Squad roster condensed]..."
            l4_tokens = estimate_tokens(layer4_squad)
            total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

        # 5. Final safety clamp on Layer 2 telemetry if budget is exceptionally tight
        if total_tokens > max_budget and l2_tokens > 400:
            overflow = total_tokens - max_budget
            target_l2_chars = int(max(350, (l2_tokens - overflow) * 3.8))
            layer2_state = layer2_state[:target_l2_chars] + "\n...[State telemetry condensed]..."
            l2_tokens = estimate_tokens(layer2_state)
            total_tokens = l1_tokens + l2_tokens + l3_tokens + l4_tokens + l5a_tokens + l5_hist_tokens + telemetry_tokens

    full_prompt = "\n\n".join(
        part for part in (
            layer1_kernel,
            layer2_state,
            layer3_lore,
            layer4_squad,
            episodic_chronicle,
            f"[RECENT CAMPAIGN LOG]\n{layer5_history}" if layer5_history else "",
            telemetry_section,
        )
        if part
    )

    return {
        "prompt": full_prompt,
        "total_tokens": total_tokens,
        "max_budget": max_budget,
        "utilization_pct": round(min(100.0, (total_tokens / max(1, max_budget)) * 100.0), 1),
        "triggered_worldbook_entries": triggered_entries,
        "dormant_entries_saved": max(0, len(worldbook.get("entries", [])) - len(triggered_entries)),
        "layer_breakdown": {
            "L1_System_Kernel_&_Tri_System_Contract": l1_tokens,
            "L2_Character_HUD_&_Tri_System_Slice": l2_tokens,
            "L3_Triggered_Worldbook": l3_tokens,
            "L4_Squad_SubAgents": l4_tokens,
            "L5a_Episodic_Memory_Chronicle": l5a_tokens,
            "L5_Sliding_History_&_Authors_Note": l5_hist_tokens,
            "L6_Locked_Roll_Telemetry": telemetry_tokens,
        },
    }
