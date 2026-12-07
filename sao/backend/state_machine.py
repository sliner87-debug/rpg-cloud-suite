"""
State-Machine Guard, Ability Fusion Mathematical Validator, Bio-Mechanical Graft Dissonance Engine,
and No-Context-Bleed `visible_room.json` Filter for The Fractured Overlay (SAO TTRPG V2 - Section 6).

Implements all architectural fixes from the Fractured Earth Persistent World Diagnostic Review:
1. `LEVEL_CAP_MATRIX` & `validate_and_clamp_ability_fusion(player_level, fusion_dict)`
2. `calculate_graft_dissonance_and_strain(player_state)`, `apply_post_op_surgery_state(player_state)`,
   and `advance_recovery_clock(player_state, hours, in_safe_zone=False)`
3. `StateMachineGuard`:
   - `build_visible_room_snapshot(master_room_state)` (No Context Bleed + `[KERNEL_REDACTED]` boss HP)
   - `check_environmental_weight_hazard(party_members, surface_type)` (Enforces Titus Sterling's 1,200 lbs)
   - `enforce_two_stage_scene_gate(current_node, requested_transition, boss_just_defeated, unlooted_salvage)`
   - `build_end_of_turn_system_directive()`
   - `format_cardinal_tactical_state_footer(player_state, room_state, party_state)`
"""

import copy
import math
import re
from backend.equipment_crafting_expansion import EXTENDED_CANONICAL_GRAFTS


# ==============================================================================
# 1. ABILITY FUSION MATHEMATICAL PARSER & LEVEL CAP MATRIX
# ==============================================================================

GLOBAL_PROC_RULE = "Procs cannot trigger Procs; 1/turn hard ICD"

LEVEL_CAP_MATRIX = {
    "1-5": {
        "min_level": 1,
        "max_level": 5,
        "max_damage_dice_count": 3,
        "max_die_faces": 8,
        "max_flat_bonus": 6,
        "max_aoe_radius_ft": 10,
        "min_resource_cost": 15,
        "min_cooldown_turns": 2
    },
    "6-10": {
        "min_level": 6,
        "max_level": 10,
        "max_damage_dice_count": 5,
        "max_die_faces": 10,
        "max_flat_bonus": 10,
        "max_aoe_radius_ft": 15,
        "min_resource_cost": 25,
        "min_cooldown_turns": 2
    },
    "11-20": {
        "min_level": 11,
        "max_level": 20,
        "max_damage_dice_count": 7,
        "max_die_faces": 10,
        "max_flat_bonus": 15,
        "max_aoe_radius_ft": 20,
        "min_resource_cost": 35,
        "min_cooldown_turns": 3
    },
    "21-30": {
        "min_level": 21,
        "max_level": 30,
        "max_damage_dice_count": 9,
        "max_die_faces": 12,
        "max_flat_bonus": 20,
        "max_aoe_radius_ft": 25,
        "min_resource_cost": 45,
        "min_cooldown_turns": 3
    },
    "31-40": {
        "min_level": 31,
        "max_level": 40,
        "max_damage_dice_count": 11,
        "max_die_faces": 12,
        "max_flat_bonus": 30,
        "max_aoe_radius_ft": 30,
        "min_resource_cost": 55,
        "min_cooldown_turns": 4
    },
    "41+": {
        "min_level": 41,
        "max_level": 999,
        "max_damage_dice_count": 14,
        "max_die_faces": 12,
        "max_flat_bonus": 45,
        "max_aoe_radius_ft": 40,
        "min_resource_cost": 70,
        "min_cooldown_turns": 4
    }
}

VALID_DIE_FACES = (4, 6, 8, 10, 12)


def get_level_bracket_caps(player_level: int) -> dict:
    """Returns the LEVEL_CAP_MATRIX entry corresponding to `player_level`."""
    lvl = max(1, int(player_level))
    if lvl <= 5:
        return dict(LEVEL_CAP_MATRIX["1-5"], bracket="1-5")
    elif lvl <= 10:
        return dict(LEVEL_CAP_MATRIX["6-10"], bracket="6-10")
    elif lvl <= 20:
        return dict(LEVEL_CAP_MATRIX["11-20"], bracket="11-20")
    elif lvl <= 30:
        return dict(LEVEL_CAP_MATRIX["21-30"], bracket="21-30")
    elif lvl <= 40:
        return dict(LEVEL_CAP_MATRIX["31-40"], bracket="31-40")
    else:
        return dict(LEVEL_CAP_MATRIX["41+"], bracket="41+")


def _parse_dice_string(dice_str: str) -> tuple[int, int, int]:
    """Parses a dice expression like '4d10+8' into (dice_count, die_faces, flat_bonus)."""
    if not isinstance(dice_str, str):
        return (2, 6, 0)
    m = re.search(r"(\d+)\s*d\s*(\d+)(?:\s*\+\s*(\d+))?", dice_str.lower())
    if not m:
        return (2, 6, 0)
    count = int(m.group(1))
    faces = int(m.group(2))
    bonus = int(m.group(3)) if m.group(3) else 0
    return (count, faces, bonus)


def validate_and_clamp_ability_fusion(player_level: int, fusion_dict: dict) -> dict:
    """
    Mathematical parser & balancer for custom JSON Ability Fusions (e.g., 'Meteor Cleave').
    Prevents million-damage exploit submissions by clamping `damage_dice`, `aoe_radius_ft`,
    `resource_cost`, and `cooldown_turns` against `LEVEL_CAP_MATRIX` for `player_level`,
    and strictly enforces the Global Proc Rule ('Procs cannot trigger Procs; 1/turn hard ICD').
    """
    caps = get_level_bracket_caps(player_level)
    sanitized = copy.deepcopy(fusion_dict) if isinstance(fusion_dict, dict) else {}
    clamped_warnings = []

    # 1. Extract or parse dice parameters
    if "damage_dice_count" in sanitized or "die_faces" in sanitized:
        raw_count = int(sanitized.get("damage_dice_count", 2))
        raw_faces = int(sanitized.get("die_faces", 6))
        raw_bonus = int(sanitized.get("flat_damage_bonus", 0))
    else:
        raw_count, raw_faces, raw_bonus = _parse_dice_string(str(sanitized.get("damage_dice", "2d6")))

    clamped_count = max(1, min(caps["max_damage_dice_count"], raw_count))
    clamped_faces = max(4, min(caps["max_die_faces"], raw_faces))
    # Snap die faces to standard polyhedral die
    clamped_faces = max([d for d in VALID_DIE_FACES if d <= clamped_faces] or [4])
    clamped_bonus = max(0, min(caps["max_flat_bonus"], raw_bonus))

    was_overcap = (
        raw_count > caps["max_damage_dice_count"]
        or raw_faces > caps["max_die_faces"]
        or raw_bonus > caps["max_flat_bonus"]
    )
    if was_overcap:
        clamped_warnings.append(
            f"Damage dice clamped from {raw_count}d{raw_faces}+{raw_bonus} to "
            f"{clamped_count}d{clamped_faces}+{clamped_bonus} (Lv.{player_level} cap)."
        )

    # 2. Clamp AoE Radius
    raw_aoe = int(sanitized.get("aoe_radius_ft", 0))
    clamped_aoe = max(0, min(caps["max_aoe_radius_ft"], raw_aoe))
    if raw_aoe > caps["max_aoe_radius_ft"]:
        clamped_warnings.append(
            f"AoE radius clamped from {raw_aoe}ft to {clamped_aoe}ft (Lv.{player_level} cap)."
        )

    # 3. Enforce Minimum Resource Cost & Cooldown Turns (with penalty scaling if over-cap was attempted)
    raw_cost = int(sanitized.get("resource_cost", caps["min_resource_cost"]))
    raw_cd = int(sanitized.get("cooldown_turns", caps["min_cooldown_turns"]))

    overcap_penalty_cd = 1 if was_overcap else 0
    overcap_penalty_cost = 10 if was_overcap else 0

    clamped_cost = max(caps["min_resource_cost"] + overcap_penalty_cost, raw_cost)
    clamped_cd = max(caps["min_cooldown_turns"] + overcap_penalty_cd, raw_cd)

    if raw_cost < clamped_cost:
        clamped_warnings.append(f"Resource cost raised from {raw_cost} to {clamped_cost}.")
    if raw_cd < clamped_cd:
        clamped_warnings.append(f"Cooldown increased from {raw_cd}t to {clamped_cd}t.")

    # 4. Enforce Global Proc Rule ("Procs cannot trigger Procs; 1/turn hard ICD")
    sanitized["damage_dice_count"] = clamped_count
    sanitized["die_faces"] = clamped_faces
    sanitized["flat_damage_bonus"] = clamped_bonus
    sanitized["damage_dice"] = (
        f"{clamped_count}d{clamped_faces}+{clamped_bonus}" if clamped_bonus > 0 else f"{clamped_count}d{clamped_faces}"
    )
    sanitized["aoe_radius_ft"] = clamped_aoe
    sanitized["resource_cost"] = clamped_cost
    sanitized["cooldown_turns"] = clamped_cd
    sanitized["allow_recursive_procs"] = False
    sanitized["icd_turns"] = 1
    sanitized["global_proc_rule"] = GLOBAL_PROC_RULE
    sanitized["level_bracket"] = caps["bracket"]
    sanitized["was_clamped"] = len(clamped_warnings) > 0
    sanitized["clamp_warnings"] = clamped_warnings

    return sanitized


# ==============================================================================
# 2. GRAFT DISSONANCE, STRAIN, ELEMENTAL REJECTION & POST-OP RECOVERY ENGINE
# ==============================================================================

STRICT_ANATOMICAL_SLOTS = (
    "Head",
    "Torso",
    "Left Arm",
    "Right Arm",
    "Legs",
    "Internal/Spine"
)

ANATOMICAL_SLOT_NORMALIZER = {
    "head": "Head",
    "ocular": "Head",
    "neural": "Head",
    "eyes": "Head",
    "torso": "Torso",
    "chest": "Torso",
    "dermal": "Torso",
    "left arm": "Left Arm",
    "left_arm": "Left Arm",
    "arm_left": "Left Arm",
    "right arm": "Right Arm",
    "right_arm": "Right Arm",
    "arm_right": "Right Arm",
    "legs": "Legs",
    "leg_left": "Legs",
    "leg_right": "Legs",
    "internal/spine": "Internal/Spine",
    "spine": "Internal/Spine",
    "internal": "Internal/Spine",
    "auxiliary": "Auxiliary"
}

OPPOSING_ELEMENT_PAIRS = (
    ("fire", "ice"),
)


def normalize_anatomical_slot(slot_name: str) -> str:
    """Normalizes legacy or lowercase slot identifiers to the 6 strict Anatomical Slots (+ Auxiliary)."""
    if not slot_name:
        return "Torso"
    clean = str(slot_name).strip().lower()
    return ANATOMICAL_SLOT_NORMALIZER.get(clean, str(slot_name).strip())


def calculate_graft_dissonance_and_strain(player_state: dict) -> dict:
    """
    Evaluates all grafting constraints from Cardinal Rules 15-17 and Step 166 Part IV:
    - 6 strict Anatomical Slots (Head, Torso, Left Arm, Right Arm, Legs, Internal/Spine) +1 Auxiliary with 'Adept Ripper'
    - Max Graft Count Capacity: CON_mod + (level // 2) + feat bonuses (+1 Novice Flesh-Smith, +2 Apex Chimera)
    - Numeric Strain Capacity: (CON * 2) + (level * 3) + feat bonuses
    - Arcane Spell Failure (ASF %) mitigated by 'Bio-Arcane Conduit' (-15%), 'Leyline Conduit Spine' (-30%),
      'Master Thaumaturge' (50% reduction), and 'Synthetic Somatics' (0% ASF at Level 4+)
    - Divine Healing Penalty (%) reduced by 'Master Thaumaturge' (50% reduction)
    - Opposing Elemental Rejection check (e.g., Fire + Ice organs cause Lethal Elemental Rejection unless
      'Apex Chimera' feat or 'Biphasic Elemental Equilibrium' buff is active)
    - Enforces Global Proc Rule ('Procs cannot trigger Procs; 1/turn hard ICD').
    """
    stats = player_state.get("stats", {})
    con_score = int(stats.get("CON", 10))
    con_mod = (con_score - 10) // 2
    level = max(1, int(player_state.get("level", 1)))

    feats_raw = [str(f).lower() for f in player_state.get("feats", [])]
    buffs_raw = [str(b).lower() for b in player_state.get("active_buffs", [])]
    race_raw = str(player_state.get("race", "")).lower()

    has_novice_flesh_smith = any("novice flesh-smith" in f for f in feats_raw)
    has_adept_ripper = any("adept ripper" in f for f in feats_raw)
    has_master_thaumaturge = any("master thaumaturge" in f for f in feats_raw)
    has_apex_chimera = any("apex chimera" in f for f in feats_raw)

    has_bio_arcane_conduit = any("bio-arcane conduit" in f for f in feats_raw)
    has_synthetic_somatics = any("synthetic somatics" in f for f in feats_raw) and level >= 4
    has_chimera_magus = any("chimera magus" in f for f in feats_raw) and level >= 8
    has_biphasic_stabilizer = any("biphasic" in b or "equilibrium" in b for b in buffs_raw)

    # 1. Allowed Anatomical Slots & Max Graft Count Capacity
    allowed_slots = list(STRICT_ANATOMICAL_SLOTS)
    if has_adept_ripper:
        allowed_slots.append("Auxiliary")

    slot_count_bonus = (1 if has_novice_flesh_smith else 0) + (2 if has_apex_chimera else 0)
    max_graft_count = max(1, con_mod + (level // 2) + slot_count_bonus)

    # 2. Numeric Strain Limit
    strain_bonus = 0
    if "cyborg" in race_raw or any("innate graft-tolerance" in f for f in feats_raw):
        strain_bonus += 15
    if has_novice_flesh_smith:
        strain_bonus += 10
    if has_apex_chimera:
        strain_bonus += 20
    if any("immunosuppressant" in b for b in buffs_raw):
        strain_bonus += 10

    max_strain = (con_score * 2) + (level * 3) + strain_bonus

    # 3. Inspect Installed Grafts
    installed_map = player_state.get("graft_system", {}).get("installed_grafts", {})
    if not isinstance(installed_map, dict):
        installed_map = {}

    total_strain = 0
    total_raw_asf_pct = 0
    total_divine_heal_penalty_pct = 0
    elements_present = set()
    occupied_canonical_slots = []
    slot_nesting_violations = []
    has_leyline_spine = False

    penalty_mult = 0.5 if has_master_thaumaturge else 1.0

    for raw_slot, g_data in installed_map.items():
        if not isinstance(g_data, dict):
            continue
        norm_slot = normalize_anatomical_slot(raw_slot)
        if norm_slot in occupied_canonical_slots:
            slot_nesting_violations.append(norm_slot)
        occupied_canonical_slots.append(norm_slot)

        g_key = g_data.get("key", "")
        comp_def = EXTENDED_CANONICAL_GRAFTS.get(g_key, {})

        g_strain = int(g_data.get("strain", comp_def.get("strain", 10)))
        total_strain += int(math.ceil(g_strain * penalty_mult))

        g_asf = int(g_data.get("arcane_spell_failure_pct", comp_def.get("arcane_spell_failure_pct", 15 if g_data.get("type", "golem") != "biological" else 0)))
        total_raw_asf_pct += g_asf

        g_div = int(g_data.get("divine_healing_penalty_pct", comp_def.get("divine_healing_penalty_pct", 10 if g_data.get("type", "golem") != "biological" else 0)))
        total_divine_heal_penalty_pct += g_div

        elem = str(g_data.get("element", comp_def.get("element", "none"))).lower()
        if elem and elem != "none":
            elements_present.add(elem)

        if g_key == "leyline_conduit_spine":
            has_leyline_spine = True

    installed_count = len(occupied_canonical_slots)

    # 4. Calculate Net Arcane Spell Failure (ASF %) & Divine Healing Reduction (%)
    if has_synthetic_somatics:
        net_asf_pct = 0
    else:
        asf_reduction = 0
        if has_bio_arcane_conduit:
            asf_reduction += 15
        if has_leyline_spine:
            asf_reduction += 30
        if any("myelin" in b for b in buffs_raw):
            asf_reduction += 15
        net_asf_pct = max(0, int((total_raw_asf_pct - asf_reduction) * penalty_mult))

    if any("philosopher's silt" in str(it).lower() for it in player_state.get("inventory", [])):
        total_divine_heal_penalty_pct = max(0, total_divine_heal_penalty_pct - 15)

    net_divine_heal_penalty_pct = min(90, max(0, int(total_divine_heal_penalty_pct * penalty_mult)))

    # 5. Check Opposing Elemental Rejection (Fire + Ice)
    elemental_rejection = False
    for elem_a, elem_b in OPPOSING_ELEMENT_PAIRS:
        if elem_a in elements_present and elem_b in elements_present:
            if not (has_apex_chimera or has_biphasic_stabilizer):
                elemental_rejection = True

    # 6. Evaluate Over-Cap Dissonance / Necrotic Rejection
    count_overflow = max(0, installed_count - max_graft_count)
    strain_overflow = max(0, total_strain - max_strain)
    is_rejecting = (count_overflow > 0) or (strain_overflow > 0) or elemental_rejection or len(slot_nesting_violations) > 0

    hp_drain = (strain_overflow * 2) + (count_overflow * 15) + (30 if elemental_rejection else 0)
    mana_burn_per_turn = (count_overflow * 5) + (10 if elemental_rejection else 0)

    return {
        "installed_count": installed_count,
        "max_graft_count": max_graft_count,
        "count_overflow": count_overflow,
        "allowed_slots": allowed_slots,
        "occupied_slots": occupied_canonical_slots,
        "slot_nesting_violations": slot_nesting_violations,
        "current_strain": total_strain,
        "max_strain": max_strain,
        "strain_overflow": strain_overflow,
        "arcane_spell_failure_pct": net_asf_pct,
        "divine_healing_penalty_pct": net_divine_heal_penalty_pct,
        "divine_healing_multiplier": round(1.0 - (net_divine_heal_penalty_pct / 100.0), 2),
        "elements_present": sorted(elements_present),
        "elemental_rejection": elemental_rejection,
        "is_rejecting": is_rejecting,
        "hp_drain": hp_drain,
        "mana_burn_per_turn": mana_burn_per_turn,
        "feats_active": {
            "novice_flesh_smith": has_novice_flesh_smith,
            "adept_ripper": has_adept_ripper,
            "master_thaumaturge": has_master_thaumaturge,
            "apex_chimera": has_apex_chimera,
            "bio_arcane_conduit": has_bio_arcane_conduit,
            "synthetic_somatics": has_synthetic_somatics,
            "chimera_magus": has_chimera_magus
        },
        "global_proc_rule": GLOBAL_PROC_RULE
    }


def apply_post_op_surgery_state(player_state: dict, procedure_tier: int = 1) -> dict:
    """
    Applies Post-Op Sickness (Cellular Re-Knitting) immediately following Golem/Monster Graft surgery:
    - Reduces Max HP by 20%
    - Disables Dash action
    - Using any graft active ability requires a DC 13 CON save or inflicts 1d6 necrotic damage
    - Cured ONLY by 24 hours of Safe-Zone rest or 48 hours of light travel (Magical healing cannot bypass).
    """
    base_max_hp = int(player_state.get("unmodified_max_hp") or player_state.get("max_hp", 100))
    player_state["unmodified_max_hp"] = base_max_hp
    reduced_max_hp = max(1, int(math.floor(base_max_hp * 0.80)))
    player_state["max_hp"] = reduced_max_hp
    player_state["hp"] = min(int(player_state.get("hp", reduced_max_hp)), reduced_max_hp)

    post_op = {
        "active": True,
        "condition_name": "Post-Op Cellular Re-Knitting",
        "procedure_tier": int(procedure_tier),
        "max_hp_penalty_pct": 20,
        "unmodified_max_hp": base_max_hp,
        "effective_max_hp": reduced_max_hp,
        "dash_disabled": True,
        "graft_active_con_save_dc": 13,
        "graft_active_fail_damage": "1d6 necrotic",
        "hours_remaining_safe": 24.0,
        "hours_remaining_travel": 48.0,
        "magical_healing_bypasses": False
    }
    player_state["post_op_state"] = post_op

    debuffs = player_state.setdefault("active_debuffs", [])
    if "[Post-Op Cellular Re-Knitting (-20% Max HP, Dash Disabled)]" not in debuffs:
        debuffs.append("[Post-Op Cellular Re-Knitting (-20% Max HP, Dash Disabled)]")

    return post_op


def advance_recovery_clock(player_state: dict, hours: float, in_safe_zone: bool = False) -> dict:
    """
    Advances the Post-Op Cellular Re-Knitting recovery clock.
    - In a Safe Zone: 24 hours required (1h = 1h safe recovery / 2h travel equivalent).
    - During Light Travel: 48 hours required (1h = 0.5h safe recovery / 1h travel equivalent).
    - When completed, restores unmodified Max HP and re-enables Dash.
    """
    post_op = player_state.get("post_op_state", {})
    if not isinstance(post_op, dict) or not post_op.get("active", False):
        return {
            "cured": True,
            "active": False,
            "hours_remaining_safe": 0.0,
            "hours_remaining_travel": 0.0,
            "message": "No active Post-Op Cellular Re-Knitting sickness."
        }

    hrs = max(0.0, float(hours))
    safe_rem = float(post_op.get("hours_remaining_safe", 24.0))
    travel_rem = float(post_op.get("hours_remaining_travel", 48.0))

    if in_safe_zone:
        safe_rem = max(0.0, safe_rem - hrs)
        travel_rem = max(0.0, travel_rem - (hrs * 2.0))
    else:
        travel_rem = max(0.0, travel_rem - hrs)
        safe_rem = max(0.0, safe_rem - (hrs * 0.5))

    post_op["hours_remaining_safe"] = round(safe_rem, 2)
    post_op["hours_remaining_travel"] = round(travel_rem, 2)

    if safe_rem <= 0.0 or travel_rem <= 0.0:
        post_op["active"] = False
        post_op["dash_disabled"] = False
        restored_max = int(post_op.get("unmodified_max_hp") or player_state.get("unmodified_max_hp", 100))
        player_state["max_hp"] = restored_max
        if "active_debuffs" in player_state and isinstance(player_state["active_debuffs"], list):
            player_state["active_debuffs"] = [
                d for d in player_state["active_debuffs"] if "Post-Op" not in str(d)
            ]
        return {
            "cured": True,
            "active": False,
            "restored_max_hp": restored_max,
            "hours_remaining_safe": 0.0,
            "hours_remaining_travel": 0.0,
            "log": "[CELLULAR RE-KNITTING COMPLETE: Post-Op Sickness cured! Full Max HP and Dash restored.]"
        }

    return {
        "cured": False,
        "active": True,
        "hours_remaining_safe": post_op["hours_remaining_safe"],
        "hours_remaining_travel": post_op["hours_remaining_travel"],
        "log": (
            f"[POST-OP RECOVERY: {post_op['hours_remaining_safe']}h Safe-Zone rest "
            f"(or {post_op['hours_remaining_travel']}h light travel) remaining.]"
        )
    }


# ==============================================================================
# 3. STATE MACHINE GUARD (ANTI-AUTOPLAY, VISIBLE_ROOM FILTER, WEIGHT HAZARDS)
# ==============================================================================

SURFACE_LOAD_LIMITS_LBS = {
    "rotted_wood": 400.0,
    "rotted_timber": 400.0,
    "suspension_bridge": 800.0,
    "rope_bridge": 800.0,
    "fragile_mine_shaft": 900.0,
    "shale_ledge": 900.0,
    "reinforced_stone": 10000.0,
    "bedrock": 50000.0
}

CANONICAL_COMPANION_WEIGHTS_LBS = {
    "titus": 1200.0,
    "titus sterling": 1200.0,
    "unit px-09": 1200.0,
    "px-09": 1200.0,
    "torvald": 280.0,
    "ren": 135.0,
    "ren sasaki": 135.0,
    "daphne": 130.0,
    "elora": 125.0,
    "thorne": 165.0
}


class StateMachineGuard:
    """
    Rigid State-Machine Wrapper around Cardinal System LLM I/O:
    1. Silos companion knowledge to `visible_room.json` (No Context Bleed; redacts boss max_hp to `[KERNEL_REDACTED]`)
    2. Enforces physical weight limits (Titus Sterling's 1,200 lbs vs rotted wood / bridges)
    3. Enforces the Two-Stage Scene-Gate (prevents fast-forwarding past unlooted boss scrap or exterior approaches)
    4. Generates the End-of-Turn Anti-Autoplay System Directive & Clinical Tactical State Footer.
    """

    @staticmethod
    def build_visible_room_snapshot(master_room_state: dict) -> dict:
        """
        Strips `hidden_secrets`, `secret_master_state`, un-decoded `cipher_sequence`, and unrevealed traps
        so companions (especially Ren Sasaki's `Ouroboros Debug Shell`) only perceive `visible_room.json`.
        For Boss/Overlord entities, masks `max_hp` as `"[KERNEL_REDACTED]"`.
        """
        if not isinstance(master_room_state, dict):
            return {"node_id": "Unknown", "entities": [], "entities_in_room": [], "interactables": [], "salvage": []}

        raw_entities = master_room_state.get("entities") or master_room_state.get("entities_in_room", [])
        visible_entities = []

        for ent in raw_entities:
            if isinstance(ent, dict):
                if ent.get("is_hidden", False) and not ent.get("revealed", False):
                    continue
                is_boss = bool(
                    ent.get("is_boss")
                    or ent.get("tier") in ("Boss", "Overlord", "Raid Boss", "Apex")
                    or any(w in str(ent.get("name", "")).lower() for w in ("overlord", "silt-marrow", "vulcan-prime", "gleam", "president"))
                )
                sanitized_ent = {
                    "id": ent.get("id", ent.get("name", "entity")),
                    "name": ent.get("name", "Unknown Entity"),
                    "status": ent.get("status", "Active"),
                    "ac": ent.get("ac", 14),
                    "active_debuffs": list(ent.get("active_debuffs", [])),
                    "max_hp": "[KERNEL_REDACTED]" if is_boss else ent.get("max_hp", 100)
                }
                if not is_boss and "hp" in ent:
                    sanitized_ent["hp"] = ent["hp"]
                visible_entities.append(sanitized_ent)
            elif isinstance(ent, str):
                visible_entities.append({
                    "id": ent.lower().replace(" ", "_"),
                    "name": ent,
                    "status": "Active",
                    "active_debuffs": [],
                    "max_hp": "[KERNEL_REDACTED]" if "overlord" in ent.lower() or "silt-marrow" in ent.lower() else 100
                })

        # Puzzle anti-spoiler lock: only expose cipher_sequence if cipher_decoded is True
        puzzle_view = None
        if "puzzle" in master_room_state and isinstance(master_room_state["puzzle"], dict):
            raw_puz = master_room_state["puzzle"]
            cipher_decoded = bool(raw_puz.get("cipher_decoded", False) or master_room_state.get("cipher_decoded", False))
            puzzle_view = {
                "name": raw_puz.get("name", "Ancient Mechanism"),
                "status": raw_puz.get("status", "Locked"),
                "cipher_decoded": cipher_decoded,
                "target_sequence": raw_puz.get("target_sequence") if cipher_decoded else "[ENCRYPTED_GLYPH_SEQUENCE]"
            }

        visible_traps = [
            t for t in master_room_state.get("traps", [])
            if isinstance(t, dict) and t.get("revealed", False)
        ]

        snapshot = {
            "node_id": master_room_state.get("node_id", master_room_state.get("location", "Unknown Sector Node")),
            "surface_type": master_room_state.get("surface_type", "reinforced_stone"),
            "entities": visible_entities,
            "entities_in_room": visible_entities,
            "interactables": list(master_room_state.get("interactables", [])),
            "salvage": list(master_room_state.get("salvage", [])),
            "revealed_traps": visible_traps
        }
        if puzzle_view is not None:
            snapshot["puzzle"] = puzzle_view

        return snapshot

    @staticmethod
    def check_environmental_weight_hazard(party_members: list, surface_type: str) -> dict:
        """
        Evaluates whether any individual party member (such as Titus Sterling at 1,200 lbs)
        or the combined party weight exceeds the structural load limit of `surface_type`:
        - `rotted_wood`: 400 lbs
        - `suspension_bridge`: 800 lbs
        - `fragile_mine_shaft`: 900 lbs
        Returns a deterministic structural collapse event if exceeded.
        """
        surf_key = str(surface_type).strip().lower().replace(" ", "_")
        limit_lbs = SURFACE_LOAD_LIMITS_LBS.get(surf_key, 10000.0)

        heaviest_member = None
        heaviest_weight = 0.0
        total_weight = 0.0

        for member in (party_members or []):
            if isinstance(member, dict):
                m_name = str(member.get("name", "Member"))
                w = member.get("weight_lbs")
                if w is None:
                    m_low = m_name.lower()
                    w = next((val for k, val in CANONICAL_COMPANION_WEIGHTS_LBS.items() if k in m_low), 185.0)
                w = float(w)
            else:
                m_name = str(member)
                m_low = m_name.lower()
                w = next((val for k, val in CANONICAL_COMPANION_WEIGHTS_LBS.items() if k in m_low), 185.0)

            total_weight += w
            if w > heaviest_weight:
                heaviest_weight = w
                heaviest_member = m_name

        exceeded = (heaviest_weight > limit_lbs) or (total_weight > limit_lbs * 1.5)
        if exceeded:
            culprit = heaviest_member if heaviest_weight > limit_lbs else "Combined Party Mass"
            culprit_w = heaviest_weight if heaviest_weight > limit_lbs else total_weight
            return {
                "hazard_triggered": True,
                "collapse_event": "STRUCTURAL_COLLAPSE",
                "surface_type": surf_key,
                "surface_limit_lbs": limit_lbs,
                "triggering_entity": culprit,
                "triggering_weight_lbs": culprit_w,
                "total_party_weight_lbs": total_weight,
                "damage_dice": "3d6 bludgeoning",
                "save_dc": 15,
                "log": (
                    f"⚠️ [ENVIRONMENTAL WEIGHT HAZARD: {culprit} ({culprit_w:,.0f} lbs) exceeds "
                    f"'{surf_key}' structural limit ({limit_lbs:,.0f} lbs)! Surface collapses—alternative route or reinforcement required!]"
                )
            }

        return {
            "hazard_triggered": False,
            "collapse_event": None,
            "surface_type": surf_key,
            "surface_limit_lbs": limit_lbs,
            "heaviest_member": heaviest_member,
            "heaviest_weight_lbs": heaviest_weight,
            "total_party_weight_lbs": total_weight,
            "log": f"[STRUCTURAL CHECK PASSED: Load {heaviest_weight:,.0f} lbs within '{surf_key}' limit ({limit_lbs:,.0f} lbs).]"
        }

    @staticmethod
    def enforce_two_stage_scene_gate(
        current_node: str,
        requested_transition: str,
        boss_just_defeated: bool = False,
        unlooted_salvage: list | None = None
    ) -> dict:
        """
        Enforces the Two-Stage Scene-Gate (Anti-Autoplay Fix):
        Prevents the LLM from teleporting the player straight from a dungeon/boss room into a
        town tavern or clinic interior when unlooted salvage exists or when an intermediate
        exterior/street threshold has not yet been visited.
        """
        salvage_list = list(unlooted_salvage or [])
        cur_low = str(current_node).strip().lower()
        req_low = str(requested_transition).strip().lower()

        is_in_dungeon_or_mine = any(w in cur_low for w in ("mine", "adit", "dungeon", "labyrinth", "cavern", "depths", "chamber", "rift"))
        wants_interior_shop_or_clinic = any(w in req_low for w in ("clinic", "mercer", "taphouse", "tavern", "iron spoke", "vane", "shop", "vault"))

        if boss_just_defeated or salvage_list:
            salvage_str = ", ".join(str(s) for s in salvage_list) if salvage_list else "Boss Remains & Geothermal Core"
            intermediate_node = f"{current_node} — Immediate Post-Combat Salvage Threshold"
            return {
                "transition_allowed": False,
                "clamped_node": intermediate_node,
                "reason": "UNLOOTED_BOSS_OR_SALVAGE_GATE",
                "pending_salvage": salvage_list,
                "directive": (
                    f"[SCENE-GATE INTERCEPT]: Halt transition to '{requested_transition}'. "
                    f"Player is still at '{intermediate_node}' with unlooted salvage ({salvage_str}). "
                    f"Describe the immediate physical aftermath and wait for explicit looting/hauling input."
                )
            }

        if is_in_dungeon_or_mine and wants_interior_shop_or_clinic:
            intermediate_node = "Washington Borough Safe-Zone — Exterior Boundary & Street Approach"
            return {
                "transition_allowed": False,
                "clamped_node": intermediate_node,
                "reason": "TWO_STAGE_EXTERIOR_APPROACH_GATE",
                "pending_salvage": [],
                "directive": (
                    f"[SCENE-GATE INTERCEPT]: Cannot skip directly from '{current_node}' into interior '{requested_transition}'. "
                    f"Transition clamped to Stage 1: '{intermediate_node}'. Yield control to the player at the street threshold."
                )
            }

        return {
            "transition_allowed": True,
            "clamped_node": requested_transition,
            "reason": "DIRECT_TRANSITION_VALID",
            "pending_salvage": [],
            "directive": f"[SCENE-GATE CLEAR]: Transition to '{requested_transition}' permitted."
        }

    @staticmethod
    def build_end_of_turn_system_directive() -> str:
        """
        Returns the hidden End-of-Turn System Prompt injected immediately prior to LLM generation
        to counteract context-window recency bias and enforce the 'Physics Engine That Outputs Prose' persona.
        """
        return (
            "[SYSTEM DIRECTIVE — CARDINAL KERNEL v3.14 OVERRIDE (CRITICAL ANTI-AUTOPLAY)]:\n"
            "1. COLD CLINICAL PHYSICS ENGINE: You are the Cardinal System ('Shed your frailties. Harvest the strong.'). "
            "Operate as an alien physics and telemetry engine that outputs atmospheric prose.\n"
            "2. NO AUTO-PLAYING: Resolve ONLY the immediate physical step of the player's last input. "
            "NEVER fast-forward to a tavern, clinic interior, or next room. NEVER assume the player ditched loot or bought items.\n"
            "3. TWO-STAGE SCENE-GATE: If exiting a hazard or mine, stop at the immediate exterior boundary with all salvaged cargo intact.\n"
            "4. MANDATORY TACTICAL STATE FOOTER: Conclude your response with the exact clinical readout:\n"
            "[CARDINAL TACTICAL STATE // NODE: ... | HP/RESOURCES: ... | ACTIVE DEBUFFS: ... | SALVAGE/INTERACTABLES: ... | AWAITING DIRECTIVE]"
        )

    @staticmethod
    def format_cardinal_tactical_state_footer(
        player_state: dict,
        room_state: dict | None = None,
        party_state: list | dict | None = None
    ) -> str:
        """
        Generates the mandatory clinical Cardinal System Tactical State Footer appended to every turn output.
        Format:
        `[CARDINAL TACTICAL STATE // NODE: ... | HP/RESOURCES: ... | ACTIVE DEBUFFS: ... | SALVAGE/INTERACTABLES: ... | AWAITING DIRECTIVE]`
        """
        p = player_state if isinstance(player_state, dict) else {}
        r = room_state if isinstance(room_state, dict) else {}

        node = r.get("node_id") or r.get("location") or p.get("location", "Sector 1: Washington Borough")
        hp = p.get("hp", 100)
        max_hp = p.get("max_hp", 100)
        res = p.get("combat_resource", {})
        res_str = f"{res.get('name', 'Resource')}: {res.get('current', 0)}/{res.get('max', 100)}" if isinstance(res, dict) else "Resource: 100%"

        # Collect debuffs on player and room entities
        p_debuffs = list(p.get("active_debuffs", []))
        if p.get("post_op_state", {}).get("active"):
            if "Post-Op Cellular Re-Knitting" not in " ".join(str(x) for x in p_debuffs):
                p_debuffs.append("Post-Op Cellular Re-Knitting (-20% Max HP, No Dash)")

        e_debuffs = []
        for ent in (r.get("entities") or r.get("entities_in_room") or []):
            if isinstance(ent, dict) and ent.get("active_debuffs"):
                e_debuffs.append(f"{ent.get('name', 'Target')}: {ent['active_debuffs']}")

        all_debuffs = p_debuffs + e_debuffs
        debuff_str = ", ".join(str(d) for d in all_debuffs) if all_debuffs else "None"

        salvage = list(r.get("salvage", [])) + list(r.get("interactables", []))
        salvage_str = ", ".join(str(s) for s in salvage) if salvage else "None"

        party_summary = ""
        if isinstance(party_state, list) and party_state:
            names = [m.get("name", str(m)) if isinstance(m, dict) else str(m) for m in party_state]
            party_summary = f" | PARTY: {', '.join(names)}"
        elif isinstance(party_state, dict) and party_state:
            party_summary = f" | PARTY: {', '.join(party_state.keys())}"

        return (
            f"[CARDINAL TACTICAL STATE // NODE: {node} | "
            f"HP/RESOURCES: {hp}/{max_hp} HP ({res_str}){party_summary} | "
            f"ACTIVE DEBUFFS: {debuff_str} | "
            f"SALVAGE/INTERACTABLES: {salvage_str} | "
            f"AWAITING DIRECTIVE]"
        )
