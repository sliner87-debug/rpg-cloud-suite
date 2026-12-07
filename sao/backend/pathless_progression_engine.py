"""
Pathless Progression Engine (Null-Doctrine Sovereignty & Skill Fusion Forge)
=============================================================================
Enables rapid cross-class drafting, sovereign vitals allocation, attribute surges,
and probabilistic skill fusion across all 8 classical spheres.

Part of Cardinal System War / The Fractured Reality RPG backend.
"""

import random
import time
from typing import Any, Dict, List, Optional, Tuple

# =============================================================================
# 1. MASTER CROSS-CLASS ACTIVE DRAFT POOL
# =============================================================================
# Spheres:
# - Kinetic Vanguard (Warrior)
# - Arcane Ley-Weaver (Mage)
# - Glitch-Infiltrator (Rogue)
# - Covenant Templar (Cleric)
# - Elder Futhark Tech-Forgemaster (Runesmith)
# - Wildland Marksman (Ranger)
# - Oath-Bound Crusader (Paladin)
# - Thought-Weft Manifester (Psionic)

PATHLESS_ACTIVE_DRAFT_POOL: Dict[str, Dict[str, Any]] = {
    # --- Kinetic Vanguard (Warrior) ---
    "act_kinetic_colossus_smash": {
        "name": "Colossus Sledge Slam",
        "sphere": "Kinetic Vanguard (Warrior)",
        "cost": "2 AP, 15 STA",
        "brief": "Kinetic Vanguard — Strike — Brutal overhead slam that ruptures armor plating and knocks targets prone.",
        "damage": "3d10 + STR Kinetic Physical",
        "effect": "Inflicts Knockdown (DC 15 STR save) and shreds 2 points of target Damage Threshold (DT).",
        "tags": ["kinetic", "melee", "bludgeoning", "sunder", "physical"]
    },
    "act_whirlwind_sweeper": {
        "name": "Centrifugal Iron Cleave",
        "sphere": "Kinetic Vanguard (Warrior)",
        "cost": "2 AP, 20 STA",
        "brief": "Kinetic Vanguard — AoE Sweep — 360-degree rotational strike striking all adjacent hostiles.",
        "damage": "2d8 + STR Kinetic Physical",
        "effect": "Strikes up to 4 adjacent foes within 5 ft; pushback 5 ft on clean hit.",
        "tags": ["kinetic", "melee", "aoe", "cleave", "physical"]
    },
    "act_tactical_shield_charge": {
        "name": "Vanguard Bastion Charge",
        "sphere": "Kinetic Vanguard (Warrior)",
        "cost": "1 AP, 10 STA",
        "brief": "Kinetic Vanguard — Rush — Rush forward 20 ft and slam target with reinforced tower shield.",
        "damage": "1d8 + STR Blunt Impact",
        "effect": "Grants +2 DT until next turn and inflicts Stun on target (DC 14 CON save).",
        "tags": ["kinetic", "mobility", "defensive", "crowd_control"]
    },

    # --- Arcane Ley-Weaver (Mage) ---
    "act_telluric_arc_discharge": {
        "name": "Telluric Arc Discharge",
        "sphere": "Arcane Ley-Weaver (Mage)",
        "cost": "2 AP, 15 MP",
        "brief": "Arcane Ley-Weaver — Spell — Channeled lightning burst that arcs across telluric grounding wires.",
        "damage": "3d8 Lightning / Ley-Energy",
        "effect": "Chains to 2 secondary targets within 15 ft for half damage; detonates copper deposits.",
        "tags": ["arcane", "elemental", "lightning", "ranged", "chain"]
    },
    "act_thermite_fireball_lance": {
        "name": "Pyrokinesis Thermite Lance",
        "sphere": "Arcane Ley-Weaver (Mage)",
        "cost": "2 AP, 18 MP",
        "brief": "Arcane Ley-Weaver — Spell — Superheated jet of incendiary plasma piercing through covers.",
        "damage": "4d6 Fire / Thermal",
        "effect": "Ignores light cover and inflicts Severe Burning (1d6 fire per turn for 2 turns).",
        "tags": ["arcane", "elemental", "fire", "piercing", "dot"]
    },
    "act_frostbite_gravity_well": {
        "name": "Cryo-Gravitational Singularity",
        "sphere": "Arcane Ley-Weaver (Mage)",
        "cost": "3 AP, 22 MP",
        "brief": "Arcane Ley-Weaver — AoE Spell — Collapsing frost sphere that pulls enemies into a central vortex.",
        "damage": "2d10 Cold + 2d6 Crushing",
        "effect": "Pulls all targets within 20 ft radius toward epicenter; reduces target movement to 0.",
        "tags": ["arcane", "elemental", "cold", "gravity", "vortex"]
    },

    # --- Glitch-Infiltrator (Rogue) ---
    "act_glitch_shadow_step": {
        "name": "Packet-Loss Blink Strike",
        "sphere": "Glitch-Infiltrator (Rogue)",
        "cost": "1 AP, 12 STA",
        "brief": "Glitch-Infiltrator — Teleport Strike — De-sync from spatial coordinates and backstab target.",
        "damage": "2d8 + DEX Piercing (+2d6 Glitch Sneak)",
        "effect": "Teleport up to 25 ft behind target; automatically triggers Flanking advantage.",
        "tags": ["rogue", "glitch", "teleport", "melee", "sneak"]
    },
    "act_synapse_severing_strike": {
        "name": "Synapse Severing Cut",
        "sphere": "Glitch-Infiltrator (Rogue)",
        "cost": "1 AP, 10 STA",
        "brief": "Glitch-Infiltrator — Debuff — High-velocity incision targeting nervous system bio-nodes.",
        "damage": "1d8 + DEX Slashing",
        "effect": "Target loses 1 Action Point (AP) on their next turn and suffers -3 to all attack rolls.",
        "tags": ["rogue", "precision", "debuff", "action_drain"]
    },
    "act_emp_shrapnel_grenade": {
        "name": "Telluric Scrambler Shrapnel",
        "sphere": "Glitch-Infiltrator (Rogue)",
        "cost": "2 AP, 15 STA",
        "brief": "Glitch-Infiltrator — Grenade — Deploy a cluster of magnetized cold-iron shards and EMP micro-charges.",
        "damage": "2d6 Piercing + 2d6 EMP Force",
        "effect": "Blinds hostiles in 15 ft radius for 1 turn and shuts down cybernetic/electronic gear.",
        "tags": ["rogue", "tech", "grenade", "aoe", "blind"]
    },

    # --- Covenant Templar (Cleric) ---
    "act_radiant_solar_brand": {
        "name": "Solar Covenant Branding",
        "sphere": "Covenant Templar (Cleric)",
        "cost": "2 AP, 14 MP",
        "brief": "Covenant Templar — Holy Strike — Brand the target with sacred solar sigil; heals allies on hit.",
        "damage": "2d8 Radiant + WIS",
        "effect": "Brands target for 2 turns; whenever an ally strikes this target, the ally regains 1d8 HP.",
        "tags": ["divine", "radiant", "heal", "debuff", "support"]
    },
    "act_aegis_sanctuary_bubble": {
        "name": "Sanctuary Threshold Barrier",
        "sphere": "Covenant Templar (Cleric)",
        "cost": "2 AP, 18 MP",
        "brief": "Covenant Templar — Barrier — Conjure an impenetrable dome of golden lattice over allies.",
        "damage": "0 (Absorbs 40 Total Damage)",
        "effect": "Grants all allies within 15 ft +3 DT and an overshield absorbing up to 40 damage for 2 turns.",
        "tags": ["divine", "barrier", "defensive", "aoe", "support"]
    },
    "act_cellular_resurgence_burst": {
        "name": "Aura of Cellular Resurgence",
        "sphere": "Covenant Templar (Cleric)",
        "cost": "1 AP, 12 MP",
        "brief": "Covenant Templar — Healing Wave — Instant flash of restorative light mending wounds.",
        "damage": "Restores 3d8 + WIS HP",
        "effect": "Removes Bleed, Poison, and Necrotic rot from target ally; grants +10 temporary HP.",
        "tags": ["divine", "healing", "cleanse", "support"]
    },

    # --- Elder Futhark Tech-Forgemaster (Runesmith) ---
    "act_anvil_shockwave_quake": {
        "name": "Thurisaz Anvil Quake",
        "sphere": "Elder Futhark Tech-Forgemaster (Runesmith)",
        "cost": "2 AP, 15 STA",
        "brief": "Elder Futhark Tech-Forgemaster — AoE Impact — Hammer the earth to detonate a tectonic shockwave.",
        "damage": "2d10 + STR Concussive",
        "effect": "Creates difficult terrain in a 20 ft cone; knocks flying or sprinting foes out of the air.",
        "tags": ["runesmith", "tectonic", "aoe", "knockdown", "earth"]
    },
    "act_sowilo_overcharge_forge": {
        "name": "Sowilo Lightning Overcharge",
        "sphere": "Elder Futhark Tech-Forgemaster (Runesmith)",
        "cost": "1 AP, 10 MP",
        "brief": "Elder Futhark Tech-Forgemaster — Weapon Buff — Imbue equipped weapons with pure solar lightning.",
        "damage": "Adds +1d8 Lightning & +1d8 Fire",
        "effect": "Lasts 3 turns; attacks bypass 3 points of enemy armor DT and emit an arc flash on critical hit.",
        "tags": ["runesmith", "buff", "weapon_imbue", "lightning", "fire"]
    },
    "act_cold_iron_turret_deploy": {
        "name": "Garrison Sentry Deployment",
        "sphere": "Elder Futhark Tech-Forgemaster (Runesmith)",
        "cost": "3 AP, 20 STA",
        "brief": "Elder Futhark Tech-Forgemaster — Construct — Deploys an automated cold-iron sentry turret.",
        "damage": "2d6 Piercing per round",
        "effect": "Automated turret possesses 30 HP, 4 DT, and attacks the nearest hostile each round on init 20.",
        "tags": ["runesmith", "construct", "turret", "minion", "tech"]
    },

    # --- Wildland Marksman (Ranger) ---
    "act_tungsten_perforating_shot": {
        "name": "Tungsten Core Hyper-Velocity Round",
        "sphere": "Wildland Marksman (Ranger)",
        "cost": "2 AP, 12 STA",
        "brief": "Wildland Marksman — Precision Shot — Sabot round puncturing through armor plates.",
        "damage": "3d10 + DEX Ballistic",
        "effect": "Ignores 50% of target DT; critical hit multiplier increased to 3x on this strike.",
        "tags": ["ranger", "ranged", "ballistic", "sniper", "armor_piercing"]
    },
    "act_beast_pack_coordinated_strike": {
        "name": "Apex Predator Pinning Volley",
        "sphere": "Wildland Marksman (Ranger)",
        "cost": "2 AP, 14 STA",
        "brief": "Wildland Marksman — Combo Shot — Fire a suppressive net-arrow while commanding tamed beasts to flank.",
        "damage": "2d8 Piercing + Beast Claws",
        "effect": "Target is Restrained (cannot move) for 1 round; allied beasts gain Advantage on target.",
        "tags": ["ranger", "beast", "suppressive", "pin", "ranged"]
    },
    "act_smoke_veil_ambush": {
        "name": "Phosphor Camouflage Veil",
        "sphere": "Wildland Marksman (Ranger)",
        "cost": "1 AP, 8 STA",
        "brief": "Wildland Marksman — Evasion — Release a thermal-damping white phosphorus cloud.",
        "damage": "0 (Grants Stealth & Invisibility)",
        "effect": "Grants Concealment (enemies suffer Disadvantage) and allows immediate Disengage action.",
        "tags": ["ranger", "stealth", "mobility", "defensive"]
    },

    # --- Oath-Bound Crusader (Paladin) ---
    "act_smite_of_the_broken_vow": {
        "name": "Vow-Breaker Holy Judgement",
        "sphere": "Oath-Bound Crusader (Paladin)",
        "cost": "2 AP, 16 MP",
        "brief": "Oath-Bound Crusader — Smite — Channel righteous fury into weapon strike to purge corruption.",
        "damage": "3d8 Radiant + 1d8 Slashing",
        "effect": "Deals +2d8 additional Radiant damage against Aberrations, Undead, and Syndicate Enforcers.",
        "tags": ["paladin", "smite", "radiant", "melee", "burst"]
    },
    "act_unflinching_bastion_taunt": {
        "name": "Challenging Roar of the Ironbound",
        "sphere": "Oath-Bound Crusader (Paladin)",
        "cost": "1 AP, 10 STA",
        "brief": "Oath-Bound Crusader — Taunt — Issue an unignorable challenge compelling enemies to face you.",
        "damage": "1d6 Psychic",
        "effect": "Forces all enemies within 30 ft to target you or suffer Disadvantage on attacks against allies.",
        "tags": ["paladin", "taunt", "tank", "crowd_control"]
    },

    # --- Thought-Weft Manifester (Psionic) ---
    "act_astral_telekinetic_crush": {
        "name": "Astral Telekinetic Compression",
        "sphere": "Thought-Weft Manifester (Psionic)",
        "cost": "2 AP, 15 MP",
        "brief": "Thought-Weft Manifester — Mind Blast — Crush enemy armor and organs using focused thought-density.",
        "damage": "3d8 True Force Damage",
        "effect": "Bypasses mundane armor completely; target must pass DC 15 INT save or suffer Stun.",
        "tags": ["psionic", "force", "telekinesis", "armor_bypass", "mind"]
    },
    "act_neural_overload_synapse": {
        "name": "Neural Cascade Scramble",
        "sphere": "Thought-Weft Manifester (Psionic)",
        "cost": "2 AP, 16 MP",
        "brief": "Thought-Weft Manifester — Psionic Debuff — Overload target brain with contradictory sensory hallucinations.",
        "damage": "2d10 Psychic",
        "effect": "Target is Confused for 1 round (50% chance to attack nearest ally or wander aimlessly).",
        "tags": ["psionic", "psychic", "confusion", "crowd_control"]
    },
    "act_chrono_phase_rewind": {
        "name": "Chrono-Phase Reversion",
        "sphere": "Thought-Weft Manifester (Psionic)",
        "cost": "1 AP, 18 MP",
        "brief": "Thought-Weft Manifester — Temporal Shift — Rewind personal physical state by 6 seconds.",
        "damage": "0 (Regains lost HP)",
        "effect": "Heals 50% of all damage taken during the previous round and breaks free from all crowd control.",
        "tags": ["psionic", "chrono", "temporal", "heal", "cleanse"]
    }
}


# =============================================================================
# 2. MASTER CROSS-CLASS PASSIVE DRAFT POOL
# =============================================================================

PATHLESS_PASSIVE_DRAFT_POOL: Dict[str, Dict[str, Any]] = {
    # --- Kinetic Vanguard ---
    "pas_juggernaut_hyper_plating": {
        "name": "Juggernaut Kinetic Absorber",
        "sphere": "Kinetic Vanguard (Warrior)",
        "brief": "Kinetic Vanguard — Armor Plating — Convert incoming kinetic trauma into stamina regeneration.",
        "perk": "+2 permanent Damage Threshold (DT). Whenever you take physical damage, regain 3 Stamina.",
        "tags": ["kinetic", "armor", "defense", "stamina"]
    },
    "pas_colossus_unyielding_stance": {
        "name": "Colossus Gyroscopic Anchor",
        "sphere": "Kinetic Vanguard (Warrior)",
        "brief": "Kinetic Vanguard — Stance — Absolute immunity to knockdown and involuntary displacement.",
        "perk": "Immune to Prone, Knockback, and forced movement effects. +10% Max HP.",
        "tags": ["kinetic", "anchor", "stability", "hp"]
    },

    # --- Arcane Ley-Weaver ---
    "pas_telluric_conduit_mastery": {
        "name": "Telluric Siphon Conduits",
        "sphere": "Arcane Ley-Weaver (Mage)",
        "brief": "Arcane Ley-Weaver — Energy Flow — Siphon background ley lines to reduce spell costs.",
        "perk": "Reduces MP cost of all spells by 2 (min 1). Spells deal +15% elemental damage.",
        "tags": ["arcane", "mana_cost", "elemental", "scaling"]
    },
    "pas_spellweaver_overcharge": {
        "name": "Arcane Overcharge Resonance",
        "sphere": "Arcane Ley-Weaver (Mage)",
        "brief": "Arcane Ley-Weaver — Critical Magic — Spells can critically strike with destructive force.",
        "perk": "Spells can critically strike (threat range 19-20) for 2x damage. +10 Max MP.",
        "tags": ["arcane", "crit", "damage", "mana"]
    },

    # --- Glitch-Infiltrator ---
    "pas_packet_loss_evasion": {
        "name": "Packet-Loss Phantom Evasion",
        "sphere": "Glitch-Infiltrator (Rogue)",
        "brief": "Glitch-Infiltrator — Spatial Glitch — 20% passive chance to phase through attacks.",
        "perk": "20% passive evasion chance against all incoming attacks. +3 Initiative bonus.",
        "tags": ["rogue", "glitch", "evasion", "initiative"]
    },
    "pas_cold_iron_arterial_precision": {
        "name": "Arterial Sunder Protocol",
        "sphere": "Glitch-Infiltrator (Rogue)",
        "brief": "Glitch-Infiltrator — Critical Precision — Critical hits cause deep hemorrhaging.",
        "perk": "Critical hits inflict Bleed (1d8 physical per turn for 3 turns) and reduce target DT by 1.",
        "tags": ["rogue", "crit", "bleed", "precision"]
    },

    # --- Covenant Templar ---
    "pas_radiant_martyr_aura": {
        "name": "Martyr's Golden Radiance",
        "sphere": "Covenant Templar (Cleric)",
        "brief": "Covenant Templar — Aura — Radiant light retaliates against attackers and heals party.",
        "perk": "Attacking hostiles take 1d6 Radiant damage per strike. All healing you cast is increased by +25%.",
        "tags": ["divine", "radiant", "thorns", "heal_boost"]
    },
    "pas_divine_providence_ward": {
        "name": "Providence Death-Ward Sigil",
        "sphere": "Covenant Templar (Cleric)",
        "brief": "Covenant Templar — Cheat Death — Once per battle, fatal damage leaves you at 1 HP instead.",
        "perk": "When taking fatal damage, drop to 1 HP instead and emit a radiant shockwave healing nearby allies for 30 HP.",
        "tags": ["divine", "cheat_death", "survival", "clutch"]
    },

    # --- Elder Futhark Tech-Forgemaster ---
    "pas_runic_lattice_reinforcement": {
        "name": "Futhark Hard-Forged Frame",
        "sphere": "Elder Futhark Tech-Forgemaster (Runesmith)",
        "brief": "Elder Futhark Tech-Forgemaster — Crafting Mastery — Enhances all equipped weapon and armor stats.",
        "perk": "+10% damage with all crafted arms, +2 DT with forged armor, +1 crafting material salvaged per scrap node.",
        "tags": ["runesmith", "crafting", "dt", "damage"]
    },
    "pas_overclocked_capacitors": {
        "name": "Superconducting Dynamo Cell",
        "sphere": "Elder Futhark Tech-Forgemaster (Runesmith)",
        "brief": "Elder Futhark Tech-Forgemaster — Battery — Increases Action Points on turn 1 of combat.",
        "perk": "Gain +1 additional Action Point (AP) on the first round of every encounter. +15 Max Stamina.",
        "tags": ["runesmith", "ap", "action_economy", "stamina"]
    },

    # --- Wildland Marksman ---
    "pas_hawkeye_ballistic_radar": {
        "name": "Hawkeye Ballistic Predictive Lens",
        "sphere": "Wildland Marksman (Ranger)",
        "brief": "Wildland Marksman — Targeting — Bypasses distance penalties and reveals weak points.",
        "perk": "Double weapon effective range without range penalty. Attacks against targets >30 ft deal +20% damage.",
        "tags": ["ranger", "range", "ballistics", "damage"]
    },
    "pas_beastmaster_neural_link": {
        "name": "Symbiotic Alpha Neural Web",
        "sphere": "Wildland Marksman (Ranger)",
        "brief": "Wildland Marksman — Beast Link — Share senses and damage threshold with tamed beasts.",
        "perk": "Tamed beasts gain +25% HP and copy your Damage Threshold (DT).",
        "tags": ["ranger", "beast", "companion", "synergy"]
    },

    # --- Oath-Bound Crusader ---
    "pas_unbreakable_righteous_resolve": {
        "name": "Unflinching Bastion Conviction",
        "sphere": "Oath-Bound Crusader (Paladin)",
        "brief": "Oath-Bound Crusader — Willpower — Complete immunity to Fear, Charm, and Mind-Control.",
        "perk": "Immune to Fear, Charm, and Confusion. When suffering negative status effects, +3 to all saving throws.",
        "tags": ["paladin", "resolve", "mental_immunity", "saves"]
    },

    # --- Thought-Weft Manifester ---
    "pas_psionic_thought_weft_shield": {
        "name": "Subconscious Telekinetic Aegis",
        "sphere": "Thought-Weft Manifester (Psionic)",
        "brief": "Thought-Weft Manifester — Mind Shield — 30% of incoming damage is redirected to MP pool.",
        "perk": "30% of all incoming damage is taken from MP/Psi points instead of HP at a 1:1 ratio.",
        "tags": ["psionic", "mana_shield", "defense", "mind"]
    },
    "pas_synaptic_velocity_accelerator": {
        "name": "Synaptic Hyperspeed overclock",
        "sphere": "Thought-Weft Manifester (Psionic)",
        "brief": "Thought-Weft Manifester — Reflexes — Reaction speed operates at quantum speeds.",
        "perk": "+5 Initiative. Gain 1 free Reaction action per combat round without spending AP.",
        "tags": ["psionic", "initiative", "reaction", "action_economy"]
    }
}


# =============================================================================
# 3. PATHLESS LEVEL UP EXECUTION ENGINE
# =============================================================================

def execute_pathless_level_up(
    character: Dict[str, Any],
    active_choice_id: str,
    passive_choice_id: str,
    hp_points: int,
    sta_points: int,
    mp_points: int,
    attr_surge: Optional[str] = None
) -> Dict[str, Any]:
    """
    Executes a Pathless Sovereign Level-Up on the character sheet:
    - Increments character level
    - Applies vitals allocation budget (+10 HP, +5 STA, +5 MP per point)
    - Applies optional Attribute Surge (+2 to chosen attribute)
    - Unlocks selected cross-class active technique
    - Unlocks selected cross-class passive node
    - Marks character as Pathless Sovereign
    - Returns structured summary and human-readable narrative log.
    """
    cur_lvl = int(character.get("level", 1))
    next_lvl = cur_lvl + 1
    character["level"] = next_lvl
    character["is_pathless"] = True
    character["class"] = "Pathless Sovereign"

    # Calculate Vitals Growth
    hp_gain = hp_points * 10
    sta_gain = sta_points * 5
    mp_gain = mp_points * 5

    character["hp_max"] = character.get("hp_max", 60) + hp_gain
    character["hp"] = character.get("hp", 60) + hp_gain
    character["sta_max"] = character.get("sta_max", 140) + sta_gain
    character["sta"] = character.get("sta", 140) + sta_gain
    character["mp_max"] = character.get("mp_max", 49) + mp_gain
    character["mp"] = character.get("mp", 49) + mp_gain

    # Attribute Surge (+2)
    surge_log = ""
    if attr_surge:
        attrs = character.setdefault("attributes", {})
        old_val = attrs.get(attr_surge, 10)
        attrs[attr_surge] = old_val + 2
        surge_log = f"\n- **🌟 Attribute Surge**: `{attr_surge}` increased from {old_val} to **{old_val + 2}** (+2 Sovereign Bonus)."

    # Active Technique Drafting
    act_data = PATHLESS_ACTIVE_DRAFT_POOL.get(active_choice_id, {
        "name": active_choice_id,
        "sphere": "Anomalous",
        "cost": "1 AP, 10 STA",
        "brief": "Cross-Class Technique",
        "damage": "2d8",
        "effect": "Custom drafted ability.",
        "tags": ["hybrid"]
    })
    
    new_active = {
        "name": act_data["name"],
        "type": "ACTIVE",
        "sphere": act_data["sphere"],
        "cost": act_data["cost"],
        "damage": act_data.get("damage", "N/A"),
        "effect": act_data["effect"],
        "tags": act_data.get("tags", []),
        "fused": False,
        "level_acquired": next_lvl
    }
    character.setdefault("skills", []).append(new_active)

    # Passive Resonance Drafting
    pas_data = PATHLESS_PASSIVE_DRAFT_POOL.get(passive_choice_id, {
        "name": passive_choice_id,
        "sphere": "Anomalous",
        "brief": "Cross-Class Passive",
        "perk": "Custom drafted perk.",
        "tags": ["hybrid"]
    })

    new_passive = {
        "name": pas_data["name"],
        "type": "PASSIVE",
        "sphere": pas_data["sphere"],
        "perk": pas_data["perk"],
        "tags": pas_data.get("tags", []),
        "level_acquired": next_lvl
    }
    character.setdefault("passives", []).append(new_passive)
    character.setdefault("passive_features", []).append(new_passive)

    # Generate Narrative Audit Log
    log_msg = (
        f"### 🌌 PATHLESS ADVANCEMENT CONFIRMED: LEVEL {next_lvl} REACHED!\n"
        f"**The Null-Doctrine expands!** Syndicate class locks shattered across 8 spheres.\n"
        f"- **Vitals Growth**: +{hp_gain} Max HP (Total: {character['hp_max']}) | "
        f"+{sta_gain} Max STA (Total: {character['sta_max']}) | "
        f"+{mp_gain} Max MP (Total: {character['mp_max']})\n"
        f"- **⚡ Active Draft**: **{new_active['name']}** `[{new_active['sphere']}]` — *{new_active['effect']}*\n"
        f"- **🛡️ Passive Node**: **{new_passive['name']}** `[{new_passive['sphere']}]` — *{new_passive['perk']}*"
        f"{surge_log}"
    )

    return {
        "level": next_lvl,
        "active_skill": new_active,
        "passive_skill": new_passive,
        "hp_gain": hp_gain,
        "sta_gain": sta_gain,
        "mp_gain": mp_gain,
        "attr_surge": attr_surge,
        "log": log_msg
    }


# =============================================================================
# 4. PROBABILISTIC SKILL FUSION ENGINE
# =============================================================================

def calculate_fusion_chance(
    character: Dict[str, Any],
    skill_a_name: str,
    skill_b_name: str
) -> Dict[str, Any]:
    """
    Calculates the statistical success rate for fusing two active skills:
    - Base Chance: 50%
    - Mastery Bonus: +2% per character level (capped at +20%)
    - Synergy Bonus: +20% if skills share matching tags or complementary spheres
    - Glitch Pity: +10% per consecutive previous fusion glitch
    - Complexity Penalty: -15% if either skill is already a fused/hybrid skill
    - Final Chance: Clamped between 15% and 95%
    """
    base_chance = 50
    lvl = int(character.get("level", 1))
    mastery_bonus = min(20, lvl * 2)

    # Find skill objects in character sheet or draft pool
    all_skills = {s.get("name"): s for s in character.get("skills", [])}
    for k, v in PATHLESS_ACTIVE_DRAFT_POOL.items():
        if v["name"] not in all_skills:
            all_skills[v["name"]] = v

    sk_a = all_skills.get(skill_a_name, {})
    sk_b = all_skills.get(skill_b_name, {})

    tags_a = set(sk_a.get("tags", []))
    tags_b = set(sk_b.get("tags", []))
    shared_tags = tags_a.intersection(tags_b)

    # Check sphere resonance (e.g. Arcane + Psionic, Kinetic + Runesmith, Rogue + Ranger)
    sph_a = sk_a.get("sphere", "")
    sph_b = sk_b.get("sphere", "")
    complementary_pairs = [
        ("Kinetic", "Runesmith"), ("Arcane", "Psionic"),
        ("Rogue", "Ranger"), ("Covenant", "Paladin"),
        ("Kinetic", "Paladin"), ("Arcane", "Runesmith")
    ]
    sphere_synergy = any(
        (pair[0] in sph_a and pair[1] in sph_b) or (pair[1] in sph_a and pair[0] in sph_b)
        for pair in complementary_pairs
    )

    has_synergy = bool(shared_tags) or sphere_synergy
    synergy_bonus = 20 if has_synergy else 0

    # Glitch Pity Bonus
    pity_count = int(character.get("fusion_glitch_pity", 0))
    pity_bonus = pity_count * 10

    # Complexity Penalty if already fused
    is_fused_a = sk_a.get("fused", False) or "Convergence" in skill_a_name or "Singularity" in skill_a_name
    is_fused_b = sk_b.get("fused", False) or "Convergence" in skill_b_name or "Singularity" in skill_b_name
    complexity_penalty = 15 if (is_fused_a or is_fused_b) else 0

    raw_chance = base_chance + mastery_bonus + synergy_bonus + pity_bonus - complexity_penalty
    final_chance = max(15, min(95, raw_chance))

    return {
        "final_chance": final_chance,
        "base_chance": base_chance,
        "mastery_bonus": mastery_bonus,
        "synergy_bonus": synergy_bonus,
        "has_synergy": has_synergy,
        "pity_bonus": pity_bonus,
        "complexity_penalty": complexity_penalty,
        "shared_tags": list(shared_tags)
    }


def execute_skill_fusion(
    character: Dict[str, Any],
    skill_a_name: str,
    skill_b_name: str,
    custom_fused_name: Optional[str] = None,
    karrick_override: bool = False
) -> Dict[str, Any]:
    """
    Executes a skill fusion attempt:
    - If karrick_override is True: 100% Critical Success forced by Null-Doctrine.
    - Otherwise: Rolls d100 vs calculated probability.
    - Success: Creates an anomalous hybrid ability with merged tags, enhanced damage,
      and combined utility.
    - Critical Success (Roll <= 10 or override): Amplified tier with 0 Action Point cost
      or double dice damage.
    - Failure: Preserves original skills, increments glitch pity counter (+10% next time).
    """
    chance_data = calculate_fusion_chance(character, skill_a_name, skill_b_name)
    success_rate = chance_data["final_chance"]

    # Roll d100
    roll = random.randint(1, 100)

    # Determine Success & Critical
    if karrick_override:
        success = True
        is_critical = True
        roll = 1
    else:
        success = (roll <= success_rate)
        is_critical = success and (roll <= 10 or roll == 1)

    all_skills = {s.get("name"): s for s in character.get("skills", [])}
    for k, v in PATHLESS_ACTIVE_DRAFT_POOL.items():
        if v["name"] not in all_skills:
            all_skills[v["name"]] = v

    sk_a = all_skills.get(skill_a_name, {"name": skill_a_name, "cost": "2 AP", "damage": "2d8", "effect": "Technique A", "tags": []})
    sk_b = all_skills.get(skill_b_name, {"name": skill_b_name, "cost": "2 AP", "damage": "2d8", "effect": "Technique B", "tags": []})

    fused_name = custom_fused_name.strip() if (custom_fused_name and custom_fused_name.strip()) else f"{skill_a_name} • {skill_b_name} Convergence"

    if success:
        # Reset glitch pity
        character["fusion_glitch_pity"] = 0

        # Synthesize hybrid damage and effects
        merged_tags = list(set(sk_a.get("tags", []) + sk_b.get("tags", []) + ["fused", "hybrid", "pathless"]))
        
        # Enhanced damage scaling
        crit_prefix = "🌟 [SOVEREIGN CRITICAL] " if is_critical else ""
        dmg_str = f"4d10 + Dual-Attr ({sk_a.get('damage', '2d8')} + {sk_b.get('damage', '2d8')})" if not is_critical else "6d12 + Dual-Attr (TRUE CONVERGENCE DAMAGE)"
        
        cost_str = "1 AP, 15 STA/MP" if is_critical else "2 AP, 20 STA/MP"

        fused_effect = (
            f"Combines **{sk_a['name']}** and **{sk_b['name']}**: "
            f"{sk_a.get('effect', 'Primary effect')} AND {sk_b.get('effect', 'Secondary effect')}. "
            f"{'🌟 CRITICAL OVERCLOCK: Bypasses all enemy Damage Threshold and grants +1 AP refund on hit.' if is_critical else ''}"
        )

        fused_skill = {
            "name": f"{crit_prefix}{fused_name}",
            "type": "ACTIVE",
            "sphere": "Anomalous Hybrid (Pathless Sovereign)",
            "cost": cost_str,
            "damage": dmg_str,
            "effect": fused_effect,
            "tags": merged_tags,
            "fused": True,
            "is_critical": is_critical,
            "parent_skills": [skill_a_name, skill_b_name],
            "level_acquired": int(character.get("level", 1))
        }

        # Add fused skill to character skills
        character.setdefault("skills", []).append(fused_skill)

        override_text = " [PRIORITY #2 {{SYSTEM OVERRIDE: KARRICK}} ACTIVATED]" if karrick_override else ""
        crit_banner = "💥 **CRITICAL SOVEREIGN MUTATION!**" if is_critical else "✅ **SKILL FUSION SUCCESSFUL!**"

        log_msg = (
            f"### {crit_banner}{override_text}\n"
            f"**Fused Technique Forged**: **{fused_skill['name']}**\n"
            f"- **Success Roll**: `{roll}` vs Target `{success_rate}%`\n"
            f"- **Cost**: `{fused_skill['cost']}` | **Damage**: `{fused_skill['damage']}`\n"
            f"- **Merged Effect**: {fused_skill['effect']}\n"
            f"- **Components Integrated**: `{skill_a_name}` + `{skill_b_name}`\n"
            f"- *Glitch Pity reset to 0.*"
        )

        return {
            "success": True,
            "is_critical": is_critical,
            "fused_skill": fused_skill,
            "roll": roll,
            "target_chance": success_rate,
            "log": log_msg
        }

    else:
        # Failure: Increment pity
        cur_pity = int(character.get("fusion_glitch_pity", 0)) + 1
        character["fusion_glitch_pity"] = cur_pity

        log_msg = (
            f"### ⚠️ FUSION FAILED — SAFE GLITCH RECOVERY\n"
            f"The probability matrix experienced a quantum de-sync.\n"
            f"- **Roll**: `{roll}` (Target was `{success_rate}%`)\n"
            f"- **Original Skills Preserved**: Both `{skill_a_name}` and `{skill_b_name}` remain intact in your arsenal.\n"
            f"- **Glitch Pity Accumulator**: Accumulated **+{cur_pity * 10}% bonus probability** for your next fusion attempt!"
        )

        return {
            "success": False,
            "is_critical": False,
            "fused_skill": None,
            "roll": roll,
            "target_chance": success_rate,
            "log": log_msg
        }
