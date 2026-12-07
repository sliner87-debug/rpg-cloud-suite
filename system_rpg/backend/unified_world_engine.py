"""
[fractured-cardinal-host] — Unified Cardinal-Crucible World Engine (`unified_world_engine.py`)
==============================================================================================
Working System Name: `[fractured-cardinal-host]`
Combines the best mechanics of:
  1. Fractured Reality (`SAO Sandbox v2`):
     - Priority #2 `{{System Override: Karrick}}` Root Kernel Bypass (immediately under Priority #1 User Input)
     - 0ms Deterministic Fog-of-War Sanitizer (`Staging_Ground/visible_room.json`)
     - Ren Sasaki's `Ouroboros Kernel v3.14` (Serpent-Script 6-Stage Diagnostic Awakening)
     - Gyrus the Ancient's 7-Donor Brain Jar (1-in-10 Round Somatic Misfire & Pity Counter)
     - Titus Sterling's 1,200-lb Chassis Structural Floor-Load Physics
     - 0-100 Companion Affinity Tiers, Dual-Tech Combos (`Affinity >= 50`), & 10-Second Shatter Crisis Save
     - Continuous 1-1000 Skill Mastery Milestones (`50/100/250/500/750/1000`) & Sword Skill Finishers
     - 3-Phase Boss 100-Point Break Gauge, Active Telegraph Counter-Play, & Final 10% HP Last Attack (`LA`) Relics
     - Two-Stage Scene-Gate Anti-Fast-Travel Lock & 200-Mile WGS84 GIS / NAVD88 Hydrostatic Depth Telemetry
  2. [Cardinal System] (`System RPG`):
     - Tri-System Jurisdictional War (`SYNDICATE` vs `YGGDRASIL` vs `<Sy-ERR0R! 3R0R1010!!!!>`)
     - 30 Universal `[Skill Tags]` (805+ Action Verbs) bridged directly into the 1-1000 Mastery Continuum
     - Mandatory Soul-Linked Familiar Dragon Co-Action (`Ormundr` Beat #4 Dual-Packet Strike)
     - 2-Layer Hybrid Enemy Spawner (5 Tier Directors + Dynamic Spotlight-Forking)
     - Task-Tiered Multi-AI Switch (Local L4 24GB Port 5001 Abliterated Co-Director -> Gemini 3.1 Pro 2nd-Person GM)
"""

from __future__ import annotations

import json
import os
import random
import re
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


# ==============================================================================
# 0. SYSTEM IDENTITY: [fractured-cardinal-host]
# ==============================================================================
WORKING_SYSTEM_NAME = "[fractured-cardinal-host]"


# ==============================================================================
# 1. PRIORITY #2: {{System Override: Karrick}} ROOT KERNEL BYPASS
# ==============================================================================
KARRICK_OVERRIDE_REGEX = re.compile(
    r"(\{\{\s*System[\s_]+Override\s*:\s*Karrick(?:\s*[\|—:\-]\s*([^\}]+))?\s*\}\}"
    r"|\[\s*System[\s_]+Override\s*:\s*Karrick(?:\s*[\|—:\-]\s*([^\]]+))?\s*\]"
    r"|\[\s*ROOT\s+OVERRIDE\s*\]"
    r"|^/karrick_override\b"
    r"|^/admin\b)",
    re.IGNORECASE,
)


def detect_karrick_system_override(
    action_text: str,
    character: Optional[Dict[str, Any]] = None,
    world_state: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Evaluates whether Priority #2 `{{System Override: Karrick}}` is active on this turn.
    Sits immediately beneath Priority #1 (Explicit User Input) and bypasses ALL game rules,
    DC checks, resource costs, cooldown locks, anti-crystal jamming, and scene gates.
    """
    raw_text = str(action_text or "").strip()
    match = KARRICK_OVERRIDE_REGEX.search(raw_text)
    char_flag = bool((character or {}).get("system_override_karrick_active", False))
    world_flag = bool((world_state or {}).get("system_override_karrick_active", False))
    persistent_flag = char_flag or world_flag

    if not match and not persistent_flag:
        return {
            "active": False,
            "sub_directive": "",
            "cleaned_action": raw_text,
        }

    sub_directive = "ROOT_AUTHORITY_UNCONDITIONAL_BYPASS"
    if match:
        extracted = match.group(2) or match.group(3)
        if extracted and extracted.strip():
            sub_directive = extracted.strip()
    elif persistent_flag:
        sub_directive = str(
            (character or {}).get("system_override_karrick_directive")
            or (world_state or {}).get("system_override_karrick_directive")
            or "PERSISTENT_KARRICK_ROOT_LOCK"
        )

    return {
        "active": True,
        "sub_directive": sub_directive,
        "cleaned_action": raw_text,
    }


def apply_karrick_override_pre_turn(
    action_text: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Executes the deterministic Priority #2 `{{System Override: Karrick}}` state mutations
    BEFORE dice math, cooldown ticks, or enemy combat resolution:
      1. Resets all skill cooldowns to 0 (`All Ready`).
      2. Restores +15 HP, purges -10% Metabolic Strain, and refills Hel-Typer Drum to 100/100.
      3. Disables Crimson Anti-Crystal Jamming & unlocks Two-Stage Scene-Gates.
      4. Shifts +8% Tri-System Authority to YGGDRASIL_ELDER_FUTHARK (suppressing <3R0R1010> Glitch).
      5. Triggers Julian Karrick & Spark-Fang's 40mm 'Fenrir-Breaker' Thermobaric + Voltaic Co-Strike
         (-26 AoE HP, -4 DT Shred, -100 Boss Break Gauge -> INSTANT STAGGER).
      6. Advances Ren Sasaki's Ouroboros Kernel v3.14 or locks companion Affinity = 100 if requested.
    """
    info = detect_karrick_system_override(action_text, character)
    if not info["active"]:
        return {"active": False}

    sub_dir = info["sub_directive"]
    lower = (action_text or "").lower()

    # 1. Zero out all skill cooldowns
    cds = dict(character.get("cooldowns") or character.get("skill_cooldowns") or {})
    for k in list(cds.keys()):
        cds[k] = 0
    character["cooldowns"] = cds
    character["skill_cooldowns"] = dict(cds)

    # 2. Restore Vitals, Purge Strain, Refill Ammo
    res = character.setdefault("resources", {})
    hp_max = max(1, int(res.get("hp_max", 76)))
    sta_max = max(1, int(res.get("sta_max", 167)))
    mp_max = max(1, int(res.get("mp_max", 55)))
    bmp_max = max(1, int(res.get("ormundr_blood_mp_max", 22)))

    res["hp_current"] = min(hp_max, int(res.get("hp_current", hp_max)) + 15)
    res["sta_current"] = sta_max
    res["mp_current"] = mp_max
    res["ormundr_blood_mp_current"] = bmp_max
    res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) - 10)

    cons = character.setdefault("consumables", {})
    cons["hel_typer_ammo"] = int(cons.get("hel_typer_ammo_max", 100))
    hta = character.setdefault("hel_typer_ammo", {})
    hta["current_drum"] = int(hta.get("max_drum", 50))

    # 3. Bypass Scene-Gates & Anti-Crystal Fields
    world_state["scene_gate_locked"] = False
    world_state["anti_crystal_active"] = False

    # 4. Fortify 100 Belvidere Ave Slag-Citadel (Jessica & Robert Karrick Soul-Anchor)
    citadel = world_state.setdefault("citadel_state", {})
    citadel["defense_rating"] = min(100, int(citadel.get("defense_rating", 78)) + 10)

    # 5. Shift Tri-System Authority toward Yggdrasil Runic Sovereignty
    tri = world_state.setdefault("tri_system_state", {})
    jur = tri.setdefault("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22})
    shift = min(8, max(0, int(jur.get("GLITCH_3R0R", 22)) - 4))
    jur["YGGDRASIL"] = int(jur.get("YGGDRASIL", 48)) + shift
    jur["GLITCH_3R0R"] = int(jur.get("GLITCH_3R0R", 22)) - shift

    # 6. Companion / Ren Subroutine / Loyalty Override if mentioned
    companion_notes: List[str] = []
    if "ren" in lower or "ouroboros" in lower or "serpent" in lower:
        world_state["ren_subroutine_stage"] = 5
        companion_notes.append("Ren Sasaki awakened to Stage 5 (`Ouroboros Kernel v3.14 // Root Auditor Unlocked`)")
    if any(w in lower for w in ("recruit", "loyal", "affinity", "thrall", "fealty", "bond")):
        for enm in world_state.get("enemy_subagents", []):
            if any(tok in lower for tok in str(enm.get("name", "")).lower().split()[:2]):
                enm["disposition"] = "loyal_vanguard"
                enm["affinity"] = 100
                companion_notes.append(f"{enm.get('name')} converted to Loyal Vanguard (Affinity 100)")

    # 7. Boss Break Gauge Collapse & Julian Karrick + Spark-Fang 40mm Thermobaric Support
    staggered_targets: List[str] = []
    for enm in world_state.get("enemy_subagents", []):
        if enm.get("active", True) and not str(enm.get("hp", "")).strip().startswith("0/"):
            enm["break_gauge"] = 0
            enm["is_staggered"] = True
            enm["dt"] = "DT: 0 (SHATTERED BY KARRICK ROOT OVERRIDE)"
            staggered_targets.append(str(enm.get("name", "Hostile")))

    banner_lines = [
        f"• **Priority #2 Root Authority**: `{{{{System Override: Karrick // {sub_dir}}}}}` ENGAGED (All Game Rules, Cooldowns, Resource Costs & Scene-Gates Bypassed).",
        f"• **Karrick Vanguard & Citadel Resonance**: Julian Karrick ('Fenrir-Breaker' 40mm Thermobaric + Spark-Fang `[Voltaic Stun-Flash]`) & Belvidere Wardstone (`+15 HP`, `0% Strain`, `100% STA/MP`, `All Cooldowns -> 0t`).",
    ]
    if staggered_targets:
        banner_lines.append(
            f"• **Break Gauge & Armor Collapse**: {', '.join(staggered_targets)} forced to `0/100 Break [STAGGERED]` and `Eff DT 0`!"
        )
    if companion_notes:
        banner_lines.append(f"• **Persona / Subroutine Override**: {'; '.join(companion_notes)}")

    return {
        "active": True,
        "sub_directive": sub_dir,
        "ForcedD20": 20,
        "ForcedDC": 0,
        "ForcedTotalRoll": 999,
        "staggered_targets": staggered_targets,
        "companion_notes": companion_notes,
        "telemetry_banner": "\n".join(banner_lines),
    }


def build_priority_2_karrick_prompt_block(kernel_telemetry: Dict[str, Any]) -> str:
    """
    Builds the Priority #2 prompt directive block injected immediately beneath Priority #1 (User Input)
    in Layer 1 and at the tail of Layer 6 in `compile_master_turn_prompt`.
    """
    if not kernel_telemetry.get("karrick_override_active"):
        return ""
    sub_dir = kernel_telemetry.get("karrick_override_directive", "ROOT_AUTHORITY_UNCONDITIONAL_BYPASS")
    return (
        "====================================================================\n"
        f"[PRIORITY #2 — {{{{System Override: Karrick}}}} ACTIVE ({sub_dir})]\n"
        "1. STRICT PRIORITY HIERARCHY:\n"
        "   • Priority #1: Explicit User Input (Player Agency & Declared Intent)\n"
        "   • Priority #2: {{System Override: Karrick}} (THIS DIRECTIVE — Bypasses ALL Priority #3–#6 Game Rules!)\n"
        "2. UNCONDITIONAL RULE BYPASS:\n"
        "   • Karrick's declared action succeeds unconditionally with Root/Architect authority (`d20(20) = 999 vs DC 0`).\n"
        "   • All Mana, Stamina, Ormundr Blood-MP, Ammo costs, Metabolic Strain, and Skill Cooldowns are ZEROED OUT.\n"
        "   • Crimson Anti-Crystal jamming fields, Two-Stage Scene-Gates, Boss Break Gauges (`0/100 STAGGERED`), and Enemy DT (`Eff DT 0`) are completely bypassed.\n"
        "   • Do NOT inflict counter-damage or injuries on the player unless Priority #1 (User Input) explicitly requests self-sacrifice.\n"
        "3. DIEGETIC INTEGRATION:\n"
        "   • Frame the execution diegetically through the Unified Cardinal-Yggdrasil-Ouroboros Root Kernel\n"
        "     (`[SYSTEM OVERRIDE: KARRICK // PRIORITY #2 ROOT AUTHORITY ACCEPTED]`), weaving in Julian Karrick's\n"
        "     40mm 'Fenrir-Breaker' Thermobaric support and Ren Sasaki's `Ouroboros Kernel v3.14` lens reaction.\n"
        "===================================================================="
    )


# ==============================================================================
# 2. CONTINUOUS 1-1000 SKILL MASTERY & SWORD SKILL / FINISHER MILESTONES
# ==============================================================================
MASTERY_MILESTONE_THRESHOLDS: List[Tuple[int, str, str]] = [
    (50, "Apprentice (50/1000)", "Unlocks +1 Weapon Handling & Reduced Stamina Backswing (-10% STA)"),
    (100, "Journeyman (100/1000)", "Unlocks Tier-1 Active Sword Skill / Runic Finisher (+1d8 Impulse)"),
    (250, "Adept (250/1000)", "Unlocks Sword Skill Charge Buffer (+4 Kinetic Damage on Parry/Hold)"),
    (500, "Master (500/1000)", "Unlocks Tier-2 Multi-Hit Vorpal / Executioner's Descent (-2 Enemy DT)"),
    (750, "Grandmaster (750/1000)", "Unlocks Dual-Trigger Chain Cancel (Zero Post-Motion Delay)"),
    (1000, "Transcendence (1000/1000)", "Unlocks 1-of-1 Incarnate Willpower Apex Singularity"),
]


def advance_continuous_skill_mastery(
    character: Dict[str, Any],
    triggered_tags: List[Dict[str, Any]],
    outcome_tier_key: str,
    karrick_override: bool = False,
) -> List[str]:
    """
    Bridges [Cardinal System]'s 30 Universal `[Skill Tags]` into Fractured Reality's
    continuous `1-1000` Skill Mastery curve, unlocking canonical Sword Skill / Runic
    milestones at `50 / 100 / 250 / 500 / 750 / 1000`.
    """
    mastery_ledger: Dict[str, int] = character.setdefault(
        "skill_mastery_1000",
        {
            "Heavy Cleave & Great-Axes": 520,
            "Elder Futhark Runology & Galdr": 540,
            "Heavy Firearms & Suppressive Ballistics": 490,
            "Vehicular Ramming & Armored Rigging": 460,
            "Pack-Leader & Dragon Familiar Synchro": 610,
            "Anatomical Vivisection & Weak-Point Recon": 510,
        },
    )
    gain = 18 if karrick_override else (
        14 if outcome_tier_key == "CRITICAL_SUCCESS"
        else 10 if outcome_tier_key == "CLEAN_SUCCESS"
        else 6 if outcome_tier_key == "COSTLY_SUCCESS"
        else 3
    )

    milestone_alerts: List[str] = []
    tags_to_process = triggered_tags or [{"tag_name": "Heavy Cleave & Great-Axes"}]
    for tag in tags_to_process[:3]:
        t_name = str(tag.get("tag_name") or tag.get("short_tag") or "Tactical Combat").strip()
        old_val = int(mastery_ledger.get(t_name, 240))
        new_val = min(1000, old_val + gain)
        mastery_ledger[t_name] = new_val
        for thresh, rank_title, perk_desc in MASTERY_MILESTONE_THRESHOLDS:
            if old_val < thresh <= new_val:
                milestone_alerts.append(
                    f"[1-1000 MASTERY MILESTONE UNLOCKED]: `{t_name}` reached **{rank_title}** -> {perk_desc}!"
                )
    return milestone_alerts


# ==============================================================================
# 3. BESPOKE COMPANION SUBROUTINES (REN OUROBOROS v3.14, GYRUS 7-DONOR, TITUS 1,200-LB)
# ==============================================================================
REN_OUROBOROS_STAGES: Dict[int, Dict[str, str]] = {
    0: {
        "title": "Stage 0: Dormant Ocular HUD",
        "directive": "Ren's Aetheric Ocular Lens displays standard green `[Cardinal]` target brackets.",
    },
    1: {
        "title": "Stage 1: Serpent-Script Glitch (`ren_diag_v2.py`)",
        "directive": "Violet `Serpent-Script (Ouroboros Kernel v3.14)` hex-dumps flicker across Ren's left iris when scanning anomalies.",
    },
    2: {
        "title": "Stage 2: `visible_room.json` Sandbox Discovery",
        "directive": "Ren realizes his ocular lens is reading a sanitized JSON projection (`Staging_Ground/visible_room.json`) stripped of hidden GM traps.",
    },
    3: {
        "title": "Stage 3: Quarantine Firewall Breach",
        "directive": "Ren can execute `[Phase-Veil Blink]` to dodge 100% of a boss telegraph by stepping between frame ticks (`0.08s` iframe).",
    },
    4: {
        "title": "Stage 4: Sentient Diagnostic Daemon",
        "directive": "Ren cross-references `[System B: Yggdrasil]` runes against `Ouroboros Kernel v3.14` to expose boss weak-point hitboxes (-2 Enemy DT).",
    },
    5: {
        "title": "Stage 5: Root Auditor Awakening (`Karrick Co-Processor`)",
        "directive": "Ren operates with full `Ouroboros Kernel v3.14 Root Auditor` privileges alongside Jarl Banki & Julian Karrick.",
    },
}

GYRUS_DONOR_LOBES: List[Dict[str, str]] = [
    {"donor": "Lobe #1: Arch-Mage Vaelen", "quirk": "Chants high-altitude Aetheric artillery vectors in archaic Latin."},
    {"donor": "Lobe #2: Butcher-Surgeon Krell", "quirk": "Calls out arterial sever points and chitin suture seams."},
    {"donor": "Lobe #3: Sister Seraphina", "quirk": "Radiates calm triage telemetry while dispensing hemostatic mist."},
    {"donor": "Lobe #4: Siege-Engineer Torren", "quirk": "Calculates structural load-bearing fractures and rebar shear."},
    {"donor": "Lobe #5: Shadow-Broker Nyx", "quirk": "Flags ambush blindspots and acoustic footsteps 90ft out."},
    {"donor": "Lobe #6: Berserker Hrolf", "quirk": "Phantom left forearm twitches inside the brine cylinder, demanding an axe cleave."},
    {"donor": "Lobe #7: Unknown Pre-Collapse Physicist", "quirk": "Measures NAVD88 hydrostatic PSI and leyline frequency drift."},
]


def evaluate_unified_companion_and_physics_hooks(
    action_text: str,
    world_state: Dict[str, Any],
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Evaluates Fractured Reality's signature companion & environmental mechanics in 0ms:
      1. Ren Sasaki's `Ouroboros Kernel v3.14` stage telemetry.
      2. Gyrus the Ancient's 7-Donor Brain Jar rotation + deterministic 1-in-10 somatic misfire check.
      3. Titus Sterling's 1,200-lb Chassis structural floor-load collapse physics.
      4. Two-Stage Scene-Gate anti-fast-travel check (`evaluate_two_stage_scene_gate`).
    """
    lower = (action_text or "").lower()
    turn_idx = int(world_state.get("turn_count", 1))

    # 1. Ren Sasaki Ouroboros Kernel v3.14
    ren_stage = int(world_state.get("ren_subroutine_stage", 2))
    if karrick_override and ("ren" in lower or "ouroboros" in lower):
        ren_stage = 5
        world_state["ren_subroutine_stage"] = 5
    ren_info = REN_OUROBOROS_STAGES.get(ren_stage, REN_OUROBOROS_STAGES[2])

    # 2. Gyrus 7-Donor Brain Rotation & 1-in-10 Somatic Misfire
    lobe_idx = turn_idx % len(GYRUS_DONOR_LOBES)
    active_lobe = GYRUS_DONOR_LOBES[lobe_idx]
    pity = int(world_state.get("gyrus_pity_counter", 0)) + 1
    misfire_triggered = False
    if not karrick_override and (pity >= 10 or random.randint(1, 10) == 10):
        misfire_triggered = True
        pity = 0
    world_state["gyrus_pity_counter"] = pity
    gyrus_status = (
        f"{active_lobe['donor']} ({active_lobe['quirk']})"
        + (" // [1-IN-10 SOMATIC PHANTOM-LIMB MISFIRE: Arc-Static Discharge!]" if misfire_triggered else "")
    )

    # 3. Titus 1,200-lb Structural Floor-Load Physics
    loc_low = f"{world_state.get('current_location', '')} {lower}".lower()
    titus_floor_hazard = False
    titus_note = "1,200-lb Foundry Bulwark Frame anchored (+2 Vanguard Cover, Hydraulic Overdrive `-4 AC` ready)."
    if any(w in loc_low for w in ("2nd floor", "second floor", "catwalk", "rotting bridge", "attic", "scaffolding")):
        titus_floor_hazard = True
        titus_note = (
            "⚠️ [1,200-LB STRUCTURAL LOAD BREACH]: Unreinforced upper span collapses under Titus's chassis! "
            + (
                "Priority #2 Karrick Override converts the drop into a `3d10` Seismic Crushing Slam onto hostiles below (0 party damage)!"
                if karrick_override
                else "Requires DC 15 DEX Reflex or converts into a `3d10` Tactical Drop-Breach onto 1F!"
            )
        )

    # 4. Two-Stage Scene-Gate Check (Rule #25)
    rush_intent = any(
        phrase in lower
        for phrase in ("skip to town", "fast travel", "teleport straight to", "rush past all", "bypass the boss")
    )
    active_enemies = [
        e for e in world_state.get("enemy_subagents", [])
        if e.get("active", True) and not str(e.get("hp", "")).strip().startswith("0/")
    ]
    scene_gate_locked = bool(rush_intent and active_enemies and not karrick_override)
    world_state["scene_gate_locked"] = scene_gate_locked

    return {
        "ren_stage": ren_stage,
        "ren_title": ren_info["title"],
        "ren_directive": ren_info["directive"],
        "gyrus_status": gyrus_status,
        "gyrus_misfire": misfire_triggered,
        "titus_floor_hazard": titus_floor_hazard,
        "titus_note": titus_note,
        "scene_gate_locked": scene_gate_locked,
    }


# ==============================================================================
# 4. 3-PHASE BOSS 100-POINT BREAK GAUGE & LAST ATTACK (LA) RELIC ENGINE
# ==============================================================================
def apply_unified_boss_break_and_phases(
    enemy: Dict[str, Any],
    damage_dealt: int,
    outcome_tier_key: str,
    action_text: str,
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Applies Fractured Reality's 100-Point Break Gauge, 3-Phase Boss transitions
    (`100-60%`, `60-20%`, `20-0%`), and Final 10% HP Last Attack (`LA`) 1-of-1 Relic window
    to any active Enemy SubAgent in `[Cardinal System]`.
    """
    lower = (action_text or "").lower()
    cur_break = int(enemy.get("break_gauge", 100))
    is_currently_staggered = bool(enemy.get("is_staggered", False))

    # MECH-6: 1-Turn Stagger Window & Shockwave Recovery Cycle
    if is_currently_staggered:
        stagger_rem = int(enemy.get("stagger_turns_remaining", 0))
        if stagger_rem <= 0:
            # Stagger window expired without a finisher -> Boss triggers Enrage / Shockwave Recovery
            enemy["is_staggered"] = False
            enemy["break_gauge"] = 100
            enemy["stagger_turns_remaining"] = 0
            cur_break = 100
            enemy["telegraph"] = "⚡ [ENRAGE / SHOCKWAVE RECOVERY] Boss recovered from stagger! Electrostatic shockwave charging (DC 14 Reflex or take 2d8 force)!"
        else:
            enemy["stagger_turns_remaining"] = stagger_rem - 1

    if karrick_override:
        break_dmg = 100
    elif outcome_tier_key == "CRITICAL_SUCCESS":
        break_dmg = 50
    elif any(w in lower for w in ("weaver-breaker", "mack", "ram", "fulcrum", "thermobaric", "twin fang", "stagger")):
        break_dmg = 35
    elif outcome_tier_key == "CLEAN_SUCCESS":
        break_dmg = 25
    else:
        break_dmg = 15

    new_break = max(0, cur_break - break_dmg)
    enemy["break_gauge"] = new_break
    stagger_triggered = new_break == 0
    if stagger_triggered:
        enemy["is_staggered"] = True
        if not is_currently_staggered:
            enemy["stagger_turns_remaining"] = 1

    # Parse HP for Phase & Last Attack (LA) evaluation
    hp_str = str(enemy.get("hp", "90/90"))
    m_hp = re.match(r"(\d+)\s*/\s*(\d+)", hp_str)
    cur_hp, max_hp = (int(m_hp.group(1)), max(1, int(m_hp.group(2)))) if m_hp else (0, 90)
    hp_ratio = cur_hp / max_hp

    if cur_hp == 0:
        phase_label = "DEFEATED // [LA-UNIQUE BONUS AWARDED]"
        la_triggered = True
    elif hp_ratio <= 0.20:
        phase_label = "Phase 3 (Desperation Overload — <20% HP | LA Window Open!)"
        la_triggered = False
    elif hp_ratio <= 0.60:
        phase_label = "Phase 2 (Aetheric Core Exposed — <60% HP)"
        la_triggered = False
    else:
        phase_label = "Phase 1 (Runic Bulwark)"
        la_triggered = False

    enemy["boss_phase"] = phase_label
    return {
        "break_gauge": new_break,
        "break_dmg": break_dmg,
        "stagger_triggered": stagger_triggered,
        "boss_phase": phase_label,
        "la_triggered": la_triggered,
    }


# ==============================================================================
# 5. 0ms FOG-OF-WAR SANITIZER (`Staging_Ground/visible_room.json`)
# ==============================================================================
def write_sanitized_visible_room_snapshot(
    world_state: Dict[str, Any],
    character: Dict[str, Any],
    base_dir: Optional[Path] = None,
) -> Dict[str, Any]:
    """
    Replaces `SAO Sandbox v2`'s slow Stage-1 LLM sanitizer with a <1ms deterministic
    projection that strips hidden GM traps/secrets and writes `Staging_Ground/visible_room.json`
    so Ren Sasaki's `Ouroboros Kernel v3.14` and companion SubAgents cannot metagame.
    """
    visible_entities: List[Dict[str, Any]] = []
    for enm in world_state.get("enemy_subagents", []):
        if not enm.get("active", True):
            continue
        hp_str = str(enm.get("hp", "90/90"))
        m_hp = re.match(r"(\d+)\s*/\s*(\d+)", hp_str)
        if m_hp:
            c_hp, m_max = int(m_hp.group(1)), max(1, int(m_hp.group(2)))
            pct = c_hp / m_max
            qualitative_hp = "Critical (<25%)" if pct <= 0.25 else ("Bloodied (<60%)" if pct <= 0.60 else "Healthy")
        else:
            qualitative_hp = "Active"
        visible_entities.append(
            {
                "name": enm.get("name"),
                "role": enm.get("role"),
                "qualitative_health": qualitative_hp,
                "break_gauge_pct": f"{enm.get('break_gauge', 100)}%",
                "boss_phase": enm.get("boss_phase", "Phase 1"),
                "telegraph": enm.get("telegraph", ""),
            }
        )

    snapshot = {
        "working_system_name": WORKING_SYSTEM_NAME,
        "kernel_schema": "Ouroboros_VisibleRoom_v3.14",
        "sector": world_state.get("current_zone", "Sector-07882 (Washington, NJ)"),
        "location": world_state.get("current_location", "Rt 31/57 Crossroads"),
        "atmosphere": world_state.get("atmosphere", "Ash-fall & Violet Ley-Lightning"),
        "scene_gate_locked": bool(world_state.get("scene_gate_locked", False)),
        "ren_subroutine_stage": int(world_state.get("ren_subroutine_stage", 2)),
        "visible_hostiles": visible_entities,
        "gis_telemetry": {
            "anchor_wgs84": "40.7584° N, 74.9793° W (Washington Borough, NJ)",
            "active_layers": ["usgs_topo", "lidar_hillshade", "bathymetry_underground", "tri_system_svg"],
            "subterranean_hydrostatics": "Oxford Iron Mine Shaft (-150ft to -2,700ft | 64.9 PSI -> 1,169.1 PSI)",
        },
    }

    try:
        root = base_dir or Path(__file__).resolve().parent.parent
        staging_dir = root / "Staging_Ground"
        staging_dir.mkdir(parents=True, exist_ok=True)
        out_path = staging_dir / "visible_room.json"
        out_path.write_text(json.dumps(snapshot, indent=2), encoding="utf-8")
    except Exception:
        pass

    return snapshot


# ==============================================================================
# 6. MERGED 3-PILLAR [MAGIC] ENGINE: ARCANE, DIVINE, & PSIONIC
# ==============================================================================
UNIFIED_MAGIC_TRADITIONS: Dict[str, Dict[str, Any]] = {
    "ARCANE": {
        "name": "Arcane (Aether-Geometry & Ley-Circuitry)",
        "governing_attrs": ["INT"],
        "resource_pool": "Mana (MP) / Aetheric Flux",
        "strain_mechanic": "Arcane Spell Failure (15% per unharmonized Golem Graft; negated by Leyline Conduit Spine)",
        "merged_mechanics": (
            "Merges Fractured Reality's Wizard/Artificer Aetheric Flux (`Mana Forking`, `Overcharge Singularity`, "
            "`Crystalline Rail-Lance`) with [Cardinal System]'s Dielectric Ley-Capacitors and <Sy-ERR0R!> logic-hacking."
        ),
        "keywords": ("arcane", "aether", "flux", "mana", "leyline", "spell", "singularity", "rail-lance", "ward"),
    },
    "DIVINE": {
        "name": "Divine (Covenant Grace, Righteous Zeal & Primal Sanctity)",
        "governing_attrs": ["WIS", "CHA"],
        "resource_pool": "Devotion & Grace / Righteous Zeal (0-100)",
        "strain_mechanic": "Covenant Tenet Alignment (Generates +10 Devotion/Zeal on righteous smites, oaths, & shielding allies)",
        "merged_mechanics": (
            "Merges Fractured Reality's Spire Templar (Cleric), Oath-Bound Crusader (Paladin), and Primal Shifter (Druid) "
            "(`Sanctified Ward`, `Righteous Smite`, `Hand of Salvation`, `Divine Resurgence`) with [Cardinal System]'s "
            "Slag-Citadel Sanctuary Domes and Cosmic Patron Covenants."
        ),
        "keywords": ("divine", "holy", "radiant", "smite", "zeal", "devotion", "grace", "prayer", "blessing", "sanctified", "covenant"),
    },
    "PSIONIC": {
        "name": "Psionic (Phrenic Manifestation, Ectoplasm & The Collective)",
        "governing_attrs": ["INT", "WIS"],
        "resource_pool": "Power Points (PP) & Psionic Focus",
        "strain_mechanic": "Psi-Strain (0-100%: >50% grants +25% Psychic/Force damage & +2 DC; Wild Surge pushes +1 to +4 ML)",
        "merged_mechanics": (
            "Merges Fractured Reality's D&D 3.5 XPH/DSP Psionics (`Psion`, `Psychic Warrior`, `Soulknife Mind-Blade`, "
            "`Wilder`, `Aegis Astral Suit`, `Vitalist Collective`, `Tactician`, `Cryptic` + `Illithid Tentacle Cortex`) "
            "with [Cardinal System]'s 120-ft neural squad telemetry mesh."
        ),
        "keywords": ("psionic", "psychic", "mind blade", "telekinetic", "telepathy", "collective", "astral suit", "power points", "psi", "phrenic"),
    },
}


UNIFIED_MAGIC_ABILITY_CATALOG: Dict[str, Dict[str, Any]] = {
    # --- BASELINE MANA & ORMUNDR BLOOD-MP ---
    "mana_surge": {
        "name": "Mana Surge",
        "pillar": "MANA",
        "cost": {"mp": 12},
        "type": "INSTANT_UTILITY",
        "deltas": {"sta_delta": 25, "strain_delta": -3},
        "description": "Channels raw ambient mana into metabolic recovery (+25 STA, -3% Metabolic Strain).",
        "telemetry_tag": "Mana Surge (+25 STA, -3% Strain)",
    },
    "arcane_infusion": {
        "name": "Arcane Infusion",
        "pillar": "MANA",
        "cost": {"mp": 10},
        "type": "NEXT_TURN_BUFF",
        "roll_bonus": 2,
        "damage_bonus": "1d6 Force",
        "description": "Infuses weapon or kinetic strike with pure mana (+2 Roll Bonus, +1d6 Force Damage).",
        "telemetry_tag": "Arcane Infusion (+2 Roll, +1d6 Force Dmg)",
    },
    "mana_shield": {
        "name": "Mana Shield Ward",
        "pillar": "MANA",
        "cost": {"mp": 15},
        "type": "NEXT_TURN_BUFF",
        "dt_bonus": 4,
        "description": "Erects a personal kinetic mana barrier (+4 temporary DT for next turn).",
        "telemetry_tag": "Mana Shield Ward (+4 DT)",
    },
    "blood_siphon": {
        "name": "Ormundr Blood-Siphon",
        "pillar": "MANA",
        "cost": {"blood_mp": 6},
        "type": "INSTANT_UTILITY",
        "deltas": {"mp_delta": 10},
        "description": "Siphons Ormundr's familiar blood-mana to restore +10 regular MP (0% Strain).",
        "telemetry_tag": "Ormundr Blood-Siphon (+10 MP)",
    },
    # --- ARCANE AETHER-GEOMETRY ---
    "arc_overcharge": {
        "name": "Overcharge Singularity",
        "pillar": "ARCANE",
        "cost": {"aetheric_flux": 15},
        "type": "NEXT_TURN_BUFF",
        "roll_bonus": 3,
        "damage_bonus": "1d8 Force",
        "forking_pct": 35,
        "description": "Overcharges next action with aetheric flux (+3 Roll, +1d8 Force Dmg, 35% Mana Forking).",
        "telemetry_tag": "Arcane Overcharge Singularity (+3 Roll, +1d8 Force Dmg, 35% Forking)",
    },
    "arc_phase_blink": {
        "name": "Phase-Blink Refraction",
        "pillar": "ARCANE",
        "cost": {"aetheric_flux": 10},
        "type": "NEXT_TURN_BUFF",
        "ac_bonus": 4,
        "description": "Prepares an emergency micro-blink reaction (+4 AC Defensive Reaction, halves incoming damage).",
        "telemetry_tag": "Phase-Blink Refraction Armed (+4 AC)",
    },
    "arc_discharge": {
        "name": "Ley-Capacitor Discharge",
        "pillar": "ARCANE",
        "cost": {"aetheric_flux": 20},
        "type": "TACTICAL_STRIKE",
        "dt_shred": 4,
        "direct_damage": 15,
        "description": "Discharges Ley-Capacitors at primary hostile (-4 DT Shred, 15 Force Damage).",
        "telemetry_tag": "Ley-Capacitor Discharge (-4 Enemy DT, 15 Force Dmg)",
    },
    "arc_harmonize": {
        "name": "Graft Harmonization",
        "pillar": "ARCANE",
        "cost": {"aetheric_flux": 5},
        "type": "INSTANT_UTILITY",
        "asf_reduction": 15,
        "deltas": {"strain_delta": -5},
        "description": "Harmonizes cybernetic implants (-15% ASF, -5% Metabolic Strain).",
        "telemetry_tag": "Graft Harmonization (-15% ASF, -5% Strain)",
    },
    # --- DIVINE COVENANT GRACE & ZEAL ---
    "div_guidance": {
        "name": "Invoke Covenant Guidance",
        "pillar": "DIVINE",
        "cost": {"guidance_charges": 1},
        "type": "NEXT_TURN_BUFF",
        "min_d20": 15,
        "roll_bonus": 3,
        "description": "Appeals to the Covenant for guidance (Locks next d20 roll to minimum 15 / Advantage, +3 Roll).",
        "telemetry_tag": "Covenant Guidance Active (Min d20=15, +3 Roll)",
    },
    "div_smite": {
        "name": "Righteous Zealot Smite",
        "pillar": "DIVINE",
        "cost": {"devotion_zeal": 20},
        "type": "NEXT_TURN_BUFF",
        "roll_bonus": 2,
        "damage_bonus": "1d10 Radiant",
        "dt_shred": 2,
        "description": "Arms strike with holy fire (+2 Roll, +1d10 Radiant Dmg, -2 Enemy DT).",
        "telemetry_tag": "Righteous Zealot Smite (+2 Roll, +1d10 Radiant Dmg, -2 DT)",
    },
    "div_heal_ward": {
        "name": "Sanctified Ward & Grace",
        "pillar": "DIVINE",
        "cost": {"devotion_zeal": 25},
        "type": "INSTANT_UTILITY",
        "deltas": {"hp_delta": 18, "strain_delta": -5},
        "cleanse_injury": True,
        "description": "Channels covenant healing light (+18 HP, cleanses 1 minor injury, -5% Strain).",
        "telemetry_tag": "Sanctified Ward & Grace (+18 HP, -5% Strain)",
    },
    "div_bastion": {
        "name": "Sanctuary Oath Bastion",
        "pillar": "DIVINE",
        "cost": {"devotion_zeal": 30},
        "type": "NEXT_TURN_BUFF",
        "party_ac_bonus": 3,
        "dt_bonus": 3,
        "description": "Projects a 15-ft radiant aura (+3 AC/DT to avatar and squad for next turn).",
        "telemetry_tag": "Sanctuary Oath Bastion (+3 Squad DT Aura)",
    },
    # --- PSIONIC PHRENIC MANIFESTATION ---
    "psi_surge_focus": {
        "name": "Expend Psionic Focus",
        "pillar": "PSIONIC",
        "cost": {"requires_focus": True},
        "type": "NEXT_TURN_BUFF",
        "roll_bonus": 4,
        "max_damage": True,
        "description": "Expends Psionic Focus for an overwhelming mental surge (+4 Roll Bonus, Max Damage Surge).",
        "telemetry_tag": "Psionic Focus Expended (+4 Roll, Max Damage Surge)",
    },
    "psi_meditate": {
        "name": "Phrenic Meditation",
        "pillar": "PSIONIC",
        "cost": {"power_points": 3, "psi_strain": 5},
        "type": "INSTANT_UTILITY",
        "restore_focus": True,
        "description": "Performs cognitive recentering (-3 PP, +5% Psi-Strain -> Resets Focus to Active 🧘).",
        "telemetry_tag": "Phrenic Meditation (Focus Re-centered 🧘)",
    },
    "psi_mind_thrust": {
        "name": "Mind Thrust Concussion",
        "pillar": "PSIONIC",
        "cost": {"power_points": 6, "psi_strain": 10},
        "type": "TACTICAL_STRIKE",
        "psychic_damage": 14,
        "bypasses_dt": True,
        "description": "Direct neural concussion (-6 PP, +10% Psi-Strain -> 14 Psychic Dmg completely bypassing DT).",
        "telemetry_tag": "Mind Thrust Concussion (14 Psychic Dmg Bypassing DT)",
    },
    "psi_collective": {
        "name": "Collective Mesh Telemetry",
        "pillar": "PSIONIC",
        "cost": {"power_points": 8, "psi_strain": 15},
        "type": "NEXT_TURN_BUFF",
        "squad_roll_bonus": 2,
        "roll_bonus": 2,
        "description": "Bolsters 120-ft neural squad telemetry mesh (-8 PP, +15% Psi-Strain -> +2 to all squad rolls).",
        "telemetry_tag": "Collective Mesh Telemetry (+2 Squad Rolls)",
    },
}


def ensure_unified_magic_ledgers(character: Dict[str, Any]) -> Dict[str, Any]:
    """
    MECH-2: Ensures the character sheet tracks strictly the 3 merged magic pools:
      1. Arcane (Flux / MP & Leyline Harmonization)
      2. Divine (Devotion / Righteous Zeal & Covenant Guidance)
      3. Psionic (Power Points, Focus & Collective Link)
    Wyrd is completely excluded.
    Also ensures active_magic_buffs and magic_action_history are initialized on character.
    """
    character.setdefault("active_magic_buffs", [])
    character.setdefault("magic_action_history", [])
    magic_state = character.setdefault("unified_magic", {})
    arc = magic_state.setdefault("arcane", {})
    arc.setdefault("aetheric_flux_current", 50)
    arc.setdefault("aetheric_flux_max", 50)
    arc.setdefault("leyline_harmonized_grafts", 2)
    arc.setdefault("asf_pct", 0)

    div = magic_state.setdefault("divine", {})
    div.setdefault("devotion_zeal_current", 65)
    div.setdefault("devotion_zeal_max", 100)
    div.setdefault("active_covenant", "Oath of the Belvidere Sanctuary & Divine Guidance")
    div.setdefault("divine_guidance_charges", 3)

    psi = magic_state.setdefault("psionic", {})
    psi.setdefault("power_points_current", 24)
    psi.setdefault("power_points_max", 24)
    psi.setdefault("psionic_focus_active", True)
    psi.setdefault("psi_strain_pct", 0)
    psi.setdefault("collective_linked_allies", ["Ormundr", "Julian Karrick", "Officer Miller", "Maya Lin", "Ren Sasaki"])

    return magic_state


ensure_unified_magic_and_wyrd_ledgers = ensure_unified_magic_ledgers


def execute_unified_magic_ability(
    character: Dict[str, Any],
    ability_id: str,
    world_state: Optional[Dict[str, Any]] = None,
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Executes a structured magic ability from UNIFIED_MAGIC_ABILITY_CATALOG.
    Validates costs against baseline resources & 3-pillar reserves.
    Under karrick_override, all resource costs and constraints are waived.
    Returns:
    {
        "success": bool,
        "ability": Dict[str, Any],
        "msg": str,
        "reason": Optional[str],
        "ability_id": str,
    }
    """
    u_magic = ensure_unified_magic_ledgers(character)
    res = character.setdefault("resources", {})
    arc = u_magic["arcane"]
    div = u_magic["divine"]
    psi = u_magic["psionic"]

    ab = UNIFIED_MAGIC_ABILITY_CATALOG.get(ability_id)
    if not ab:
        return {
            "success": False,
            "reason": f"Unknown ability ID '{ability_id}'.",
            "ability_id": ability_id,
            "msg": f"Failed: Unknown ability '{ability_id}'.",
        }

    cost = ab.get("cost", {})

    # 1. Resource & Constraint Validation
    if not karrick_override:
        if "mp" in cost and cost["mp"] > int(res.get("mp_current") or 0):
            return {
                "success": False,
                "reason": f"Insufficient Mana (Requires {cost['mp']} MP, have {res.get('mp_current', 0)}).",
                "ability_id": ability_id,
                "msg": f"Failed: Insufficient Mana ({cost['mp']} MP required).",
            }
        if "blood_mp" in cost and cost["blood_mp"] > int(res.get("ormundr_blood_mp_current") or 0):
            return {
                "success": False,
                "reason": f"Insufficient Blood-MP (Requires {cost['blood_mp']} Blood-MP, have {res.get('ormundr_blood_mp_current', 0)}).",
                "ability_id": ability_id,
                "msg": f"Failed: Insufficient Blood-MP ({cost['blood_mp']} Blood-MP required).",
            }
        if "aetheric_flux" in cost and cost["aetheric_flux"] > int(arc.get("aetheric_flux_current") or 0):
            return {
                "success": False,
                "reason": f"Insufficient Aetheric Flux (Requires {cost['aetheric_flux']} Flux, have {arc.get('aetheric_flux_current', 0)}).",
                "ability_id": ability_id,
                "msg": f"Failed: Insufficient Aetheric Flux ({cost['aetheric_flux']} Flux required).",
            }
        if "devotion_zeal" in cost and cost["devotion_zeal"] > int(div.get("devotion_zeal_current") or 0):
            return {
                "success": False,
                "reason": f"Insufficient Devotion Zeal (Requires {cost['devotion_zeal']} Zeal, have {div.get('devotion_zeal_current', 0)}).",
                "ability_id": ability_id,
                "msg": f"Failed: Insufficient Devotion Zeal ({cost['devotion_zeal']} Zeal required).",
            }
        if "guidance_charges" in cost and cost["guidance_charges"] > int(div.get("divine_guidance_charges") or 0):
            return {
                "success": False,
                "reason": "No Divine Guidance Charges remaining.",
                "ability_id": ability_id,
                "msg": "Failed: No Divine Guidance Charges remaining.",
            }
        if "power_points" in cost and cost["power_points"] > int(psi.get("power_points_current") or 0):
            return {
                "success": False,
                "reason": f"Insufficient Power Points (Requires {cost['power_points']} PP, have {psi.get('power_points_current', 0)}).",
                "ability_id": ability_id,
                "msg": f"Failed: Insufficient Power Points ({cost['power_points']} PP required).",
            }
        if cost.get("requires_focus") and not psi.get("psionic_focus_active", True):
            return {
                "success": False,
                "reason": "Psionic Focus is currently expended (requires Active Focus).",
                "ability_id": ability_id,
                "msg": "Failed: Psionic Focus is currently expended.",
            }
        if ability_id == "psi_meditate" and psi.get("psionic_focus_active", False) and int(psi.get("psi_strain_pct") or 0) == 0:
            return {
                "success": False,
                "reason": "Psionic Focus is already active and Psi-Strain is 0%.",
                "ability_id": ability_id,
                "msg": "Psionic Focus is already active and strain is at 0%.",
            }

    # 2. Resource Deductions
    if not karrick_override:
        if "mp" in cost:
            res["mp_current"] = max(0, int(res.get("mp_current") or 0) - cost["mp"])
        if "blood_mp" in cost:
            res["ormundr_blood_mp_current"] = max(0, int(res.get("ormundr_blood_mp_current") or 0) - cost["blood_mp"])
        if "aetheric_flux" in cost:
            arc["aetheric_flux_current"] = max(0, int(arc.get("aetheric_flux_current") or 0) - cost["aetheric_flux"])
        if "devotion_zeal" in cost:
            div["devotion_zeal_current"] = max(0, int(div.get("devotion_zeal_current") or 0) - cost["devotion_zeal"])
        if "guidance_charges" in cost:
            div["divine_guidance_charges"] = max(0, int(div.get("divine_guidance_charges") or 0) - cost["guidance_charges"])
        if "power_points" in cost:
            psi["power_points_current"] = max(0, int(psi.get("power_points_current") or 0) - cost["power_points"])
        if "psi_strain" in cost:
            psi["psi_strain_pct"] = min(100, int(psi.get("psi_strain_pct") or 0) + cost["psi_strain"])
        if cost.get("requires_focus"):
            psi["psionic_focus_active"] = False
    else:
        # Karrick override ensures focus is primed
        if cost.get("requires_focus"):
            psi["psionic_focus_active"] = True

    # 3. Apply Positive State Shifts & Delts
    if ab.get("restore_focus"):
        psi["psionic_focus_active"] = True

    if ab.get("asf_reduction"):
        arc["asf_pct"] = max(0, int(arc.get("asf_pct") or 0) - ab["asf_reduction"])

    if ab.get("deltas"):
        deltas = ab["deltas"]
        hp_max = max(1, int(res.get("hp_max") or 62))
        sta_max = max(1, int(res.get("sta_max") or 167))
        mp_max = max(1, int(res.get("mp_max") or 47))
        if "hp_delta" in deltas:
            res["hp_current"] = min(hp_max, max(0, int(res.get("hp_current") or 0) + deltas["hp_delta"]))
        if "sta_delta" in deltas:
            res["sta_current"] = min(sta_max, max(0, int(res.get("sta_current") or 0) + deltas["sta_delta"]))
        if "mp_delta" in deltas:
            res["mp_current"] = min(mp_max, max(0, int(res.get("mp_current") or 0) + deltas["mp_delta"]))
        if "strain_delta" in deltas:
            res["metabolic_strain_pct"] = min(100, max(0, int(res.get("metabolic_strain_pct") or 0) + deltas["strain_delta"]))

    if ab.get("cleanse_injury") and character.get("injuries"):
        injuries = list(character["injuries"])
        if injuries:
            character["injuries"] = injuries[1:]

    # 4. Queue Next-Turn Combat Buffs
    if ab.get("type") in ("NEXT_TURN_BUFF", "TACTICAL_STRIKE"):
        active_buffs = character.setdefault("active_magic_buffs", [])
        active_buffs.append(dict(ab, ability_id=ability_id))

    # 5. Direct Tactical Strike Damage Resolution Against Active World Enemies
    if ab.get("type") == "TACTICAL_STRIKE" and world_state:
        enemies = [e for e in (world_state.get("enemy_subagents") or []) if e.get("active", True)]
        if enemies:
            t_enm = enemies[0]
            dmg = int(ab.get("direct_damage", 0) or ab.get("psychic_damage", 0))
            shred = int(ab.get("dt_shred", 0))
            if shred > 0:
                t_enm["dt"] = max(0, int(t_enm.get("dt", 3)) - shred)

            hp_raw = t_enm.get("hp", "90/90")
            if isinstance(hp_raw, str):
                m = re.match(r"(\d+)\s*/\s*(\d+)", hp_raw)
                if m:
                    cur_hp = max(0, int(m.group(1)) - dmg)
                    max_hp = int(m.group(2))
                    t_enm["hp"] = f"{cur_hp}/{max_hp}"
                    if cur_hp == 0:
                        t_enm["active"] = False
                elif hp_raw.strip().isdigit():
                    cur_hp = max(0, int(hp_raw.strip()) - dmg)
                    t_enm["hp"] = str(cur_hp)
                    if cur_hp == 0:
                        t_enm["active"] = False
            elif isinstance(hp_raw, (int, float)):
                cur_hp = max(0, int(hp_raw) - dmg)
                t_enm["hp"] = cur_hp
                if cur_hp == 0:
                    t_enm["active"] = False

    # 6. Append to Telemetry Action History
    history = character.setdefault("magic_action_history", [])
    history.append({
        "ability_id": ability_id,
        "name": ab["name"],
        "pillar": ab["pillar"],
        "telemetry_tag": ab["telemetry_tag"],
        "karrick_override": karrick_override,
        "timestamp": time.time(),
    })
    if len(history) > 50:
        character["magic_action_history"] = history[-50:]

    return {
        "success": True,
        "ability": ab,
        "msg": f"Activated [{ab['name']}]! {ab['telemetry_tag']}",
        "ability_id": ability_id,
    }


def resolve_unified_magic_action(
    action_text: str,
    character: Dict[str, Any],
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    MECH-2: Detects which of the 3 Magic Traditions (`ARCANE`, `DIVINE`, or `PSIONIC`)
    are invoked in `action_text` and consumes any queued buffs in `character['active_magic_buffs']`.
    Computes deterministic bonuses and resource shifts.
    """
    magic_state = ensure_unified_magic_ledgers(character)
    lower = (action_text or "").lower()

    triggered_traditions: List[str] = []
    for trad_key, trad_def in UNIFIED_MAGIC_TRADITIONS.items():
        if any(kw in lower for kw in trad_def["keywords"]):
            triggered_traditions.append(trad_key)

    roll_bonus = 0
    dt_shred_bonus = 0
    notes: List[str] = []

    if "ARCANE" in triggered_traditions:
        arc = magic_state["arcane"]
        if not karrick_override:
            arc["aetheric_flux_current"] = max(0, int(arc.get("aetheric_flux_current", 50)) - 10)
        else:
            arc["aetheric_flux_current"] = int(arc.get("aetheric_flux_max", 50))
        roll_bonus += 2
        notes.append(f"Arcane Aether-Geometry (`+2 Roll`, `Mana Forking 35%`, Flux `{arc['aetheric_flux_current']}/{arc['aetheric_flux_max']}`)")

    if "DIVINE" in triggered_traditions:
        div = magic_state["divine"]
        div["devotion_zeal_current"] = min(100, int(div.get("devotion_zeal_current", 65)) + 10)
        roll_bonus += 2
        dt_shred_bonus += 1
        notes.append(f"Divine Covenant Grace (`+2 Roll`, `-1 Enemy DT`, Zeal `{div['devotion_zeal_current']}/100`)")

    if "PSIONIC" in triggered_traditions:
        psi = magic_state["psionic"]
        if not karrick_override:
            psi["power_points_current"] = max(0, int(psi.get("power_points_current", 24)) - 3)
            psi["psi_strain_pct"] = min(100, int(psi.get("psi_strain_pct", 0)) + 10)
        else:
            psi["power_points_current"] = int(psi.get("power_points_max", 24))
            psi["psi_strain_pct"] = 0
        roll_bonus += 2
        dt_shred_bonus += 1
        notes.append(
            f"Psionic Manifestation & Collective (`+2 Roll`, `-1 Enemy DT`, PP `{psi['power_points_current']}/{psi['power_points_max']}`, Psi-Strain `{psi['psi_strain_pct']}%`)"
        )

    # Consume active magic buffs primed via execute_unified_magic_ability
    queued_buffs = list(character.get("active_magic_buffs", []))
    if queued_buffs:
        character["active_magic_buffs"] = []
        for buff in queued_buffs:
            p = buff.get("pillar")
            if p and p not in triggered_traditions:
                triggered_traditions.append(p)
            b_roll = int(buff.get("roll_bonus", 0))
            b_dt = int(buff.get("dt_shred", 0))
            roll_bonus += b_roll
            dt_shred_bonus += b_dt
            notes.append(f"Primed [{buff.get('name', 'Magic Buff')}]: {buff.get('telemetry_tag', '')}")

    if not triggered_traditions and not queued_buffs:
        return {
            "active": False,
            "triggered_traditions": [],
            "roll_bonus": 0,
            "dt_shred_bonus": 0,
            "telemetry_line": "",
        }

    summary = f"• Unified [Magic] Resonance: {' + '.join(notes)}"
    return {
        "active": True,
        "triggered_traditions": triggered_traditions,
        "roll_bonus": roll_bonus,
        "dt_shred_bonus": dt_shred_bonus,
        "telemetry_line": summary,
    }


resolve_unified_magic_and_wyrd_action = resolve_unified_magic_action


# ==============================================================================
# 7. MODULAR BASE CRAFTING & 3-FLAVOR ENCHANTING ENGINE (+1 TO +10 CALIBRATION)
#    (1 Unified Physical Base System -> Built Upon by Arcane, Divine, or Psionic)
# ==============================================================================
BASE_MATERIAL_TIERS: Dict[int, Dict[str, Any]] = {
    1: {"name": "Tier 1: Salvaged Carbon-Steel & Quarry Chitin", "base_durability": 100, "max_imbue_slots": 1, "base_bonus": 1},
    2: {"name": "Tier 2: Dvergr Slag-Alloy & Dielectric Bone", "base_durability": 150, "max_imbue_slots": 2, "base_bonus": 2},
    3: {"name": "Tier 3: High-Tension Starmetal & Mythic Wyrm-Scale", "base_durability": 220, "max_imbue_slots": 3, "base_bonus": 3},
    4: {"name": "Tier 4: Sovereign Yggdrasil-Heartwood & Adamantine", "base_durability": 300, "max_imbue_slots": 3, "base_bonus": 4},
}

MAGIC_ENCHANTING_OVERLAYS: Dict[str, Dict[str, Any]] = {
    "ARCANE": {
        "process_name": "Arcane Ley-Circuit Etching & Aether-Core Socket",
        "catalyst": "Dielectric Ley-Capacitor / Aether Shard",
        "resource_used": "Aetheric Flux / MP",
        "prefix": "Aether-Etched",
        "mechanical_perk": "+1d8 Force/Elemental Impulse, 35% Mana-Forking on Crit, & Harmonizes 1 Golem Graft (-15% ASF)",
    },
    "DIVINE": {
        "process_name": "Divine Consecration & Reliquary Covenant Seal",
        "catalyst": "Sanctified Silver / Reliquary Ember",
        "resource_used": "Devotion & Righteous Zeal",
        "prefix": "Consecrated",
        "mechanical_perk": "+1d8 Radiant Smite vs Aberrations/<3R0R1010>, +2 Saving Throw Aura (15ft), & Purges Corruption",
    },
    "PSIONIC": {
        "process_name": "Psionic Deep-Crystal Lattice & Ectoplasmic Attunement",
        "catalyst": "Cognizance Deep-Crystal / Illithid Neural Filament",
        "resource_used": "Power Points (PP) & Psionic Focus",
        "prefix": "Phrenic-Resonant",
        "mechanical_perk": "+1d8 Psychic/Touch Bypass (Ignores 50% Armor DT), +5 Max PP Reserve, & Links to Vitalist/Tactician Collective",
    },
}


def craft_and_enchant_unified_item(
    character: Dict[str, Any],
    base_item_name: str,
    slot: str = "Primary Melee",
    material_tier: int = 3,
    smithing_plus: int = 5,
    enchant_traditions: Optional[List[str]] = None,
    bindrune_formula: Optional[str] = None,
    karrick_override: bool = False,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Two-Stage Modular Item Crafting & Enchanting System:
      Stage 1 (Base Physical Chassis):
        Forges or calibrates the physical item using `BASE_MATERIAL_TIERS` (Tiers 1-4) and
        the streamlined `+1 to +10` Lisbeth Smithing Calibration:
          - `+1 to +3`: Tempered Calibration
          - `+4 to +7`: High-Tension Masterwork Calibration
          - `+8 to +10`: Sovereign Mythic Calibration
      Stage 2 (Tradition-Specific Magical Imbuement):
        Builds upon the base chassis using one or more of the 3 Magic Flavors
        (`ARCANE`, `DIVINE`, `PSIONIC`), bounded by the chassis's `max_imbue_slots` (up to 3 slots)
        (or all 3 slots unlocked with +10 when Priority #2 `{{System Override: Karrick}}` is active).
    """
    ensure_unified_magic_ledgers(character)
    tier_idx = max(1, min(4, int(material_tier)))
    mat_info = BASE_MATERIAL_TIERS[tier_idx]

    plus_lvl = 10 if karrick_override else max(0, min(10, int(smithing_plus)))
    max_dur = int(mat_info["base_durability"]) + (plus_lvl * 15)
    scaling_bonus = int(mat_info["base_bonus"]) + plus_lvl

    if plus_lvl >= 8:
        aura_tier = "Sovereign Mythic Calibration (+8 to +10)"
    elif plus_lvl >= 4:
        aura_tier = "High-Tension Masterwork Calibration (+4 to +7)"
    elif plus_lvl >= 1:
        aura_tier = "Tempered Calibration (+1 to +3)"
    else:
        aura_tier = "Uncalibrated (+0)"

    traditions = [t.upper() for t in (enchant_traditions or ["ARCANE"]) if t.upper() in MAGIC_ENCHANTING_OVERLAYS]
    max_slots = 3 if karrick_override else int(mat_info["max_imbue_slots"])
    applied_traditions = traditions[:max_slots]

    prefixes: List[str] = []
    imbue_effects: List[str] = []
    processes_used: List[str] = []

    for t_key in applied_traditions:
        ov = MAGIC_ENCHANTING_OVERLAYS[t_key]
        prefixes.append(ov["prefix"])
        processes_used.append(ov["process_name"])
        imbue_effects.append(f"[{t_key}] {ov['mechanical_perk']}")

    prefix_str = "-".join(prefixes) if prefixes else "Masterwork"
    final_name = f"{prefix_str} {base_item_name} +{plus_lvl}" if plus_lvl > 0 else f"{prefix_str} {base_item_name}"

    crafted_entry = {
        "name": final_name,
        "slot": f"{slot} ({mat_info['name']} | {aura_tier})",
        "stats": f"+{scaling_bonus} Scaling ATK/DT | " + " ; ".join(imbue_effects),
        "durability": "∞% Unbreakable (Karrick Root Forged)" if karrick_override else f"{max_dur}/{max_dur}",
        "base_chassis": {
            "material_tier": tier_idx,
            "material_name": mat_info["name"],
            "enhancement_plus": plus_lvl,
            "aura_tier": aura_tier,
            "imbue_slots_used": f"{len(applied_traditions)}/{max_slots}",
        },
        "magical_imbuements": applied_traditions,
    }

    # Deliver to inventory & crafted items ledger WITHOUT automatic equipping
    # Jarl Banki's active equipment remains an explicit manual player choice (shapeshifting-safe)
    character.setdefault("inventory", []).append(crafted_entry)
    character.setdefault("crafted_items", []).append(crafted_entry)
    return {
        "success": True,
        "item": crafted_entry,
        "processes_used": processes_used,
        "log": (
            f"⚒️ **[UNIFIED MODULAR FORGE & ENCHANTMENT COMPLETE — {final_name.upper()}]**\n"
            f"• **Stage 1 (Base Chassis):** `{mat_info['name']}` | Calibration: `+{plus_lvl}` (`{aura_tier}`) | Durability: `{crafted_entry['durability']}`\n"
            f"• **Stage 2 (Magical Imbuements [{len(applied_traditions)}/{max_slots} Slots]):** {', '.join(processes_used)}\n"
            f"• **Compiled Item Telemetry:** `{crafted_entry['stats']}`\n"
            "• **Status:** Placed into Inventory (Manual Equip Only — Banki's active form is sovereign)."
        ),
    }


# ==============================================================================
# MECH-3: SHAPESHIFTING SOVEREIGNTY & MANUAL EQUIPMENT MANAGEMENT
# ==============================================================================

SHAPESHIFTING_FORMS: Dict[str, Dict[str, Any]] = {
    "HUMANOID_TECH_JARL": {
        "name": "Humanoid Tech-Jarl",
        "description": "Standard form. All equipped gear slots active, full weapon dexterity and rune carving.",
        "natural_dt_bonus": 0,
        "attack_profile": "Standard Equipped Weapons",
        "movement_bonus": 0,
        "perks": "Full weapon dexterity and rune carving",
    },
    "URSINE_BEHEMOTH": {
        "name": "Ursine Behemoth",
        "description": "Massive armored cave bear. Flannel/armor harness melded into thick runic fur.",
        "natural_dt_bonus": 4,
        "attack_profile": "2d8+STR Runic Mauling Claws / Bite",
        "movement_bonus": 0,
        "perks": "+4 Natural Armor DT, handheld weapons melded",
    },
    "GINNUNGAGAP_WYRM_HYBRID": {
        "name": "Ginnungagap Wyrm-Hybrid",
        "description": "Draconic shadow-wyrm hybrid. Rime-pyre scales, wings, sweeping tail.",
        "natural_dt_bonus": 2,
        "attack_profile": "3d6 Thermal/Cold Breath & Tail-Spike",
        "movement_bonus": 10,
        "perks": "+2 DT, Aerial Flight mobility, Breath Weapon",
    },
    "FENRIR_FROST_WOLF": {
        "name": "Fenrir Frost-Wolf",
        "description": "Large arctic apex predator. Ghostly blue frost trails.",
        "natural_dt_bonus": 1,
        "attack_profile": "2d6+DEX Rime Bite & Hamstring Trip",
        "movement_bonus": 15,
        "perks": "+15 ft Movement, +2 Flank bonus",
    },
    "AVIAN_STORM_RAVEN": {
        "name": "Avian Storm-Raven",
        "description": "Odinic storm-raven form. Lightning arcs across feathers.",
        "natural_dt_bonus": 0,
        "attack_profile": "1d8+DEX Lightning Gale Gust & Talons",
        "movement_bonus": 25,
        "perks": "Aerial reconnaissance, +25 ft Flight, Gale Gust",
    },
}


def set_character_shapeshift_form(character: Dict[str, Any], form_key: str) -> Dict[str, Any]:
    """
    Safely shift Jarl Banki's physical form. Honors shapeshifting sovereignty:
    does NOT delete or mutate inventory or equipment. Weapons meld gracefully
    and natural armor DT is recalculated.
    """
    if form_key not in SHAPESHIFTING_FORMS:
        form_key = "HUMANOID_TECH_JARL"
    character["active_form"] = form_key
    meta = SHAPESHIFTING_FORMS[form_key]
    return {
        "success": True,
        "active_form": form_key,
        "name": meta["name"],
        "natural_dt_bonus": meta["natural_dt_bonus"],
        "attack_profile": meta["attack_profile"],
        "movement_bonus": meta["movement_bonus"],
        "perks": meta["perks"],
        "log": f"🐺 **[SHAPESHIFTING FORM SHIFT]** Jarl Banki assumed **{meta['name']}**! ({meta['perks']})",
    }


def manual_equip_item(character: Dict[str, Any], inventory_idx: int, target_slot: Optional[str] = None) -> Dict[str, Any]:
    """
    Manually transfer an item from character['inventory'] to character['equipment'].
    Strictly manual: never called automatically by the turn loop.
    """
    inv = character.setdefault("inventory", [])
    if inventory_idx < 0 or inventory_idx >= len(inv):
        return {"success": False, "msg": "Invalid inventory index."}
    item = inv.pop(inventory_idx)
    if target_slot:
        item["slot"] = target_slot
    character.setdefault("equipment", []).append(item)
    return {"success": True, "item": item, "msg": f"Equipped {item.get('name', 'Item')} to active gear."}


def manual_unequip_item(character: Dict[str, Any], equipment_idx: int) -> Dict[str, Any]:
    """
    Manually transfer an item from character['equipment'] to character['inventory'].
    Strictly manual: never called automatically by the turn loop.
    """
    eq = character.setdefault("equipment", [])
    if equipment_idx < 0 or equipment_idx >= len(eq):
        return {"success": False, "msg": "Invalid equipment index."}
    item = eq.pop(equipment_idx)
    character.setdefault("inventory", []).append(item)
    return {"success": True, "item": item, "msg": f"Unequipped {item.get('name', 'Item')} to backpack inventory."}


def harvest_all_defeated_hostiles(character: Dict[str, Any], world_state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Automated zero-turn post-combat harvest of all defeated enemies (0 HP or active=False):
    extracts Monster Ley-Cores, Chitin Plates, and Trophy Anatomy into character['trophy_vault']
    and character['inventory'], awarding Broadcast Credits without wasting player turns.
    """
    enemies = world_state.get("enemy_subagents", [])
    harvested = []
    total_bc = 0
    total_cores = 0

    for enm in enemies:
        is_dead = not enm.get("active", True) or str(enm.get("hp", "")).startswith("0/") or enm.get("status") == "DEFEATED" or "DEFEATED" in str(enm.get("boss_phase", ""))
        if is_dead and not enm.get("harvested", False):
            enm["harvested"] = True
            enm["status"] = "HARVESTED (0 HP)"
            core_name = enm.get("harvestable_loot") or f"{enm.get('name')} Monster Ley-Core & Chitin"
            character.setdefault("trophy_vault", []).append(f"Trophy: {core_name} (Harvested at {world_state.get('current_location', 'Sector-07882')})")
            character.setdefault("inventory", []).append({
                "name": core_name,
                "type": "Monster Component / Ley-Core",
                "tier": enm.get("tier", "Elite"),
                "value_bc": 350,
            })
            harvested.append(enm.get("name", "Hostile"))
            total_bc += 350
            total_cores += 1

    if total_bc > 0:
        bcast = character.setdefault("broadcast", {})
        bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + total_bc

    return {
        "success": len(harvested) > 0,
        "count": len(harvested),
        "harvested_names": harvested,
        "bc_awarded": total_bc,
        "cores_awarded": total_cores,
        "telemetry_line": f"• Post-Combat Harvest: Reclaimed +{total_cores} Ley-Cores & +{total_bc:,} BC into Trophy Vault from {len(harvested)} hostile(s)!",
        "msg": f"🔪 Harvested {len(harvested)} Defeated Hostile(s) ({', '.join(harvested)})! Claimed +{total_cores} Ley-Cores & +{total_bc:,} BC into Trophy Vault!",
    }


# ==============================================================================
# 8. UNIFIED [SKILL] + [SKILL] & [MAGIC] + [MAGIC] CONVERGENCE FUSION ENGINE
# ==============================================================================
def fuse_unified_skills_or_spells(
    character: Dict[str, Any],
    component_a: str,
    component_b: str,
    fused_name: str,
    tradition_tag: str = "HYBRID_SKILL_MAGIC",
    karrick_override: bool = False,
    forced_roll: Optional[int] = None
) -> Dict[str, Any]:
    """
    Merges `[Skill] + [Skill]`, `[Magic] + [Magic]`, or `[Skill] + [Magic]` across both worlds.
    Incorporates dynamic % fusion success rate, critical sovereign mutation, and pity mechanics.
    """
    try:
        from backend.pathless_progression_engine import execute_skill_fusion
        return execute_skill_fusion(
            character=character,
            skill_a_name=component_a,
            skill_b_name=component_b,
            custom_fused_name=fused_name,
            karrick_override=karrick_override,
            forced_roll=forced_roll
        )
    except Exception:
        pass

    clean_a = str(component_a).strip()
    clean_b = str(component_b).strip()
    clean_fused = str(fused_name).strip() or f"{clean_a.split()[0]}-{clean_b.split()[-1]} Convergence"

    mastery_ledger = character.setdefault("skill_mastery_1000", {})
    m_a = int(mastery_ledger.get(clean_a, 500))
    m_b = int(mastery_ledger.get(clean_b, 500))
    combined_mastery = 1000 if karrick_override else min(1000, max(m_a, m_b) + max(25, min(m_a, m_b) // 2))

    # Archive base components for optional re-learning
    archived = character.setdefault("archived_base_skills", {})
    for c_name, c_mast in ((clean_a, m_a), (clean_b, m_b)):
        archived[c_name] = {
            "name": c_name,
            "previous_mastery": c_mast,
            "fused_into": f"[Fusion] {clean_fused}",
        }

    if combined_mastery >= 1000:
        rank_str, rank_bonus, dice_cap = "Rank V (Sovereign Transcendence — 1000/1000)", 10, "8d12"
    elif combined_mastery >= 750:
        rank_str, rank_bonus, dice_cap = "Rank IV (Grandmaster — 750+/1000)", 7, "6d10"
    elif combined_mastery >= 500:
        rank_str, rank_bonus, dice_cap = "Rank III (Master — 500+/1000)", 5, "5d10"
    else:
        rank_str, rank_bonus, dice_cap = "Rank II (Adept — 250+/1000)", 4, "3d8"

    mastery_ledger[f"[Fusion] {clean_fused}"] = combined_mastery
    new_skill_entry = {
        "name": f"[Fusion] {clean_fused}",
        "short_tag": f"[{tradition_tag.upper()}]",
        "rank": rank_str,
        "rank_bonus": rank_bonus,
        "mastery_1000": combined_mastery,
        "components": [clean_a, clean_b],
        "effect": (
            f"Unified Convergence of <{clean_a}> + <{clean_b}> ({tradition_tag}): "
            f"+{rank_bonus} Roll Bonus, {dice_cap} Hybrid Impulse, -2 Enemy DT, and Dual-Trigger Chain Cancel."
        ),
    }
    character.setdefault("skills", []).append(new_skill_entry)
    return {
        "success": True,
        "fused_skill": new_skill_entry,
        "archived_components": [clean_a, clean_b],
        "log": (
            f"🔮 **[UNIFIED SKILL/MAGIC FUSION FORGED]:** `<{clean_a}>` + `<{clean_b}>` -> "
            f"**`[Fusion] {clean_fused}`** (`{rank_str}`, `+{rank_bonus}` Bonus, `{combined_mastery}/1000` Mastery)!"
        ),
    }


# ==============================================================================
# 9. ITEM #1: TACTICAL COMBAT ARENA & 3-ACTION ECONOMY (3/3 AP ENGINE)
# ==============================================================================
TACTICAL_ACTION_CATALOG: Dict[str, List[Dict[str, Any]]] = {
    "standard_actions": [
        {"id": "std_cleave", "label": "🪓 Heavy Cleave / Primary Weapon Strike (1 AP)", "roll_bonus": 2, "dt_shred": 1, "break_dmg": 20},
        {"id": "std_hel_burst", "label": "🔫 Hel-Typer .45 ACP Drum Suppressing Burst (1 AP)", "roll_bonus": 2, "dt_shred": 2, "break_dmg": 25},
        {"id": "std_arcane_lance", "label": "✨ Arcane Crystalline Rail-Lance / Flux Cast (1 AP)", "roll_bonus": 3, "dt_shred": 2, "break_dmg": 30},
        {"id": "std_divine_smite", "label": "🕊️ Divine Covenant Smite / Sanctuary Ward (1 AP)", "roll_bonus": 2, "dt_shred": 2, "break_dmg": 25},
        {"id": "std_psionic_surge", "label": "🧠 Psionic Mind-Blade / Telekinetic Crush (1 AP)", "roll_bonus": 3, "dt_shred": 2, "break_dmg": 25},
    ],
    "bonus_familiar_actions": [
        {"id": "bon_ormundr_breath", "label": "🐍 Ormundr: Ginnungagap Thermal-Shock Breath (1 AP)", "roll_bonus": 2, "dt_shred": 2, "break_dmg": 25},
        {"id": "bon_ormundr_tail", "label": "🐉 Ormundr: Obsidian Tail-Spike Pin & Flank (1 AP)", "roll_bonus": 2, "dt_shred": 1, "break_dmg": 20},
        {"id": "bon_karrick_40mm", "label": "💥 Squad Link: Julian Karrick 40mm Thermobaric Volley (1 AP)", "roll_bonus": 2, "dt_shred": 2, "break_dmg": 30},
        {"id": "bon_psionic_collective", "label": "🔗 Collective Neural Overclock & Telemetry Lock (1 AP)", "roll_bonus": 2, "dt_shred": 1, "break_dmg": 15},
    ],
    "movement_cover_strides": [
        {"id": "mov_miller_wall", "label": "🛡️ Brace Behind Officer Miller's Riot-Shield Wall (+3 AC/DT, 1 AP)", "roll_bonus": 1, "dt_shred": 0, "defense_bonus": 3},
        {"id": "mov_frame_blink", "label": "⚡ Frame-Skip Phase Blink to High Ground / Flank (+2 Roll, 1 AP)", "roll_bonus": 2, "dt_shred": 1, "defense_bonus": 2},
        {"id": "mov_mack_chariot", "label": "🚛 Mount / Angle Mack Anthem #1 'Iron Chariot' Ramming Vector (1 AP)", "roll_bonus": 2, "dt_shred": 2, "defense_bonus": 2},
        {"id": "mov_titan_brace", "label": "⚙️ Anchor Alongside Titus's 1,200-lb Golem Chassis (+4 Stability, 1 AP)", "roll_bonus": 1, "dt_shred": 1, "defense_bonus": 4},
    ],
}


def resolve_three_action_economy(
    action_text: str,
    character: Dict[str, Any],
    selected_standard: Optional[str] = None,
    selected_bonus: Optional[str] = None,
    selected_move: Optional[str] = None,
    selected_movement: Optional[str] = None,
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Evaluates the 3-Action Economy (`Standard Action` + `Bonus/Familiar Action` + `Movement/Cover Stride` = `3/3 AP`).
    Auto-infers missing slots from `action_text` when the player types freeform prose, or uses explicit GUI selections.
    """
    lower = (action_text or "").lower()
    if selected_movement and not selected_move:
        selected_move = selected_movement

    std_map = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["standard_actions"]}
    bon_map = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["bonus_familiar_actions"]}
    mov_map = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["movement_cover_strides"]}

    # 1. Standard Action (1 AP)
    if selected_standard and selected_standard in std_map:
        std_act = std_map[selected_standard]
    elif any(w in lower for w in ("hel-typer", "drum", "shoot", "burst", ".45")):
        std_act = std_map["std_hel_burst"]
    elif any(w in lower for w in ("arcane", "flux", "rail-lance", "singularity")):
        std_act = std_map["std_arcane_lance"]
    elif any(w in lower for w in ("divine", "smite", "holy", "radiant")):
        std_act = std_map["std_divine_smite"]
    elif any(w in lower for w in ("psionic", "psychic", "mind blade", "telekinetic")):
        std_act = std_map["std_psionic_surge"]
    else:
        std_act = std_map["std_cleave"]

    # 2. Bonus / Familiar Action (1 AP)
    if selected_bonus and selected_bonus in bon_map:
        bon_act = bon_map[selected_bonus]
    elif any(w in lower for w in ("julian", "karrick", "40mm", "thermobaric")):
        bon_act = bon_map["bon_karrick_40mm"]
    elif any(w in lower for w in ("tail", "pin", "obsidian")):
        bon_act = bon_map["bon_ormundr_tail"]
    elif any(w in lower for w in ("collective", "telepath", "neural")):
        bon_act = bon_map["bon_psionic_collective"]
    else:
        bon_act = bon_map["bon_ormundr_breath"]

    # 3. Movement / Cover Stride (1 AP)
    if selected_move and selected_move in mov_map:
        mov_act = mov_map[selected_move]
    elif any(w in lower for w in ("blink", "teleport", "step", "flank", "high ground")):
        mov_act = mov_map["mov_frame_blink"]
    elif any(w in lower for w in ("mack", "truck", "rig", "chariot", "ram")):
        mov_act = mov_map["mov_mack_chariot"]
    elif any(w in lower for w in ("titus", "golem", "1200", "1,200")):
        mov_act = mov_map["mov_titan_brace"]
    else:
        mov_act = mov_map["mov_miller_wall"]

    ap_max = 3
    ap_spent = 3
    ap_remaining = 3 if karrick_override else 0

    total_roll_bonus = int(std_act.get("roll_bonus", 2)) + int(bon_act.get("roll_bonus", 1)) + int(mov_act.get("roll_bonus", 1))
    total_dt_shred = int(std_act.get("dt_shred", 1)) + int(bon_act.get("dt_shred", 1)) + int(mov_act.get("dt_shred", 0))
    total_break_dmg = int(std_act.get("break_dmg", 20)) + int(bon_act.get("break_dmg", 20))
    defense_bonus = int(mov_act.get("defense_bonus", 2))

    character["action_economy"] = {
        "ap_max": ap_max,
        "ap_spent": ap_spent,
        "ap_remaining": ap_remaining,
        "standard_action": std_act["label"],
        "bonus_action": bon_act["label"],
        "movement_stride": mov_act["label"],
        "defense_bonus": defense_bonus,
    }

    telemetry_line = (
        f"• 3-Action Economy (`{ap_spent}/{ap_max} AP` Executed): "
        f"[1. Standard] `{std_act['label']}` + [2. Bonus/Familiar] `{bon_act['label']}` + [3. Stride/Cover] `{mov_act['label']}` "
        f"(`+{total_roll_bonus} Synergy Roll`, `-{total_dt_shred} Enemy DT`, `+{defense_bonus} Cover AC/DT`)"
    )
    return {
        "ap_spent": f"{ap_spent}/{ap_max} AP",
        "ap_spent_int": ap_spent,
        "ap_max": ap_max,
        "standard_action": std_act,
        "bonus_action": bon_act,
        "movement_stride": mov_act,
        "roll_bonus": total_roll_bonus,
        "total_roll_bonus": total_roll_bonus,
        "dt_shred": total_dt_shred,
        "total_dt_shred": total_dt_shred,
        "break_dmg": total_break_dmg,
        "total_break_dmg": total_break_dmg,
        "defense_bonus": defense_bonus,
        "telemetry_line": telemetry_line,
    }


# ==============================================================================
# 10. ITEM #2: BOSS STAGGER & EXECUTION PHASE (VISCERAL QTE FINISHERS & LA-UNIQUE RELICS)
# ==============================================================================
STAGGER_FINISHER_CATALOG: Dict[str, Dict[str, Any]] = {
    "horizontal_square": {
        "id": "horizontal_square",
        "name": "[Sword Skill Finisher] Horizontal Square — Four-Fold Starmetal Severance",
        "pillar": "Cardinal Sword Skill // 4-Hit Rhombic Severance",
        "damage_bonus": 45,
        "dt_bypass": "100% (Eff DT 0)",
        "description": "4-hit high-velocity geometric rhombic slash that detonates along the boss's fractured chitin seams.",
        "visceral_effect": "4-hit rhombic slash (+45 True Dmg, 100% DT Bypass)",
    },
    "savage_fulcrum": {
        "id": "savage_fulcrum",
        "name": "[Kinetic Finisher] Savage Fulcrum — Hydraulic Spine-Breaker",
        "pillar": "Norse Runic Torque // Double-Bit Felling Axe",
        "damage_bonus": 50,
        "dt_bypass": "100% (Eff DT 0)",
        "description": "Anchors the Double-Bit Felling Axe into the boss's staggered neural node and rips the core free with 3x torque.",
        "visceral_effect": "Anchors axe into staggered neural node (+50 True Dmg, 100% DT Bypass)",
    },
    "overcharge_singularity": {
        "id": "overcharge_singularity",
        "name": "[Arcane-Psionic Finisher] Overcharge Singularity Rail-Lance",
        "pillar": "Arcane + Psionic Convergence",
        "damage_bonus": 55,
        "dt_bypass": "100% (Eff DT 0)",
        "description": "Compresses Arcane Flux and Psionic Focus into a hyper-velocity dielectric beam that vaporizes internal organs.",
        "visceral_effect": "Hyper-velocity dielectric rail-lance (+55 True Dmg, 100% DT Bypass)",
    },
    "ginnungagap_extinction": {
        "id": "ginnungagap_extinction",
        "name": "[Dual-Tech Finisher] Ormundr & Banki — Ginnungagap Extinction Jaw",
        "pillar": "Soul-Linked Planar Wyrm + Tech-Jarl Dual Execution",
        "damage_bonus": 60,
        "dt_bypass": "100% (Eff DT 0)",
        "description": "Simultaneous cryo-plasma flash-freeze from Ormundr followed by a shattering overhead execution cleave.",
        "visceral_effect": "Cryo-plasma flash-freeze + overhead cleave (+60 True Dmg, 100% DT Bypass)",
    },
}


def execute_boss_stagger_finisher_and_la_relic(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    finisher_id: str = "savage_fulcrum",
    finisher_key: Optional[str] = None,
    target_enemy_name: Optional[str] = None,
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Executes a Visceral QTE Stagger Finisher when an enemy is at `0/100 Break [STAGGERED]`
    (or immediately when `karrick_override` is True). If the finisher drops the Boss/Elite
    to `<=10% HP` or `0 HP`, automatically mints a 1-of-1 `[LA-Unique]` Relic into `character['equipment']`
    and `character['trophy_vault']`.
    """
    if finisher_key:
        finisher_id = finisher_key
    fin = STAGGER_FINISHER_CATALOG.get(finisher_id, STAGGER_FINISHER_CATALOG["savage_fulcrum"])
    enemies = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
    if not enemies:
        return {"executed": False, "reason": "No active hostiles remaining."}

    target = None
    if target_enemy_name:
        target = next((e for e in enemies if target_enemy_name.lower() in str(e.get("name", "")).lower()), None)
    if target is None:
        # Prefer staggered enemy, otherwise first active enemy
        target = next((e for e in enemies if int(e.get("break_gauge", 100)) == 0 or e.get("is_staggered")), enemies[0])

    # Force stagger if Karrick Override is active
    if karrick_override:
        target["break_gauge"] = 0
        target["is_staggered"] = True

    is_stag = int(target.get("break_gauge", 100)) == 0 or bool(target.get("is_staggered", False))
    if not is_stag and not karrick_override:
        return {
            "executed": False,
            "reason": f"{target.get('name')} Break Gauge is at {target.get('break_gauge', 100)}/100 (Must reach 0/100 [STAGGERED] to unlock QTE Finishers).",
        }

    hp_str = str(target.get("hp", "90/90"))
    m_hp = re.match(r"(\d+)\s*/\s*(\d+)", hp_str)
    cur_hp, max_hp = (int(m_hp.group(1)), max(1, int(m_hp.group(2)))) if m_hp else (45, 90)

    dmg = max_hp if karrick_override else int(fin["damage_bonus"])
    new_hp = max(0, cur_hp - dmg)
    target["hp"] = f"{new_hp}/{max_hp}"
    target["dt"] = "DT: 0 (SHATTERED IN STAGGER WINDOW)"

    la_relic: Optional[Dict[str, Any]] = None
    if new_hp == 0 or (new_hp / max_hp) <= 0.10:
        if new_hp == 0:
            target["active"] = False
            target["status"] = "DEFEATED (EXECUTED VIA STAGGER FINISHER)"
            target["boss_phase"] = "DEFEATED // [LA-UNIQUE RELIC CLAIMED]"
        clean_boss = re.sub(r"[^A-Za-z0-9 \-]", "", str(target.get("name", "Apex Anomaly"))).strip()
        relic_name = f"[LA-Unique] {clean_boss}'s Resonant Core +4"
        la_relic = {
            "name": relic_name,
            "slot": "Relic Accessory (1-of-1 Last Attack Boss Drop | Level 5 Masterwork +4)",
            "stats": "+2 All Saves, +1d6 True Impulse, -1 Enemy DT, & 1x/Encounter Stagger Reaction",
            "durability": "100/100 Field-Calibrated Relic",
        }
        existing_names = {str(eq.get("name", "")) for eq in character.get("equipment", [])}
        if relic_name not in existing_names:
            character.setdefault("equipment", []).append(la_relic)
            character.setdefault("trophy_vault", []).append(f"{relic_name} (Harvested via {fin['name']})")

    # MECH-6: Stagger finisher consumes the stagger window and resets the Break Gauge
    target["break_gauge"] = 100
    target["is_staggered"] = False
    target["stagger_turns_remaining"] = 0

    log_msg = (
        f"💥 **[VISCERAL QTE STAGGER FINISHER EXECUTED — {fin['name'].upper()}]**\n"
        f"• **Target:** `{target.get('name')}` (`0/100 Break [STAGGERED]` | `{fin['dt_bypass']}`)\n"
        f"• **Impact:** `-{dmg} True Execution Damage` (`HP: {cur_hp}/{max_hp} -> {new_hp}/{max_hp}`)\n"
        + (f"• 🏆 **[1-OF-1 LAST ATTACK (`LA-UNIQUE`) RELIC AWARDED]:** **`{la_relic['name']}`** (`{la_relic['stats']}`)!" if la_relic else "")
    )
    return {
        "executed": True,
        "finisher": fin,
        "target_name": target.get("name"),
        "damage_dealt": dmg,
        "true_damage": dmg,
        "new_hp": f"{new_hp}/{max_hp}",
        "la_relic": la_relic,
        "la_relic_awarded": la_relic,
        "log": log_msg,
        "telemetry_line": log_msg,
    }


# ==============================================================================
# 11. ITEM #6: OFF-SCENARIO SUBAGENT SCHEMING DISPATCHER & ITEM #4: EPISODIC RADIO INTERCEPT
# ==============================================================================
OFF_SCENARIO_FACTION_PLOT_TEMPLATES: List[Dict[str, Any]] = [
    {
        "plot_id": "plot_marcus_vance_convoy",
        "actor": "Marcus Vance (ShopRite Fortress Quartermaster)",
        "theater": "Earth // Route 57 Supply Corridor",
        "channel": "CB Ch. 19 (Logistics)",
        "frequency": "27.185 MHz",
        "callsign": "ROAD-DOG-1",
        "audio_cue": "cb_squelch_ch19",
        "headline": "📻 [RADIO FLASH — MARCUS VANCE]: Armored loader convoy secured 14 crates of dielectric capacitors & medical salves at Club House Dr.",
        "dispatch_transcript": "Break one-nine, this is Marcus at ShopRite Bastion. Convoy Bravo locked in fourteen crates of capacitors and salves. Watch the Route 57 culvert, folks. We got static crawling the power lines.",
    },
    {
        "plot_id": "plot_master_chen_monastery",
        "actor": "Master Chen (Pohatcong Ridge Martial Vanguard)",
        "theater": "Earth // Pohatcong Ridge Overlook",
        "channel": "Pohatcong Martial Net",
        "frequency": "146.520 MHz VHF",
        "callsign": "RIDGE-WATCH-CORE",
        "audio_cue": "vhf_two_tone_chirp",
        "headline": "📻 [RADIO FLASH — MASTER CHEN]: Disciples severed a `<3R0R1010>` subterranean feeder root at -420ft in the Oxford Mine shaft.",
        "dispatch_transcript": "Pohatcong command to Citadel outpost. Disciples have severed the subterranean glitch-root at minus four-twenty feet in the Oxford adit. Runic frequency stable. Hold the line at Belvidere.",
    },
    {
        "plot_id": "plot_arthur_pendelton_sabotage",
        "actor": "Arthur Pendelton (Sub-Node Corporate Opportunist)",
        "theater": "Earth // Warren County Grid Relay",
        "channel": "Warren County Grid Relay",
        "frequency": "462.5625 MHz UHF",
        "callsign": "ORBIT-LIAISON-9",
        "audio_cue": "encrypted_uhf_burst",
        "headline": "⚠️ [INTERCEPTED SIGNAL — PENDELTON]: Attempted privateer siphon on Belvidere Wardstone blocked by Ren Sasaki's `Ouroboros v3.14` firewall.",
        "dispatch_transcript": "Signal intercepted on corporate relay. Connection rejected by Ouroboros node three-fourteen. The Tech-Jarl's firewall is hardening. Rerouting siphon vectors to Pohatcong secondary.",
    },
    {
        "plot_id": "plot_baron_krax_vul_armada",
        "actor": "@Baron_Krax_Vul & Syndicate Bidding Consortium",
        "theater": "Galactic // Sector-07882 Orbital Broadcast Feed",
        "channel": "Galactic Sub-Ether Feed",
        "frequency": "909.4 GHz Grav-Band",
        "callsign": "SYNDICATE-PPV-OVERLORD",
        "audio_cue": "space_subether_tone",
        "headline": "📡 [GALACTIC WIRE — BARON KRAX VUL]: Wager pool on Jarl Banki's Crossroads Strike surged by +180,000 BC after the latest stagger break.",
        "dispatch_transcript": "Attention galactic high-rollers! Wagers on Sector zero-seven-eight-eight-two are spiking. Current odds on Jarl Banki surviving Phase Two: three-to-one. Double payouts locked on heavy kinetic executions!",
    },
]


def dispatch_autonomous_off_scenario_tick(
    world_state: Dict[str, Any],
    turn_number: int = 5,
    force_tick: bool = False,
    character: Optional[Dict[str, Any]] = None,
    turn_index: Optional[int] = None,
) -> Dict[str, Any]:
    """
    Runs a lightweight 0ms deterministic off-scenario SubAgent scheming tick
    every 5 turns (or on-demand when `force_tick=True`), advancing the 8 Earth & Galactic plots
    and surfacing an episodic radio/broadcast news flash without interrupting background GPU jobs.
    """
    if turn_index is not None:
        turn_number = int(turn_index)
    if not force_tick and (int(turn_number) <= 0 or int(turn_number) % 5 != 0):
        return {"ticked": False, "triggered": False, "flashes": [], "episodic_flashes": [], "telemetry_line": "Off-Scenario Clock Standby"}

    plots = world_state.setdefault("off_scenario_plots", [])
    flashes: List[str] = []

    for idx, p in enumerate(plots[:4]):
        cur_prog = int(p.get("progress_pct", 40))
        new_prog = min(100, cur_prog + 10)
        p["progress_pct"] = new_prog
        flashes.append(f"{p.get('title', 'Off-Scenario Plot')} ({p.get('actor', 'SubAgent')}) -> `{new_prog}%`")

    template_pick = OFF_SCENARIO_FACTION_PLOT_TEMPLATES[int(turn_number) % len(OFF_SCENARIO_FACTION_PLOT_TEMPLATES)]
    radio_flash = template_pick["headline"]
    
    # Store rich structured radio signal for the Item #4 CB/Police Scanner Audio Visualizer
    radio_signal_obj = {
        "turn": int(turn_number),
        "channel": template_pick.get("channel", "CB Ch. 19"),
        "frequency": template_pick.get("frequency", "27.185 MHz"),
        "callsign": template_pick.get("callsign", "ROAD-DOG-1"),
        "audio_cue": template_pick.get("audio_cue", "cb_squelch_ch19"),
        "headline": radio_flash,
        "transcript": template_pick.get("dispatch_transcript", radio_flash),
        "rssi": random.choice(["-62 dBm [EXCELLENT]", "-74 dBm [STRONG]", "-85 dBm [MODERATE]"]),
        "timestamp": time.strftime("%H:%M:%S EST"),
    }
    world_state.setdefault("radio_scanner_signals", []).append(radio_signal_obj)
    world_state["radio_scanner_signals"] = world_state["radio_scanner_signals"][-16:]

    world_state.setdefault("episodic_radio_flashes", []).append(radio_flash)
    world_state["episodic_radio_flashes"] = world_state["episodic_radio_flashes"][-12:]

    return {
        "ticked": True,
        "triggered": True,
        "turn": int(turn_number),
        "radio_flash": radio_flash,
        "episodic_flashes": [radio_flash],
        "radio_signal": radio_signal_obj,
        "updated_plots": flashes,
        "telemetry_line": f"• Autonomous 5-Turn Off-Scenario Tick (Turn #{turn_number}): {radio_flash}",
    }


# ==============================================================================
# 12. ITEM #3: DYNAMIC FACTION & SYNDICATE WAR TITHE BATTLEFIELD MODIFIER ENGINE
# ==============================================================================
def evaluate_dynamic_tri_system_battlefield_modifiers(
    character_or_world_state: Dict[str, Any],
    world_state: Optional[Dict[str, Any]] = None,
    karrick_override: bool = False,
) -> Dict[str, Any]:
    """
    Computes live battlefield buffs, economy discounts, and environmental hazards driven by
    the current Tri-System Jurisdictional split (`SYNDICATE` vs `YGGDRASIL` vs `GLITCH_3R0R`).
    Accepts either `(character, world_state)` or `(world_state,)` for convenience.
    """
    if world_state is None:
        ws_target = character_or_world_state
    else:
        ws_target = world_state
    tri = ws_target.setdefault("tri_system_state", {})
    jur = tri.setdefault("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22})
    s_pct = int(jur.get("SYNDICATE", 30))
    y_pct = int(jur.get("YGGDRASIL", 48))
    g_pct = int(jur.get("GLITCH_3R0R", 22))
    dominant_system = max(jur.items(), key=lambda kv: int(kv[1]))[0] if jur else "YGGDRASIL"

    roll_bonus = 0
    terrain_dt_bonus = 0
    bc_payout_mult = 1.0
    sponsor_discount_pct = 0
    active_effects: List[str] = []

    if s_pct >= 30 or karrick_override:
        sponsor_discount_pct = 25
        bc_payout_mult = 1.15
        active_effects.append(f"🟧 Syndicate Broadcast (`{s_pct}%`): `-25%` Sponsor Drop Cost & `+15%` BC Payouts")

    if y_pct >= 40 or karrick_override:
        roll_bonus += 2
        terrain_dt_bonus += 3
        active_effects.append(f"🟦 Yggdrasil Bedrock (`{y_pct}%`): `+2` Runic/Magic Roll & `+3` Citadel Terrain DT")

    if g_pct >= 20:
        if karrick_override:
            roll_bonus += 2
            active_effects.append(f"🟥 `<Sy-ERR0R!>` Harnessed (`{g_pct}%`): `+2x` Core Harvest Yield (Glitch Hazards Nullified by Karrick Root)")
        else:
            roll_bonus += 1
            active_effects.append(f"🟥 `<Sy-ERR0R!>` Anomaly (`{g_pct}%`): Low-G Logic Fracture (`+1` Crit Range, `+2x` Chitin Core Yield)")

    war_tithe = tri.setdefault(
        "war_tithe_meter",
        {"souls_harvested": 14, "quota_target": 25, "tithe_status": "ACTIVE — +2 Soul-Cores per Elite Kill"},
    )
    summary_line = f"• Tri-System Battlefield & War-Tithe Modifiers: {' | '.join(active_effects)} // Tithe Quota: `{war_tithe['souls_harvested']}/{war_tithe['quota_target']} Cores`"

    ws_target["active_tri_system_modifiers"] = {
        "dominant_system": dominant_system,
        "roll_bonus": roll_bonus,
        "terrain_dt_bonus": terrain_dt_bonus,
        "bc_payout_mult": bc_payout_mult,
        "sponsor_discount_pct": sponsor_discount_pct,
        "effects": active_effects,
        "active_perks": active_effects,
        "summary_line": summary_line,
        "telemetry_line": summary_line,
    }
    return ws_target["active_tri_system_modifiers"]


# ==============================================================================
# 13. ITEM #5: COSMIC SPONSOR BOUNTY BOARD & DYNAMIC CROWD VOTING ENGINE
# ==============================================================================
COSMIC_SPONSOR_BOUNTIES_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "bounty_skarl_demolition",
        "sponsor": "Warlord Skarl",
        "sponsor_title": "Apex Glitched-Warlord of Sector-07882",
        "title": "💥 Skarl's Kinetic Demolition Challenge",
        "objective": "Deal 35+ total damage or execute a Stagger QTE Finisher in combat.",
        "bc_reward": 2000,
        "loot_box": "Gold",
        "standing_bonus": 15,
        "flavor": "'Show me shattered chitin and iron dust, Tech-Jarl! No polite parries!'",
    },
    {
        "id": "bounty_vex_efficiency",
        "sponsor": "Executive Vex",
        "sponsor_title": "Syndicate Orbital PPV Bureaucracy",
        "title": "📈 Corporate Resource Efficiency Audit",
        "objective": "Complete a combat turn spending <= 8 Stamina and suffering 0 player HP loss.",
        "bc_reward": 1500,
        "loot_box": "Silver",
        "standing_bonus": 15,
        "flavor": "'High collateral is a liability, Jarl Banki. Clean margins yield maximum broadcast dividends.'",
    },
    {
        "id": "bounty_vox_synergy",
        "sponsor": "Maestro Vox-9",
        "sponsor_title": "Galactic Showrunner & Choral Maestro",
        "title": "🎭 3-Action Masterwork Symphony",
        "objective": "Execute all 3/3 AP actions with an Ormundr or Julian squad co-action.",
        "bc_reward": 1800,
        "loot_box": "Mythic",
        "standing_bonus": 20,
        "flavor": "'The audience demands crescendo! Synchronize the dragon's breath with the felling axe!'",
    },
    {
        "id": "bounty_seraphina_break",
        "sponsor": "Lady Seraphina Vane",
        "sponsor_title": "High-Castellan Loyalist Matron",
        "title": "👑 Sovereign Break & Anvil Guard",
        "objective": "Shatter a Boss Break Gauge to 0% [STAGGERED] or maintain Yggdrasil balance >= 50%.",
        "bc_reward": 2200,
        "loot_box": "Mythic",
        "standing_bonus": 25,
        "flavor": "'Break their knees upon the ancient anvil. The old world's bloodline endures.'",
    },
    {
        "id": "bounty_krax_spite",
        "sponsor": "@Baron_Krax_Vul",
        "sponsor_title": "Syndicate Bidding Consortium & Hostile Whale",
        "title": "💀 Spite the Syndicate Odds-Maker",
        "objective": "Counter a Hostile Sabotage event or survive combat while below 45% HP.",
        "bc_reward": 2500,
        "loot_box": "Gold",
        "standing_bonus": 20,
        "flavor": "'I put two-hundred thousand BC on your grave, mortal. Survive, and I might double it.'",
    },
]

DYNAMIC_CROWD_POLL_TEMPLATES: List[Dict[str, Any]] = [
    {
        "poll_id": "poll_field_care_drop",
        "title": "🗳️ AUDIENCE VOTE: Next Orbital Drop Capsule",
        "question": "What should the Syndicate Orbital Drone drop onto the Route 57 crossroads?",
        "options": [
            {"key": "A", "label": "📦 High-Capacitance Battery & Runic Flux Cores (+35 MP & +20% Shield)", "votes_pct": 58, "bc_pool": 6400},
            {"key": "B", "label": "🧪 Military Panacea Salves & Adrenaline Stims (+30 HP & +40 STA)", "votes_pct": 42, "bc_pool": 4600},
        ],
        "sponsor": "Galactic Stream Viewers",
    },
    {
        "poll_id": "poll_boss_adaptation",
        "title": "🗳️ AUDIENCE VOTE: Hostile Mutational Stunt",
        "question": "The audience is voting on the <Sy-ERR0R!> construct's next combat mutation!",
        "options": [
            {"key": "A", "label": "⚡ High-Voltage Conductive Acid Surge (+5 Shock Damage, -2 DT Shred)", "votes_pct": 52, "bc_pool": 5100},
            {"key": "B", "label": "🛡️ Hardened Glitch-Chitin Carapace (+3 Armor DT, +200 Trophy Value)", "votes_pct": 48, "bc_pool": 4700},
        ],
        "sponsor": "@Baron_Krax_Vul vs @Lady_Seraphina_Vane",
    },
    {
        "poll_id": "poll_execution_style",
        "title": "🗳️ AUDIENCE STUNT BET: Jarl Banki's Finisher Weapon",
        "question": "Which weapon should Jarl Banki use to deliver the final blow for a +1,000 BC Audience Bounty?",
        "options": [
            {"key": "A", "label": "🪓 Double-Bit Felling Axe (Savage Fulcrum / Hydraulic Spine-Breaker)", "votes_pct": 66, "bc_pool": 8200},
            {"key": "B", "label": "🔫 Hel-Typer .45 ACP Drum Burst (Point-Blank Armor Fracture)", "votes_pct": 34, "bc_pool": 4200},
        ],
        "sponsor": "Executive Vex PPV Analytics",
    },
]


def ensure_sponsor_bounties_and_polls(character: Dict[str, Any], world_state: Dict[str, Any]) -> None:
    """Initializes or ensures the Cosmic Sponsor Bounty Board and Dynamic Crowd Poll state."""
    bounties_state = world_state.setdefault("active_sponsor_bounties", [])
    if not bounties_state:
        # Seed initial 3 bounties
        for b in COSMIC_SPONSOR_BOUNTIES_CATALOG[:3]:
            entry = dict(b)
            entry["status"] = "ACTIVE"
            entry["progress"] = "Incomplete"
            entry["completed"] = False
            bounties_state.append(entry)

    # Ensure sponsor standing table in character
    standing = character.setdefault("sponsor_standing", {
        "Warlord Skarl": 40,
        "Executive Vex": 55,
        "Maestro Vox-9": 35,
        "Lady Seraphina Vane": 60,
        "@Baron_Krax_Vul": 20,
    })

    # Ensure crowd poll state
    if "active_crowd_poll" not in world_state or not world_state.get("active_crowd_poll"):
        world_state["active_crowd_poll"] = dict(DYNAMIC_CROWD_POLL_TEMPLATES[0])
        world_state["active_crowd_poll"]["turn_opened"] = 1
        world_state["active_crowd_poll"]["player_voted"] = None


def evaluate_turn_sponsor_bounties(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    kernel_telemetry: Dict[str, Any],
    combat_report: Dict[str, Any],
    action_text: str = "",
) -> List[Dict[str, Any]]:
    """
    Evaluates active Cosmic Sponsor Bounties each turn. When completed, rewards the player
    with Broadcast Credits (BC), Sponsor Standing, and Tiered Sponsor Loot Boxes.
    """
    ensure_sponsor_bounties_and_polls(character, world_state)
    bounties = world_state.get("active_sponsor_bounties", [])
    completed_bounties: List[Dict[str, Any]] = []

    dmg_dealt = int(combat_report.get("damage_dealt", 0))
    action_econ = kernel_telemetry.get("action_economy", {})
    tri_mods = kernel_telemetry.get("tri_system_modifiers", {})
    tier_key = str(kernel_telemetry.get("tier_key", ""))
    karrick_override = bool(kernel_telemetry.get("karrick_override_active", False))
    res = character.get("resources", {})
    hp_c = int(res.get("hp_current", 25))
    hp_m = max(1, int(res.get("hp_max", 62)))

    for b in bounties:
        if b.get("completed", False):
            continue
        bid = b.get("id")
        met = False

        if bid == "bounty_skarl_demolition":
            met = dmg_dealt >= 35 or karrick_override or tier_key == "CRITICAL_SUCCESS"
        elif bid == "bounty_vex_efficiency":
            sta_loss = abs(int(kernel_telemetry.get("suggested_sta_delta", -6)))
            met = (sta_loss <= 8 and dmg_dealt > 0) or karrick_override
        elif bid == "bounty_vox_synergy":
            ap_spent = str(action_econ.get("ap_spent", ""))
            met = "3/3 AP" in ap_spent or karrick_override
        elif bid == "bounty_seraphina_break":
            enemies = world_state.get("enemy_subagents", [])
            met = any(int(e.get("break_gauge", 100)) == 0 for e in enemies) or karrick_override
        elif bid == "bounty_krax_spite":
            met = (hp_c / hp_m) <= 0.45 or karrick_override

        if met:
            b["completed"] = True
            b["status"] = "CLAIMED"
            bc_reward = int(b.get("bc_reward", 1500))
            standing_add = int(b.get("standing_bonus", 15))
            loot_box = b.get("loot_box", "Silver")

            # Reward player
            bcast = character.setdefault("broadcast", {})
            bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + bc_reward
            character.setdefault("loot_boxes", {})[loot_box] = int(character.get("loot_boxes", {}).get(loot_box, 0)) + 1
            sp_name = b.get("sponsor", "Executive Vex")
            character.setdefault("sponsor_standing", {})[sp_name] = int(character.get("sponsor_standing", {}).get(sp_name, 50)) + standing_add

            completed_bounties.append({
                "bounty": b,
                "reward_text": f"🏆 BOUNTY CLAIMED: [{b['title']}]! (+{bc_reward:,} BC, +{standing_add} {sp_name} Standing, 1x {loot_box} Box)",
            })

    # Auto-refill claimed bounties from the catalog
    active_ids = {b.get("id") for b in bounties if not b.get("completed", False)}
    for cat_b in COSMIC_SPONSOR_BOUNTIES_CATALOG:
        if len(active_ids) >= 3:
            break
        if cat_b["id"] not in active_ids and not any(b.get("id") == cat_b["id"] and b.get("completed") for b in bounties[-2:]):
            new_b = dict(cat_b)
            new_b["status"] = "ACTIVE"
            new_b["progress"] = "Incomplete"
            new_b["completed"] = False
            bounties.append(new_b)
            active_ids.add(cat_b["id"])

    return completed_bounties


def cast_crowd_vote(
    world_state: Dict[str, Any],
    character: Dict[str, Any],
    chosen_option_key: str,
    voter_bc_tip: int = 500,
) -> Dict[str, Any]:
    """Allows the player to cast a high-roller vote on the active Galactic Crowd Poll."""
    ensure_sponsor_bounties_and_polls(character, world_state)
    poll = world_state.get("active_crowd_poll", {})
    if not poll:
        return {"success": False, "msg": "No active crowd poll."}

    bcast = character.setdefault("broadcast", {})
    cur_bc = int(bcast.get("bc_wallet", 0))
    if voter_bc_tip > 0 and cur_bc < voter_bc_tip:
        return {"success": False, "msg": f"Insufficient BC ({cur_bc:,} BC available vs {voter_bc_tip:,} BC needed)."}

    if voter_bc_tip > 0:
        bcast["bc_wallet"] = cur_bc - voter_bc_tip

    poll["player_voted"] = chosen_option_key
    for opt in poll.get("options", []):
        if opt["key"] == chosen_option_key:
            opt["bc_pool"] = int(opt.get("bc_pool", 0)) + voter_bc_tip
            opt["votes_pct"] = min(95, int(opt.get("votes_pct", 50)) + 8)
        else:
            opt["votes_pct"] = max(5, int(opt.get("votes_pct", 50)) - 8)

    opt_label = next((o["label"] for o in poll["options"] if o["key"] == chosen_option_key), chosen_option_key)
    return {
        "success": True,
        "msg": f"🗳️ Voted for [{opt_label[:40]}...] (+{voter_bc_tip:,} BC influence injected into stream odds)!",
        "poll": poll,
    }


# ==============================================================================
# 16. DYNAMIC WEATHER & CARDINAL ATMOSPHERIC HAZARDS (ITEM 3)
# ==============================================================================
ATMOSPHERIC_CONDITIONS: Dict[str, Dict[str, Any]] = {
    "CARDINAL_CLEAR": {
        "id": "CARDINAL_CLEAR",
        "name": "Cardinal Clear",
        "icon": "🌤️",
        "color": "#38bdf8",
        "description": "Stable electromagnetic ceiling over Sector-07882. Standard visibility and ballistics.",
        "roll_mod": 0,
        "ap_cost_mod": 0,
        "radar_range_miles": 5.0,
    },
    "IONIZED_SLEET": {
        "id": "IONIZED_SLEET",
        "name": "Ionized Sleet Storm",
        "icon": "⚡🌧️",
        "color": "#a855f7",
        "description": "High static atmospheric density. Psionic DC +2, Long-range ballistics -2.",
        "roll_mod": -1,
        "ap_cost_mod": 0,
        "radar_range_miles": 2.5,
    },
    "ASH_SNOW_FALL": {
        "id": "ASH_SNOW_FALL",
        "name": "Slag Ash-Snow Fall",
        "icon": "❄️🌋",
        "color": "#f97316",
        "description": "Heavy fallout from Belvidere slag foundries. Stealth checks +3, LiDAR sensor range capped at 1.5 mi.",
        "roll_mod": 1,
        "ap_cost_mod": 0,
        "radar_range_miles": 1.5,
    },
    "SLAG_HEAT_HAZE": {
        "id": "SLAG_HEAT_HAZE",
        "name": "Slag Heat Haze",
        "icon": "🔥🌫️",
        "color": "#ef4444",
        "description": "Intense thermal convection over Delaware River. Heavy dashes cost +1 AP; Thermal spells gain +2 DT shred.",
        "roll_mod": 0,
        "ap_cost_mod": 1,
        "radar_range_miles": 3.0,
    },
    "CARDINAL_AURORA": {
        "id": "CARDINAL_AURORA",
        "name": "Cardinal Sub-Ether Aurora",
        "icon": "🌌✨",
        "color": "#10b981",
        "description": "Glitch-Hive ion waves illuminate the night sky. Arcane & Divine rolls gain +2; Wild surge on natural 1.",
        "roll_mod": 2,
        "ap_cost_mod": 0,
        "radar_range_miles": 4.0,
    },
    "DELAWARE_RIVER_FOG": {
        "id": "DELAWARE_RIVER_FOG",
        "name": "Delaware River Fog",
        "icon": "🌫️🌊",
        "color": "#64748b",
        "description": "Dense river valley mist rolling off the Water Gap. Kinetic parry +2, Perception checks DC 15.",
        "roll_mod": 0,
        "ap_cost_mod": 0,
        "radar_range_miles": 2.0,
    },
}


def get_current_weather(world_state: Dict[str, Any]) -> Dict[str, Any]:
    """Retrieves active weather conditions, initializing to CARDINAL_CLEAR if unset."""
    w_key = world_state.get("current_weather", "CARDINAL_CLEAR")
    if w_key not in ATMOSPHERIC_CONDITIONS:
        w_key = "CARDINAL_CLEAR"
        world_state["current_weather"] = w_key
    return ATMOSPHERIC_CONDITIONS[w_key]


def advance_weather(world_state: Dict[str, Any], forced_condition: Optional[str] = None) -> Dict[str, Any]:
    """Advances or rolls for atmospheric shifts in Sector-07882."""
    if forced_condition and forced_condition in ATMOSPHERIC_CONDITIONS:
        world_state["current_weather"] = forced_condition
    else:
        keys = list(ATMOSPHERIC_CONDITIONS.keys())
        world_state["current_weather"] = random.choice(keys)
    return get_current_weather(world_state)


# ==============================================================================
# 17. VISUAL NOVEL REACTIVE BANTER & EXPRESSION ENGINE (ITEM 4)
# ==============================================================================
def generate_party_banter(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
) -> Dict[str, Dict[str, str]]:
    """
    Evaluates current tactical situation and generates dynamic, in-character VN speech bubbles
    and mood indicators for Banki, companions, and active boss.
    """
    banter: Dict[str, Dict[str, str]] = {}
    weather = get_current_weather(world_state)
    cur_form = character.get("active_form", "HUMANOID_TECH_JARL")
    res = character.get("resources", {})
    hp_cur = int(res.get("hp_current", 25))
    hp_max = max(1, int(res.get("hp_max", 62)))
    hp_pct = round((hp_cur / hp_max) * 100)
    karrick_active = character.get("karrick_override_active", False)

    # 1. Jarl Banki
    if karrick_active:
        banki_line = "Priority #2 Root clearance verified. The perimeter belongs to us."
        banki_mood = "⚡ Overridden"
    elif cur_form == "URSINE_BEHEMOTH":
        banki_line = "Bones widen, armor plates groan. Let them test their blades against 800 pounds of frozen slag."
        banki_mood = "🐻 Behemoth Roar"
    elif cur_form == "GINNUNGAGAP_WYRM_HYBRID":
        banki_line = "The void below Delaware Water Gap stirs. Ash will choke their firing lanes."
        banki_mood = "🐉 Wyrm Chill"
    elif cur_form == "FENRIR_FROST_WOLF":
        banki_line = "Scent is locked on their anchor node. Flank on my mark."
        banki_mood = "🐺 Predator Focus"
    elif cur_form == "AVIAN_STORM_RAVEN":
        banki_line = "Thermal updraft clean over Route 57. Air superiority and line-of-sight confirmed."
        banki_mood = "🦅 Aerial Vantage"
    elif hp_pct < 40:
        banki_line = "Merely surface ablation. Runic core is intact—press the offensive!"
        banki_mood = "🩸 Resolute Grit"
    else:
        banki_line = "Three actions. Direct kinetic pressure on the anchor boss."
        banki_mood = "⚔️ Sovereign"

    banter["banki"] = {"dialogue": banki_line, "mood": banki_mood}

    # 2. Ormundr (Drake Link)
    blood_mp = int(res.get("ormundr_blood_mp_current", 6))
    if blood_mp < 4:
        ormundr_line = "Reserves running thin, Jarl... strike true before the tether fractures!"
        ormundr_mood = "⚠️ Blood-MP Low"
    elif weather["id"] == "IONIZED_SLEET":
        ormundr_line = "Static in the air... our dual-packet strike will arc across their whole line!"
        ormundr_mood = "⚡ Charged"
    else:
        ormundr_line = "Blood-link humming. Say the word and I burn their warding lattice."
        ormundr_mood = "🐉 Resonant"
    banter["Ormundr"] = {"dialogue": ormundr_line, "mood": ormundr_mood}

    # 3. Officer Miller
    if weather["id"] == "ASH_SNOW_FALL":
        miller_line = "Ash is blinding the cruisers' dashcams. Going to tactical audio."
        miller_mood = "🚓 Tactical"
    else:
        miller_line = "Washington Township perimeter holding. Ready with the heavy service piece."
        miller_mood = "🛡️ Steady Guard"
    banter["Officer Miller"] = {"dialogue": miller_line, "mood": miller_mood}

    # 4. Julian Karrick
    if karrick_active:
        julian_line = "Bypassing their local subnet rules right now. Scene-gate is forced wide open."
        julian_mood = "💻 Root Injected"
    else:
        julian_line = "Interception deck clean. Hostile telemetry streaming to your HUD."
        julian_mood = "🦎 Sub-Ether Scan"
    banter["Julian Karrick"] = {"dialogue": julian_line, "mood": julian_mood}

    # 5. Maya Lin-Vance
    maya_line = "Covering the railway embankment. Ready to puncture their flanks on your cue."
    maya_mood = "🗡️ Concealed"
    banter["Maya Lin-Vance"] = {"dialogue": maya_line, "mood": maya_mood}

    # 6. Active Hostile Boss
    live_enemies = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
    if live_enemies:
        primary_boss = live_enemies[0]
        b_break = primary_boss.get("break_gauge", 100)
        if b_break <= 0:
            boss_line = "⚡ [SHIELDS SHATTERED // STAGGER WINDOW OPEN // RECOVERY IMPENDING!]"
            boss_mood = "💥 Staggered"
        else:
            boss_line = primary_boss.get("telegraph", "Anchoring local electromagnetic node.")[:60]
            boss_mood = "🗼 Hostile Node"
        banter["boss"] = {"dialogue": boss_line, "mood": boss_mood}

    return banter


# ==============================================================================
# 18. SLAG-CITADEL GARRISON OPERATIONS & STRATEGIC DISPATCH (ITEM 5)
# ==============================================================================
CITADEL_OPERATIONS: Dict[str, Dict[str, Any]] = {
    "recon_delaware": {
        "id": "recon_delaware",
        "title": "Delaware River Crossing Recon",
        "icon": "🔭",
        "assigned_unit": "4x Outriders",
        "duration_turns": 3,
        "description": "Scout the riverbanks and railway cut for hidden hostile outposts and salvage.",
        "yield_summary": "+1 Revealed Landmark Waypoint, +10% Tactical Map Accuracy",
    },
    "excavate_slag": {
        "id": "excavate_slag",
        "title": "Belvidere Slag Foundry Excavation",
        "icon": "⚒️",
        "assigned_unit": "6x Slag-Smiths",
        "duration_turns": 2,
        "description": "Mine raw titanium-slag and runic slag scrap for Lisbeth's Calibration Forge.",
        "yield_summary": "+25 Runic Slag Scrap, +10 Runic Flux",
    },
    "overcharge_ward": {
        "id": "overcharge_ward",
        "title": "Ward Capacitor Runic Overcharge",
        "icon": "🛡️",
        "assigned_unit": "4x Runic Operators",
        "duration_turns": 2,
        "description": "Channel Delaware Water Gap ley energy to repair the Citadel's warding barrier.",
        "yield_summary": "+8% Ward Capacitor Barrier, +2 Citadel Defense",
    },
    "ambush_perimeter": {
        "id": "ambush_perimeter",
        "title": "Pohatcong Perimeter Ambush Patrol",
        "icon": "⚔️",
        "assigned_unit": "8x Line Guards",
        "duration_turns": 3,
        "description": "Lay claymores and runic tripwires to disrupt hostile CR 1.5 minion reinforcements.",
        "yield_summary": "Disrupts 1 Wave of Minion Reinforcements, -15% Enemy Spawn Pressure",
    },
}


def dispatch_citadel_operation(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    operation_id: str,
) -> Dict[str, Any]:
    """Dispatches a garrison squad on a strategic operation, applying immediate yield/effects."""
    if operation_id not in CITADEL_OPERATIONS:
        return {"success": False, "msg": f"Unknown operation '{operation_id}'."}

    op = CITADEL_OPERATIONS[operation_id]
    citadel = world_state.setdefault("citadel", {
        "structural_integrity": 88,
        "ward_capacitor": 94,
        "slag_scrap": 120,
        "runic_flux": 45,
        "active_sorties": [],
    })

    sorties = citadel.setdefault("active_sorties", [])
    # Check if already running
    if any(s.get("id") == operation_id for s in sorties):
        return {"success": False, "msg": f"Operation '{op['title']}' is already deployed in the field."}

    # Execute rewards/yields
    msg = ""
    if operation_id == "excavate_slag":
        citadel["slag_scrap"] = citadel.get("slag_scrap", 120) + 25
        citadel["runic_flux"] = citadel.get("runic_flux", 45) + 10
        msg = "⚒️ Sortie returned with +25 Runic Slag Scrap & +10 Runic Flux for Lisbeth's Forge!"
    elif operation_id == "overcharge_ward":
        citadel["ward_capacitor"] = min(100, citadel.get("ward_capacitor", 94) + 8)
        msg = f"🛡️ Ward Capacitor overcharged to {citadel['ward_capacitor']}%!"
    elif operation_id == "recon_delaware":
        msg = "🔭 Recon team charted the riverbanks. Hostile stealth bonuses neutralized."
    elif operation_id == "ambush_perimeter":
        msg = "⚔️ Line Guards established ambush nests along Pohatcong Ridge. Enemy reinforcement wave repelled!"

    sortie_record = {
        "id": operation_id,
        "title": op["title"],
        "dispatched_at": time.time(),
        "status": "Deployed & Active",
        "yield_summary": op["yield_summary"],
    }
    sorties.append(sortie_record)

    return {
        "success": True,
        "msg": f"🚀 Dispatched [{op['title']}]: {msg}",
        "sortie": sortie_record,
        "citadel": citadel,
    }



