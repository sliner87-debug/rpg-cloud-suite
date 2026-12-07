"""
Deterministic Dice, Attribute Math, 4-Tier Anti-Plot Armor Outcome Matrix,
Bidirectional Enemy HP/Cooldown/Loot Engine, Tri-System Clash Integration,
and [KERNEL TELEMETRY] Builder for [System] RPG: Sector-07882.
"""

import json
import math
import os
import random
import re
from typing import Any, Dict, List, Optional, Tuple

from backend.tri_system_engine import (
    EXECUTION_PROTOCOLS,
    ensure_tri_system_state,
    evaluate_tri_system_clash,
)


ATTRIBUTE_KEYS = ("STR", "DEX", "CON", "INT", "WIS", "CHA")

OUTCOME_TIERS = {
    "CRITICAL_FAILURE": "[CRITICAL FAILURE]",
    "FAILURE": "[DEFLECTED / FAILURE]",
    "COSTLY_SUCCESS": "[COSTLY SUCCESS]",
    "CLEAN_SUCCESS": "[CLEAN SUCCESS]",
    "CRITICAL_SUCCESS": "[CRITICAL EXECUTION]",
}

WAR_TITHE_ALERTS = [
    "SYSTEM WAR-TITHE: <ERR_CLERICAL_TYPO_9901 // SOUL-CORE HARVEST QUOTA MONITORING>",
    "SYSTEM WAR-TITHE: <ERR_RUNIC_UNREGISTERED_SYNTAX // KERNEL FIREWALL DESYNC 0.04s>",
    "SYSTEM WAR-TITHE: <WARN_3R0R1010_OUTER_RING_PRESSURE // BROADCAST TITANIUM LOCK>",
    "SYSTEM WAR-TITHE: <AUDIT_OVERRIDE_85_PERCENT_PPV_ROYALTY_ACTIVE // GILDED_MAW_BLOCKED>",
    "SYSTEM WAR-TITHE: <GINNUNGAGAP_SHADOW_CONDUIT_DETECTED // BINDRUNE_4_ZERO_STRAIN>",
]


def compute_attribute_modifier(score: int) -> int:
    """Computes standard [System] RPG modifier: floor((score - 10) / 2)."""
    return math.floor((int(score) - 10) / 2)


def ensure_character_combat_ledgers(character: Dict[str, Any]) -> Dict[str, Any]:
    """Ensures character has structured `consumables`, `hel_typer_ammo`, `skill_cooldowns`, and `trophy_vault`."""
    if "consumables" not in character or not isinstance(character.get("consumables"), dict):
        character["consumables"] = {
            "hemostatic_salves": 3,
            "panacea_injectors": 1,
            "smelling_salts": 2,
            "aegis_injectors": 1,
            "breaching_charges": 2,
            "hel_typer_ammo": 80,
            "hel_typer_ammo_max": 100,
        }
    else:
        character["consumables"].setdefault("hemostatic_salves", 3)
        character["consumables"].setdefault("panacea_injectors", 1)
        character["consumables"].setdefault("smelling_salts", 2)

    if "hel_typer_ammo" not in character or not isinstance(character.get("hel_typer_ammo"), dict):
        character["hel_typer_ammo"] = {
            "current_drum": 50,
            "max_drum": 50,
            "spare_drums": 10,
        }
    if "cooldowns" not in character or not isinstance(character.get("cooldowns"), dict):
        character["cooldowns"] = {
            "Kinetic Fulcrum Rip": 0,
            "Frame-Skip Blink": 0,
        }
    if "skill_cooldowns" not in character or not isinstance(character.get("skill_cooldowns"), dict):
        character["skill_cooldowns"] = dict(character["cooldowns"])
    if "trophy_vault" not in character or not isinstance(character.get("trophy_vault"), list):
        character["trophy_vault"] = [
            "Tier-1 Arcane-Burmese Constrictor Core",
            "Tier-2 Void-Weaver Chitin Mandibles",
        ]
    sync_universal_skill_tags_to_character(character)
    return character


_CACHED_UNIVERSAL_SKILL_TAGS: Optional[List[Dict[str, Any]]] = None


def load_universal_skill_tag_matrix() -> List[Dict[str, Any]]:
    """
    Loads the 32 Universal [Skill Tags] (805+ grouped action verbs across 6 Pillars)
    synthesized on the Webserver (presets/universal_skill_tag_matrix.json).
    Guarantees that literally any action a player performs falls under a canonical [Skill Tag].
    """
    global _CACHED_UNIVERSAL_SKILL_TAGS
    if _CACHED_UNIVERSAL_SKILL_TAGS is not None:
        return _CACHED_UNIVERSAL_SKILL_TAGS

    preset_path = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "presets",
        "universal_skill_tag_matrix.json",
    )
    if os.path.exists(preset_path):
        try:
            with open(preset_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                tags = data.get("universal_skill_tags", [])
                if isinstance(tags, list) and len(tags) > 0:
                    _CACHED_UNIVERSAL_SKILL_TAGS = tags
                    return tags
        except Exception:
            pass
    return []


def sync_universal_skill_tags_to_character(character: Dict[str, Any]) -> None:
    """
    Attaches canonical Umbrella [Skill Tag] metadata and grouped action verbs to each
    skill on `character['skills']` and indexes all 32 Universal [Skill Tags].
    """
    if not isinstance(character, dict):
        return
    tags = load_universal_skill_tag_matrix()
    if not tags:
        return
    skills = character.get("skills", [])
    if not isinstance(skills, list):
        return

    for sk in skills:
        s_name_low = str(sk.get("name", "")).lower()
        for t_obj in tags:
            linked_low = str(t_obj.get("linked_canonical_skill", "")).lower()
            t_name_low = str(t_obj.get("tag_name", "")).lower()
            if (linked_low and (linked_low in s_name_low or s_name_low in linked_low)) or (
                t_name_low and t_name_low.strip("[]") in s_name_low
            ):
                sk["skill_tag"] = t_obj.get("tag_name", "")
                sk["short_tag"] = t_obj.get("short_tag", "")
                sk["pillar"] = t_obj.get("pillar", "")
                sk["governing_attrs"] = t_obj.get("governing_attrs", ["DEX"])
                # Merge grouped_actions into keywords for broad action matching
                existing_kw = {str(k).lower() for k in sk.get("keywords", [])}
                grouped = [str(g).lower() for g in t_obj.get("grouped_actions", [])]
                sk["grouped_actions"] = grouped
                for g_verb in grouped[:24]:
                    if g_verb not in existing_kw:
                        sk.setdefault("keywords", []).append(g_verb)
                        existing_kw.add(g_verb)
                break


def compute_viewer_rating_perks(
    viewership_multiplier: float,
    ppv_royalty_pct: int = 85,
) -> Dict[str, Any]:
    """
    Translates the player's live Viewer Rating (1.00x to 50.00x Sector Cap) and PPV Royalty %
    into tangible, deterministic combat, resource, economy, and progression bonuses applied every turn.
    """
    rating = max(1.0, min(50.0, float(viewership_multiplier or 1.0)))
    royalty_scale = max(0.15, float(ppv_royalty_pct or 85) / 85.0)

    if rating >= 50.0:
        tier_name = "TIER V: SECTOR-07882 HARD-CAP SOVEREIGN (50.00x)"
        roll_bonus = 4
        crit_threshold = 19  # Nat 19-20 both Critical Execution!
        nat1_protection = True  # Downgrades Nat 1 Critical Failure -> Deflected/Failure
        dt_shred = 2
        bc_mult = round(6.5 * royalty_scale, 2)
        passive_bc_per_turn = round(1700 * royalty_scale)
        passive_sta_regen = 8
        passive_blood_mp_regen = 2
        passive_strain_cooling = -2
        xp_mult = 2.0
        trade_discount_pct = 25
        summary = (
            "+4 Hype Roll Bonus | 19-20 Crit Range | Nat-1 Edit Protection | -2 Enemy DT | "
            f"+{passive_bc_per_turn:,} BC/turn | +8 STA & +2 Blood-MP/turn | -2% Strain/turn | 2.0x XP"
        )
    elif rating >= 40.0:
        tier_name = "TIER IV: GALACTIC PPV PHENOMENON (40.00x–49.99x)"
        roll_bonus = 3
        crit_threshold = 19
        nat1_protection = False
        dt_shred = 1
        bc_mult = round(5.0 * royalty_scale, 2)
        passive_bc_per_turn = round(1100 * royalty_scale)
        passive_sta_regen = 5
        passive_blood_mp_regen = 1
        passive_strain_cooling = -1
        xp_mult = 1.75
        trade_discount_pct = 15
        summary = (
            "+3 Hype Roll Bonus | 19-20 Crit Range | -1 Enemy DT | "
            f"+{passive_bc_per_turn:,} BC/turn | +5 STA & +1 Blood-MP/turn | 1.75x XP"
        )
    elif rating >= 25.0:
        tier_name = "TIER III: QUADRANT PRIME-TIME HEADLINER (25.00x–39.99x)"
        roll_bonus = 2
        crit_threshold = 20
        nat1_protection = False
        dt_shred = 1
        bc_mult = round(3.5 * royalty_scale, 2)
        passive_bc_per_turn = round(600 * royalty_scale)
        passive_sta_regen = 3
        passive_blood_mp_regen = 1
        passive_strain_cooling = 0
        xp_mult = 1.5
        trade_discount_pct = 10
        summary = (
            "+2 Hype Roll Bonus | -1 Enemy DT | "
            f"+{passive_bc_per_turn:,} BC/turn | +3 STA & +1 Blood-MP/turn | 1.5x XP"
        )
    elif rating >= 10.0:
        tier_name = "TIER II: SYNDICATE SECTOR CONTENDER (10.00x–24.99x)"
        roll_bonus = 1
        crit_threshold = 20
        nat1_protection = False
        dt_shred = 0
        bc_mult = round(2.0 * royalty_scale, 2)
        passive_bc_per_turn = round(250 * royalty_scale)
        passive_sta_regen = 2
        passive_blood_mp_regen = 0
        passive_strain_cooling = 0
        xp_mult = 1.25
        trade_discount_pct = 5
        summary = f"+1 Hype Roll Bonus | +{passive_bc_per_turn:,} BC/turn | +2 STA/turn | 1.25x XP"
    else:
        tier_name = "TIER I: LOCAL SUB-NODE FEED (1.00x–9.99x)"
        roll_bonus = 0
        crit_threshold = 20
        nat1_protection = False
        dt_shred = 0
        bc_mult = 1.0
        passive_bc_per_turn = 50
        passive_sta_regen = 0
        passive_blood_mp_regen = 0
        passive_strain_cooling = 0
        xp_mult = 1.0
        trade_discount_pct = 0
        summary = "Base Broadcast Feed (+50 BC/turn | Reach 10.00x+ for Roll, Crit, & Regen Perks)"

    return {
        "rating": rating,
        "tier_name": tier_name,
        "roll_bonus": roll_bonus,
        "crit_threshold": crit_threshold,
        "nat1_protection": nat1_protection,
        "dt_shred": dt_shred,
        "bc_mult": bc_mult,
        "passive_bc_per_turn": passive_bc_per_turn,
        "passive_sta_regen": passive_sta_regen,
        "passive_blood_mp_regen": passive_blood_mp_regen,
        "passive_strain_cooling": passive_strain_cooling,
        "xp_mult": xp_mult,
        "trade_discount_pct": trade_discount_pct,
        "summary": summary,
    }


def is_system_query(text: str) -> bool:
    """
    Determines whether player input is an out-of-character (OOC) system query,
    database inspection, or rule inquiry rather than an in-character tactical combat action.
    """
    if not text or not isinstance(text, str):
        return False

    t = text.strip()
    lower = t.lower()

    # 1. Any explicit OOC prefix ({OOC: ...}, [OOC: ...], (OOC: ...), OOC: ...) is ALWAYS a zero-turn System Query
    if re.match(r"^[\[\{\(]*\s*ooc\b", lower):
        return True

    # Priority #2 {{System Override: Karrick}} is NEVER a read-only query; it is an active Root Kernel execution!
    if "system override" in lower or "system_override" in lower or "karrick_override" in lower or "[root override]" in lower:
        return False

    action_prefixes = (
        "attack", "strike", "fire", "shoot", "cast", "trigger", "initiate", "slam",
        "crush", "cleave", "dodge", "blink", "sidestep", "ram", "floor", "sprint",
        "leap", "charge", "spend", "consume", "crush 1x", "option a", "option b", "option c"
    )

    clean_body = re.sub(
        r"^[\[\{\(]*\s*(?:cardinal\s+system|system|arcane-kernel|kernel|query|ooc)[^\]\}\)]*[\]\}\)]*\s*",
        "",
        lower,
        flags=re.IGNORECASE,
    ).strip()
    for act in action_prefixes:
        if clean_body.startswith(act):
            return False

    query_bracket_patterns = (
        r"^[\[\{\(]*\s*(?:cardinal\s+system|system)\s*[:\]\}\)]*\s*(?:query|define|inspect|examine|give me|what|which|how|why|where|who|can i|do i|are there|display|list|show|check|explain|describe|mechanics|rules|sheet|character|skills|skill|unlearned|unlockable|unlock|learn|available|status|info|help)\b",
        r"^[\[\{\(]*\s*(?:query|inspect|define|rules|ooc|help|cardinal\s+system)\s*[:\]\}\)]\b",
        r"^[\[\{\(]*\s*arcane-kernel\s*[:\]\}\)]*\s*(?:query|status|readout|inspect|display|skills|unlearned|unlock)\b",
    )
    for pat in query_bracket_patterns:
        if re.search(pat, lower):
            return True

    if lower.startswith(("/query", "/define", "/inspect", "/skill", "/skills", "/sheet", "/help", "/rules", "/ooc", "/unlock")):
        return True

    nl_query_patterns = (
        r"^(?:what is|what are|what about|which|define|explain|describe|show me|display|list|tell me about|how does|how do)\s+(?:each\s+of\s+|all\s+of\s+|all\s+|my\s+|the\s+|any\s+|new\s+|unlearned\s+|unlockable\s+|unknown\s+)?(?:skill|skills|mechanic|mechanics|ability|abilities|weapon|item|rune|bindrune|spell|system|formula|perk|rank|ranks|character sheet)\b",
        r"(?:skills?|abilities)\s+(?:that\s+)?(?:i\s+don\'?t\s+know|i\s+do\s+not\s+(?:currently\s+)?know|don\'?t\s+i\s+know|do\s+i\s+not\s+(?:currently\s+)?know|i\s+haven\'?t\s+learned|to\s+learn|to\s+unlock|available\s+to\s+learn|unlearned|unlockable)",
        r"^(?:how\s+do\s+i|how\s+can\s+i|where\s+do\s+i)\s+(?:learn|unlock|acquire|get)\s+(?:new\s+|more\s+|other\s+)?(?:skills?|abilities|runes?|perks?)\b",
        r"^(?:what is|what are|define|explain)\s+(?:the\s+)?(?:mechanics|description|effect|cost|cooldown|origin|ranks)\s+(?:of|for|on)\b",
        r"^(?:what is|define)\s+\[?[a-zA-Z0-9\s\-\'\&]+\]?\s*\?*$",
        r"^can you (?:define|explain|show|describe|display|list)\b",
    )
    for pat in nl_query_patterns:
        if re.search(pat, lower):
            return True

    return False


CANONICAL_SKILL_DATABASE: Dict[str, Dict[str, Any]] = {
    "kinetic fulcrum rip": {
        "name": "Kinetic Fulcrum Rip",
        "rank": "Rank I (Initiate, +50% Rending / 0 DT)",
        "rank_bonus": 3,
        "classification": "Custom Unindexed Combat Macro (Physical / Leverage / Rending)",
        "origin": (
            "Forged in Zone 1 (Route 57 East Dollar Tree) combat against the Arcane-Burmese Constrictor "
            "by chaining two-handed warhammer/axe cleaves with lodged-weapon extraction physics."
        ),
        "trigger": (
            "Striking a target that already has an embedded weapon (axe, tomahawk, beak, spike) "
            "OR wrenching an impaled blade/tool free using two-handed leverage (Bec-de-Corbin Warhammer, Axe, Pry-Bar)."
        ),
        "effects": (
            "• +50% Bonus Rending Damage on the strike or extraction.\n"
            "• Bypasses 100% of remaining Carapace / Hide Damage Threshold (DT) (0 DT).\n"
            "• Inflicts mandatory [Structural Stagger] (breaks enemy stance / cancels charged telegraphs)."
        ),
        "higher_ranks": (
            "• **Rank II (Adept — +4 Bonus)**: +75% Rending Damage, 0 DT, rips off 1 intact armor plate/limb on extraction, and reduces cooldown from 2 Turns to 1 Turn.\n"
            "• **Rank III (Master — +5 Bonus)**: +100% Rending Damage (2.0x), triggers a 15-ft Chitin-Shrapnel cone (3d8 Piercing) behind the target, and refunds +10 Stamina on a limb/core rip."
        ),
        "cost": "10 Stamina (STA)",
        "cooldown": "2 Turns",
        "synergies": (
            "Pairs devastatingly with lodgable weapons (Woodsman's Double-Bit Axe, Tomahawk) and heavy leverage tools "
            "(All-Steel Warhammer, Lineman's Pry-Bar, or 'Weaver-Breaker')."
        ),
        "full_card_text": (
            "### 📜 [SYSTEM SKILL ARCHIVE: KINETIC FULCRUM RIP]\n\n"
            "**Classification:** Custom Unindexed Combat Macro | **Rank:** Rank I (Initiate)\n\n"
            "**Origin:** Forged in Zone 1 (Route 57 East Dollar Tree) during the Arcane-Burmese Constrictor battle by chaining "
            "two-handed warhammer/axe cleaves with embedded-weapon extraction physics.\n\n"
            "**Activation Condition:** Striking a target that already has a weapon lodged in its carapace/flesh OR wrenching "
            "an impaled weapon free using two-handed leverage.\n\n"
            "**Mechanical Effects:**\n"
            "- **Damage:** +50% Bonus Rending Damage\n"
            "- **Armor Penetration:** Bypasses 100% of remaining Carapace / Hide Damage Threshold (DT = 0)\n"
            "- **Crowd Control:** Inflicts mandatory **[Structural Stagger]** on the target\n"
            "- **Cost:** 10 Stamina (STA)\n"
            "- **Cooldown:** 2 Turns\n\n"
            "**Higher Ranks Unlock:**\n"
            "- **Rank II (Adept):** +75% Rending Damage, 1-Turn Cooldown, and strips 1 armor plate/limb on wrench.\n"
            "- **Rank III (Master):** +100% Rending Damage + 15-ft Chitin-Shrapnel Cone & +10 STA refund on core rip.\n\n"
            "**Tactical Synergies:** Embed a throwing axe, tomahawk, or harpoon on Turn 1, then trigger Kinetic Fulcrum Rip on Turn 2 "
            "with 'Weaver-Breaker' to shred heavy boss armor with zero DT penalty."
        ),
    },
    "esoteric norse runology": {
        "name": "Esoteric Norse Runology & Occult Lore",
        "rank": "Rank II (Adept, +19 Mod)",
        "rank_bonus": 5,
        "classification": "Academic & Primordial Bedrock Runology",
        "origin": "Pre-Initialization academic research in Old Norse linguistics combined with Ginnungagap Primordial Bedrock integration.",
        "trigger": "Passive / Inscription action / Spatial calculation.",
        "effects": "Inscribes Elder Futhark runes on weapons, armor, and terrain; deciphers arcane system architecture; calculates spatial dimensional geometries (+19 Mod).",
        "higher_ranks": (
            "• **Rank III (Master — Runelord of Yggdrasil, +6 Bonus)**: Unlocks **4-Rune Mythic Bindrunes**, reduces combat inscription time to a **Free Action**, and allows rewriting enemy `<Sy-ERR0R!>` hex-telegraphs mid-flight.\n"
            "• **Rank IV (Grandmaster — Sovereign Law-Carver, +8 Bonus)**: Carves permanent Realm-Pylons into Earth's bedrock that overwrite Syndicate Zone Rules in a 500-yard radius."
        ),
        "cost": "Varies by Inscription",
        "cooldown": "None (Subject to material and time constraints)",
        "synergies": "Fuels Bindrune #4 Galdr Links, Runic Doorways (Dimension Door), and Ginnungagap Shadow Conduits.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: ESOTERIC NORSE RUNOLOGY & OCCULT LORE]\n\n**Rank:** Rank II (Adept, +19 Mod)\n**Effect:** Inscribes Elder Futhark runes on gear/terrain; deciphers alien system architecture and dimensional mathematics.\n**Next Rank (Rank III Master):** Unlocks 4-Rune Mythic Bindrunes & Free-Action mid-combat runic inscription.",
    },
    "seiðr & galdr blood-weaving": {
        "name": "Seiðr & Galdr Blood-Weaving",
        "rank": "Rank II (Adept, +20 Mod)",
        "rank_bonus": 5,
        "classification": "Esoteric Vocal Chanting & Blood Sorcery",
        "origin": "Rooted in ancient Norse vocal chanting (galdr) and sorcery (seiðr), catalyzed by personal blood sacrifice and Ormundr familiar symbiosis.",
        "trigger": "Vocal invocation / Free action / Reaction.",
        "effects": "Invokes divine aspects (Thor's Voltaic Shockwave, Odin's Far-Sight, Vidar's Bedrock Stride, Freya's Gullveig Wildfire Burst, Ægishjálmur Helm of Awe). Can tap Ormundr's Blood-MP pool at 0% Runic Metabolic Strain.",
        "higher_ranks": (
            "• **Rank III (Master — Dual-Aspect Galdr Weaver, +6 Bonus)**: Simultaneously chant **2 Norse God Aspects** in a single breath (e.g., Thor + Vidar), increases Ormundr Blood-MP pool by **+8 Max**, and converts 25% of spell damage into Squad Temp-HP.\n"
            "• **Rank IV (Grandmaster — All-Father's Voice, +8 Bonus)**: Unlocks Sector-Wide Galdr Broadcast Chants that buff all 31 Allied SubAgents across Washington, NJ simultaneously."
        ),
        "cost": "Personal MP or Ormundr Blood-MP",
        "cooldown": "Varies by aspect",
        "synergies": "Taps Ormundr's blood reserves to cast mythic tier spells without incurring metabolic graft strain.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: SEIÐR & GALDR BLOOD-WEAVING]\n\n**Rank:** Rank II (Adept, +20 Mod)\n**Effect:** Vocal and blood sorcery invoking Norse god aspects; allows tapping Ormundr's Blood-MP at 0% strain.\n**Next Rank (Rank III Master):** Dual-Aspect simultaneous invocation & +8 Max Ormundr Blood-MP.",
    },
    "systems & crafting heuristics": {
        "name": "Systems & Crafting Heuristics (Vector Prime)",
        "rank": "Rank II (Adept)",
        "rank_bonus": 4,
        "classification": "Reverse-Engineering & Masterwork Synthesis",
        "origin": "Engineering and crafting heuristics adapted to reverse-engineer [System] artifacts, constructs, and foreign operating systems.",
        "trigger": "Inspection / Synthesis / Combat engineering.",
        "effects": "Free-action analysis of technical blueprints, weak points, and energy flows; operates Dvergr Hydraulic Armor-Press; crafts mythic weapons and armored panoplies.",
        "higher_ranks": (
            "• **Rank III (Master — Dvergr Forge-Architect, +5 Bonus)**: Unlocks **Tier-3 Mythic Alloy & Core Fusion**, allows instant field-hijacking of enemy `<Sy-ERR0R!>` turrets/spires on a DC 16 INT check, and adds **+1 Rune Slot** to all forged gear.\n"
            "• **Rank IV (Grandmaster — Kernel Engineer, +7 Bonus)**: Reverse-engineers Syndicate Drop-Pods and orbital relays into permanent Citadel war-machines."
        ),
        "cost": "Varies by craft",
        "cooldown": "None",
        "synergies": "Allows instant field identification of boss weak spots and enemy mechanical conduits.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: SYSTEMS & CRAFTING HEURISTICS (VECTOR PRIME)]\n\n**Rank:** Rank II (Adept)\n**Effect:** Instant structural analysis, reverse-engineering of foreign system tech, and masterwork forge crafting.\n**Next Rank (Rank III Master):** Tier-3 Mythic Core Fusion, +1 Rune Slot on forged gear, and live turret/spire hijacking.",
    },
    "ballistic & ranged marksmanship": {
        "name": "Ballistic & Ranged Marksmanship",
        "rank": "Rank II (Adept, +4 Hit / -25% DT)",
        "rank_bonus": 4,
        "classification": "Combat Firearms & Precision Ranged",
        "origin": "Tactical firearms mastery synchronized with runic recoil stabilization.",
        "trigger": "Ranged attack action.",
        "effects": "+4 to hit with firearms and projectile weapons; ignores 25% of target DT; unlocks Speed-Reload as a Free Minor Action; precision burst-fire with 'Hel-Typer' (.45 ACP Runic SMG).",
        "higher_ranks": (
            "• **Rank III (Master — Runic Ricochet & Deadeye, +5 Bonus)**: Ignores **50% of target DT**, rounds ricochet between up to **3 targets** via `Raidho` vectoring, and critical hits sever enemy weapon/tether conduits automatically.\n"
            "• **Rank IV (Grandmaster — Sovereign Gun-Kata, +7 Bonus)**: Allows dual-wielding 'Hel-Typer' and a two-handed melee weapon with zero penalty and 0-ammo runic phantom-rounds."
        ),
        "cost": "Ammunition",
        "cooldown": "None",
        "synergies": "Combines with Raidho+Kenaz+Thurisaz runic tracer rounds for hyper-penetration.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: BALLISTIC & RANGED MARKSMANSHIP]\n\n**Rank:** Rank II (Adept, +4 Hit / -25% DT)\n**Effect:** +4 to hit, ignores 25% DT, Free Minor Action Speed-Reload, and precision runic burst fire.\n**Next Rank (Rank III Master):** Ignores 50% DT & unlocks 3-Target Runic Ricochet.",
    },
    "outdoors craft & bushcraft": {
        "name": "Outdoors Craft & Bushcraft (Butcher's Eye)",
        "rank": "Rank II (Adept, -2 Enemy DT)",
        "rank_bonus": 4,
        "classification": "Field Anatomy & Survival Harvesting",
        "origin": "Field dressing, tracking, wilderness survival, and anatomical dissection.",
        "trigger": "Free Action / Harvest Action.",
        "effects": "Free-Action 'Butcher's Eye' anatomical scan revealing core locations and weak joints; axes and bladed weapons ignore 2 DT; harvest pristine Ley-Cores and biological graft plates without damage.",
        "higher_ranks": (
            "• **Rank III (Master — Apex Monster Vivisector, +5 Bonus)**: Ignores **4 Enemy DT** with axes/blades, extracts **2x Ley-Cores & Rare Mutagens** per boss kill, and allows mid-combat harvesting on a living boss below 25% HP.\n"
            "• **Rank IV (Grandmaster — Primordial Huntsman, +7 Bonus)**: Grants permanent +25% damage against any beast/insectoid species already harvested in the Trophy Vault."
        ),
        "cost": "None",
        "cooldown": "None",
        "synergies": "Reveals enemy weak spots for Kinetic Fulcrum Rip and prevents core destruction during salvage.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: OUTDOORS CRAFT & BUSHCRAFT (BUTCHER'S EYE)]\n\n**Rank:** Rank II (Adept, -2 Enemy DT)\n**Effect:** Free-Action Butcher's Eye scan, -2 enemy DT on bladed weapons, and pristine core harvesting.\n**Next Rank (Rank III Master):** -4 Enemy DT, 2x Core Yield, and live-boss core extraction below 25% HP.",
    },
    "professor's rage & pendulum/jump cleave": {
        "name": "Professor's Rage & Pendulum/Jump Cleave",
        "rank": "Rank I (Custom Macros, +4 INT to Melee)",
        "rank_bonus": 4,
        "classification": "Neuro-Kinetic Heavy Melee & Physics Cleave",
        "origin": "Banki's signature fusion of academic physics calculations (INT) with berserker two-handed warhammer/axe momentum.",
        "trigger": "Heavy melee cleave, leap attack, or pendulum swing with 'Weaver-Breaker' or 'Void-Stalker's Twin Fang'.",
        "effects": "Adds **INT Modifier (+INT)** directly to melee attack and damage rolls alongside STR; converts falling or vehicle-launch velocity into bonus sonic-boom shatter damage.",
        "higher_ranks": (
            "• **Rank II (Adept — Relativistic Fulcrum Cleave, +5 Bonus)**: Adds **BOTH +INT and +WIS Modifiers** to melee hit & damage, creates a 10-ft 40,000V grounding shockwave on impact, and grants immunity to knockback mid-swing.\n"
            "• **Rank III (Master — Mjölnir Tectonic Crater, +6 Bonus)**: Leap cleaves shatter terrain in a 25-ft radius, knocking all Tier-2/3 enemies prone and bypassing 100% of structural girder DT."
        ),
        "cost": "8 Stamina (STA)",
        "cooldown": "None",
        "synergies": "Scales directly with Banki's newly boosted INT and WIS attributes!",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: PROFESSOR'S RAGE & PENDULUM/JUMP CLEAVE]\n\n**Rank:** Rank I (Custom Macros, +4 INT to Melee)\n**Effect:** Adds INT modifier to melee hit/damage and converts leap/pendulum momentum into shatter damage.\n**Next Rank (Rank II Adept):** Adds BOTH +INT and +WIS modifiers to melee hit/damage + 10-ft 40,000V grounding shockwave!",
    },
    "pack-leader & familiar synchronization": {
        "name": "Pack-Leader & Familiar Synchronization",
        "rank": "Rank I (+2 Hit/DT to All Familiars)",
        "rank_bonus": 3,
        "classification": "Symbiotic Soul-Bond & Beast Pack Command",
        "origin": "Forged through Banki's blood-bond with Ormundr (Shadow-Wyrm) and the taming of Bjorn, Ursa, Spark-Fang, and Nyx.",
        "trigger": "Passive aura / Coordinated familiar strike.",
        "effects": "Grants **+2 Hit and +2 DT** to Ormundr and all 4 Tamed Beasts; allows shared sensory telemetry and zero-strain Blood-MP channeling through Bindrune #4.",
        "higher_ranks": (
            "• **Rank II (Adept — Ginnungagap Wing-Mount & Dual-Cast, +4 Bonus)**: Ormundr's wing-thrusters can carry Banki for **60-ft Free-Action Aerial Dashes**, all Familiars gain **+4 Hit / +3 DT**, and Ormundr can fire [Ginnungagap Breath] as a joint reaction to Banki's melee strikes.\n"
            "• **Rank III (Master — Sovereign Beast-Lord, +6 Bonus)**: Allows taming Tier-2.5/Tier-3 Elite Monsters and sharing Banki's equipped armor DT across the entire beast pack."
        ),
        "cost": "Passive / 0 Strain",
        "cooldown": "None",
        "synergies": "Links Banki, Ormundr, Bjorn, Ursa, Spark-Fang, and Nyx into a single shared neural reflex network.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: PACK-LEADER & FAMILIAR SYNCHRONIZATION]\n\n**Rank:** Rank I (+2 Hit/DT to All Familiars)\n**Effect:** +2 Hit/DT to Ormundr and all Tamed Beasts; enables zero-strain Blood-MP symbiosis.\n**Next Rank (Rank II Adept):** +4 Hit/+3 DT to all Familiars, 60-ft Free-Action Ormundr Wing-Dash, and Joint Breath Reactions.",
    },
    "heavy vehicle & armored convoy ramming": {
        "name": "Heavy Vehicle & Armored Convoy Ramming",
        "rank": "Rank I (+2 Ram / -50% Collision Dmg)",
        "rank_bonus": 3,
        "classification": "Mechanized Siege & Convoy Warfare",
        "origin": "Developed commanding Big Mike, Sal, and Dave in the 3x up-armored Mack Anthem semi-trucks along Route 57.",
        "trigger": "Vehicle ramming, mobile overwatch, or fighting from Mack Anthem #1 ('The Iron Chariot').",
        "effects": "**+2 to Vehicle Ramming & Mounted Combat checks**, reduces collision damage to friendly trucks by **50%**, and links the 50,000V Stag-Antler Bull-Bar to Bindrune #4.",
        "higher_ranks": (
            "• **Rank II (Adept — Jötunn-Chariot Overdrive, +4 Bonus)**: Reduces friendly truck collision damage by **80%**, adds **+3d10 Voltaic Ram Damage**, and allows all 3 Mack Anthems to form an electrified mobile fortress wall (DT 12).\n"
            "• **Rank III (Master — Bifrost Highway Express, +6 Bonus)**: Mack Anthem #1 can phase-shift through physical roadblocks/wreckage via `Raidho` runic overdrive at 80 MPH."
        ),
        "cost": "Diesel / Capacitor Charge",
        "cooldown": "None",
        "synergies": "Turns Big Mike's 20-ton Mack Anthem #1 into a boss-shattering siege weapon.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: HEAVY VEHICLE & ARMORED CONVOY RAMMING]\n\n**Rank:** Rank I (+2 Ram / -50% Collision Dmg)\n**Effect:** +2 Ramming/Mounted checks and -50% collision damage to Mack Anthem trucks.\n**Next Rank (Rank II Adept):** -80% collision damage, +3d10 Voltaic Bull-Bar damage, and DT 12 Mobile Fortress formation.",
    },
    "fourth-wall crowd-worker": {
        "name": "Fourth-Wall Crowd-Worker",
        "rank": "Rank II (Adept, 20% Kiosk Discount)",
        "rank_bonus": 4,
        "classification": "Broadcast Manipulation & Sponsor Engagement",
        "origin": "Direct metagame interaction with the Intergalactic 'Broadcast Overlay' and cosmic viewers.",
        "trigger": "Dialogue / Stream address / Sponsor appeal.",
        "effects": "+2 to Sponsor Favor checks; unlocks live Syndicate Bounty negotiations and instant VIP Sponsor Drop Pods; 20% discount on System Kiosk and Broadcast Shop purchases.",
        "higher_ranks": (
            "• **Rank III (Master — Showrunner's Executive Veto, +5 Bonus)**: Increases System Kiosk & Citadel Upgrade discount to **35%**, adds **+25% faster Paid Assistance Pool fill rate**, and allows Banki to **hijack Hostile Sabotage Drop-Pods** (converting 50% of enemy sabotage BC into his own wallet!).\n"
            "• **Rank IV (Grandmaster — Star-Stream Majority Shareholder, +7 Bonus)**: Banki claims a 5% dividend on all bets placed across Sector-07882, whether bettors win or lose."
        ),
        "cost": "None",
        "cooldown": "None",
        "synergies": "Directly drives Viewership Multiplier up to the 50.00x Sector Cap for massive BC payouts.",
        "full_card_text": "### 📜 [SYSTEM SKILL ARCHIVE: FOURTH-WALL CROWD-WORKER]\n\n**Rank:** Rank II (Adept, 20% Kiosk Discount)\n**Effect:** +2 Sponsor Favor, live bounty drop unlocks, and 20% System Kiosk purchase discount.\n**Next Rank (Rank III Master):** 35% Kiosk Discount, +25% Paid Assistance fill rate, and Hostile Sabotage BC Hijack.",
    },
}


def format_all_character_skills_archive_card(character: Dict[str, Any]) -> str:
    """
    Renders a 100% canonical, zero-hallucination Markdown Archive Card of ALL skills
    on Jarl Banki's character sheet, their Umbrella [Skill Tag], their Grouped Actions,
    their current Rank & mechanical effects, and what evolving each skill to higher ranks unlocks.
    """
    sync_universal_skill_tags_to_character(character)
    attrs = character.get("attributes", {})
    upg = character.get("unspent_upgrades", {})
    skills = character.get("skills", [])
    all_tags = load_universal_skill_tag_matrix()
    total_verbs = sum(len(t.get("grouped_actions", [])) for t in all_tags)

    lines = [
        "### 📜 [SYSTEM KERNEL // COMPLETE CANONICAL SKILL MATRIX, `[SKILL TAGS]` & EVOLUTION PREVIEW]",
        f"**Avatar:** `{character.get('name', 'Jarl Banki')}` | **Level:** `{character.get('level', 6)}` | "
        f"**Attributes:** `STR {attrs.get('STR', 12)} | DEX {attrs.get('DEX', 14)} | CON {attrs.get('CON', 12)} | INT {attrs.get('INT', 22)} | WIS {attrs.get('WIS', 14)} | CHA {attrs.get('CHA', 12)}`",
        f"**Available Upgrades:** `{upg.get('attribute_points', 2)} Unspent Attribute Points` | **`{upg.get('skill_evolution_tokens', 1)}x Skill Evolution Token Ready`** | **Universal `[Skill Tag]` Coverage:** `{len(all_tags)} Umbrella [Tags] // {total_verbs} Grouped Actions`",
        "",
        "---",
    ]

    for idx, sk in enumerate(skills, 1):
        s_name = sk.get("name", "Skill")
        s_rank = sk.get("rank", "Rank I")
        s_bonus = sk.get("rank_bonus", 3)
        s_tag = sk.get("skill_tag") or f"[{s_name}]"
        s_short = sk.get("short_tag") or s_tag
        s_pillar = sk.get("pillar", "Core Combat & Runic")
        grouped_verbs = sk.get("grouped_actions") or sk.get("keywords", [])

        # Match in CANONICAL_SKILL_DATABASE
        matched_db = None
        s_low = s_name.lower()
        for k, v in CANONICAL_SKILL_DATABASE.items():
            if k in s_low or v.get("name", "").lower() == s_low:
                matched_db = v
                break

        eff = matched_db.get("effects", "").replace("\n", " ") if matched_db else (sk.get("effect") or f"+{s_bonus} Rank Bonus to {', '.join(sk.get('keywords', []))}.")
        higher = matched_db.get("higher_ranks", "• **Next Rank**: +1 Rank Bonus & expanded tactical mastery.") if matched_db else "• **Next Rank**: +1 Rank Bonus."
        cost_cd = f"Cost: `{matched_db.get('cost', 'None')}` | Cooldown: `{matched_db.get('cooldown', 'None')}`" if matched_db else "Cost: `Standard`"
        verbs_preview = ", ".join(f"`{v}`" for v in grouped_verbs[:18])
        if len(grouped_verbs) > 18:
            verbs_preview += f", *+{len(grouped_verbs) - 18} more*"

        lines.append(f"#### {idx}. **{s_name}** — `{s_rank}` (`+{s_bonus} Roll Bonus` | {cost_cd})")
        lines.append(f"- **Umbrella `[Skill Tag]`:** **`{s_tag}`** (`{s_short}` | *{s_pillar}*)")
        lines.append(f"- **Grouped Actions Under This `[Tag]` ({len(grouped_verbs)} triggers):** {verbs_preview}")
        lines.append(f"- **Current Rank Capabilities:** {eff}")
        lines.append(f"- **Higher Rank Evolution Unlocks (1x Skill Evolution Token):**\n{higher}")
        lines.append("")

    lines.append("---")
    lines.append(
        "💡 **How to Evolve Any Skill Above:** Type `[System: Spend 1 Skill Evolution Token to evolve <Skill Name> to the next Rank]` "
        "either as a free OOC command or at the start of your next tactical turn!\n"
        "🏷️ **Want to see all 30 Umbrella `[Skill Tags]` (805 Grouped Actions across every possible TTRPG action)?** Click **🏷️ All 30 [Skill Tags] (805 Actions)** or ask `[System: Query - Show all 30 Universal [Skill Tags] and Grouped Actions]`."
    )
    return "\n".join(lines)


def parse_and_apply_inline_attribute_allocations(
    action_text: str,
    character: Dict[str, Any],
) -> List[str]:
    """
    Detects inline player commands such as:
      - `[System: Drop 4 points in intelligence, 4 in Wisdom.]`
      - `Spend 2 points in CON, 2 in DEX`
      - `Put 4 in INT and 4 in WIS`
    In RPG/LitRPG parlance, 'drop/put/spend/invest/allocate/add X points in [Stat]' means
    INVESTING Unspent Attribute Points to INCREASE that attribute!
    Applies the changes directly to `character['attributes']` and `character['unspent_upgrades']['attribute_points']`
    and returns a list of human-readable execution logs for `[KERNEL TELEMETRY]`.
    """
    if not action_text or not isinstance(character, dict):
        return []

    upg = character.setdefault("unspent_upgrades", {"attribute_points": 0, "skill_evolution_tokens": 1})
    avail_pts = int(upg.get("attribute_points", 0))
    if avail_pts <= 0:
        return []

    lower = action_text.lower()
    if not any(w in lower for w in ("point", "points", "int", "intelligence", "wis", "wisdom", "str", "strength", "dex", "dexterity", "con", "constitution", "cha", "charisma")):
        return []
    if not any(v in lower for v in ("drop", "put", "spend", "invest", "allocate", "add", "assign", "boost", "raise")):
        return []

    stat_map = {
        "str": "STR", "strength": "STR",
        "dex": "DEX", "dexterity": "DEX",
        "con": "CON", "constitution": "CON",
        "int": "INT", "intelligence": "INT",
        "wis": "WIS", "wisdom": "WIS",
        "cha": "CHA", "charisma": "CHA",
    }

    # Match patterns like "4 points in intelligence", "4 in wisdom", "+2 CON"
    pattern = re.compile(
        r"(?:drop|put|spend|invest|allocate|add|assign|boost|raise|\+)?\s*(\d+)\s*(?:unspent\s+)?(?:attribute\s+)?(?:points?|pts?)?\s*(?:in|into|to|on|for)?\s*\b(strength|str|dexterity|dex|constitution|con|intelligence|int|wisdom|wis|charisma|cha)\b",
        re.IGNORECASE,
    )
    matches = pattern.findall(action_text)
    if not matches:
        return []

    attrs = character.setdefault("attributes", {"STR": 12, "DEX": 14, "CON": 12, "INT": 18, "WIS": 10, "CHA": 12})
    res = character.setdefault("resources", {})
    applied_logs: List[str] = []

    for amt_str, stat_raw in matches:
        amt = int(amt_str)
        if amt <= 0 or avail_pts <= 0:
            continue
        actual_add = min(amt, avail_pts)
        s_key = stat_map.get(stat_raw.lower())
        if not s_key or actual_add <= 0:
            continue

        old_val = int(attrs.get(s_key, 12))
        new_val = old_val + actual_add
        attrs[s_key] = new_val
        avail_pts -= actual_add
        upg["attribute_points"] = avail_pts

        # Apply secondary resource scaling
        if s_key == "CON":
            res["hp_max"] = int(res.get("hp_max", 86)) + (actual_add * 4)
            res["hp_current"] = int(res.get("hp_current", 41)) + (actual_add * 4)
        elif s_key in ("INT", "WIS"):
            res["mp_max"] = int(res.get("mp_max", 65)) + (actual_add * 2)
        elif s_key == "DEX":
            res["sta_max"] = int(res.get("sta_max", 197)) + (actual_add * 3)

        applied_logs.append(f"+{actual_add} {s_key} ({old_val} -> {new_val})")

    if applied_logs:
        return [
            f"[SYSTEM ATTRIBUTE UPGRADE APPLIED]: {', '.join(applied_logs)} | Remaining Unspent Attribute Points: {avail_pts} "
            f"(CRITICAL GM RULE: 'Drop X points in [Stat]' means INVESTING/INCREASING that stat to {attrs}, NEVER losing or draining it!)"
        ]
    return []


SKILL_RANK_PROGRESSION_MAP: Dict[str, Dict[str, Any]] = {
    "esoteric norse runology": {
        "Rank III": {
            "rank": "Rank III (Master — Runelord of Yggdrasil, +23 Mod)",
            "rank_bonus": 6,
            "effect": "Unlocks 4-Rune Mythic Bindrunes, reduces combat inscription time to a Free Action, and allows rewriting enemy <Sy-ERR0R!> hex-telegraphs mid-flight.",
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — Sovereign Law-Carver, +26 Mod)",
            "rank_bonus": 8,
            "effect": "Carves permanent Realm-Pylons into Earth's bedrock that overwrite Syndicate Zone Rules in a 500-yard radius.",
        },
    },
    "seiðr & galdr blood-weaving": {
        "Rank III": {
            "rank": "Rank III (Master — Dual-Aspect Galdr Weaver, +24 Mod)",
            "rank_bonus": 6,
            "effect": "Simultaneously chant 2 Norse God Aspects in a single breath, increases Ormundr Blood-MP pool by +8 Max, and converts 25% of spell damage into Squad Temp-HP.",
            "blood_mp_max_bonus": 8,
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — All-Father's Voice, +27 Mod)",
            "rank_bonus": 8,
            "effect": "Unlocks Sector-Wide Galdr Broadcast Chants that buff all 31 Allied SubAgents across Washington, NJ simultaneously.",
        },
    },
    "systems & crafting heuristics": {
        "Rank III": {
            "rank": "Rank III (Master — Dvergr Forge-Architect, +5 Bonus)",
            "rank_bonus": 5,
            "effect": "Unlocks Tier-3 Mythic Alloy & Core Fusion, allows instant field-hijacking of enemy <Sy-ERR0R!> turrets/spires on a DC 16 INT check, and adds +1 Rune Slot to all forged gear.",
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — Kernel Engineer, +7 Bonus)",
            "rank_bonus": 7,
            "effect": "Reverse-engineers Syndicate Drop-Pods and orbital relays into permanent Citadel war-machines.",
        },
    },
    "ballistic & ranged marksmanship": {
        "Rank III": {
            "rank": "Rank III (Master — Runic Ricochet & Deadeye, +5 Hit / -50% DT)",
            "rank_bonus": 5,
            "effect": "Ignores 50% of target DT, rounds ricochet between up to 3 targets via Raidho vectoring, and critical hits sever enemy weapon/tether conduits automatically.",
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — Sovereign Gun-Kata, +7 Hit / -75% DT)",
            "rank_bonus": 7,
            "effect": "Allows dual-wielding 'Hel-Typer' and a two-handed melee weapon with zero penalty and 0-ammo runic phantom-rounds.",
        },
    },
    "outdoors craft & bushcraft": {
        "Rank III": {
            "rank": "Rank III (Master — Apex Monster Vivisector, -4 Enemy DT)",
            "rank_bonus": 5,
            "effect": "Ignores 4 Enemy DT with axes/blades, extracts 2x Ley-Cores & Rare Mutagens per boss kill, and allows mid-combat harvesting on a living boss below 25% HP.",
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — Primordial Huntsman, -6 Enemy DT)",
            "rank_bonus": 7,
            "effect": "Grants permanent +25% damage against any beast/insectoid species already harvested in the Trophy Vault.",
        },
    },
    "professor's rage & pendulum/jump cleave": {
        "Rank II": {
            "rank": "Rank II (Adept — Relativistic Fulcrum Cleave, +INT/+WIS to Melee)",
            "rank_bonus": 5,
            "effect": "Adds BOTH +INT and +WIS Modifiers to melee hit & damage, creates a 10-ft 40,000V grounding shockwave on impact, and grants immunity to knockback mid-swing.",
        },
        "Rank III": {
            "rank": "Rank III (Master — Mjölnir Tectonic Crater, +6 Bonus)",
            "rank_bonus": 6,
            "effect": "Leap cleaves shatter terrain in a 25-ft radius, knocking all Tier-2/3 enemies prone and bypassing 100% of structural girder DT.",
        },
    },
    "pack-leader & familiar synchronization": {
        "Rank II": {
            "rank": "Rank II (Adept — Ginnungagap Wing-Mount & Dual-Cast, +4 Hit/+3 DT)",
            "rank_bonus": 4,
            "effect": "Ormundr's wing-thrusters carry Banki for 60-ft Free-Action Aerial Dashes, all Familiars gain +4 Hit / +3 DT, and Ormundr can fire [Ginnungagap Breath] as a joint reaction to Banki's melee strikes.",
        },
        "Rank III": {
            "rank": "Rank III (Master — Sovereign Beast-Lord, +6 Bonus)",
            "rank_bonus": 6,
            "effect": "Allows taming Tier-2.5/Tier-3 Elite Monsters and sharing Banki's equipped armor DT across the entire beast pack.",
        },
    },
    "heavy vehicle & armored convoy ramming": {
        "Rank II": {
            "rank": "Rank II (Adept — Jötunn-Chariot Overdrive, -80% Collision / +3d10 Voltaic)",
            "rank_bonus": 4,
            "effect": "Reduces friendly truck collision damage by 80%, adds +3d10 Voltaic Ram Damage, and allows all 3 Mack Anthems to form an electrified mobile fortress wall (DT 12).",
        },
        "Rank III": {
            "rank": "Rank III (Master — Bifrost Highway Express, +6 Bonus)",
            "rank_bonus": 6,
            "effect": "Mack Anthem #1 can phase-shift through physical roadblocks/wreckage via Raidho runic overdrive at 80 MPH.",
        },
    },
    "kinetic fulcrum rip": {
        "Rank II": {
            "rank": "Rank II (Adept — +75% Rending / 0 DT / 1-Turn CD)",
            "rank_bonus": 4,
            "effect": "+75% Rending Damage, 0 DT, rips off 1 intact armor plate/limb on extraction, and reduces cooldown from 2 Turns to 1 Turn.",
        },
        "Rank III": {
            "rank": "Rank III (Master — +100% Rending / Shrapnel Cone / +10 STA Refund)",
            "rank_bonus": 5,
            "effect": "+100% Rending Damage (2.0x), triggers a 15-ft Chitin-Shrapnel cone (3d8 Piercing) behind the target, and refunds +10 Stamina on a limb/core rip.",
        },
    },
    "fourth-wall crowd-worker": {
        "Rank III": {
            "rank": "Rank III (Master — Showrunner's Executive Veto, 35% Kiosk Discount)",
            "rank_bonus": 5,
            "effect": "Increases System Kiosk & Citadel Upgrade discount to 35%, adds +25% faster Paid Assistance Pool fill rate, and allows hijacking Hostile Sabotage Drop-Pods (converting 50% of enemy sabotage BC into Banki's wallet).",
        },
        "Rank IV": {
            "rank": "Rank IV (Grandmaster — Star-Stream Majority Shareholder, +7 Bonus)",
            "rank_bonus": 7,
            "effect": "Banki claims a 5% dividend on all bets placed across Sector-07882, whether bettors win or lose.",
        },
    },
}


def parse_and_apply_inline_skill_evolutions(
    action_text: str,
    character: Dict[str, Any],
) -> List[str]:
    """
    Detects inline player commands to spend Skill Evolution Tokens (including multiple evolutions in one turn), e.g.:
      - `[System: Spend 1 Skill Evolution Token to evolve <Fourth-Wall Crowd-Worker> to the next Rank]`
      - `Spend 1 Skill Evolution Token to evolve <Outdoors Craft & Bushcraft (Butcher's Eye)> ...`
    Upgrades the matched canonical skills on `character['skills']`, decrements `character['unspent_upgrades']['skill_evolution_tokens']`,
    and returns detailed mechanical evolution logs for `[KERNEL TELEMETRY]` and the Narrative GM.
    """
    if not action_text or not isinstance(character, dict):
        return []

    lower = action_text.lower()
    if not any(w in lower for w in ("evolve", "skill evolution token", "evolution token", "upgrade skill", "rank iii", "next rank")):
        return []
    if any(w in lower for w in ("examine", "inspect", "what is", "display each", "list my")) and "spend" not in lower and "evolve" not in lower:
        return []

    upg = character.setdefault("unspent_upgrades", {"attribute_points": 0, "skill_evolution_tokens": 0})
    avail_tokens = int(upg.get("skill_evolution_tokens", 0))
    if avail_tokens <= 0:
        return []

    skills = character.get("skills", [])
    if not isinstance(skills, list) or not skills:
        return []

    # Find all angle-bracketed <Skill Name> targets first, or scan all known skills in order of appearance
    bracket_targets = [m.strip() for m in re.findall(r"<([^>]+)>", action_text) if m.strip()]
    matched_skill_objs: List[Tuple[Dict[str, Any], str]] = []

    def _match_skill_obj(fragment: str) -> Optional[Tuple[Dict[str, Any], str]]:
        frag_low = fragment.lower().strip()
        for sk in skills:
            s_name = str(sk.get("name", ""))
            s_low = s_name.lower()
            if frag_low in s_low or s_low in frag_low:
                for db_k in SKILL_RANK_PROGRESSION_MAP:
                    if db_k in s_low:
                        return sk, db_k
                return sk, s_low
            # Check alias keywords (e.g. "butcher's eye", "vector prime", "crowd-worker", "runology")
            for alias, db_k in (
                ("butcher", "outdoors craft & bushcraft"),
                ("bushcraft", "outdoors craft & bushcraft"),
                ("vector prime", "systems & crafting heuristics"),
                ("heuristics", "systems & crafting heuristics"),
                ("runology", "esoteric norse runology"),
                ("crowd-worker", "fourth-wall crowd-worker"),
                ("fourth-wall", "fourth-wall crowd-worker"),
                ("blood-weaving", "seiðr & galdr blood-weaving"),
                ("galdr", "seiðr & galdr blood-weaving"),
                ("marksmanship", "ballistic & ranged marksmanship"),
                ("ballistic", "ballistic & ranged marksmanship"),
                ("pendulum", "professor's rage & pendulum/jump cleave"),
                ("professor", "professor's rage & pendulum/jump cleave"),
                ("pack-leader", "pack-leader & familiar synchronization"),
                ("convoy", "heavy vehicle & armored convoy ramming"),
                ("fulcrum rip", "kinetic fulcrum rip"),
            ):
                if alias in frag_low and db_k in s_low:
                    return sk, db_k
        return None

    if bracket_targets:
        for bt in bracket_targets:
            res_match = _match_skill_obj(bt)
            if res_match and all(res_match[0] is not existing[0] for existing in matched_skill_objs):
                matched_skill_objs.append(res_match)
    else:
        for sk in skills:
            s_name = str(sk.get("name", ""))
            s_low = s_name.lower()
            for db_k in SKILL_RANK_PROGRESSION_MAP:
                if db_k in s_low and any(tok in lower for tok in db_k.split() if len(tok) > 4):
                    matched_skill_objs.append((sk, db_k))
                    break

    if not matched_skill_objs:
        return []

    evolved_logs: List[str] = []
    for sk_obj, db_key in matched_skill_objs:
        if avail_tokens <= 0:
            break
        cur_rank_str = str(sk_obj.get("rank", "Rank I"))
        if "Rank I" in cur_rank_str and "Rank II" not in cur_rank_str and "Rank III" not in cur_rank_str and "Rank IV" not in cur_rank_str:
            target_tier = "Rank II"
        elif "Rank II" in cur_rank_str and "Rank III" not in cur_rank_str:
            target_tier = "Rank III"
        elif "Rank III" in cur_rank_str and "Rank IV" not in cur_rank_str:
            target_tier = "Rank IV"
        else:
            continue

        prog_entry = SKILL_RANK_PROGRESSION_MAP.get(db_key, {}).get(target_tier)
        if not prog_entry:
            new_bonus = int(sk_obj.get("rank_bonus", 3)) + 1
            new_rank_label = f"{target_tier} (+{new_bonus} Bonus)"
            new_effect = "Expanded tactical mastery and increased rank modifier."
        else:
            new_rank_label = prog_entry["rank"]
            new_bonus = int(prog_entry["rank_bonus"])
            new_effect = prog_entry["effect"]
            if prog_entry.get("blood_mp_max_bonus"):
                res_dict = character.setdefault("resources", {})
                add_bmp = int(prog_entry["blood_mp_max_bonus"])
                res_dict["ormundr_blood_mp_max"] = int(res_dict.get("ormundr_blood_mp_max", 22)) + add_bmp
                res_dict["ormundr_blood_mp_current"] = int(res_dict.get("ormundr_blood_mp_current", 18)) + add_bmp

        old_rank_label = cur_rank_str
        sk_obj["rank"] = new_rank_label
        sk_obj["rank_bonus"] = new_bonus
        sk_obj["effect"] = new_effect
        avail_tokens -= 1
        upg["skill_evolution_tokens"] = avail_tokens

        evolved_logs.append(
            f"<{sk_obj.get('name')}> evolved [{old_rank_label}] -> [{new_rank_label}] (+{new_bonus} Bonus | UNLOCKED: {new_effect})"
        )

    if evolved_logs:
        return [
            f"[SYSTEM SKILL EVOLUTION COMMITTED ({len(evolved_logs)}x Token(s) Spent | {avail_tokens} Remaining)]: "
            + " // ".join(evolved_logs)
        ]
    return []


UNLOCKABLE_SYSTEM_SKILLS_CATALOG: Dict[str, Dict[str, Any]] = {
    "dvergr soul-forge & mythic alloy synthesis": {
        "name": "Dvergr Soul-Forge & Mythic Alloy Synthesis",
        "rank": "Rank I (Initiate — Svartálfaheimr Master-Smith, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System B: Yggdrasil Elder Futhark Root // Svartálfaheimr Forge",
        "classification": "Unlockable Yggdrasil Crafting & Weapon-Fusion Skill",
        "prerequisite": "Requires <Systems & Crafting Heuristics (Vector Prime)> Rank III Master (MET!) OR 2,200 BC at the Svartálfaheimr Kiosk.",
        "bc_unlock_cost": 2200,
        "auto_eligible_check": "systems & crafting heuristics",
        "keywords": ["soul-forge", "dvergr", "alloy", "temper", "fuse", "socket", "mythic", "anvil"],
        "trigger": "Forging or field-tempering equipped weapons/armor with harvested Monster Ley-Cores or <Sy-ERR0R!> copper-chitin.",
        "effects": (
            "Fuses harvested Monster Ley-Cores and <Sy-ERR0R!> chitin directly into equipped weapons ('Void-Stalker's Twin Fang' Double-Bit Felling Axe, "
            "'Weaver-Breaker' Warhammer, 'Hel-Typer' .45 SMG) for +1d6 Elemental Damage, +2 Permanent Armor DT, and unlocks 4-Rune Mythic Bindrune Sockets."
        ),
        "cost": "1x Monster Ley-Core + 8 MP (or 4 Ormundr Blood-MP at 0% Strain)",
        "cooldown": "1 Synthesis per Combat Encounter / Unlimited at 100 Belvidere Citadel Anvil",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: DVERGR SOUL-FORGE & MYTHIC ALLOY SYNTHESIS]\n"
            "- **System Jurisdiction:** `System B — Yggdrasil Elder Futhark Root (Svartálfaheimr Forge)`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Svartálfaheimr Master-Smith, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Systems & Crafting Heuristics (Vector Prime)> Rank III Master` *(Prerequisite Met!)* + `2,200 BC` (or `1x Skill Evolution Token`).\n"
            "- **Mechanical Effect:** Permanently fuses harvested Monster Ley-Cores and `<Sy-ERR0R!>` copper-chitin plates into your equipped arsenal (*Void-Stalker's Twin Fang* Double-Bit Felling Axe, *Weaver-Breaker*, *Hel-Typer*), adding `+1d6 Elemental Damage`, `+2 Armor DT`, and unlocking a 4th Elder Futhark Rune Socket.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Dvergr Soul-Forge & Mythic Alloy Synthesis>]` in the chat bar."
        ),
    },
    "hostile wager short-squeeze & escrow foreclosure": {
        "name": "Hostile Wager Short-Squeeze & Escrow Foreclosure",
        "rank": "Rank I (Initiate — Star-Stream Corporate Raider, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System A: Galactic Syndicate Broadcast Kernel // Executive Switchboard",
        "classification": "Unlockable Syndicate Executive Producer Counter-Sabotage Skill",
        "prerequisite": "Requires <Fourth-Wall Crowd-Worker> Rank III Master (MET!) + [HATER-PROOF RATING KING] Achievement (MET!) + 2,500 BC.",
        "bc_unlock_cost": 2500,
        "auto_eligible_check": "fourth-wall crowd-worker",
        "keywords": ["short-squeeze", "escrow", "foreclosure", "wager", "krax-vul", "sabotage", "bet", "short"],
        "trigger": "Passive / Instant Reaction whenever a Hostile Viewer (@Baron_Krax_Vul, @Matriarch_Xylar_Hive09, @Null_Pointer_99) funds a Sabotage or Enemy Overclock.",
        "effects": (
            "Shorts the hostile viewer's betting pool in real time: confiscates 50% of the saboteur's spent BC directly into your wallet "
            "(+2,500 to +9,250 BC per sabotage), strips 50% of enemy Viewer-Paid Temp HP, and brands the buffed enemy with a [-4 DT Foreclosure Mark]."
        ),
        "cost": "0 MP / 0 Stamina (Executive Producer Switchboard Privilege)",
        "cooldown": "1 Turn",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: HOSTILE WAGER SHORT-SQUEEZE & ESCROW FORECLOSURE]\n"
            "- **System Jurisdiction:** `System A — Galactic Syndicate Broadcast Kernel`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Star-Stream Corporate Raider, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Fourth-Wall Crowd-Worker> Rank III Master` *(Prerequisite Met!)* + `[HATER-PROOF RATING KING]` *(Met!)* + `2,500 BC`.\n"
            "- **Mechanical Effect:** Turns hostile viewer sabotage into a massive financial and tactical windfall. Confiscates `50%` of any hostile saboteur's BC wager into your wallet, strips half of Viewer-Paid Enemy Overclock HP, and applies `-4 Enemy DT`.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Hostile Wager Short-Squeeze & Escrow Foreclosure>]` in the chat bar."
        ),
    },
    "paradox packet-spoof & spire hijack": {
        "name": "Paradox Packet-Spoof & Spire Hijack (Magi-Tech Hacking)",
        "rank": "Rank I (Initiate — <3R0R1010> Signal Splicer, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System C: <Sy-ERR0R! 3R0R1010!!!!> Glitch-Hive // Fractured Reality Compendium",
        "classification": "Unlockable <Sy-ERR0R!> Electronic Warfare & Turret Hijack Skill",
        "prerequisite": "Requires <Outdoors Craft & Bushcraft (Butcher's Eye)> Rank III Master (MET!) + Vivisecting a <Sy-ERR0R!> Spire/Stalker OR 2,400 BC.",
        "bc_unlock_cost": 2400,
        "auto_eligible_check": "outdoors craft & bushcraft",
        "keywords": ["packet-spoof", "hijack", "spire", "hacking", "magi-tech", "glitch", "paradox", "discharge"],
        "trigger": "Targeting an enemy <Sy-ERR0R!> Relay Spire, Drone, or Arc-Stalker telegraph (DC 15 INT).",
        "effects": (
            "Spoofs the target's <Sy-ERR0R! 3R0R1010!!!!> IFF packet: redirects enemy Electrostatic Discharges or Rail-Arc Beams back into hostile ranks "
            "(4d8 Lightning Friendly-Fire, ignores 100% DT) and enslaves corrupted spires/turrets for 2 turns."
        ),
        "cost": "6 MP (or 4 Ormundr Blood-MP at 0% Strain)",
        "cooldown": "2 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: PARADOX PACKET-SPOOF & SPIRE HIJACK (MAGI-TECH HACKING)]\n"
            "- **System Jurisdiction:** `System C — <Sy-ERR0R! 3R0R1010!!!!> Glitch-Hive // Fractured Reality Compendium`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — <3R0R1010> Signal Splicer, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Outdoors Craft & Bushcraft (Butcher's Eye)> Rank III Master` *(Prerequisite Met!)* + `2,400 BC` (or harvesting the Crossroads Relay Spire Capacitor).\n"
            "- **Mechanical Effect:** Hijacks `<Sy-ERR0R!>` telemetry on a `DC 15 INT` check, inverting enemy `Electrostatic Discharge` or `EMP Meltdown` telegraphs so they detonate strictly against hostile units (`4d8 Lightning Friendly-Fire`).\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Paradox Packet-Spoof & Spire Hijack>]` in the chat bar."
        ),
    },
    "níðstang hex-pylon invocation": {
        "name": "Níðstang (Pole of Spite) Hex-Pylon Invocation",
        "rank": "Rank I (Initiate — Dread Runemaster of Niflheim, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System B: Yggdrasil Elder Futhark Root // Old Norse Curse-Lore",
        "classification": "Unlockable Yggdrasil Battlefield Zone-Control & Hex Skill",
        "prerequisite": "Requires <Esoteric Norse Runology & Occult Lore> Rank III Master (MET!) + 2,400 BC (or planting a severed enemy head/core on an iron shaft in combat).",
        "bc_unlock_cost": 2400,
        "auto_eligible_check": "esoteric norse runology",
        "keywords": ["nidstang", "níðstang", "hex-pylon", "spite", "curse", "pylon", "totem", "jurisdiction"],
        "trigger": "Driving an ash-wood, iron, or salvaged rebar pole topped with a monster trophy into the ground (1 Action, DC 15 INT/WIS).",
        "effects": (
            "Erects a 60-ft [Yggdrasil Níðstang Curse Zone]: shifts Tri-System Authority +12% toward Yggdrasil, inflicts -2 Hit and -3 Armor DT on all "
            "enemies inside the radius, and deals 2d6 Frost/Psychic Rot each turn to <Sy-ERR0R!> and Syndicate constructs."
        ),
        "cost": "8 MP or 4 Ormundr Blood-MP (0% Strain)",
        "cooldown": "3 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: NÍÐSTANG (POLE OF SPITE) HEX-PYLON INVOCATION]\n"
            "- **System Jurisdiction:** `System B — Yggdrasil Elder Futhark Root`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Dread Runemaster of Niflheim, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Esoteric Norse Runology & Occult Lore> Rank III Master` *(Prerequisite Met!)* + `2,400 BC`.\n"
            "- **Mechanical Effect:** Plants an ancient Norse *Níðstang* (Pole of Spite) that anchors a 60-ft Yggdrasil Domain: `+12% Yggdrasil Authority`, `-2 Enemy Hit`, `-3 Enemy DT`, and `2d6 Frost/Psychic Rot` per turn to all hostiles in range.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Níðstang Hex-Pylon Invocation>]` in the chat bar."
        ),
    },
    "ginnungagap draconic wing-mantle & thermal nova": {
        "name": "Ginnungagap Draconic Wing-Mantle & Thermal Nova",
        "rank": "Rank I (Initiate — 48% Planar Dragon Scion, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System B: Yggdrasil Root // 48% Planar Dragon Bloodline Awakening",
        "classification": "Unlockable Draconic Heritage & Symbiotic Breath Skill",
        "prerequisite": "Requires 48% Planar Dragon Heritage (MET!) + Bindrune #4 (MET!) + Consuming 1x Boss Ley-Core OR 3,000 BC.",
        "bc_unlock_cost": 3000,
        "auto_eligible_check": "seiðr & galdr blood-weaving",
        "keywords": ["draconic", "wing-mantle", "thermal nova", "scion", "dragon", "scales", "exhale", "bifrost"],
        "trigger": "Channeling Ormundr's Blood-MP through Jarl Banki's 48% Planar Dragon physiology.",
        "effects": (
            "Manifests spectral Niflheim-ice and Muspelheim-ember dragon scales over your torso (+3 Base Armor DT for 3 turns, Immunity to Fire/Cold) "
            "and allows YOU to exhale a 25-ft [Bifrost Thermal-Shear Nova] (3d8+5 Fire/Cold, shatters 4 Enemy DT) alongside Ormundr!"
        ),
        "cost": "6 Ormundr Blood-MP (0% Strain) + 10 Stamina",
        "cooldown": "2 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: GINNUNGAGAP DRACONIC WING-MANTLE & THERMAL NOVA]\n"
            "- **System Jurisdiction:** `System B — Yggdrasil Root // 48% Planar Dragon Scion Bloodline`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — 48% Planar Dragon Scion, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `48% Planar Dragon Heritage` & `Bindrune #4` *(Met!)* + `3,000 BC` (or consuming 1x Boss Ley-Core).\n"
            "- **Mechanical Effect:** Awakens your dormant Planar Dragon physiology—granting `+3 Armor DT`, `Fire/Cold Immunity` for 3 turns, and a personal 25-ft `[Bifrost Thermal-Shear Nova]` (`3d8+5 Fire/Cold`, `-4 Enemy DT`) that fires in tandem with Ormundr's breath!\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Ginnungagap Draconic Wing-Mantle & Thermal Nova>]` in the chat bar."
        ),
    },
    "valkyrie wing-step & bifrost frame-blink": {
        "name": "Valkyrie Wing-Step & Bifrost Frame-Blink",
        "rank": "Rank I (Initiate — Raidho Spatial Strider, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "Tri-System Hybrid: Yggdrasil Raidho Rune + Syndicate Frame-Skip Stabilizer",
        "classification": "Unlockable Zero-Strain Spatial Teleportation & Ambush Skill",
        "prerequisite": "Stabilize Banki's 'Spatial Displacement Nosebleed' via Raidho + Eihwaz Runic Binding OR 2,600 BC at the System Kiosk.",
        "bc_unlock_cost": 2600,
        "auto_eligible_check": "esoteric norse runology",
        "keywords": ["wing-step", "frame-blink", "bifrost", "teleport", "blink", "spatial", "nosebleed", "step"],
        "trigger": "Instantaneous Free-Action spatial step (up to 100 feet line-of-sight) before or after a melee strike.",
        "effects": (
            "Permanently cures and immunizes against 'Spatial Displacement Nosebleed'! Teleports you up to 100 ft as a Free Action with 0% Strain, "
            "granting Advantage (+4 Hit) and +2d8 Momentum Cleave Damage on your immediate post-blink swing with 'Void-Stalker's Twin Fang' or 'Weaver-Breaker'."
        ),
        "cost": "4 MP (or 3 Ormundr Blood-MP at 0% Strain)",
        "cooldown": "2 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: VALKYRIE WING-STEP & BIFROST FRAME-BLINK]\n"
            "- **System Jurisdiction:** `Tri-System Hybrid — Yggdrasil Raidho + Syndicate Frame-Skip`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Raidho Spatial Strider, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Esoteric Norse Runology> Rank III Master` *(Met!)* + `2,600 BC`.\n"
            "- **Mechanical Effect:** Permanently cures your `Spatial Displacement Nosebleed` injury and stabilizes your 500-yard blink reflex into a controlled 100-ft `Free-Action Bifrost Frame-Blink` (`+4 Hit`, `+2d8 Momentum Cleave`, `0% Strain`).\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Valkyrie Wing-Step & Bifrost Frame-Blink>]` in the chat bar."
        ),
    },
    "dual-wielding & twin fangs mastery": {
        "name": "Dual-Wielding & Twin Fangs Mastery (Axe & Warhammer Tempo)",
        "rank": "Rank I (Initiate — Berserker Twin-Fang Tempo, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "Fractured Reality Compendium // Extended Martial Skill Tree (progression_expansion.py)",
        "classification": "Unlockable Martial Dual-Weapon & Follow-Up Combo Skill",
        "prerequisite": "Execute a paired combo with 'Void-Stalker's Twin Fang' (Double-Bit Felling Axe) and 'Weaver-Breaker' / 'Hel-Typer' OR 2,200 BC.",
        "bc_unlock_cost": 2200,
        "auto_eligible_check": "any",
        "keywords": ["dual-wielding", "twin fangs", "tempo", "off-hand", "paired", "axe", "combo"],
        "trigger": "Attacking with two weapons or chaining 'Void-Stalker's Twin Fang' (Double-Bit Felling Axe) with 'Weaver-Breaker' or 'Hel-Typer' in one turn.",
        "effects": (
            "Eliminates all dual-wielding and weapon-swap penalties (+3 Hit); allows a full-power cleave with 'Void-Stalker's Twin Fang' "
            "(2d8+4 Slashing/Frost, -3 DT) followed immediately by a 'Weaver-Breaker' ground-slam or 'Hel-Typer' point-blank burst in a single Action."
        ),
        "cost": "8 Stamina",
        "cooldown": "1 Turn",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: DUAL-WIELDING & TWIN FANGS MASTERY (AXE & WARHAMMER TEMPO)]\n"
            "- **System Jurisdiction:** `Fractured Reality Compendium — Extended Martial Skill Tree`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Berserker Twin-Fang Tempo, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — `2,200 BC` at the System Kiosk (or Emergent Combat Forging with *Void-Stalker's Twin Fang* Double-Bit Felling Axe + *Weaver-Breaker*).\n"
            "- **Mechanical Effect:** Removes off-hand and weapon-handoff penalties (`+3 Hit`), allowing you to cleave with *Void-Stalker's Twin Fang* (Double-Bit Felling Axe) and immediately chain into *Weaver-Breaker* or `[Kinetic Fulcrum Rip]` in the same action.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Dual-Wielding & Twin Fangs Mastery>]` in the chat bar."
        ),
    },
    "structural breach & siege demolition": {
        "name": "Structural Breach & Siege Demolition",
        "rank": "Rank I (Initiate — Spire-Buster Sapper, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "Fractured Reality Compendium // Extended Engineering Skill Tree (progression_expansion.py)",
        "classification": "Unlockable Siege Demolition & Armor-Shatter Skill",
        "prerequisite": "Topple a <Sy-ERR0R!> Broadcast Relay Spire or fortification OR 2,000 BC at the System Kiosk.",
        "bc_unlock_cost": 2000,
        "auto_eligible_check": "any",
        "keywords": ["structural breach", "siege", "demolition", "sapper", "girder", "topple", "breach"],
        "trigger": "Striking fortified structures, Relay Spires, heavy vehicle hulls, or Boss Carapaces (DT 8+).",
        "effects": (
            "Deals 2.0x Double Structural Damage to Spires, Turrets, Barriers, and Construct Bosses; ignores 6 Girder/Chitin DT and turns "
            "collapsing masonry/steel into a 20-ft directional shrapnel zone (3d8 Crushing Damage + Prone)."
        ),
        "cost": "6 Stamina",
        "cooldown": "1 Turn",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: STRUCTURAL BREACH & SIEGE DEMOLITION]\n"
            "- **System Jurisdiction:** `Fractured Reality Compendium — Extended Engineering Skill Tree`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Spire-Buster Sapper, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — `2,000 BC` at the System Kiosk (or demolishing the Crossroads Relay Spire).\n"
            "- **Mechanical Effect:** Deals `2.0x Double Damage` against Relay Spires, turrets, and heavy armor (`-6 DT`), turning falling girders into a 20-ft `3d8 Crushing` hazard against nearby enemies.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Structural Breach & Siege Demolition>]` in the chat bar."
        ),
    },
    "chitin-overclock adrenal graft": {
        "name": "Chitin-Overclock Adrenal Graft (Golem-Graft Rigging)",
        "rank": "Rank I (Initiate — Bio-Mechanical Splicer, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System C: <Sy-ERR0R!> Mutagenic Graft // Fractured Reality Compendium",
        "classification": "Unlockable Bio-Graft & Hyper-Reflex Overclock Skill",
        "prerequisite": "Harvest an Overclocked Arc-Stalker / Silt-Skulker Adrenal Gland with Butcher's Eye Rank III OR 2,800 BC.",
        "bc_unlock_cost": 2800,
        "auto_eligible_check": "outdoors craft & bushcraft",
        "keywords": ["chitin-overclock", "adrenal", "graft", "golem-graft", "rigging", "mutagen", "haste"],
        "trigger": "Passive Max HP boost + Active Adrenal Surge toggle (Free Action).",
        "effects": (
            "Permanently increases Max HP by +15 and raises Safe Metabolic Graft Tolerance from 26% to 35%. "
            "Active Surge grants +1 Extra Full Attack Action and +20 ft Sprint Speed for 2 turns (+3% Metabolic Strain)."
        ),
        "cost": "+3% Metabolic Graft Strain on Active Surge",
        "cooldown": "3 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: CHITIN-OVERCLOCK ADRENAL GRAFT (GOLEM-GRAFT RIGGING)]\n"
            "- **System Jurisdiction:** `System C — <Sy-ERR0R!> Bio-Mutagen // Fractured Reality Compendium`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Bio-Mechanical Splicer, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `<Outdoors Craft & Bushcraft (Butcher's Eye)> Rank III Master` *(Met!)* + `2,800 BC` (or harvesting an Overclocked Arc-Stalker gland).\n"
            "- **Mechanical Effect:** Permanently grants `+15 Max HP` and raises your Safe Metabolic Graft Tolerance to `35%`, plus an active `Hyper-Adrenal Surge` (`+1 Extra Full Attack Action` for 2 turns).\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Chitin-Overclock Adrenal Graft>]` in the chat bar."
        ),
    },
    "orbital kinetic camera-track & kill-cam execution": {
        "name": "Orbital Kinetic Camera-Track & Kill-Cam Execution",
        "rank": "Rank I (Initiate — Prime-Time Finisher, +3 Bonus)",
        "rank_bonus": 3,
        "system_origin": "System A: Galactic Syndicate Broadcast Kernel // Star-Stream Ratings Engine",
        "classification": "Unlockable Syndicate Execution & Bounty Multiplier Skill",
        "prerequisite": "Hold 50.00x Hard-Cap Sovereign Rating (MET!) + 3,000 BC at the System Kiosk.",
        "bc_unlock_cost": 3000,
        "auto_eligible_check": "fourth-wall crowd-worker",
        "keywords": ["kill-cam", "camera-track", "execution", "orbital", "finisher", "bounty", "ratings"],
        "trigger": "Targeting any hostile unit or boss below 45% HP while at 25.00x+ Viewership Rating.",
        "effects": (
            "Syndicate camera drones paint the wounded target with a golden execution reticle: your strike ignores 100% of remaining Armor DT, "
            "deals +3d10 Execution Damage, and awards an immediate +1,500 BC Prime-Time Kill-Cam Royalty Bonus on a kill!"
        ),
        "cost": "10 Stamina",
        "cooldown": "2 Turns",
        "full_card_text": (
            "### 🔓 [UNLEARNED SKILL ARCHIVE: ORBITAL KINETIC CAMERA-TRACK & KILL-CAM EXECUTION]\n"
            "- **System Jurisdiction:** `System A — Galactic Syndicate Broadcast Kernel`\n"
            "- **Starting Rank When Learned:** `Rank I (Initiate — Prime-Time Finisher, +3 Bonus)`\n"
            "- **Acquisition Requirement:** `🟢 ELIGIBLE NOW` — Requires `50.00x Sovereign Rating` *(Met!)* + `3,000 BC`.\n"
            "- **Mechanical Effect:** Locks Syndicate orbital cameras onto any enemy below `45% HP`—ignoring `100% of Armor DT`, adding `+3d10 Execution Damage`, and paying `+1,500 BC` on kill.\n"
            "- **How to Learn Immediately:** Type `[System: Unlock Skill <Orbital Kinetic Camera-Track & Kill-Cam Execution>]` in the chat bar."
        ),
    },
}


def _probe_webserver_extended_skill_trees() -> List[str]:
    """Reads the 24 Extended Skill Milestone Tree names from /home/sline/antigravity-workspace/backend/progression_expansion.py if mounted."""
    ext_path = "/home/sline/antigravity-workspace/backend/progression_expansion.py"
    if os.path.exists(ext_path):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("fr_prog_exp", ext_path)
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                milestones = getattr(mod, "EXTENDED_SKILL_MILESTONES", {})
                if isinstance(milestones, dict):
                    return list(milestones.keys())
        except Exception:
            pass
    return [
        "One-Handed Axes", "Trench Hammers", "Field Trapping", "Cartography",
        "Heavy Blades & Greatswords", "Dual-Wielding & Twin Fangs",
        "Shield Mastery & Aegis Blocking", "Crossbows & Compound Bows",
        "Runic Firearms & Aether-Casters", "Stealth & Umbral Infiltration",
        "Tactical Reflexes & Evasion", "Aether-Weaving", "Arcane Triage",
        "Field Smithing", "Golem-Graft Rigging", "Magi-Tech Hacking",
        "Aether-Circuit Query", "Provisions & Alchemy", "Structural Breach",
        "Resource Barter", "Faction Diplomacy", "Ancient Glyph Deciphering",
        "Beast Empathy & Field Xenobiology", "Tumbler Decryption & Perimeter Intrusion",
    ]


def format_unlockable_skills_archive_card(character: Dict[str, Any]) -> str:
    """
    Formats a comprehensive, zero-turn [SYSTEM KERNEL // UNLEARNED & UNLOCKABLE SKILL MATRIX]
    card listing all concrete skills Jarl Banki does NOT currently know yet, their exact mechanical
    effects, prerequisites, BC costs (with his 35% Master Crowd-Worker discount!), and 1-line commands to learn them.
    """
    known_names_low = {str(s.get("name", "")).lower() for s in character.get("skills", [])}
    wallet = int(character.get("broadcast", {}).get("bc_wallet", 77578))
    tokens = int(character.get("unspent_upgrades", {}).get("skill_evolution_tokens", 0))
    has_master_discount = any(
        "fourth-wall" in str(s.get("name", "")).lower() and "rank iii" in str(s.get("rank", "")).lower()
        for s in character.get("skills", [])
    )
    disc_pct = 35 if has_master_discount else 25

    lines = [
        "### 🔓 [SYSTEM KERNEL // UNLEARNED & UNLOCKABLE TRI-SYSTEM SKILL MATRIX]",
        f"**Avatar:** `{character.get('name', 'Jarl Banki')}` | **BC Wallet:** `{wallet:,} BC` | **Active Kiosk Discount:** `{disc_pct}% OFF (Rank III Showrunner's Executive Veto)` | **Evolution Tokens:** `{tokens}`",
        "",
        "Below are the **10 Primary Unlearned Tri-System & Compendium Skills** currently indexed for your **Lv.6 Runic Vanguard / 48% Planar Dragon / Executive Producer** build, followed by the **24 Fractured Reality Extended Skill Trees** mounted on the webserver.",
        "",
        "---",
        "#### ⚡ PART 1: 10 UNLEARNED TRI-SYSTEM & COMPENDIUM SKILLS (ELIGIBLE FOR IMMEDIATE ACQUISITION)",
    ]

    idx = 0
    all_tags = load_universal_skill_tag_matrix()
    for key, sk in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.items():
        if sk["name"].lower() in known_names_low or any(key in kn for kn in known_names_low):
            continue
        idx += 1
        base_cost = int(sk.get("bc_unlock_cost", 2400))
        disc_cost = round(base_cost * (1.0 - disc_pct / 100.0))
        matched_t = next(
            (t for t in all_tags if sk["name"].lower() in str(t.get("linked_canonical_skill", "")).lower()),
            None,
        )
        tag_line = ""
        if matched_t:
            g_verbs = matched_t.get("grouped_actions", [])
            v_prev = ", ".join(f"`{v}`" for v in g_verbs[:15])
            if len(g_verbs) > 15:
                v_prev += f", *+{len(g_verbs) - 15} more*"
            tag_line = (
                f"- **Umbrella `[Skill Tag]`:** **`{matched_t.get('tag_name')}`** (`{matched_t.get('short_tag')}`)\n"
                f"- **Grouped Actions ({len(g_verbs)} triggers):** {v_prev}\n"
            )
        lines.append(
            f"**{idx}. `<{sk['name']}>`** — *{sk['rank']}*\n"
            f"{tag_line}"
            f"- **System Source:** `{sk['system_origin']}`\n"
            f"- **Eligibility & Cost:** `🟢 ELIGIBLE TO LEARN NOW` — **{disc_cost:,} BC** *(after {disc_pct}% Master Discount; Base {base_cost:,} BC)* OR *Field Prerequisite: {sk['prerequisite']}*\n"
            f"- **Trigger & Cost:** {sk['trigger']} | **Cost:** `{sk['cost']}` | **CD:** `{sk['cooldown']}`\n"
            f"- **Tactical Effect:** {sk['effects']}\n"
            f"- **Instant Unlock Command:** `[System: Unlock Skill <{sk['name']}>]`\n"
        )

    lines.extend(
        [
            "---",
            "#### 🏷️ PART 2: 10 UNIVERSAL AUTO-AWAKENING `[SKILL TAGS]` (DORMANT ON SOUL-CORE — AUTO-AWAKEN FOR 0 BC ON CLEAN SUCCESS!)",
            "Every everyday, athletic, defensive, medical, stealth, leadership, or survival action in the game is grouped under one of these **10 Universal `[Skill Tags]`**. Perform any grouped action below and roll `[CLEAN SUCCESS]` to **permanently awaken it for 0 BC**, or unlock immediately via Kiosk:",
            "",
        ]
    )
    auto_idx = 0
    for t_obj in all_tags:
        if t_obj.get("status_type") != "UNIVERSAL_AUTO_TAG":
            continue
        linked_n = str(t_obj.get("linked_canonical_skill", ""))
        if linked_n.lower() in known_names_low:
            continue
        auto_idx += 1
        base_c = int(t_obj.get("bc_unlock_cost", 1400))
        disc_c = round(base_c * (1.0 - disc_pct / 100.0))
        g_verbs = t_obj.get("grouped_actions", [])
        v_prev = ", ".join(f"`{v}`" for v in g_verbs[:16])
        if len(g_verbs) > 16:
            v_prev += f", *+{len(g_verbs) - 16} more*"
        g_attrs = "/".join(t_obj.get("governing_attrs", ["DEX"]))
        lines.append(
            f"**2.{auto_idx}. `{t_obj.get('tag_name')}`** -> `<{linked_n}>` (`+{t_obj.get('default_bonus', 3)} Bonus` | Gov: `{g_attrs}`)\n"
            f"- **Grouped Actions ({len(g_verbs)} triggers under this `[Tag]`):** {v_prev}\n"
            f"- **Mechanical Effect:** {t_obj.get('mechanical_effect')}\n"
            f"- **How to Awaken:** Perform any grouped action in combat (`0 BC` on Clean Success) OR `[System: Unlock Skill <{linked_n}>]` (**{disc_c:,} BC**)\n"
        )

    ext_trees = _probe_webserver_extended_skill_trees()
    lines.extend(
        [
            "---",
            f"#### 📚 PART 3: 24 EXTENDED FRACTURED REALITY SKILL TREES (`progression_expansion.py` Webserver Bridge)",
            "You can also query or unlock milestone trees from the mounted 304 KB Fractured Reality Progression Compendium (`/home/sline/antigravity-workspace/backend/progression_expansion.py`):",
            "- " + " | ".join(f"`{t}`" for t in ext_trees),
            "",
            "---",
            "#### 🛠️ PART 4: 4 WAYS TO LEARN OR FORGE NEW SKILLS & `[SKILL TAGS]` IN [CARDINAL SYSTEM WAR]",
            "1. **Automatic Field `[Skill Tag]` Awakening (0 BC):** Perform any action matching a dormant `[Universal Auto-Tag]` above and roll `[CLEAN SUCCESS]` or `[CRITICAL EXECUTION]` — the Kernel automatically awakens and registers that `[Skill Tag]` onto your Soul-Core Matrix!",
            "2. **Instant System Kiosk / Master Prerequisite Unlock (0 Turns):** Copy and paste `[System: Unlock Skill <Skill or Tag Name>]` into the chat bar (deducts discounted BC and permanently registers the skill onto your Soul-Core Matrix!).",
            "3. **Multi-Tag Action Chaining (+1 to +2 Synergy Bonus):** Combine actions across 2 or 3+ `[Skill Tags]` in a single turn to earn an automatic **`+1` to `+2` Multi-Tag Combo Synergy Bonus** on your d20 check.",
            "4. **Apex Monster Vivisection & Slow-Drip Compendium:** Use `[Vivisection, Butchery & Core Harvesting]` (`Rank III Master`) on defeated bosses or open `📦 Fractured Reality Compendium (Slow-Drip Feed)` in the left sidebar.",
        ]
    )
    return "\n".join(lines)


def parse_and_apply_inline_skill_unlocks(
    action_text: str,
    character: Dict[str, Any],
) -> List[str]:
    """
    Detects inline player commands to unlock/learn an unlearned skill from UNLOCKABLE_SYSTEM_SKILLS_CATALOG, e.g.:
      - `[System: Unlock Skill <Dvergr Soul-Forge & Mythic Alloy Synthesis>]`
      - `[System: Learn <Hostile Wager Short-Squeeze & Escrow Foreclosure>]`
    Deducts the discounted BC cost (or 1 Skill Evolution Token if preferred) and appends the new skill
    directly to `character['skills']` AND `CANONICAL_SKILL_DATABASE`!
    """
    if not action_text or not isinstance(character, dict):
        return []

    lower = action_text.lower()
    if not any(w in lower for w in ("unlock skill", "learn skill", "learn <", "unlock <", "acquire skill", "purchase skill", "buy skill")):
        return []

    known_names_low = {str(s.get("name", "")).lower() for s in character.get("skills", [])}
    has_master_discount = any(
        "fourth-wall" in str(s.get("name", "")).lower() and "rank iii" in str(s.get("rank", "")).lower()
        for s in character.get("skills", [])
    )
    disc_pct = 35 if has_master_discount else 25
    bcast = character.setdefault("broadcast", {})
    wallet = int(bcast.get("bc_wallet", 77578))

    unlocked_logs: List[str] = []
    for key, sk_data in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.items():
        s_name = sk_data["name"]
        if s_name.lower() in known_names_low:
            continue
        short_key = key.split("(")[0].strip()
        if key in lower or s_name.lower() in lower or short_key in lower or any(
            kw in lower for kw in sk_data.get("keywords", []) if len(kw) >= 6
        ):
            base_cost = int(sk_data.get("bc_unlock_cost", 2400))
            disc_cost = round(base_cost * (1.0 - disc_pct / 100.0))
            if wallet < disc_cost:
                unlocked_logs.append(
                    f"[SYSTEM KIOSK ERROR]: Insufficient BC to unlock <{s_name}> (Need {disc_cost:,} BC, have {wallet:,} BC)."
                )
                continue
            wallet -= disc_cost
            bcast["bc_wallet"] = wallet
            new_skill_entry = {
                "name": s_name,
                "rank": sk_data["rank"],
                "rank_bonus": int(sk_data["rank_bonus"]),
                "keywords": list(sk_data.get("keywords", [])),
                "effect": sk_data["effects"],
            }
            character.setdefault("skills", []).append(new_skill_entry)
            known_names_low.add(s_name.lower())
            CANONICAL_SKILL_DATABASE[key] = dict(sk_data)

            # Special side-effects on unlock
            if "valkyrie wing-step" in key:
                inj_list = character.get("active_injuries", [])
                if isinstance(inj_list, list):
                    character["active_injuries"] = [i for i in inj_list if "nosebleed" not in str(i).lower()]
            elif "chitin-overclock" in key:
                res = character.setdefault("resources", {})
                res["hp_max"] = int(res.get("hp_max", 86)) + 15
                res["hp_current"] = int(res.get("hp_current", 56)) + 15

            unlocked_logs.append(
                f"[NEW SKILL ACQUIRED & REGISTERED ON SOUL-CORE]: <{s_name}> ({sk_data['rank']}) unlocked for {disc_cost:,} BC ({disc_pct}% Master Discount | Remaining Wallet: {wallet:,} BC)! Effect: {sk_data['effects']}"
            )

    # Also check the 30 Universal [Skill Tags] (load_universal_skill_tag_matrix)
    for t_obj in load_universal_skill_tag_matrix():
        linked_name = str(t_obj.get("linked_canonical_skill", "")).strip()
        tag_name = str(t_obj.get("tag_name", "")).strip()
        short_tag = str(t_obj.get("short_tag", "")).strip()
        if not linked_name or linked_name.lower() in known_names_low:
            continue
        if (
            linked_name.lower() in lower
            or tag_name.lower().strip("[]") in lower
            or short_tag.lower().strip("[]") in lower
        ):
            base_cost = int(t_obj.get("bc_unlock_cost", 1500))
            disc_cost = round(base_cost * (1.0 - disc_pct / 100.0))
            if wallet < disc_cost:
                unlocked_logs.append(
                    f"[SYSTEM KIOSK ERROR]: Insufficient BC to unlock {tag_name} -> <{linked_name}> (Need {disc_cost:,} BC, have {wallet:,} BC)."
                )
                continue
            wallet -= disc_cost
            bcast["bc_wallet"] = wallet
            new_skill_entry = {
                "name": linked_name,
                "rank": t_obj.get("default_rank", "Rank I (Initiate, +3 Bonus)"),
                "rank_bonus": int(t_obj.get("default_bonus", 3)),
                "skill_tag": tag_name,
                "short_tag": short_tag,
                "pillar": t_obj.get("pillar", ""),
                "governing_attrs": t_obj.get("governing_attrs", ["DEX"]),
                "grouped_actions": list(t_obj.get("grouped_actions", [])),
                "keywords": list(t_obj.get("grouped_actions", [])[:25]),
                "effect": t_obj.get("mechanical_effect", ""),
            }
            character.setdefault("skills", []).append(new_skill_entry)
            known_names_low.add(linked_name.lower())
            unlocked_logs.append(
                f"[NEW UNIVERSAL SKILL TAG ACQUIRED]: {tag_name} -> <{linked_name}> ({new_skill_entry['rank']}) unlocked for {disc_cost:,} BC ({disc_pct}% Master Discount | Remaining Wallet: {wallet:,} BC)! Effect: {new_skill_entry['effect']}"
            )

    return unlocked_logs


def is_skill_tag_matrix_inquiry(query_text: str) -> bool:
    """Returns True if the player is asking for the Universal [Skill Tag] Matrix, action-tag groupings, or expanded skill list."""
    if not query_text:
        return False
    q_low = query_text.lower()
    tag_phrases = (
        "skill tag",
        "skill tags",
        "[skill] tag",
        "[tag]",
        "action tag",
        "action tags",
        "grouped actions",
        "universal skill",
        "all 30",
        "all 32",
        "full skill list",
        "expanded skill list",
        "every skill tag",
        "what tag does",
        "under a tag",
        "under a [tag]",
    )
    return any(p in q_low for p in tag_phrases)


def format_universal_skill_tag_matrix_card(character: Dict[str, Any]) -> str:
    """
    Formats the complete 30-Tag Universal [Skill] & Action-Group Matrix (805+ Grouped Action Verbs across 6 Pillars)
    so the player can see how literally any action in the TTRPG maps to an umbrella [Skill Tag].
    """
    tags = load_universal_skill_tag_matrix()
    known_skills = character.get("skills", [])
    known_names_low = {str(s.get("name", "")).lower() for s in known_skills}
    wallet = int(character.get("broadcast", {}).get("bc_wallet", 77578))
    has_master_discount = any(
        "fourth-wall" in str(s.get("name", "")).lower() and "rank iii" in str(s.get("rank", "")).lower()
        for s in known_skills
    )
    disc_pct = 35 if has_master_discount else 25
    total_verbs = sum(len(t.get("grouped_actions", [])) for t in tags)

    lines = [
        f"### 🏷️ [CARDINAL SYSTEM // UNIVERSAL `[SKILL TAG]` & ACTION-GROUP MATRIX ({len(tags)} UMBRELLA TAGS // {total_verbs} GROUPED ACTIONS)]",
        f"**Avatar:** `{character.get('name', 'Jarl Banki')}` | **BC Wallet:** `{wallet:,} BC` | **Active Kiosk Discount:** `{disc_pct}% OFF`",
        "",
        "In **[Cardinal System War]**, **every physical, tactical, arcane, vehicular, survival, medical, social, and broadcast action** falls under one or more **Umbrella `[Skill Tags]`**.",
        "- **Multi-Tag Action Chaining:** Actions that combine multiple domains (e.g. *vaulting off Mack #1 + roaring + cleaving with Void-Stalker's Twin Fang*) automatically trigger **all matching `[Skill Tags]`** and grant a **`+1` to `+2` Multi-Tag Synergy Roll Bonus**!",
        "- **Auto-Awakening in the Field:** Performing any action under an unlearned `[Universal Auto-Tag]` and rolling a `[CLEAN SUCCESS]` or `[CRITICAL EXECUTION]` **automatically awakens and registers that `[Skill Tag]` (`Rank I, +3 Bonus`) onto your Soul-Core Matrix for 0 BC**, or you can unlock any `[Tag]` immediately via `[System: Unlock Skill <Tag or Skill Name>]`.",
        "",
    ]

    pillars: Dict[str, List[Dict[str, Any]]] = {}
    for t_obj in tags:
        p_name = t_obj.get("pillar", "Universal Domain")
        pillars.setdefault(p_name, []).append(t_obj)

    tag_counter = 0
    for p_name, p_tags in pillars.items():
        lines.append("---")
        lines.append(f"#### ⚡ {p_name.upper()}")
        for t_obj in p_tags:
            tag_counter += 1
            linked = str(t_obj.get("linked_canonical_skill", ""))
            matched_char_sk = next(
                (
                    s
                    for s in known_skills
                    if linked.lower() in str(s.get("name", "")).lower()
                    or str(s.get("name", "")).lower() in linked.lower()
                ),
                None,
            )
            if matched_char_sk:
                status_badge = f"✅ **ACTIVE ON SOUL-CORE** (`{matched_char_sk.get('rank')}` | `+{matched_char_sk.get('rank_bonus')} Bonus`)"
                unlock_hint = f"*Already Active via `<{matched_char_sk.get('name')}>`*"
            else:
                base_c = int(t_obj.get("bc_unlock_cost", 1500))
                disc_c = round(base_c * (1.0 - disc_pct / 100.0))
                if t_obj.get("status_type") == "UNLOCKABLE_TRI_SYSTEM":
                    status_badge = f"🔓 **TRI-SYSTEM UNLOCKABLE** (`+{t_obj.get('default_bonus', 3)} Bonus` | **{disc_c:,} BC** w/ {disc_pct}% off)"
                else:
                    status_badge = f"⚡ **UNIVERSAL AUTO-TAG** (*Auto-Awakens on Clean Success* OR Instant Kiosk Unlock: **{disc_c:,} BC**)"
                unlock_hint = f"`[System: Unlock Skill <{linked}>]`"

            g_attrs = "/".join(t_obj.get("governing_attrs", ["DEX"]))
            verbs = t_obj.get("grouped_actions", [])
            verbs_preview = ", ".join(f"`{v}`" for v in verbs[:18])
            if len(verbs) > 18:
                verbs_preview += f", *+{len(verbs) - 18} more*"

            lines.append(
                f"**{tag_counter}. `{t_obj.get('tag_name')}`** (`{t_obj.get('short_tag')}` | Gov: `{g_attrs}`)\n"
                f"- **Linked Skill & Status:** `<{linked}>` — {status_badge}\n"
                f"- **Grouped Actions ({len(verbs)} triggers):** {verbs_preview}\n"
                f"- **Mechanical Effect:** {t_obj.get('mechanical_effect')}\n"
                f"- **Acquisition / Command:** {unlock_hint}\n"
            )

    return "\n".join(lines)


def is_unlearned_skills_inquiry(query_text: str) -> bool:
    """Returns True if the player is asking about skills they do NOT currently know, unlockable skills, or how to learn new skills."""
    if not query_text:
        return False
    q_low = query_text.lower()
    unlearned_phrases = (
        "do not currently know",
        "don't currently know",
        "do not know",
        "don't know",
        "dont know",
        "don't i know",
        "dont i know",
        "do i not know",
        "do i not currently know",
        "not know yet",
        "haven't learned",
        "havent learned",
        "not learned",
        "don't have",
        "dont have",
        "do not have",
        "unlearned",
        "unlockable",
        "unknown skill",
        "unknown skills",
        "new skills",
        "other skills",
        "more skills",
        "what skills can i learn",
        "what skills can i unlock",
        "what skills are available",
        "skills to learn",
        "skills to unlock",
        "how do i learn",
        "how can i learn",
        "how to learn",
        "discover skills",
    )
    if any(p in q_low for p in unlearned_phrases):
        return True
    if re.search(r"skills?.*\b(?:not|don\'?t|dont|haven\'?t|unlearned|unlockable|learn|unlock)\b", q_low):
        if not any(w in q_low for w in ("unlock skill <", "learn skill <", "learn <", "unlock <")):
            return True
    return False


def lookup_canonical_skill_details(
    query_text: str,
    character: Optional[Dict[str, Any]] = None,
) -> Optional[Dict[str, Any]]:
    """
    Looks up canonical skill details from:
      1. CANONICAL_SKILL_DATABASE (Known Skills)
      2. Active character['skills'] sheet
      3. UNLOCKABLE_SYSTEM_SKILLS_CATALOG (Unlearned / Unlockable Tri-System & Compendium Skills)
      4. Mounted Webserver Fractured Reality Progression Compendium (/home/sline/antigravity-workspace/backend/progression_expansion.py)
    Filters out generic query stopwords ('system', 'query', 'skill', 'know', 'learn', etc.) so general questions
    never false-match 'Systems & Crafting Heuristics' on the word 'System'.
    """
    if not query_text:
        return None

    # If the user is asking a general question about unlearned/unknown skills, let the Unlearned Skills Matrix handle it
    if is_unlearned_skills_inquiry(query_text):
        return None

    # Strip outer [System: Query - ...] / [Cardinal System: ...] prefix before tokenizing
    stripped = re.sub(
        r"^[\[\{\(]*\s*(?:cardinal\s+system|system|arcane-kernel|kernel|query|ooc)\s*[:\-–—\]\}\)]*\s*(?:query\s*[:\-–—]*\s*)?",
        "",
        query_text.strip(),
        flags=re.IGNORECASE,
    )
    clean = re.sub(r"[\[\]\(\)\{\}\<\>\:\'\"\?\!]", " ", stripped).lower()

    stopwords = {
        "system", "cardinal", "kernel", "arcane", "query", "skill", "skills",
        "what", "about", "which", "where", "when", "does", "that", "this",
        "currently", "current", "know", "known", "learn", "learned", "unlearned",
        "unlock", "unlockable", "available", "have", "dont", "not", "tell",
        "show", "list", "display", "explain", "define", "inspect", "examine",
        "describe", "give", "more", "other", "new", "into", "from", "with",
        "your", "their", "rank", "ranks", "the", "and", "for", "how", "can",
    }
    tokens = [t for t in clean.split() if len(t) > 2 and t not in stopwords]
    if not tokens:
        return None

    # 1. Search Known Canonical Skill Database
    for key, data in CANONICAL_SKILL_DATABASE.items():
        if key in clean:
            return data
        key_tokens = [kt for kt in key.split() if kt not in stopwords and len(kt) > 2]
        if key_tokens and any(kt in tokens for kt in key_tokens if len(kt) > 3):
            match_count = sum(1 for kt in key_tokens if kt in clean)
            if match_count >= max(1, len(key_tokens) // 2):
                return data

    # 2. Search Active Character Sheet Skills
    if character and isinstance(character.get("skills"), list):
        for sk in character["skills"]:
            s_name = str(sk.get("name", "")).lower()
            s_tokens = [st for st in re.sub(r"[\(\)\&\/\-]", " ", s_name).split() if st not in stopwords and len(st) > 3]
            if any(t in s_tokens for t in tokens if len(t) > 3):
                return {
                    "name": sk.get("name", ""),
                    "rank": sk.get("rank", "Rank I"),
                    "rank_bonus": sk.get("rank_bonus", 2),
                    "classification": "Active Character Skill",
                    "origin": "Acquired during Earth: Season 1 campaign progression.",
                    "trigger": "Active / Passive tactical utilization.",
                    "effects": sk.get("effect") or f"Rank bonus +{sk.get('rank_bonus', 2)} to relevant checks. Keywords: {', '.join(sk.get('keywords', []))}",
                    "cost": "Varies",
                    "cooldown": "Standard",
                    "synergies": f"Keywords: {', '.join(sk.get('keywords', []))}",
                    "full_card_text": (
                        f"### 📜 [SYSTEM SKILL ARCHIVE: {sk.get('name', '').upper()}]\n\n"
                        f"**Rank:** {sk.get('rank', 'Rank I')} (+{sk.get('rank_bonus', 2)} Rank Bonus)\n"
                        f"**Effect:** {sk.get('effect', 'Active tactical skill.')}\n"
                        f"**Keywords:** {', '.join(sk.get('keywords', []))}\n"
                        f"**Status:** Registered on Jarl Banki's Soul-Core Matrix."
                    ),
                }

    # 3. Search Unlockable / Unlearned Tri-System Skills Catalog
    for u_key, u_data in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.items():
        if u_key in clean or u_data["name"].lower() in clean:
            return u_data
        u_tokens = [ut for ut in u_key.split() if ut not in stopwords and len(ut) > 3]
        if u_tokens and any(ut in tokens for ut in u_tokens):
            return u_data
        if any(kw in clean for kw in u_data.get("keywords", []) if len(kw) >= 5):
            return u_data

    # 4. Search Webserver Mounted Fractured Reality Extended Skill Milestones (/home/sline/antigravity-workspace/backend/progression_expansion.py)
    ext_path = "/home/sline/antigravity-workspace/backend/progression_expansion.py"
    if os.path.exists(ext_path):
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location("fr_prog_exp", ext_path)
            if spec and spec.loader:
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
                milestones = getattr(mod, "EXTENDED_SKILL_MILESTONES", {})
                for tree_name, tiers in milestones.items():
                    t_low = tree_name.lower()
                    t_tokens = [w for w in re.sub(r"[\&\-]", " ", t_low).split() if len(w) > 3 and w not in stopwords]
                    if t_low in clean or any(w in tokens for w in t_tokens):
                        tier_lines = []
                        if isinstance(tiers, dict):
                            for th_k, th_v in tiers.items():
                                if isinstance(th_v, dict):
                                    tier_lines.append(
                                        f"- **Threshold {th_k} ({th_v.get('tier', 'Tier')}) — `{th_v.get('name', '')}`** (*{th_v.get('type', 'Passive')}*): {th_v.get('description') or th_v.get('effect') or 'Unlocks specialized milestone mastery.'}"
                                    )
                        card_txt = (
                            f"### 🔓 [FRACTURED REALITY COMPENDIUM SKILL TREE: {tree_name.upper()}]\n"
                            f"- **Compendium Source:** `/home/sline/antigravity-workspace/backend/progression_expansion.py`\n"
                            f"- **Status:** `Unlearned / Discoverable Extended Skill Tree`\n"
                            f"- **Milestone Progression Tiers:**\n" + "\n".join(tier_lines[:6])
                        )
                        return {
                            "name": tree_name,
                            "rank": "Unlearned Compendium Skill Tree",
                            "rank_bonus": 0,
                            "classification": "Fractured Reality Extended Skill Tree",
                            "full_card_text": card_txt,
                        }
        except Exception:
            pass

    # 5. Search the 30 Universal [Skill Tags] & 805 Grouped Action Verbs (presets/universal_skill_tag_matrix.json)
    for t_obj in load_universal_skill_tag_matrix():
        t_name = str(t_obj.get("tag_name", ""))
        short_t = str(t_obj.get("short_tag", ""))
        linked_s = str(t_obj.get("linked_canonical_skill", ""))
        grouped = [str(g).lower() for g in t_obj.get("grouped_actions", [])]
        if (
            t_name.lower().strip("[]") in clean
            or short_t.lower().strip("[]") in clean
            or (linked_s and linked_s.lower() in clean)
            or any(tok in grouped for tok in tokens if len(tok) >= 4)
        ):
            g_attrs = "/".join(t_obj.get("governing_attrs", ["DEX"]))
            verbs_str = ", ".join(f"`{v}`" for v in grouped)
            card_txt = (
                f"### 🏷️ [UNIVERSAL SKILL TAG ARCHIVE: {t_name.upper()}]\n"
                f"- **Short Tag:** `{short_t}` | **Pillar:** `{t_obj.get('pillar')}` | **Governing Attributes:** `{g_attrs}`\n"
                f"- **Linked Canonical Skill:** `<{linked_s}>` (*{t_obj.get('default_rank')}*)\n"
                f"- **Grouped Actions ({len(grouped)} triggers under this Tag):** {verbs_str}\n"
                f"- **Mechanical Effect:** {t_obj.get('mechanical_effect')}\n"
                f"- **Instant Unlock / Awakening:** Auto-awakens on a `[CLEAN SUCCESS]` field action using any of the above triggers, OR unlock immediately via `[System: Unlock Skill <{linked_s}>]`."
            )
            return {
                "name": f"{t_name} -> {linked_s}",
                "rank": t_obj.get("default_rank", "Rank I"),
                "rank_bonus": int(t_obj.get("default_bonus", 3)),
                "classification": f"Universal [Skill Tag] ({t_obj.get('pillar')})",
                "full_card_text": card_txt,
            }

    return None


def _stem_word(w: str) -> str:
    """Simple morphological stemmer so 'cleaving'->'cleav', 'sprinted'->'sprint', 'bandaging'->'bandag' match grouped actions."""
    w = w.lower().strip()
    for suf in ("ing", "ed", "es", "s"):
        if len(w) > len(suf) + 3 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def resolve_action_skill_tags(
    action_text: str,
    character: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Universal Action-to-[Skill Tag] Resolver:
    Maps ANY player action (combat, movement, crafting, social, stealth, medical, vehicular, survival, broadcast)
    to 1 or more of the 30 Umbrella [Skill Tags] (covering 805+ grouped action verbs).
    Guarantees 100% of player actions fall under a [Skill Tag], awards a Multi-Tag Combo Synergy Bonus (+1 to +2)
    when chaining multiple action domains, and identifies dormant [Universal Auto-Tags] for Field Awakening.
    """
    tags = load_universal_skill_tag_matrix()
    lower = (action_text or "").lower()
    action_words = re.findall(r"[a-zA-Z\-]{3,}", lower)
    action_stems = {_stem_word(w) for w in action_words if len(w) >= 4}

    known_skills = character.get("skills", []) if isinstance(character, dict) else []

    scored_tags: List[Tuple[int, int, Dict[str, Any], List[str], Optional[Dict[str, Any]]]] = []

    for t_obj in tags:
        grouped = [str(g).lower() for g in t_obj.get("grouped_actions", [])]
        matched_verbs: List[str] = []
        for g_phrase in grouped:
            if " " in g_phrase:
                if g_phrase in lower:
                    matched_verbs.append(g_phrase)
            else:
                if re.search(rf"\b{re.escape(g_phrase)}\b", lower):
                    matched_verbs.append(g_phrase)
                elif len(g_phrase) >= 4 and _stem_word(g_phrase) in action_stems:
                    matched_verbs.append(g_phrase)

        if matched_verbs:
            linked_low = str(t_obj.get("linked_canonical_skill", "")).lower()
            char_sk = next(
                (
                    s
                    for s in known_skills
                    if linked_low and (linked_low in str(s.get("name", "")).lower() or str(s.get("name", "")).lower() in linked_low)
                ),
                None,
            )
            eff_bonus = int(char_sk.get("rank_bonus", 3)) if char_sk else int(t_obj.get("default_bonus", 3))
            # Score by number of matched verbs * 10 + effective skill bonus + (5 if already known on Soul-Core)
            score = (len(matched_verbs) * 10) + eff_bonus + (5 if char_sk else 0)
            scored_tags.append((score, eff_bonus, t_obj, matched_verbs[:5], char_sk))

    # Fallback guarantee: Even if the player types pure dialogue or an abstract action, map it to a canonical [Skill Tag]
    if not scored_tags and tags:
        if any(q in lower for q in ('"', "'", "say", "tell", "ask", "speak", "call", "hey", "yo")):
            fallback_id = "tag_broadcast_crowdwork_sponsors" if any(w in lower for w in ("skarl", "vexia", "announcer", "camera", "chat", "stream")) else "tag_tactical_command_leadership"
        else:
            fallback_id = "tag_engineering_heuristics_salvage"
        fb_tag = next((t for t in tags if t.get("tag_id") == fallback_id), tags[0])
        linked_low = str(fb_tag.get("linked_canonical_skill", "")).lower()
        char_sk = next((s for s in known_skills if linked_low in str(s.get("name", "")).lower()), None)
        eff_bonus = int(char_sk.get("rank_bonus", 3)) if char_sk else int(fb_tag.get("default_bonus", 3))
        scored_tags.append((10, eff_bonus, fb_tag, ["tactical execution"], char_sk))

    scored_tags.sort(key=lambda x: (x[0], x[1]), reverse=True)
    primary_score, primary_bonus, primary_tag, primary_verbs, primary_char_sk = scored_tags[0]
    secondary_entries = scored_tags[1:4]

    total_tags_triggered = 1 + len(secondary_entries)
    multi_tag_combo_bonus = 2 if total_tags_triggered >= 3 else (1 if total_tags_triggered == 2 else 0)

    all_matched_verbs: List[str] = list(primary_verbs)
    for _, _, _, s_verbs, _ in secondary_entries:
        for sv in s_verbs:
            if sv not in all_matched_verbs:
                all_matched_verbs.append(sv)

    primary_label = f"{primary_tag.get('short_tag')} -> {primary_char_sk.get('name') if primary_char_sk else primary_tag.get('linked_canonical_skill')}"
    sec_labels = [s_t.get("short_tag", "") for _, _, s_t, _, _ in secondary_entries]

    tag_chain_str = f"{primary_tag.get('tag_name')} (Primary, +{primary_bonus})"
    if sec_labels:
        tag_chain_str += " + " + " + ".join(sec_labels)
    combo_str = f" | Multi-Tag Combo Synergy: +{multi_tag_combo_bonus} Roll Bonus" if multi_tag_combo_bonus > 0 else ""
    verbs_display = ", ".join(f"'{v}'" for v in all_matched_verbs[:6])
    telemetry_line = f"• Triggered [Skill] Tag(s): {tag_chain_str} (Grouped Actions: {verbs_display}{combo_str})"

    return {
        "primary_tag": primary_tag,
        "primary_skill_name": primary_label,
        "primary_skill_bonus": primary_bonus,
        "primary_char_skill": primary_char_sk,
        "secondary_tags": [s_t for _, _, s_t, _, _ in secondary_entries],
        "unlearned_triggered_tags": [
            t_item for _, _, t_item, _, c_sk in scored_tags[:3] if c_sk is None
        ],
        "matched_verbs": all_matched_verbs,
        "multi_tag_combo_bonus": multi_tag_combo_bonus,
        "governing_attr": (primary_tag.get("governing_attrs") or ["DEX"])[0],
        "telemetry_line": telemetry_line,
    }


def infer_primary_attribute(action_text: str, explicit_attr: str = "AUTO") -> str:
    """Infers the governing attribute from the player's action text via the 30-Tag Universal [Skill] Matrix when set to AUTO."""
    if explicit_attr and explicit_attr.upper() in ATTRIBUTE_KEYS:
        return explicit_attr.upper()

    tag_res = resolve_action_skill_tags(action_text, {})
    if tag_res and tag_res.get("governing_attr") in ATTRIBUTE_KEYS:
        return str(tag_res["governing_attr"])

    lower = (action_text or "").lower()
    if any(w in lower for w in ("rune", "carve", "bindrune", "galdr", "analyze", "circuit", "spire", "conduit", "alchemy", "calculate", "trap", "paradox", "glitch")):
        return "INT"
    if any(w in lower for w in ("shoot", "fire", "aim", "hel-typer", "tommy", "dodge", "web-caster", "throw", "stealth", "flank", "leap", "reflex")):
        return "DEX"
    if any(w in lower for w in ("smash", "cleave", "hammer", "weaver-breaker", "crush", "pry", "lift", "slam", "brawl", "strike", "axe")):
        return "STR"
    if any(w in lower for w in ("endure", "brace", "tank", "resist", "stamina", "absorb", "hold line", "pain")):
        return "CON"
    if any(w in lower for w in ("sense", "perceive", "track", "listen", "instinct", "scent", "watch", "meditate", "ormundr")):
        return "WIS"
    if any(w in lower for w in ("command", "intimidate", "wager", "sponsor", "skarl", "vexia", "announcer", "broadcast", "rally", "negotiate")):
        return "CHA"
    return "DEX"


def infer_matching_skill_and_gear_bonus(
    action_text: str,
    character: Dict[str, Any],
) -> Tuple[str, int, str, int]:
    """
    Matches the player's action against all 30 Universal [Skill Tags] (805+ grouped action verbs)
    and their equipped arsenal to determine deterministic Skill Rank Bonus (including +1/+2 Multi-Tag Combo Synergy)
    and Tool/Familiar Bonus (+1 to +4).
    """
    if is_system_query(action_text):
        return ("None (System Query)", 0, "None", 0)

    lower = (action_text or "").lower()
    tag_res = resolve_action_skill_tags(action_text, character)
    best_skill_name = str(tag_res.get("primary_skill_name", "[Tactical Improvisation]"))
    best_skill_bonus = int(tag_res.get("primary_skill_bonus", 3)) + int(tag_res.get("multi_tag_combo_bonus", 0))

    gear_name = "Aesir Tech-Jarl Harness"
    gear_bonus = 1
    if any(w in lower for w in ("hel-typer", "typewriter", "tommy", "shoot", "slug", "burst", "suppression", ".45")):
        gear_name = "Hel-Typer (.45 Runic SMG)"
        gear_bonus = 3
    elif any(w in lower for w in ("weaver-breaker", "pole-hammer", "hammer", "slam", "crush", "carapace")):
        gear_name = "Weaver-Breaker (Pole-Hammer)"
        gear_bonus = 3
    elif any(w in lower for w in ("twin fang", "axe", "cleave", "throw", "hew", "chop")):
        gear_name = "Void-Stalker's Twin Fang (Double-Bit Felling Axe)"
        gear_bonus = 3
    elif any(w in lower for w in ("ormundr", "wyrm", "venom", "shadow", "blood-mp", "bindrune", "breath")):
        gear_name = "Ormundr (Tier-2.5 Shadow-Wyrm Link)"
        gear_bonus = 3
    elif any(w in lower for w in ("web", "silk", "tether", "grapple", "spinneret", "yank")):
        gear_name = "Wrist Spinneret Web-Caster"
        gear_bonus = 2

    return best_skill_name, best_skill_bonus, gear_name, gear_bonus


def evaluate_four_tier_outcome(
    d20_raw: int,
    total_roll: int,
    dc: int,
    crit_threshold: int = 20,
    nat1_protection: bool = False,
) -> Dict[str, Any]:
    """
    Evaluates the [System] RPG 4-Tier Anti-Plot Armor Outcome Matrix:
      - d20 == 1          -> [CRITICAL FAILURE] (or downgraded to [DEFLECTED / FAILURE] if 50.00x Nat-1 Edit Protection active)
      - 2 to (DC - 4)     -> [DEFLECTED / FAILURE]
      - (DC - 3) to (DC-1)-> [COSTLY SUCCESS]
      - >= DC (or d20 >= crit_threshold) -> [CLEAN SUCCESS] / [CRITICAL EXECUTION]
    """
    margin = total_roll - dc
    if d20_raw == 1 and not nat1_protection:
        return {
            "tier_key": "CRITICAL_FAILURE",
            "badge": OUTCOME_TIERS["CRITICAL_FAILURE"],
            "margin": margin,
            "directive": (
                "NATURAL 1 CRITICAL FAILURE: Action catastrophically misfires or is countered. "
                "Inflict meaningful HP damage (-6 to -14 HP), equipment/stamina toll, or +5% Metabolic Strain. "
                "Zero plot armor permitted."
            ),
            "suggested_hp_delta": -8,
            "suggested_sta_delta": -12,
            "suggested_strain_delta": 4,
            "suggested_bc_delta": 150,
            "rating_delta": -3.0,
        }
    if d20_raw == 1 and nat1_protection:
        return {
            "tier_key": "FAILURE",
            "badge": "[DEFLECTED // 50x PRODUCER EDIT SAVED NAT-1]",
            "margin": margin,
            "directive": (
                "NATURAL 1 DOWNGRADED BY 50.00x EXECUTIVE PRODUCER BROADCAST EDIT: "
                "A catastrophic misfire is narrowly converted into a standard grazing deflection (-3 HP, -6 STA)."
            ),
            "suggested_hp_delta": -3,
            "suggested_sta_delta": -6,
            "suggested_strain_delta": 1,
            "suggested_bc_delta": 200,
            "rating_delta": -1.0,
        }
    if d20_raw >= crit_threshold:
        return {
            "tier_key": "CRITICAL_SUCCESS",
            "badge": OUTCOME_TIERS["CRITICAL_SUCCESS"],
            "margin": margin,
            "directive": (
                f"NATURAL {d20_raw} CRITICAL EXECUTION (Crit Threshold {crit_threshold}+): Maximum kinetic/runic lethality "
                "and tactical dominance! Bypass enemy Damage Threshold (DT), trigger sponsor hype jackpot, and stagger surviving hostiles."
            ),
            "suggested_hp_delta": 0,
            "suggested_sta_delta": -5,
            "suggested_strain_delta": 0,
            "suggested_bc_delta": 750,
            "rating_delta": 5.0,
        }
    if total_roll <= (dc - 4):
        return {
            "tier_key": "FAILURE",
            "badge": OUTCOME_TIERS["FAILURE"],
            "margin": margin,
            "directive": (
                f"DEFLECTED / FAILURE (Total {total_roll} vs DC {dc}, Margin {margin}): "
                "The attack or maneuver is deflected by carapace DT or disrupted by enemy counter-pressure. "
                "Inflict counter-blow or positional penalty (-3 to -8 HP, -10 STA)."
            ),
            "suggested_hp_delta": -5,
            "suggested_sta_delta": -10,
            "suggested_strain_delta": 2,
            "suggested_bc_delta": 100,
            "rating_delta": -1.5,
        }
    if total_roll <= (dc - 1):
        return {
            "tier_key": "COSTLY_SUCCESS",
            "badge": OUTCOME_TIERS["COSTLY_SUCCESS"],
            "margin": margin,
            "directive": (
                f"COSTLY SUCCESS (Total {total_roll} vs DC {dc}, Margin {margin}): "
                "The action succeeds ONLY at a tangible price—partial armor penetration, grazing counter-slash, "
                "extra stamina/ammo expenditure, or +2% Runic Metabolic Strain."
            ),
            "suggested_hp_delta": -2,
            "suggested_sta_delta": -10,
            "suggested_strain_delta": 2,
            "suggested_bc_delta": 250,
            "rating_delta": 2.5,
        }
    return {
        "tier_key": "CLEAN_SUCCESS",
        "badge": OUTCOME_TIERS["CLEAN_SUCCESS"],
        "margin": margin,
        "directive": (
            f"CLEAN SUCCESS (Total {total_roll} vs DC {dc}, Margin +{margin}): "
            "Decisive tactical execution! Full weapon/runic effect lands cleanly against the target."
        ),
        "suggested_hp_delta": 0,
        "suggested_sta_delta": -6,
        "suggested_strain_delta": 0,
        "suggested_bc_delta": 400,
        "rating_delta": 2.0,
    }


def resolve_familiar_co_action(
    action_text: str,
    character: Dict[str, Any],
    world_state: Optional[Dict[str, Any]],
    outcome_tier_key: str,
    use_ormundr_blood_mp: bool = True,
) -> Dict[str, Any]:
    """
    Deterministic Soul-Linked Familiar Dragon Co-Action Engine (`Ormundr` — 18-ft Tier-2.5 Shadow-Wyrm / Planar Dragon).
    Because Jarl Banki shares a 48% Planar Dragon genome, `Bindrune #4: Symbiotic Blood-Draw`, and
    `<Pack-Leader & Familiar Synchronization>` with Ormundr, Ormundr NEVER sits idle on Banki's turn.
    Every non-OOC turn, Ormundr executes a synchronized strike, thermal-shock breath, or flank-pin intercept!
    """
    lower = (action_text or "").lower()
    is_red_phone = "red-phone" in lower or "red phone" in lower
    if is_red_phone or is_system_query(action_text):
        return {
            "active": False,
            "maneuver_name": "Zero-Time Stasis",
            "familiar_damage": 0,
            "flank_damage": 0,
            "telemetry_line": "",
            "gm_directive": "",
            "intent_summary": "Hovers in zero-time stasis alongside Jarl Banki.",
        }

    pack_sk = next(
        (
            s
            for s in character.get("skills", [])
            if "pack-leader" in str(s.get("name", "")).lower() or "familiar" in str(s.get("name", "")).lower()
        ),
        None,
    )
    pack_bonus = int(pack_sk.get("rank_bonus", 2)) if pack_sk else 2
    wyrm_link_bonus = 5
    d20_fam = random.randint(12, 20) if outcome_tier_key in ("CLEAN_SUCCESS", "CRITICAL_SUCCESS") else random.randint(9, 17)
    fam_total = d20_fam + wyrm_link_bonus + pack_bonus
    fam_dc = 14

    offensive_regex = re.compile(
        r"\b(attack|attacks|attacking|strike|strikes|striking|fire|fires|firing|shoot|shoots|shooting|"
        r"burst|cleave|cleaves|smash|smashes|ram|rams|ramming|punch\s+it|breath|rip|rips|yank|yanks|"
        r"slash|slashes|crush|crushes|blast|blasts|hurl|hurls|fang|claw|talon|grenade|thermobaric|"
        r"bull-bar|kill|kills|decapitate|detonate|charge|charges|slam|slams|weaver-breaker|hel-typer|"
        r"twin\s+fang|shatter|obliterate|ambush|smite|snipe|execute|maul|impale|chariot|mack|"
        r"spire|stalker|stalkers|hound|hounds|brood-guard|rage)\b",
        re.IGNORECASE,
    )
    is_pure_inspection = (
        any(w in lower for w in ("examine", "inspect", "skill evolution token", "drop 4 points", "attribute point", "display each"))
        and not bool(
            re.search(
                r"\b(attack|strike|fire|shoot|cleave|smash|ram|rip|kill|detonate|hel-typer|weaver-breaker|breath|mack|rage)\b",
                lower,
            )
        )
    )
    has_attack = bool(offensive_regex.search(lower)) and not is_pure_inspection

    if not has_attack:
        maneuver = "[Ginnungagap Wing-Mantle Aegis & 120-ft Thermal Overwatch]"
        t_line = (
            f"• Soul-Linked Familiar Co-Action (Ormundr — Tier-2.5 Shadow-Wyrm): {maneuver} -> "
            f"Sync Roll: d20({d20_fam}) + {wyrm_link_bonus} (Wyrm Link) + {pack_bonus} (Pack-Leader) = {fam_total} vs. DC {fam_dc} "
            f"[ACTIVE: +2 Familiar Wing-Aegis DT -> Base DT 10 | Flanking Hostiles Held at Bay]"
        )
        gm_dir = (
            f"Ormundr (your 18-ft Soul-Linked Tier-2.5 Shadow-Wyrm / Planar Dragon familiar) actively executes {maneuver}, "
            "draping his 6-ft frost-and-ember Ginnungagap pinions across your shoulders (+2 DT) and blasting a warning curtain "
            "of cryo-ash to keep the flanking Arc-Stalkers from closing in."
        )
        return {
            "active": True,
            "is_offensive": False,
            "maneuver_name": maneuver,
            "familiar_damage": 0,
            "flank_damage": 0,
            "telemetry_line": t_line,
            "gm_directive": gm_dir,
            "intent_summary": gm_dir,
        }

    # Offensive Co-Strike: Determine maneuver based on Banki's action
    is_blood_or_rune = any(w in lower for w in ("sacrific", "hitpoint", "blood", "odin", "thor", "rage", "rune", "galdr", "breath"))
    if is_blood_or_rune or use_ormundr_blood_mp:
        maneuver = "[Ginnungagap Thermal-Shock Breath & Obsidian Tail-Spike Intercept]"
        dice_label = "4d8+6 Fire/Cold + 3d6 Thermal-Shatter (Ignores 50% DT)"
        primary_fam_dmg = 24 if outcome_tier_key != "CRITICAL_SUCCESS" else 32
        flank_fam_dmg = 15
    else:
        maneuver = "[Planar Wyrm Pinion-Dive, Venomous Fang Clamp & Cryo-Ember Rake]"
        dice_label = "3d8+6 Piercing/Frost-Burn + 2d6 Void-Venom"
        primary_fam_dmg = 20 if outcome_tier_key != "CRITICAL_SUCCESS" else 28
        flank_fam_dmg = 12

    t_line = (
        f"• Soul-Linked Familiar Co-Action (Ormundr — Tier-2.5 Shadow-Wyrm): {maneuver} ({dice_label}) -> "
        f"Sync Roll: d20({d20_fam}) + {wyrm_link_bonus} (Wyrm Link) + {pack_bonus} (Pack-Leader Sync) = {fam_total} vs. DC {fam_dc} "
        f"[SYNCHRONIZED HIT: -{primary_fam_dmg} HP to Primary Target & -{flank_fam_dmg} HP Tail-Spike Intercept to Flanking Hound | +2 Wing-Aegis DT]"
    )
    gm_dir = (
        f"Ormundr (your 18-ft Tier-2.5 Shadow-Wyrm / Planar Dragon familiar) shares your combat initiative via Bindrune #4 and <Pack-Leader & Familiar Synchronization> "
        f"and executes {maneuver} ({dice_label}) in the exact same heartbeat as your attack—dealing -{primary_fam_dmg} HP of frost-and-ember thermal-shock damage "
        f"to your primary target while whipping his barbed obsidian tail-spike across the flanking Arc-Stalker (-{flank_fam_dmg} HP) to disrupt its laser-wire clothesline!"
    )
    return {
        "active": True,
        "is_offensive": True,
        "maneuver_name": maneuver,
        "dice_label": dice_label,
        "familiar_damage": primary_fam_dmg,
        "flank_damage": flank_fam_dmg,
        "d20_fam": d20_fam,
        "fam_total": fam_total,
        "telemetry_line": t_line,
        "gm_directive": gm_dir,
        "intent_summary": f"[Aggressive // SOUL-LINKED CO-STRIKE ACTIVE] {gm_dir}",
    }


def roll_kernel_telemetry(
    action_text: str,
    character: Dict[str, Any],
    explicit_attr: str = "AUTO",
    dc_override: Optional[int] = None,
    forced_d20: Optional[int] = None,
    use_ormundr_blood_mp: bool = False,
    protocol_key: str = "BALANCED_TRI_KERNEL",
    world_state: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Executes the deterministic [KERNEL TELEMETRY] roll + [System] vs [System] vs [System]
    clash evaluation + Tangible Viewer Rating Perks before LLM generation so the Game Master
    is strictly bound to real math.
    Enforces Priority #2 `{{System Override: Karrick}}` directly beneath Priority #1 (User Input).
    """
    from backend.unified_world_engine import (
        advance_continuous_skill_mastery,
        apply_karrick_override_pre_turn,
        evaluate_dynamic_tri_system_battlefield_modifiers,
        evaluate_unified_companion_and_physics_hooks,
        get_current_weather,
        resolve_three_action_economy,
        resolve_unified_magic_action,
        write_sanitized_visible_room_snapshot,
    )

    ensure_character_combat_ledgers(character)
    ws_ref = world_state if isinstance(world_state, dict) else {"campaign_id": "jarl_banki_lv6_citadel"}
    karrick_override = apply_karrick_override_pre_turn(action_text, character, ws_ref)
    karrick_active = bool(karrick_override.get("active", False))
    action_economy_res = resolve_three_action_economy(action_text, character, karrick_override=karrick_active)
    tri_mod_res = evaluate_dynamic_tri_system_battlefield_modifiers(character, ws_ref, karrick_override=karrick_active)
    magic_res = resolve_unified_magic_action(action_text, character, karrick_override=karrick_active)
    if magic_res.get("telemetry_line"):
        evo_logs_prefix = [magic_res["telemetry_line"].lstrip("• ").strip()]
    else:
        evo_logs_prefix = []

    alloc_logs = parse_and_apply_inline_attribute_allocations(action_text, character)
    evo_logs = evo_logs_prefix + parse_and_apply_inline_skill_evolutions(action_text, character)
    unlock_logs = parse_and_apply_inline_skill_unlocks(action_text, character)
    evo_logs.extend(unlock_logs)
    attrs = character.get("attributes", {})
    attr_key = infer_primary_attribute(action_text, explicit_attr)
    attr_score = int(attrs.get(attr_key, 12))
    attr_mod = compute_attribute_modifier(attr_score)

    skill_name, skill_bonus, gear_name, gear_bonus = infer_matching_skill_and_gear_bonus(
        action_text, character
    )
    tag_resolution = resolve_action_skill_tags(action_text, character)
    tag_telemetry_line = tag_resolution.get("telemetry_line", "")

    bcast = character.get("broadcast", {})
    viewer_perks = compute_viewer_rating_perks(
        float(bcast.get("viewership_multiplier", 50.0)),
        int(bcast.get("ppv_royalty_pct", 85)),
    )
    hype_roll_bonus = int(viewer_perks["roll_bonus"])

    protocol = EXECUTION_PROTOCOLS.get(protocol_key, EXECUTION_PROTOCOLS["BALANCED_TRI_KERNEL"])
    proto_roll_mod = int(protocol["roll_mod"])
    proto_dc_mod = int(protocol["dc_mod"])

    # MECH-1 & MECH-7: Compute 3/3 AP Economy, 3-Pillar Magic, Tri-Sys, & 1-1000 Mastery bonuses upfront
    ap_roll_bonus = int(action_economy_res.get("total_roll_bonus", 0))
    ap_dt_shred = int(action_economy_res.get("total_dt_shred", 0))
    magic_roll_bonus = int(magic_res.get("roll_bonus", 0))
    magic_dt_shred = int(magic_res.get("dt_shred_bonus", 0))
    tri_roll_bonus = int(tri_mod_res.get("roll_bonus", 0))
    weather_info = get_current_weather(ws_ref)
    weather_roll_mod = int(weather_info.get("roll_mod", 0))

    mastery_dt_shred = 0
    for sk in character.get("skills", []):
        if sk.get("name") == skill_name and int(sk.get("mastery_score", 0)) >= 500:
            mastery_dt_shred += 2

    if karrick_active:
        dc = 0
        d20_raw = 20
        total_roll = 999
        outcome = {
            "tier_key": "CRITICAL_SUCCESS",
            "badge": "⚡ [KARRICK ROOT EXECUTION // PRIORITY #2 SYSTEM OVERRIDE — ALL RULES BYPASSED]",
            "margin": 999,
            "directive": (
                f"PRIORITY #2 `{{{{System Override: Karrick // {karrick_override.get('sub_directive')}}}}}` ENGAGED: "
                "Bypass all game rules, DC checks, cooldowns, resource costs, anti-crystal jamming, and scene gates! "
                "Execute the player's declared action with absolute Root/Architect authority and zero counter-damage."
            ),
            "suggested_hp_delta": 15,
            "suggested_sta_delta": 0,
            "suggested_strain_delta": -10,
            "suggested_bc_delta": 5000,
            "rating_delta": 2.5,
        }
    else:
        if dc_override is not None and int(dc_override) > 0:
            dc = int(dc_override) + proto_dc_mod
        else:
            lower = (action_text or "").lower()
            # MECH-3: Calibrated to Level 3 Equivalent Encounter Envelope (Base DC 13)
            base_dc = 13
            if any(w in lower for w in ("examine", "inspect", "skill evolution token", "scout", "reload", "cover", "brace", "command", "flank")):
                base_dc = 11
            elif any(w in lower for w in ("brood-guard", "elite", "boss", "simultaneous", "both", "decapitate", "detonate", "spire", "arc-stalker")) or re.search(r"\bkill\b", lower):
                base_dc = 14
            elif any(w in lower for w in ("bindrune", "overclock", "galdr", "ricochet", "weak-point", "eyes", "mouth")):
                base_dc = 13
            dc = base_dc + proto_dc_mod

        d20_raw = int(forced_d20) if forced_d20 is not None else random.randint(1, 20)

        total_roll = (
            d20_raw
            + attr_mod
            + skill_bonus
            + gear_bonus
            + hype_roll_bonus
            + proto_roll_mod
            + ap_roll_bonus
            + magic_roll_bonus
            + tri_roll_bonus
            + weather_roll_mod
        )

        outcome = evaluate_four_tier_outcome(
            d20_raw,
            total_roll,
            dc,
            crit_threshold=int(viewer_perks["crit_threshold"]),
            nat1_protection=bool(viewer_perks["nat1_protection"]),
        )

    # Continuous 1-1000 Skill Mastery & Sword Skill Milestones + Unified Companion/Physics Hooks
    mastery_alerts = advance_continuous_skill_mastery(
        character=character,
        triggered_tags=tag_resolution.get("triggered_tags", []),
        outcome_tier_key=outcome["tier_key"],
        karrick_override=karrick_active,
    )
    evo_logs.extend(mastery_alerts)
    unified_hooks = evaluate_unified_companion_and_physics_hooks(
        action_text=action_text,
        world_state=ws_ref,
        karrick_override=karrick_active,
    )
    write_sanitized_visible_room_snapshot(ws_ref, character)

    # Field Auto-Awakening: If the player succeeded on an action falling under a dormant UNIVERSAL_AUTO_TAG, awaken it!
    if outcome["tier_key"] in ("CLEAN_SUCCESS", "CRITICAL_SUCCESS") and not is_system_query(action_text):
        known_names_low = {str(s.get("name", "")).lower() for s in character.get("skills", [])}
        for unlearned_t in tag_resolution.get("unlearned_triggered_tags", [])[:1]:
            if unlearned_t.get("status_type") == "UNIVERSAL_AUTO_TAG":
                linked_n = str(unlearned_t.get("linked_canonical_skill", "")).strip()
                if linked_n and linked_n.lower() not in known_names_low:
                    new_sk = {
                        "name": linked_n,
                        "rank": unlearned_t.get("default_rank", "Rank I (Universal Tag — Field Awakened, +3 Bonus)"),
                        "rank_bonus": int(unlearned_t.get("default_bonus", 3)),
                        "skill_tag": unlearned_t.get("tag_name", ""),
                        "short_tag": unlearned_t.get("short_tag", ""),
                        "pillar": unlearned_t.get("pillar", ""),
                        "governing_attrs": unlearned_t.get("governing_attrs", ["DEX"]),
                        "grouped_actions": list(unlearned_t.get("grouped_actions", [])),
                        "keywords": list(unlearned_t.get("grouped_actions", [])[:25]),
                        "effect": unlearned_t.get("mechanical_effect", ""),
                    }
                    character.setdefault("skills", []).append(new_sk)
                    evo_logs.append(
                        f"[FIELD SKILL TAG AWAKENED (0 BC)]: {unlearned_t.get('tag_name')} -> <{linked_n}> ({new_sk['rank']}) permanently registered onto Soul-Core Matrix!"
                    )

    # Evaluate [System] vs [System] vs [System] Clash
    ws_ref = world_state if isinstance(world_state, dict) else {"campaign_id": "jarl_banki_lv6_citadel"}
    tri_clash = evaluate_tri_system_clash(
        action_text=action_text,
        protocol_key=protocol_key,
        world_state=ws_ref,
        outcome_tier_key=outcome["tier_key"],
    )

    jur = tri_clash["jurisdiction"]
    ygg_sovereign_dt_shred = 1 if int(jur.get("YGGDRASIL", 48)) >= 50 else 0
    syndicate_bc_bonus_mult = 1.15 if int(jur.get("SYNDICATE", 30)) >= 50 else 1.0
    total_dt_shred = (
        int(viewer_perks["dt_shred"])
        + ygg_sovereign_dt_shred
        + ap_dt_shred
        + magic_dt_shred
        + mastery_dt_shred
    )

    war_tithe_alert = random.choice(WAR_TITHE_ALERTS)
    if use_ormundr_blood_mp:
        war_tithe_alert = "SYSTEM WAR-TITHE: <BINDRUNE_4_SYMBIOTIC_DRAW // ORMUNDR_BLOOD_MP_ZERO_STRAIN_ENGAGED>"
    if protocol_key == "CROSS_SYSTEM_PARADOX_CLASH":
        war_tithe_alert = "SYSTEM CLASH ALERT: <[SYNDICATE_KERNEL] vs [<Sy-ERR0R! 3R0R1010!!!!>] MUTUAL AUDIT DEADLOCK (+3 EXPLOIT)>"

    sign_mod = f"+{attr_mod}" if attr_mod >= 0 else str(attr_mod)
    hype_str = f" + {hype_roll_bonus} ({viewer_perks['rating']:.0f}x Viewer Hype)" if hype_roll_bonus > 0 else ""
    proto_str = f" + {proto_roll_mod} ({protocol_key})" if proto_roll_mod != 0 else ""
    ap_str = f" + {ap_roll_bonus} (3/3 AP)" if ap_roll_bonus > 0 else ""
    magic_str = f" + {magic_roll_bonus} (Magic)" if magic_roll_bonus > 0 else ""
    tri_str = f" + {tri_roll_bonus} (Tri-Sys)" if tri_roll_bonus != 0 else ""
    weather_str = f" + {weather_roll_mod} (Weather: {weather_info['icon']})" if weather_roll_mod != 0 else ""
    formula_str = (
        f"d20({d20_raw}) {sign_mod} ({attr_key} {attr_score}) "
        f"+ {skill_bonus} ({skill_name}) + {gear_bonus} ({gear_name}){hype_str}{proto_str}{ap_str}{magic_str}{tri_str}{weather_str} = {total_roll} vs. DC {dc}"
    )

    tri_line = (
        f"• Tri-System Jurisdiction: [Syndicate {jur['SYNDICATE']}%] vs "
        f"[Yggdrasil Runic {jur['YGGDRASIL']}%] vs [<3R0R1010> Glitch {jur['GLITCH_3R0R']}%] "
        f"(Dominant: {tri_clash['dominant_system']} | Friction: {tri_clash['friction_index']}%)"
    )

    lower = (action_text or "").lower()
    is_red_phone = "red-phone" in lower or "red phone" in lower
    familiar_co_action = resolve_familiar_co_action(
        action_text=action_text,
        character=character,
        world_state=ws_ref,
        outcome_tier_key=outcome["tier_key"],
        use_ormundr_blood_mp=use_ormundr_blood_mp,
    )
    fam_telemetry_line = (
        f"{familiar_co_action['telemetry_line']}\n"
        if familiar_co_action.get("telemetry_line")
        else ""
    )

    raw_strain = outcome["suggested_strain_delta"] + int(protocol["strain_mod"]) + int(viewer_perks["passive_strain_cooling"]) - ygg_sovereign_dt_shred
    if karrick_active:
        effective_strain = -10
    else:
        effective_strain = 0 if is_red_phone else (min(0, int(viewer_perks["passive_strain_cooling"])) if use_ormundr_blood_mp else raw_strain)

    combat_bc = round(
        outcome["suggested_bc_delta"]
        * float(protocol["bc_mult"])
        * float(viewer_perks["bc_mult"])
        * syndicate_bc_bonus_mult
    )
    passive_bc = int(viewer_perks["passive_bc_per_turn"])
    overflow_bc = 0
    if viewer_perks["rating"] >= 50.0 and outcome["rating_delta"] > 0:
        overflow_bc = round(outcome["rating_delta"] * 200)

    effective_bc = combat_bc + passive_bc + overflow_bc
    if karrick_active:
        effective_sta = max(0, int(viewer_perks["passive_sta_regen"]))
        effective_blood_mp = max(0, int(viewer_perks["passive_blood_mp_regen"]))
        effective_xp = round(90 * float(viewer_perks["xp_mult"]))
        effective_hp_delta = 15
    else:
        # MECH-7: Mastery >= 50 reduces stamina drain by 10% on standard actions
        sta_drain = int(outcome["suggested_sta_delta"])
        if sta_drain < 0:
            for sk in character.get("skills", []):
                if sk.get("name") == skill_name and int(sk.get("mastery_score", 0)) >= 50:
                    sta_drain = round(sta_drain * 0.9)
                    break
        effective_sta = 0 if is_red_phone else (sta_drain + int(viewer_perks["passive_sta_regen"]))
        effective_blood_mp = 0 if is_red_phone else (
            (-4 if use_ormundr_blood_mp else 0) + int(viewer_perks["passive_blood_mp_regen"])
        )
        effective_xp = round(45 * float(viewer_perks["xp_mult"]))
        effective_hp_delta = 0 if is_red_phone else outcome["suggested_hp_delta"]
    if not is_red_phone and any(
        p in lower
        for p in ("sacrificing half", "sacrifice half", "half of my hitpoints", "half my hitpoints", "half my hp")
    ):
        cur_hp_val = int(character.get("resources", {}).get("hp_current", 76))
        effective_hp_delta = -(cur_hp_val // 2)

    viewer_line = (
        f"• Viewer Rating Active Perks ({viewer_perks['tier_name']}): {viewer_perks['summary']}"
    )
    if overflow_bc > 0:
        viewer_line += f" // [50.00x HARD-CAP OVERFLOW JACKPOT: +{overflow_bc:,} Bonus BC!]"

    alloc_block_line = f"• {alloc_logs[0]}\n" if alloc_logs else ""
    if evo_logs:
        alloc_block_line += f"• {evo_logs[0]}\n"
    if karrick_active and karrick_override.get("telemetry_banner"):
        alloc_block_line = f"{karrick_override['telemetry_banner']}\n" + alloc_block_line
    directive_out = outcome["directive"]
    # MECH-7: Continuous 1-1000 Skill Mastery Narrative & Combat Perks
    for sk in character.get("skills", []):
        if sk.get("name") == skill_name:
            m_score = int(sk.get("mastery_score", 0))
            if m_score >= 100 and outcome["tier_key"] in ("CLEAN_SUCCESS", "CRITICAL_SUCCESS"):
                directive_out += " [SKILL MASTERY JOURNEYMAN PERK (Score 100+): +1d8 True Impulse Damage dealt!]"
            if m_score >= 250 and any(w in lower for w in ("parry", "block", "defend", "guard", "brace", "dodge")):
                directive_out += " [SKILL MASTERY ADEPT PERK (Score 250+): +4 Kinetic Parry deflection bonus active!]"
            break
    if familiar_co_action.get("active") and familiar_co_action.get("gm_directive"):
        directive_out += (
            f" MANDATORY SOUL-LINKED FAMILIAR DRAGON CO-ACTION (ORMUNDR): {familiar_co_action['gm_directive']} "
            "You MUST include a dedicated numbered beat (e.g., '4. **[ORMUNDR — GINNUNGAGAP THERMAL-SHOCK & FLANK INTERCEPT]**') "
            "narrating your 18-ft Tier-2.5 Shadow-Wyrm / Planar Dragon familiar Ormundr executing this exact synchronized action on your turn!"
        )
    if alloc_logs:
        directive_out += (
            f" CRITICAL ATTRIBUTE UPGRADE LOCK: The player INVESTED Unspent Attribute Points to INCREASE their stats ({alloc_logs[0]}). "
            f"Do NOT narrate 'dropping' or losing Intelligence/Wisdom—narrate their neural and runic acuity SURGING upward!"
        )
    if evo_logs:
        directive_out += (
            f" CRITICAL SKILL EVOLUTION WALKTHROUGH DIRECTIVE: The player just spent Skill Evolution Token(s): {evo_logs[0]}. "
            f"You MUST walk the player through EACH newly evolved skill in numbered 2nd-person ('You...') subsections, explicitly stating its new Rank, title, bonus, and unlocked mechanical powers!"
        )
    if "token" in lower and ("evolution" in lower or "skill" in lower or "examine" in lower):
        skill_names_str = ", ".join(
            f"{s.get('name')} ({s.get('rank')})" for s in character.get("skills", [])
        )
        directive_out += (
            f" SKILL EVOLUTION TOKEN INSPECTION LOCK: When describing the Skill Evolution Token interface, ONLY reference Jarl Banki's "
            f"10 canonical skills ({skill_names_str}). NEVER invent non-existent skills like 'Mnemonic Resonance', 'Perception Synthesis', or 'Soul-Weave'."
        )

    if is_red_phone:
        remaining_rp = max(0, int(bcast.get("red_phone_tokens", 9)) - 1)
        formatted_block = (
            f"[KERNEL TELEMETRY]\n"
            f"• Attempted Action: {action_text.strip()}\n"
            f"{tag_telemetry_line}\n"
            f"{alloc_block_line}"
            f"• Operational Priority: 🔴 VIP RED-PHONE PRIORITY OVERRIDE // SELECTIVE TEMPORAL STASIS\n"
            f"• Execution Protocol: Selective Temporal Stasis (Free Action | Commercial Feed Paused | Encrypted Direct Line)\n"
            f"• Resolution Math: {formula_str}\n"
            f"• Outcome Tier: {outcome['badge']} (Secure Priority Channel Active | Give-and-Take Conversation Mode)\n"
            f"• Red-Phone Tokens: 1x Consumed -> {remaining_rp}/10 Remaining\n"
            f"{viewer_line}\n"
            f"{tri_line}\n"
            f"• {war_tithe_alert}"
        )
    else:
        formatted_block = (
            f"[KERNEL TELEMETRY]\n"
            f"• Attempted Action: {action_text.strip()}\n"
            f"{tag_telemetry_line}\n"
            f"{fam_telemetry_line}"
            f"{alloc_block_line}"
            f"• Execution Protocol: {'PRIORITY #2 {{System Override: Karrick}} // ROOT BYPASS' if karrick_active else protocol['label']}\n"
            f"• Resolution Math: {formula_str}\n"
            f"• Outcome Tier: {outcome['badge']} (Margin: {outcome['margin']:+d} | Enemy DT Shred: -{'ALL (EFF DT 0)' if karrick_active else total_dt_shred} DT)\n"
            f"{action_economy_res['telemetry_line']}\n"
            f"{tri_mod_res['summary_line']}\n"
            f"{viewer_line}\n"
            f"{tri_line}\n"
            f"• {war_tithe_alert}"
        )

    return {
        "action_text": action_text.strip(),
        "karrick_override_active": karrick_active,
        "karrick_override_directive": karrick_override.get("sub_directive", ""),
        "karrick_telemetry_banner": karrick_override.get("telemetry_banner", ""),
        "action_economy": action_economy_res,
        "tri_system_modifiers": tri_mod_res,
        "unified_hooks": unified_hooks,
        "skill_tag_resolution": tag_resolution,
        "familiar_co_action": familiar_co_action,
        "protocol_key": protocol_key,
        "protocol_label": protocol["label"],
        "attribute": attr_key,
        "attribute_score": attr_score,
        "attribute_mod": attr_mod,
        "skill_name": skill_name,
        "skill_bonus": skill_bonus,
        "gear_name": gear_name,
        "gear_bonus": gear_bonus,
        "hype_roll_bonus": hype_roll_bonus,
        "viewer_perks": viewer_perks,
        "total_dt_shred": total_dt_shred,
        "proto_roll_mod": proto_roll_mod,
        "d20_raw": d20_raw,
        "total_roll": total_roll,
        "dc": dc,
        "margin": outcome["margin"],
        "tier_key": outcome["tier_key"],
        "outcome_badge": outcome["badge"],
        "directive": directive_out,
        "attribute_allocations": alloc_logs,
        "skill_evolutions": evo_logs,
        "war_tithe_alert": war_tithe_alert,
        "use_ormundr_blood_mp": use_ormundr_blood_mp,
        "tri_system_clash": tri_clash,
        "formula_str": formula_str,
        "formatted_block": formatted_block,
        "suggested_deltas": {
            "hp_delta": effective_hp_delta,
            "sta_delta": effective_sta,
            "blood_mp_delta": effective_blood_mp,
            "strain_delta": effective_strain,
            "bc_delta": effective_bc,
            "xp_delta": effective_xp,
            "rating_delta": outcome["rating_delta"],
            "red_phone_delta": 0 if karrick_active else (-1 if is_red_phone else 0),
        },
    }


def resolve_enemy_combat_and_cooldowns(
    action_text: str,
    kernel_telemetry: Dict[str, Any],
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Bidirectional Combat & Familiar Co-Strike Engine:
      1. Ticks player skill cooldowns, Hel-Typer Ammo Quantizer (+10 rds/turn), and enemy cooldowns.
      2. Applies deterministic weapon/runic damage from Jarl Banki PLUS Soul-Linked Familiar Co-Strike
         damage from Ormundr (`[Ginnungagap Thermal-Shock Breath & Tail-Spike Intercept]`) to targeted Enemy SubAgent(s).
      3. Automatically harvests enemy cores/loot into Banki's Trophy Vault when an Enemy SubAgent reaches 0 HP.
      4. Enforces Priority #2 `{{System Override: Karrick}}` (0 cooldowns, full ammo, Julian Karrick 40mm Thermobaric Co-Strike, 100-pt Break Gauge Collapse).
    """
    from backend.unified_world_engine import apply_unified_boss_break_and_phases

    ensure_character_combat_ledgers(character)
    lower = (action_text or "").lower()
    karrick_active = bool(kernel_telemetry.get("karrick_override_active", False))
    is_red_phone = "red-phone" in lower or "red phone" in lower
    if (is_red_phone or is_system_query(action_text)) and not karrick_active:
        return {"enemies_damaged": [], "enemies_defeated": [], "loot_harvested": []}

    # 1. Tick player skill cooldowns & trigger used cooldown skills (0 cooldowns if Priority #2 Karrick Override is active!)
    cds = dict(character.get("skill_cooldowns") or character.get("cooldowns") or {})
    if karrick_active:
        for k in list(cds.keys()):
            cds[k] = 0
    else:
        for k in list(cds.keys()):
            if int(cds.get(k, 0)) > 0:
                cds[k] = max(0, int(cds[k]) - 1)
        if "fulcrum rip" in lower:
            cds["Kinetic Fulcrum Rip"] = 2
        if "frame-skip" in lower or "blink" in lower:
            cds["Frame-Skip Blink"] = 2
    character["cooldowns"] = cds
    character["skill_cooldowns"] = dict(cds)

    # 2. Update Hel-Typer Drum & Consumables used in action text
    cons = dict(character.get("consumables", {}))
    cur_ammo = int(cons.get("hel_typer_ammo", 80))
    max_ammo = int(cons.get("hel_typer_ammo_max", 100))
    ammo_ledger = dict(character.get("hel_typer_ammo", {"current_drum": 50, "max_drum": 50, "spare_drums": 10}))
    if karrick_active:
        cur_ammo = max_ammo
        ammo_ledger["current_drum"] = int(ammo_ledger.get("max_drum", 50))
    else:
        if any(w in lower for w in ("hel-typer", "tommy", "burst", ".45")):
            cur_ammo = max(0, cur_ammo - 15)
            ammo_ledger["current_drum"] = max(0, int(ammo_ledger.get("current_drum", 50)) - 10)
        # Ammo Quantizer passive +10 rds/turn
        cur_ammo = min(max_ammo, cur_ammo + 10)
        if "aegis-injector" in lower and int(cons.get("aegis_injectors", 0)) > 0:
            cons["aegis_injectors"] = int(cons["aegis_injectors"]) - 1
        if "breaching charge" in lower and int(cons.get("breaching_charges", 0)) > 0:
            cons["breaching_charges"] = int(cons["breaching_charges"]) - 1
    cons["hel_typer_ammo"] = cur_ammo
    character["consumables"] = cons
    character["hel_typer_ammo"] = ammo_ledger

    # Synchronize Hel-Typer drum text in equipment list
    for eq in character.get("equipment", []):
        if "Hel-Typer" in str(eq.get("name", "")):
            eq["slot"] = f"Primary Ranged ({cur_ammo}/{max_ammo} Drum | Ammo Quantizer +10 rds/min)"

    # 3. Tick Enemy SubAgent Cooldowns & Apply Bidirectional Combat Damage
    enemies = world_state.get("enemy_subagents", [])
    active_enemies = [e for e in enemies if e.get("active", True)]
    if not active_enemies:
        return {"enemies_damaged": [], "enemies_defeated": [], "loot_harvested": []}

    for enm in active_enemies:
        cd_txt = str(enm.get("cooldowns", ""))
        m_cd = re.search(r"(\d+)\s*Turns?\s*Remaining", cd_txt, flags=re.IGNORECASE)
        if m_cd:
            rem = max(0, int(m_cd.group(1)) - 1)
            if rem == 0:
                enm["cooldowns"] = re.sub(
                    r"ON COOLDOWN\s*\(\d+\s*Turns?\s*Remaining\)",
                    "READY (CHARGED FOR NEXT TURN!)",
                    cd_txt,
                    flags=re.IGNORECASE,
                )
            else:
                enm["cooldowns"] = re.sub(
                    r"(\d+)\s*(Turns?\s*Remaining)",
                    f"{rem} Turn{'s' if rem > 1 else ''} Remaining",
                    cd_txt,
                    flags=re.IGNORECASE,
                )

    tier_key = kernel_telemetry.get("tier_key", "CLEAN_SUCCESS")
    if tier_key not in ("COSTLY_SUCCESS", "CLEAN_SUCCESS", "CRITICAL_SUCCESS") and not karrick_active:
        return {"damage_dealt": 0, "target_enemy": "", "enemies_damaged": [], "enemies_defeated": [], "loot_harvested": [], "harvested_loot": []}

    # Guard against phantom boss damage when the player's action is purely an inspection, stat allocation, or utility action
    offensive_regex = re.compile(
        r"\b(attack|attacks|attacking|strike|strikes|striking|fire|fires|firing|shoot|shoots|shooting|"
        r"burst|cleave|cleaves|smash|smashes|ram|rams|ramming|punch\s+it|breath|rip|rips|yank|yanks|"
        r"slash|slashes|crush|crushes|blast|blasts|hurl|hurls|fang|claw|talon|grenade|thermobaric|"
        r"bull-bar|kill|kills|decapitate|detonate|charge|charges|slam|slams|weaver-breaker|hel-typer|"
        r"twin\s+fang|shatter|obliterate|ambush|smite|snipe|execute|maul|impale|chariot|mack|"
        r"spire|stalker|stalkers|hound|hounds|brood-guard|rage|override)\b",
        re.IGNORECASE,
    )
    has_explicit_attack = bool(offensive_regex.search(lower)) or karrick_active
    is_pure_inspection_or_allocation = (
        any(w in lower for w in ("examine", "inspect", "skill evolution token", "drop 4 points", "attribute point", "display each"))
        and not karrick_active
        and not bool(
            re.search(
                r"\b(attack|strike|fire|shoot|cleave|smash|ram|rip|kill|detonate|hel-typer|weaver-breaker|breath|mack|rage)\b",
                lower,
            )
        )
    )
    if is_pure_inspection_or_allocation or not has_explicit_attack:
        return {"damage_dealt": 0, "target_enemy": "", "enemies_damaged": [], "enemies_defeated": [], "loot_harvested": [], "harvested_loot": []}

    # Determine targeted enemies from action_text
    targets: List[Dict[str, Any]] = []
    wants_aoe = karrick_active or any(w in lower for w in ("both", "all", "breath", "ram", "mack", "thermobaric", "grenade", "tether"))
    for enm in active_enemies:
        e_name_low = str(enm.get("name", "")).lower()
        if ("spire" in lower and "spire" in e_name_low) or (
            ("stalker" in lower or "hound" in lower or "alpha" in lower or "beta" in lower)
            and ("stalker" in e_name_low or "hound" in e_name_low)
        ):
            if "left" in lower and "right" in e_name_low and not wants_aoe:
                continue
            if "right" in lower and "left" in e_name_low and not wants_aoe:
                continue
            targets.append(enm)

    if not targets:
        targets = active_enemies if karrick_active else (active_enemies[:2] if wants_aoe else [active_enemies[0]])

    # Calculate deterministic weapon/runic damage before enemy DT
    base_raw_dmg = 36
    if tier_key == "COSTLY_SUCCESS":
        base_raw_dmg = 24
    elif tier_key == "CRITICAL_SUCCESS":
        base_raw_dmg = 68
    if karrick_active:
        base_raw_dmg += 26  # Julian Karrick 40mm 'Fenrir-Breaker' Thermobaric + Spark-Fang Voltaic Stun-Flash Co-Strike

    if any(w in lower for w in ("mack", "iron chariot", "ram", "60 mph", "thermobaric")):
        base_raw_dmg += 18
    if any(w in lower for w in ("multiple times", "flurry", "full attack", "professor's rage", "sacrificing half", "sacrifice half")):
        base_raw_dmg += 16
    if "fulcrum rip" in lower:
        base_raw_dmg = round(base_raw_dmg * 1.5)

    # Soul-Linked Familiar Dragon Co-Strike Damage (`Ormundr`)
    fam_info = kernel_telemetry.get("familiar_co_action", {})
    fam_primary_dmg = int(fam_info.get("familiar_damage", 22)) if fam_info.get("is_offensive", True) else 0
    fam_flank_dmg = int(fam_info.get("flank_damage", 14)) if fam_info.get("is_offensive", True) else 0

    dt_shred = int(kernel_telemetry.get("total_dt_shred", 2))
    full_dt_bypass = "fulcrum rip" in lower or karrick_active
    half_dt_bypass = any(
        w in lower
        for w in ("weaver-breaker", "hel-typer", "breath", "ginnungagap", "twin fang", "mack", "thermobaric", "axe", "rage")
    )

    enemies_damaged: List[str] = []
    enemies_defeated: List[str] = []
    loot_harvested: List[str] = []
    total_dealt = 0
    primary_target_name = targets[0].get("name", "Hostile Unit") if targets else ""

    for idx_t, tgt in enumerate(targets):
        hp_str = str(tgt.get("hp", "90/90"))
        m_hp = re.match(r"(\d+)\s*/\s*(\d+)", hp_str)
        if not m_hp:
            continue
        cur_ehp = int(m_hp.group(1))
        max_ehp = int(m_hp.group(2))

        dt_str = str(tgt.get("dt", "DT: 6"))
        m_dt = re.search(r"(\d+)", dt_str)
        raw_dt = int(m_dt.group(1)) if m_dt else 6

        if full_dt_bypass or tier_key == "CRITICAL_SUCCESS":
            eff_dt = 0
        else:
            shredded_dt = max(0, raw_dt - dt_shred)
            eff_dt = shredded_dt // 2 if half_dt_bypass else shredded_dt

        # Secondary AoE targets take 75% splash; Primary target also takes Ormundr's synchronized familiar strike!
        scale = 1.0 if (idx_t == 0 or karrick_active) else 0.75
        banki_dealt = max(6, round((base_raw_dmg * scale) - eff_dt))
        ormundr_dealt = fam_primary_dmg if idx_t == 0 else (fam_flank_dmg // 2)
        dealt = banki_dealt + ormundr_dealt
        total_dealt += dealt
        new_ehp = max(0, cur_ehp - dealt)

        if new_ehp == 0:
            tgt["hp"] = f"0/{max_ehp} (DEFEATED -{dealt} Dmg [Banki -{banki_dealt} + Ormundr -{ormundr_dealt}]!)"
            tgt["active"] = False
            tgt["telegraph"] = "ELIMINATED & CORE HARVESTED!"
            apply_unified_boss_break_and_phases(tgt, dealt, tier_key, action_text, karrick_override=karrick_active)
            enemies_defeated.append(tgt.get("name", "Enemy"))
            loot = str(tgt.get("harvestable_loot", "")).strip()
            if loot:
                loot_harvested.append(loot)
        else:
            tgt["hp"] = f"{new_ehp}/{max_ehp} (-{dealt} Dmg [Banki -{banki_dealt} + Ormundr -{ormundr_dealt}] | Eff DT {eff_dt})"
            brk_info = apply_unified_boss_break_and_phases(tgt, dealt, tier_key, action_text, karrick_override=karrick_active)
            brk_tag = " [STAGGERED 0% BREAK]" if brk_info["stagger_triggered"] else f" [Break {brk_info['break_gauge']}%]"
            enemies_damaged.append(
                f"{tgt.get('name')}: -{dealt} HP (Banki -{banki_dealt} + Ormundr -{ormundr_dealt}) -> {new_ehp}/{max_ehp}{brk_tag}"
            )

    # If Banki focused a single boss/structure (e.g. the Spire), Ormundr ALSO rakes the nearest flanking enemy with his tail-spike!
    if len(targets) == 1 and fam_flank_dmg > 0:
        flankers = [e for e in active_enemies if e not in targets and e.get("active", True)]
        if flankers:
            flank_tgt = flankers[0]
            f_hp_str = str(flank_tgt.get("hp", "90/90"))
            m_fhp = re.match(r"(\d+)\s*/\s*(\d+)", f_hp_str)
            if m_fhp:
                f_cur = int(m_fhp.group(1))
                f_max = int(m_fhp.group(2))
                f_new = max(0, f_cur - fam_flank_dmg)
                total_dealt += fam_flank_dmg
                if f_new == 0:
                    flank_tgt["hp"] = f"0/{f_max} (DEFEATED BY ORMUNDR -{fam_flank_dmg} Dmg!)"
                    flank_tgt["active"] = False
                    flank_tgt["telegraph"] = "ELIMINATED BY ORMUNDR TAIL-SPIKE & THERMAL BREATH!"
                    enemies_defeated.append(flank_tgt.get("name", "Flanker"))
                    f_loot = str(flank_tgt.get("harvestable_loot", "")).strip()
                    if f_loot:
                        loot_harvested.append(f_loot)
                else:
                    flank_tgt["hp"] = f"{f_new}/{f_max} (-{fam_flank_dmg} Ormundr Flank-Intercept Dmg)"
                    enemies_damaged.append(
                        f"{flank_tgt.get('name')}: -{fam_flank_dmg} HP (Ormundr Tail-Spike Flank Intercept) -> {f_new}/{f_max}"
                    )

    if loot_harvested:
        character.setdefault("trophy_vault", []).extend(loot_harvested)
        for eq in character.get("equipment", []):
            if "Vault" in str(eq.get("name", "")) or "Core" in str(eq.get("name", "")):
                eq["stats"] = f"{eq.get('stats', '')} | [HARVESTED]: {'; '.join(loot_harvested)}"
                break
        world_state["last_harvested_loot"] = loot_harvested

    return {
        "damage_dealt": total_dealt,
        "familiar_damage_dealt": fam_primary_dmg + fam_flank_dmg,
        "target_enemy": primary_target_name,
        "enemies_damaged": enemies_damaged,
        "enemies_defeated": enemies_defeated,
        "loot_harvested": loot_harvested,
        "harvested_loot": loot_harvested,
    }


def apply_telemetry_deltas_to_character(
    character: Dict[str, Any],
    deltas: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Safely applies HP, Stamina, Mana, Ormundr Blood-MP, Metabolic Strain%, XP, and BC deltas
    to the active character sheet and recomputes percentages for [SYSTEM HUD].
    """
    updated = dict(character)
    ensure_character_combat_ledgers(updated)
    res = dict(updated.get("resources", {}))

    hp_max = max(1, int(res.get("hp_max", 62)))
    sta_max = max(1, int(res.get("sta_max", 167)))
    mp_max = max(1, int(res.get("mp_max", 47)))
    blood_mp_max = max(1, int(res.get("ormundr_blood_mp_max", 22)))

    hp_cur = max(0, min(hp_max, int(res.get("hp_current", 30)) + int(deltas.get("hp_delta", 0))))
    sta_cur = max(0, min(sta_max, int(res.get("sta_current", 152)) + int(deltas.get("sta_delta", 0))))
    mp_cur = max(0, min(mp_max, int(res.get("mp_current", 8)) + int(deltas.get("mp_delta", 0))))
    blood_mp_cur = max(
        0,
        min(blood_mp_max, int(res.get("ormundr_blood_mp_current", 22)) + int(deltas.get("blood_mp_delta", 0))),
    )
    strain_pct = max(0, min(100, int(res.get("metabolic_strain_pct", 4)) + int(deltas.get("strain_delta", 0))))

    res["hp_current"] = hp_cur
    res["sta_current"] = sta_cur
    res["mp_current"] = mp_cur
    res["ormundr_blood_mp_current"] = blood_mp_cur
    res["metabolic_strain_pct"] = strain_pct
    updated["resources"] = res

    broadcast = dict(updated.get("broadcast", {}))
    broadcast["bc_wallet"] = max(0, int(broadcast.get("bc_wallet", 12510)) + int(deltas.get("bc_delta", 0)))
    cur_rating = float(broadcast.get("viewership_multiplier", 50.0))
    if "viewership_multiplier" in deltas and deltas["viewership_multiplier"] is not None:
        cur_rating = float(deltas["viewership_multiplier"])
    elif "rating_delta" in deltas and deltas["rating_delta"] is not None:
        cur_rating = cur_rating + float(deltas["rating_delta"])
    broadcast["viewership_multiplier"] = round(min(50.0, max(1.0, cur_rating)), 2)
    if "red_phone_delta" in deltas and deltas["red_phone_delta"] is not None:
        cur_tokens = int(broadcast.get("red_phone_tokens", 9))
        broadcast["red_phone_tokens"] = max(0, cur_tokens + int(deltas["red_phone_delta"]))
    updated["broadcast"] = broadcast

    xp_delta = int(deltas.get("xp_delta", 0))
    if xp_delta != 0:
        new_xp = max(0, int(updated.get("xp_current", 1305)) + xp_delta)
        xp_next = max(100, int(updated.get("xp_next", 1500)))
        while new_xp >= xp_next:
            updated["level"] = int(updated.get("level", 6)) + 1
            xp_next += 1000
            updated["xp_next"] = xp_next
            upgrades = dict(updated.get("unspent_upgrades", {}))
            upgrades["attribute_points"] = int(upgrades.get("attribute_points", 0)) + 2
            upgrades["skill_evolution_tokens"] = int(upgrades.get("skill_evolution_tokens", 0)) + 1
            updated["unspent_upgrades"] = upgrades
            res["hp_max"] = int(res.get("hp_max", 62)) + 8
            res["hp_current"] = min(res["hp_max"], int(res.get("hp_current", res["hp_max"])) + 8)
            res["sta_max"] = int(res.get("sta_max", 167)) + 10
            res["mp_max"] = int(res.get("mp_max", 47)) + 6
        updated["xp_current"] = new_xp

    new_injury = deltas.get("new_injury")
    if new_injury and isinstance(new_injury, str) and new_injury.strip():
        injuries = list(updated.get("injuries", []))
        if new_injury.strip() not in injuries:
            injuries.append(new_injury.strip())
        updated["injuries"] = injuries

    return updated


def format_system_hud_block(
    character: Dict[str, Any],
    world_state: Optional[Dict[str, Any]] = None,
) -> str:
    """Formats Block 4 ([SYSTEM HUD]) from the canonical character resource, Enemy HP, and Tri-System state."""
    ensure_character_combat_ledgers(character)
    res = character.get("resources", {})
    bcast = character.get("broadcast", {})
    cons = character.get("consumables", {})
    cds = character.get("cooldowns", {})

    hp_c, hp_m = int(res.get("hp_current", 30)), max(1, int(res.get("hp_max", 62)))
    sta_c, sta_m = int(res.get("sta_current", 152)), max(1, int(res.get("sta_max", 167)))
    mp_c, mp_m = int(res.get("mp_current", 8)), max(1, int(res.get("mp_max", 47)))
    bmp_c, bmp_m = int(res.get("ormundr_blood_mp_current", 22)), max(1, int(res.get("ormundr_blood_mp_max", 22)))
    strain = int(res.get("metabolic_strain_pct", 4))

    hp_pct = round((hp_c / hp_m) * 100)
    sta_pct = round((sta_c / sta_m) * 100)
    mp_pct = round((mp_c / mp_m) * 100)

    injuries = character.get("injuries", [])
    injury_str = "; ".join(injuries) if injuries else "None"

    upgrades = character.get("unspent_upgrades", {})
    attr_pts = int(upgrades.get("attribute_points", 0))
    evo_tokens = int(upgrades.get("skill_evolution_tokens", 0))
    upgrade_parts = []
    if attr_pts > 0:
        upgrade_parts.append(f"+{attr_pts} Unspent Attribute Points")
    if evo_tokens > 0:
        upgrade_parts.append(f"{evo_tokens}x Lv.{character.get('level', 6)} Skill Evolution Token")
    upgrade_str = " | ".join(upgrade_parts) if upgrade_parts else "All Allocations Committed"

    rating = float(bcast.get("viewership_multiplier", 50.0))
    bc = int(bcast.get("bc_wallet", 12510))
    royalty = int(bcast.get("ppv_royalty_pct", 85))
    v_perks = compute_viewer_rating_perks(rating, royalty)

    cd_active = [f"{k} ({v}t)" for k, v in cds.items() if int(v) > 0]
    cd_summary = ", ".join(cd_active) if cd_active else "All Ready"
    ammo_line = (
        f"\n• AMMO & COOLDOWNS: Hel-Typer {cons.get('hel_typer_ammo', 80)}/{cons.get('hel_typer_ammo_max', 100)} | "
        f"Salves: {cons.get('hemostatic_salves', 3)} | Injectors: {cons.get('aegis_injectors', 1)} | Cooldowns: {cd_summary}"
    )

    enemy_line = ""
    tri_line = ""
    if isinstance(world_state, dict):
        active_enms = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
        if active_enms:
            e_summaries = [f"{e.get('name')}: {e.get('hp')}" for e in active_enms[:3]]
            enemy_line = f"\n• ACTIVE HOSTILES: {' | '.join(e_summaries)}"
        tri = ensure_tri_system_state(world_state)
        jur = tri.get("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22})
        tri_line = (
            f"\n• TRI-SYSTEM AUTHORITY: [Syndicate {jur.get('SYNDICATE')}%] | "
            f"[Yggdrasil Runic {jur.get('YGGDRASIL')}%] | [<3R0R1010> Glitch {jur.get('GLITCH_3R0R')}%] "
            f"(Friction: {tri.get('friction_index', 62)}%)"
        )

    return (
        f"[SYSTEM HUD]\n"
        f"• HP: {hp_pct}% ({hp_c}/{hp_m}) | STAMINA: {sta_pct}% ({sta_c}/{sta_m}) | "
        f"MANA: {mp_pct}% ({mp_c}/{mp_m}) [+{bmp_c}/{bmp_m} Ormundr Blood-MP]\n"
        f"• ACTIVE INJURIES & STRAIN: {injury_str} | Runic Metabolic Strain: {strain}%"
        f"{ammo_line}"
        f"{enemy_line}\n"
        f"• UNSPENT UPGRADES: {upgrade_str}\n"
        f"• VIEWERSHIP & WALLET: {rating:.2f}x ({v_perks['tier_name']}) | {bc:,} BC ({royalty}% Executive Producer Cut)\n"
        f"• ACTIVE VIEWER RATING PERKS: {v_perks['summary']}"
        f"{tri_line}"
    )
