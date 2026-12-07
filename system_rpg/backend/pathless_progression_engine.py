#!/usr/bin/env python3
"""
pathless_progression_engine.py
=============================================================================
Authoritative Level-Up and Skill Fusion Engine for the 'Pathless' Class
(Null-Doctrine Sovereign) in [System RPG].

1. Modular Level-Up Draft System:
   - Universal Active Technique Draft (All 8 Spheres) with concise dropdown descriptions.
   - Universal Passive Resonance Node Draft (All 8 Spheres) with concise dropdown descriptions.
   - 10-Point Vitals Allocation Budget (HP x10, STA x5, MP/PSI x5).
   - 4th-Level Attribute Surge (+2 to any base stat).

2. Probabilistic Skill Fusion Engine (% Chance):
   - Computes dynamic % fusion success rate from Base + Mastery + Synergy - Tier Complexity + Pity.
   - 3-Tier Outcome Matrix:
       * Critical Sovereign Mutation (Top 10-15%): -1 AP cost, Sovereign Rank V, +150 Mastery.
       * Stable Convergence (Roll <= Chance): Fuses skills, archives bases safely.
       * Resonance Collapse (Roll > Chance): Base skills preserved safely, grants +15% pity residue.
=============================================================================
"""

import random
from typing import Dict, List, Tuple, Any, Optional

# =============================================================================
# 1. MASTER DRAFT POOL: ACTIVE TECHNIQUES (ALL SPHERES)
# =============================================================================
PATHLESS_ACTIVE_DRAFT_POOL: Dict[str, Dict[str, Any]] = {
    # --- WARRIOR SPHERE ---
    "war_cleaving_guillotine": {
        "id": "war_cleaving_guillotine",
        "sphere": "WARRIOR",
        "name": "Cleaving Guillotine",
        "cost": "2 AP, 15 STA",
        "tag": "KINETIC_MELEE",
        "brief": "2 AP, 15 STA — Strike target for [STR x1.5 + Wpn Dmg]; 180° frontal cleave for 50% damage.",
        "damage": "STR x 1.5 + Weapon Die",
        "effect": "Deals massive kinetic damage; cleaves all adjacent enemies in a 180-degree frontal arc for 50% damage."
    },
    "war_iron_fortress_stance": {
        "id": "war_iron_fortress_stance",
        "sphere": "WARRIOR",
        "name": "Iron Fortress Stance",
        "cost": "1 AP, 10 STA",
        "tag": "KINETIC_DEFENSE",
        "brief": "1 AP, 10 STA — Root self to gain 40% Damage Reduction and immunity to Knockdown/Push.",
        "damage": "N/A (Defensive Buff)",
        "effect": "Grants 40% Damage Reduction and absolute immunity to Knockdown and Forced Displacement for 1 round."
    },
    "war_seismic_impact": {
        "id": "war_seismic_impact",
        "sphere": "WARRIOR",
        "name": "Seismic Impact",
        "cost": "2 AP, 20 STA",
        "tag": "KINETIC_AOE",
        "brief": "2 AP, 20 STA — 5m shockwave dealing 2d8 Kinetic damage; forces DC 14 STR check or fall Prone.",
        "damage": "2d8 Kinetic",
        "effect": "Slams ground; 5m radius shockwave deals 2d8 kinetic damage and forces DC 14 STR save or knocks prone."
    },
    "war_overpowering_decap": {
        "id": "war_overpowering_decap",
        "sphere": "WARRIOR",
        "name": "Overpowering Decapitation",
        "cost": "3 AP, 30 STA",
        "tag": "KINETIC_EXECUTE",
        "brief": "3 AP, 30 STA — Execution strike [STR x2.0 + 3d10]; deals double damage if target is below 25% HP.",
        "damage": "STR x 2.0 + 3d10 Physical",
        "effect": "Brutal execution blow. If target is below 25% HP, final damage is doubled."
    },

    # --- MAGE SPHERE ---
    "mag_arcane_needle_array": {
        "id": "mag_arcane_needle_array",
        "sphere": "MAGE",
        "name": "Arcane Needle Array",
        "cost": "1 AP, 10 MP",
        "tag": "ARCANE_MISSILE",
        "brief": "1 AP, 10 MP — Fire 3 homing force darts (1d6+2 each) that never miss within 20m.",
        "damage": "3x (1d6+2) Arcane Force",
        "effect": "Releases 3 unerring guided aether darts. Bypasses standard evasion within 20 meters."
    },
    "mag_thermal_inversion": {
        "id": "mag_thermal_inversion",
        "sphere": "MAGE",
        "name": "Thermal Inversion Beam",
        "cost": "2 AP, 25 MP",
        "tag": "ELEMENTAL_BEAM",
        "brief": "2 AP, 25 MP — 15m piercing beam dealing 3d8 Frost-Burn and inflicting 50% Slow.",
        "damage": "3d8 Frost-Burn",
        "effect": "Linear 15m piercing beam. Inflicts 3d8 damage and applies [Chilled: -50% Movement Speed] for 1 round."
    },
    "mag_chain_overload": {
        "id": "mag_chain_overload",
        "sphere": "MAGE",
        "name": "Chain Overload",
        "cost": "2 AP, 30 MP",
        "tag": "LIGHTNING_CASCADE",
        "brief": "2 AP, 30 MP — 4d6 Lightning strike; arcs to 3 adjacent enemies within 5m for 50% damage.",
        "damage": "4d6 Electrical (Primary), 2d6 Arcs",
        "effect": "Arcs high-voltage current to up to 3 secondary targets within 5 meters."
    },
    "mag_singularity_well": {
        "id": "mag_singularity_well",
        "sphere": "MAGE",
        "name": "Singularity Well",
        "cost": "3 AP, 45 MP",
        "tag": "GRAVITY_CONTROL",
        "brief": "3 AP, 45 MP — Gravitational tear pulling all foes within 8m to center for 3d10 Gravity damage.",
        "damage": "3d10 Gravity",
        "effect": "Pulls all targets within an 8m radius to epicenter and crushes with 3d10 gravity damage."
    },

    # --- ROGUE SPHERE ---
    "rog_shadow_step": {
        "id": "rog_shadow_step",
        "sphere": "ROGUE",
        "name": "Shadow Step",
        "cost": "1 AP, 10 STA",
        "tag": "SHADOW_MOBILITY",
        "brief": "1 AP, 10 STA — Teleport up to 10m into shadow; next melee strike gains Advantage.",
        "damage": "N/A (Mobility/Advantage)",
        "effect": "Instantly phase-shifts up to 10m into unlit terrain. Grants Advantage on next melee attack."
    },
    "rog_arterial_rupture": {
        "id": "rog_arterial_rupture",
        "sphere": "ROGUE",
        "name": "Arterial Rupture",
        "cost": "2 AP, 15 STA",
        "tag": "PIERCING_BLEED",
        "brief": "2 AP, 15 STA — [DEX x1.2 + Wpn Dmg] + 1d8 Bleed per round for 3 rounds.",
        "damage": "DEX x 1.2 + Wpn + 1d8 Bleed/round",
        "effect": "Precision laceration causing severe arterial hemorrhaging (1d8 bleed/turn for 3 turns)."
    },
    "rog_smoke_screen": {
        "id": "rog_smoke_screen",
        "sphere": "ROGUE",
        "name": "Nanite Smoke Screen",
        "cost": "1 AP, 10 STA",
        "tag": "STEALTH_UTILITY",
        "brief": "1 AP, 10 STA — 6m aerosol cloud granting Heavy Obscurement and +4 Stealth.",
        "damage": "N/A (Utility/Cover)",
        "effect": "Deploys a dense optical-scattering cloud. Grants total concealment from ranged attacks."
    },
    "rog_nerve_toxin_strike": {
        "id": "rog_nerve_toxin_strike",
        "sphere": "ROGUE",
        "name": "Nerve Toxin Strike",
        "cost": "2 AP, 20 STA",
        "tag": "TOXIN_DEBUFF",
        "brief": "2 AP, 20 STA — Strike target for 2d6 Poison and inflict [Stun] on failed DC 15 CON check.",
        "damage": "Weapon Die + 2d6 Poison",
        "effect": "Inoculates synthetic neurotoxin. Targets failing DC 15 CON check lose 1 AP next turn."
    },

    # --- CLERIC SPHERE ---
    "cle_aegis_of_grace": {
        "id": "cle_aegis_of_grace",
        "sphere": "CLERIC",
        "name": "Aegis of Grace",
        "cost": "1 AP, 15 MP",
        "tag": "DIVINE_SHIELD",
        "brief": "1 AP, 15 MP — Grant ally/self a radiant barrier absorbing [WIS x3 + 20] damage.",
        "damage": "N/A (Absorption Barrier)",
        "effect": "Surrounds target in sacred light, absorbing incoming damage before HP is reduced."
    },
    "cle_judgement_flare": {
        "id": "cle_judgement_flare",
        "sphere": "CLERIC",
        "name": "Judgement Flare",
        "cost": "2 AP, 20 MP",
        "tag": "DIVINE_AOE",
        "brief": "2 AP, 20 MP — Orbital light packet dealing 3d8 Radiant damage and Blinding for 1 round.",
        "damage": "3d8 Radiant",
        "effect": "Blinding pillar of sunlight. Inflicts 3d8 radiant damage and blinds foes failing DC 14 WIS save."
    },
    "cle_cellular_regeneration": {
        "id": "cle_cellular_regeneration",
        "sphere": "CLERIC",
        "name": "Cellular Regeneration",
        "cost": "2 AP, 25 MP",
        "tag": "HOLY_HEALING",
        "brief": "2 AP, 25 MP — Restore [WIS x2.5 + 30] HP and cleanse 1 poison or disease.",
        "damage": "Healing: WIS x 2.5 + 30 HP",
        "effect": "Rapidly accelerates tissue repair. Restores significant health and clears harmful status effects."
    },
    "cle_consecrated_ground": {
        "id": "cle_consecrated_ground",
        "sphere": "CLERIC",
        "name": "Consecrated Ground",
        "cost": "3 AP, 35 MP",
        "tag": "SANCTUARY_ZONE",
        "brief": "3 AP, 35 MP — 8m aura granting allies +2 Armor and healing 10 HP per turn for 3 turns.",
        "damage": "Buff / Healing Field",
        "effect": "Purifies terrain. Allies in zone take -2 DT damage and regenerate 10 HP at start of turn."
    },

    # --- RUNESMITH SPHERE ---
    "run_thurisaz_discharge": {
        "id": "run_thurisaz_discharge",
        "sphere": "RUNESMITH",
        "name": "Thurisaz Kinetic Discharge",
        "cost": "2 AP, 15 STA/MP",
        "tag": "RUNIC_BLAST",
        "brief": "2 AP, 15 STA/MP — Detonate weapon rune for [STR x1.2 + 2d10 Force]; shreds 2 Enemy DT.",
        "damage": "STR x 1.2 + 2d10 Force",
        "effect": "Ignites carved giant-thorn glyph, shattering enemy physical armor and shredding 2 DT."
    },
    "run_algiz_aegis_ward": {
        "id": "run_algiz_aegis_ward",
        "sphere": "RUNESMITH",
        "name": "Algiz Aegis Ward",
        "cost": "1 AP, 10 MP",
        "tag": "RUNIC_SHIELD",
        "brief": "1 AP, 10 MP — Inscribe protection rune granting +4 Armor and 20 Temp HP for 2 rounds.",
        "damage": "N/A (Runic Ward)",
        "effect": "Carves elk-sedge ward into armor plate, absorbing 20 damage and bolstering defense."
    },
    "run_kenaz_forge_heat": {
        "id": "run_kenaz_forge_heat",
        "sphere": "RUNESMITH",
        "name": "Kenaz Forge Heat",
        "cost": "1 AP, 12 MP",
        "tag": "RUNIC_FIRE",
        "brief": "1 AP, 12 MP — Coat weapons in thermal plasma (+1d8 Fire damage on all strikes for 3 turns).",
        "damage": "+1d8 Thermal per hit",
        "effect": "Kindles torch-rune flame along blades and ammunition barrels for 3 rounds."
    },
    "run_tiwaz_overclock": {
        "id": "run_tiwaz_overclock",
        "sphere": "RUNESMITH",
        "name": "Tiwaz Overclock",
        "cost": "2 AP, 25 STA",
        "tag": "RUNIC_OVERCLOCK",
        "brief": "2 AP, 25 STA — Supercharge gear to grant +2 AP next round and auto-crit on 18-20.",
        "damage": "Buff (AP + Crit Window)",
        "effect": "Channels Tyr's sovereign authority into exoskeletal conduits, boosting reaction tempo."
    },

    # --- RANGER SPHERE ---
    "ran_twin_fang_pin": {
        "id": "ran_twin_fang_pin",
        "sphere": "RANGER",
        "name": "Twin-Fang Pinning Shot",
        "cost": "2 AP, 15 STA",
        "tag": "RANGED_PIN",
        "brief": "2 AP, 15 STA — Two rapid shots [DEX x1.2 + 2d8]; pins target to surface for 1 round.",
        "damage": "2x (DEX x 0.8 + 1d8) Ballistic",
        "effect": "Twin high-velocity bolts pierce target and pin them to adjacent walls or ground."
    },
    "ran_dead_eye_aim": {
        "id": "ran_dead_eye_aim",
        "sphere": "RANGER",
        "name": "Dead-Eye Aim",
        "cost": "1 AP, 10 STA",
        "tag": "RANGED_SNIPER",
        "brief": "1 AP, 10 STA — Next ranged attack gains +50% range, ignores cover, and adds +3 to Hit.",
        "damage": "Buff (Accuracy & Range)",
        "effect": "Calibrates ocular zoom and windage. Ignores partial cover and guarantees +3 to attack rolls."
    },
    "ran_caltrop_scatter": {
        "id": "ran_caltrop_scatter",
        "sphere": "RANGER",
        "name": "Caltrop Scatter Mine",
        "cost": "1 AP, 10 STA",
        "tag": "TRAP_ZONE",
        "brief": "1 AP, 10 STA — Deploy 5m field of micro-spikes; enemies take 1d6 Piercing and lose 50% speed.",
        "damage": "1d6 Piercing + Slow",
        "effect": "Deploys hazardous area denial caltrops across a 5-meter entry corridor."
    },
    "ran_barrage_volley": {
        "id": "ran_barrage_volley",
        "sphere": "RANGER",
        "name": "Barrage Volley",
        "cost": "3 AP, 30 STA",
        "tag": "RANGED_AOE",
        "brief": "3 AP, 30 STA — Rain arrows/rounds over 10m zone for 4d8 Physical damage.",
        "damage": "4d8 Physical Area",
        "effect": "Suppresses an entire 10-meter combat quadrant with high-angle ballistic rain."
    },

    # --- PALADIN SPHERE ---
    "pal_wrath_dawnbringer": {
        "id": "pal_wrath_dawnbringer",
        "sphere": "PALADIN",
        "name": "Wrath of the Dawnbringer",
        "cost": "2 AP, 20 MP/STA",
        "tag": "HOLY_SMITE",
        "brief": "2 AP, 20 MP/STA — Melee smite for [STR x1.3 + 3d8 Radiant]; blinds demons/undead.",
        "damage": "STR x 1.3 + 3d8 Radiant",
        "effect": "Channels solar oath-light through weapon edge. Deals double critical damage to aberrant foes."
    },
    "pal_vow_of_retribution": {
        "id": "pal_vow_of_retribution",
        "sphere": "PALADIN",
        "name": "Vow of Retribution",
        "cost": "1 AP, 12 MP",
        "tag": "OATH_MARK",
        "brief": "1 AP, 12 MP — Mark hostile; whenever they attack an ally, they suffer 2d8 Holy recoil.",
        "damage": "2d8 Radiant Recoil",
        "effect": "Binds an enemy's malice into a retaliatory feedback loop for 3 turns."
    },
    "pal_bastion_bulwark": {
        "id": "pal_bastion_bulwark",
        "sphere": "PALADIN",
        "name": "Bastion Bulwark",
        "cost": "2 AP, 15 STA",
        "tag": "INTERCEPT_GUARD",
        "brief": "2 AP, 15 STA — Intercept attack targeting ally within 5m, taking 50% reduced damage.",
        "damage": "N/A (Interception)",
        "effect": "Dashes into trajectory of an ally's incoming blow, absorbing it with fortified shield."
    },
    "pal_aura_of_cleansing": {
        "id": "pal_aura_of_cleansing",
        "sphere": "PALADIN",
        "name": "Aura of Cleansing",
        "cost": "2 AP, 25 MP",
        "tag": "HOLY_PURGE",
        "brief": "2 AP, 25 MP — Dispel all curses, bleeds, and debuffs from squad within 8 meters.",
        "damage": "N/A (Group Cleanse)",
        "effect": "Emits an expurgating holy flash that purges negative afflictions across the entire fireteam."
    },

    # --- PSIONIC SPHERE ---
    "psi_mind_thrust": {
        "id": "psi_mind_thrust",
        "sphere": "PSIONIC",
        "name": "Mind Thrust Concussion",
        "cost": "2 AP, 20 PSI",
        "tag": "PSIONIC_BLAST",
        "brief": "2 AP, 20 PSI — Assault target's neural cortex for 3d8 Psychic damage (bypasses physical armor).",
        "damage": "3d8 Pure Psychic",
        "effect": "Direct neural rupture. Bypasses physical armor and shields completely."
    },
    "psi_kinetic_barrier": {
        "id": "psi_kinetic_barrier",
        "sphere": "PSIONIC",
        "name": "Telekinetic Barrier",
        "cost": "1 AP, 15 PSI",
        "tag": "PSIONIC_SHIELD",
        "brief": "1 AP, 15 PSI — Deflect projectile/physical attacks; absorbs up to 35 damage.",
        "damage": "N/A (Forcefield)",
        "effect": "Creates a localized inertial dampener field that halts incoming ballistic and melee impact."
    },
    "psi_telekinetic_crush": {
        "id": "psi_telekinetic_crush",
        "sphere": "PSIONIC",
        "name": "Telekinetic Crush",
        "cost": "3 AP, 35 PSI",
        "tag": "PSIONIC_CRUSH",
        "brief": "3 AP, 35 PSI — Suspend target in air and crush for 4d10 Force; target is [Incapacitated].",
        "damage": "4d10 Force",
        "effect": "Levitates and violently compresses hostile. Target cannot take reactions for 1 round."
    },
    "psi_synaptic_overdrive": {
        "id": "psi_synaptic_overdrive",
        "sphere": "PSIONIC",
        "name": "Synaptic Overdrive",
        "cost": "1 AP, 15 PSI",
        "tag": "PSIONIC_HASTE",
        "brief": "1 AP, 15 PSI — Accelerate neural clock: gain +1 AP this turn and +4 to Initiative.",
        "damage": "Buff (Haste)",
        "effect": "Overclocks synaptic transmission speeds, granting instantaneous action economy acceleration."
    },

    # --- NULL VOID (PATHLESS NATIVE) ---
    "pth_system_override_void": {
        "id": "pth_system_override_void",
        "sphere": "PATHLESS",
        "name": "System Override: Null Void",
        "cost": "2 AP, 20 MP/STA",
        "tag": "NULL_DOCTRINE",
        "brief": "2 AP, 20 Res — Shatter target's system link for 3d10 True Damage; disables active skills for 1 round.",
        "damage": "3d10 True Damage",
        "effect": "Nullifies Cardinal Syndicate firmware in target. Ignores all DT/Armor and silences active abilities."
    },
    "pth_reality_glitch_phase": {
        "id": "pth_reality_glitch_phase",
        "sphere": "PATHLESS",
        "name": "Reality Glitch: Phase Shift",
        "cost": "1 RX, 15 MP/STA",
        "tag": "GLITCH_REACTION",
        "brief": "1 Reaction — Exploit memory leak to turn completely intangible, dodging 100% of an incoming attack.",
        "damage": "N/A (Invulnerability Reaction)",
        "effect": "De-renders somatic hitbox for 0.4 seconds, rendering incoming attacks completely harmless."
    }
}


# =============================================================================
# 2. MASTER DRAFT POOL: PASSIVE NODES (ALL SPHERES)
# =============================================================================
PATHLESS_PASSIVE_DRAFT_POOL: Dict[str, Dict[str, Any]] = {
    # --- WARRIOR SPHERE ---
    "pas_war_juggernaut_plating": {
        "id": "pas_war_juggernaut_plating",
        "sphere": "WARRIOR",
        "name": "Juggernaut Plating",
        "brief": "Warrior — +15 Max HP per character level; Heavy Armor movement penalties reduced to 0%.",
        "perk": "+15 Max HP/level and zero heavy armor movement penalties."
    },
    "pas_war_blood_fuel_engine": {
        "id": "pas_war_blood_fuel_engine",
        "sphere": "WARRIOR",
        "name": "Blood-Fuel Engine",
        "brief": "Warrior — Killing an enemy immediately restores 20 Stamina and gives +2 Movement for 2 turns.",
        "perk": "Restore 20 STA on kill and gain +2 Movement speed."
    },
    "pas_war_colossus_grip": {
        "id": "pas_war_colossus_grip",
        "sphere": "WARRIOR",
        "name": "Colossus Grip",
        "brief": "Warrior — Wield Two-Handed weapons in one hand without damage penalty if STR >= 14.",
        "perk": "Dual-wield two-handed weapons with full base damage die."
    },
    "pas_war_vengeance_vector": {
        "id": "pas_war_vengeance_vector",
        "sphere": "WARRIOR",
        "name": "Vengeance Vector",
        "brief": "Warrior — Taking melee hits grants +10% physical damage on next strike (stacks 5x).",
        "perk": "+10% physical damage per hit taken, stacking up to +50%."
    },

    # --- MAGE SPHERE ---
    "pas_mag_ley_line_conduit": {
        "id": "pas_mag_ley_line_conduit",
        "sphere": "MAGE",
        "name": "Ley-Line Conduit",
        "brief": "Mage — Regenerate 10% of maximum Mana at the start of each combat round.",
        "perk": "10% Mana regeneration per combat round."
    },
    "pas_mag_mana_burn_infusion": {
        "id": "pas_mag_mana_burn_infusion",
        "sphere": "MAGE",
        "name": "Mana-Burn Infusion",
        "brief": "Mage — Weapon strikes expend 5 MP to deal +1d8 Pure Arcane damage on every hit.",
        "perk": "Expend 5 MP to infuse +1d8 Pure Arcane damage into weapon attacks."
    },
    "pas_mag_spell_weave_acceleration": {
        "id": "pas_mag_spell_weave_acceleration",
        "sphere": "MAGE",
        "name": "Spell-Weave Acceleration",
        "brief": "Mage — Casting a spell reduces the AP cost of your next spell by 1 (minimum 1 AP).",
        "perk": "-1 AP cost on subsequent spellcasts in the same turn."
    },
    "pas_mag_elemental_resonance": {
        "id": "pas_mag_elemental_resonance",
        "sphere": "MAGE",
        "name": "Elemental Resonance",
        "brief": "Mage — Dealing elemental damage reduces target's resistances by 15% for 2 turns.",
        "perk": "Elemental attacks strip 15% enemy resistances."
    },

    # --- ROGUE SPHERE ---
    "pas_rog_lethal_precision": {
        "id": "pas_rog_lethal_precision",
        "sphere": "ROGUE",
        "name": "Lethal Precision",
        "brief": "Rogue — Critical hit multiplier increased to 2.5x; Crits inflict severe Bleeding.",
        "perk": "2.5x critical multiplier and automatic bleeding on critical hits."
    },
    "pas_rog_cloak_of_static": {
        "id": "pas_rog_cloak_of_static",
        "sphere": "ROGUE",
        "name": "Cloak of Static",
        "brief": "Rogue — Moving at least 5m grants [Light Distortion: 30% Miss Chance] until next turn.",
        "perk": "30% evasion/miss chance after moving 5 meters."
    },
    "pas_rog_opportunist": {
        "id": "pas_rog_opportunist",
        "sphere": "ROGUE",
        "name": "Opportunist's Gambit",
        "brief": "Rogue — +3 Attack Roll bonus and +2d6 damage against debuffed, blinded, or prone targets.",
        "perk": "+3 Hit and +2d6 damage against afflicted hostiles."
    },
    "pas_rog_shadow_runner": {
        "id": "pas_rog_shadow_runner",
        "sphere": "ROGUE",
        "name": "Shadow Runner",
        "brief": "Rogue — Entering stealth or shadows immediately refunds 1 Action Point (1x per round).",
        "perk": "Refund 1 AP upon entering concealment."
    },

    # --- CLERIC SPHERE ---
    "pas_cle_martyrs_battery": {
        "id": "pas_cle_martyrs_battery",
        "sphere": "CLERIC",
        "name": "Martyr's Battery",
        "brief": "Cleric — When an ally takes damage, immediately recover 10 MP and 10 STA.",
        "perk": "Gain 10 MP and 10 STA whenever an ally within 15m is struck."
    },
    "pas_cle_divine_ward": {
        "id": "pas_cle_divine_ward",
        "sphere": "CLERIC",
        "name": "Divine Ward",
        "brief": "Cleric — Base armor and energy shield values increased by +20% of your Wisdom.",
        "perk": "+20% Wisdom added directly to passive Armor rating."
    },
    "pas_cle_radiant_surge": {
        "id": "pas_cle_radiant_surge",
        "sphere": "CLERIC",
        "name": "Radiant Surge",
        "brief": "Cleric — Healing abilities leave a radiant shield absorbing 50% of the healed value.",
        "perk": "Heals grant an absorption shield equal to 50% of amount healed."
    },
    "pas_cle_aura_of_zeal": {
        "id": "pas_cle_aura_of_zeal",
        "sphere": "CLERIC",
        "name": "Aura of Zeal",
        "brief": "Cleric — Allies within 10m gain +1 Attack Roll and are immune to Fear and Charm.",
        "perk": "+1 Attack aura and mental status immunity for squad."
    },

    # --- RUNESMITH SPHERE ---
    "pas_run_master_inscriber": {
        "id": "pas_run_master_inscriber",
        "sphere": "RUNESMITH",
        "name": "Master Inscriber",
        "brief": "Runesmith — +1 Free Rune Slot on all gear; Runic enchantment potency increased by +25%.",
        "perk": "+1 extra rune slot per item and +25% rune potency."
    },
    "pas_run_thermite_tempering": {
        "id": "pas_run_thermite_tempering",
        "sphere": "RUNESMITH",
        "name": "Thermite Tempering",
        "brief": "Runesmith — Attacks apply lingering slag, permanently shredding 1 enemy DT (stacks 3x).",
        "perk": "Permanently shreds 1 DT per strike, up to -3 DT."
    },
    "pas_run_resonant_metallurgy": {
        "id": "pas_run_resonant_metallurgy",
        "sphere": "RUNESMITH",
        "name": "Resonant Metallurgy",
        "brief": "Runesmith — Runed weapons gain +2 to Hit and generate 5 Stamina on critical strikes.",
        "perk": "+2 Attack rolls and 5 STA recovery on weapon crits."
    },
    "pas_run_futhark_overdrive": {
        "id": "pas_run_futhark_overdrive",
        "sphere": "RUNESMITH",
        "name": "Futhark Overdrive",
        "brief": "Runesmith — Detonating a rune grants 20% movement speed and +1 AP on the following turn.",
        "perk": "Rune triggers grant +1 AP next turn."
    },

    # --- RANGER SPHERE ---
    "pas_ran_apex_predators_eye": {
        "id": "pas_ran_apex_predators_eye",
        "sphere": "RANGER",
        "name": "Apex Predator's Eye",
        "brief": "Ranger — Free weak-point recon on all targets; +2 to Hit targets further than 20 meters.",
        "perk": "Free telemetry recon and +2 Hit against distant targets."
    },
    "pas_ran_point_blank_ballistics": {
        "id": "pas_ran_point_blank_ballistics",
        "sphere": "RANGER",
        "name": "Point-Blank Ballistics",
        "brief": "Ranger — Ranged attacks suffer 0 melee range penalties and deal +25% damage at <3m.",
        "perk": "Zero melee range penalty for firearms/bows; +25% close-range damage."
    },
    "pas_ran_camouflaged_defilade": {
        "id": "pas_ran_camouflaged_defilade",
        "sphere": "RANGER",
        "name": "Camouflaged Defilade",
        "brief": "Ranger — Taking cover grants +4 Armor and complete immunity to sniper criticals.",
        "perk": "+4 Armor in cover and immunity to ranged critical strikes."
    },
    "pas_ran_fleet_of_foot": {
        "id": "pas_ran_fleet_of_foot",
        "sphere": "RANGER",
        "name": "Fleet of Foot",
        "brief": "Ranger — Difficult terrain costs 0 extra movement; Disengage action costs 0 AP (1x/round).",
        "perk": "Free disengage once per round and unimpeded terrain traversal."
    },

    # --- PALADIN SPHERE ---
    "pas_pal_aura_of_the_sovereign": {
        "id": "pas_pal_aura_of_the_sovereign",
        "sphere": "PALADIN",
        "name": "Aura of the Sovereign Oath",
        "brief": "Paladin — Squad within 12m deals +1d6 Holy damage on all attacks and resists mind control.",
        "perk": "+1d6 Holy damage aura for allies and mental coercion immunity."
    },
    "pas_pal_righteous_retaliation": {
        "id": "pas_pal_righteous_retaliation",
        "sphere": "PALADIN",
        "name": "Righteous Retaliation",
        "brief": "Paladin — Successful blocks trigger an immediate counter-jab dealing 1d8 Radiant damage.",
        "perk": "Free 1d8 Radiant counter-strike upon blocking."
    },
    "pas_pal_iron_devotion": {
        "id": "pas_pal_iron_devotion",
        "sphere": "PALADIN",
        "name": "Iron Devotion",
        "brief": "Paladin — While above 50% HP, gain +3 Armor and +20% resistance to all magic.",
        "perk": "+3 Armor and +20% magic resistance while healthy."
    },
    "pas_pal_unyielding_bastion": {
        "id": "pas_pal_unyielding_bastion",
        "sphere": "PALADIN",
        "name": "Unyielding Bastion",
        "brief": "Paladin — Lethal damage drops you to 1 HP instead of 0 (1x per long rest).",
        "perk": "Survive fatal damage once per combat scenario with 1 HP."
    },

    # --- PSIONIC SPHERE ---
    "pas_psi_thought_speed_reflexes": {
        "id": "pas_psi_thought_speed_reflexes",
        "sphere": "PSIONIC",
        "name": "Thought-Speed Reflexes",
        "brief": "Psionic — Substitute INT or WIS for DEX in Initiative and Armor Class calculations.",
        "perk": "Use INT/WIS for defense and turn order calculations."
    },
    "pas_psi_psionic_feed": {
        "id": "pas_psi_psionic_feed",
        "sphere": "PSIONIC",
        "name": "Psionic Feed",
        "brief": "Psionic — Dealing psychic or force damage leeches 15% of that damage back into Mana/Psi.",
        "perk": "Leech 15% of psionic damage dealt as MP/PSI recovery."
    },
    "pas_psi_telekinetic_deflection": {
        "id": "pas_psi_telekinetic_deflection",
        "sphere": "PSIONIC",
        "name": "Telekinetic Deflection",
        "brief": "Psionic — Gain a passive kinetic shield deflecting 2 damage from every physical strike.",
        "perk": "Flat -2 damage taken from all incoming kinetic and physical attacks."
    },
    "pas_psi_mind_over_matter": {
        "id": "pas_psi_mind_over_matter",
        "sphere": "PSIONIC",
        "name": "Mind Over Matter",
        "brief": "Psionic — Convert up to 50% of incoming physical damage into Psi/Mana strain instead of HP.",
        "perk": "Route 50% of damage taken into Mana/Psi pool to protect health."
    },

    # --- NULL VOID (PATHLESS NATIVE) ---
    "pas_pth_unbound_sovereignty": {
        "id": "pas_pth_unbound_sovereignty",
        "sphere": "PATHLESS",
        "name": "Unbound Sovereignty",
        "brief": "Pathless — Complete immunity to [Class-Lock], [Silence], and DRM command codes.",
        "perk": "Permanent immunity to silence, gear locks, and class DRM penalties."
    },
    "pas_pth_cross_class_resonance": {
        "id": "pas_pth_cross_class_resonance",
        "sphere": "PATHLESS",
        "name": "Cross-Class Resonance",
        "brief": "Pathless — Alternating abilities from different spheres refunds 1 AP and adds +1d8 True damage.",
        "perk": "Cross-sphere combos refund 1 AP and add +1d8 True damage."
    }
}


# =============================================================================
# 3. PROBABILISTIC SKILL FUSION ENGINE (% CHANCE)
# =============================================================================
def calculate_fusion_chance(
    character: Dict[str, Any],
    skill_a_name: str,
    skill_b_name: str
) -> Dict[str, Any]:
    """
    Calculates the exact percentage chance of two skills fusing together.
    Factors:
      - Base Chance: 65%
      - Combined Mastery: +1% per 50 combined points (up to +20%)
      - Resonance Tag Synergy: +15% if complementary tags align
      - Pity Bonus: +15% if character holds an 'unstable_glitch_residue'
      - Complexity / Rank Penalty: -5% per combined rank above Rank II
    Clamped strictly between 15% and 95% (unless bypassed by override).
    """
    mastery_ledger = character.setdefault("skill_mastery_1000", {})
    m_a = int(mastery_ledger.get(skill_a_name, 500))
    m_b = int(mastery_ledger.get(skill_b_name, 500))
    
    base_chance = 65
    mastery_bonus = min(20, (m_a + m_b) // 50)
    
    # Check synergy tags
    skills = character.get("skills", [])
    tag_a = next((s.get("short_tag", "") for s in skills if s.get("name") == skill_a_name), "")
    tag_b = next((s.get("short_tag", "") for s in skills if s.get("name") == skill_b_name), "")
    
    synergy_pairs = [
        ("KINETIC", "ARCANE"), ("KINETIC", "ELEMENTAL"), ("SHADOW", "TOXIN"),
        ("DIVINE", "HOLY"), ("RUNIC", "KINETIC"), ("RANGED", "KINETIC"),
        ("PSIONIC", "ARCANE"), ("NULL", "GLITCH"), ("RUNIC", "ELEMENTAL")
    ]
    has_synergy = any((p1 in tag_a and p2 in tag_b) or (p2 in tag_a and p1 in tag_b) for p1, p2 in synergy_pairs)
    synergy_bonus = 15 if has_synergy else 0
    
    # Pity bonus
    pity_tokens = int(character.get("unstable_glitch_residue", 0))
    pity_bonus = min(30, pity_tokens * 15)
    
    # Complexity penalty
    rank_a = next((s.get("rank_bonus", 2) for s in skills if s.get("name") == skill_a_name), 2)
    rank_b = next((s.get("rank_bonus", 2) for s in skills if s.get("name") == skill_b_name), 2)
    complexity_penalty = max(0, ((rank_a + rank_b) - 4) * 3)
    
    raw_chance = base_chance + mastery_bonus + synergy_bonus + pity_bonus - complexity_penalty
    final_chance = max(15, min(95, raw_chance))
    
    return {
        "final_chance": final_chance,
        "base_chance": base_chance,
        "mastery_bonus": mastery_bonus,
        "synergy_bonus": synergy_bonus,
        "pity_bonus": pity_bonus,
        "complexity_penalty": complexity_penalty,
        "has_synergy": has_synergy,
        "tag_a": tag_a,
        "tag_b": tag_b,
        "mastery_a": m_a,
        "mastery_b": m_b
    }


def execute_skill_fusion(
    character: Dict[str, Any],
    skill_a_name: str,
    skill_b_name: str,
    custom_fused_name: Optional[str] = None,
    karrick_override: bool = False,
    forced_roll: Optional[int] = None
) -> Dict[str, Any]:
    """
    Executes the probabilistic skill fusion.
    Outcomes:
      1. CRITICAL SUCCESS (Top 10-15%): Sovereign Mutation (+150 mastery, -1 AP cost reduction trait).
      2. SUCCESS (Roll <= Chance): Stable Convergence (clean combination, base skills archived safely).
      3. FAILURE (Roll > Chance): Resonance Collapse (base skills PRESERVED, grants +15% pity residue).
    """
    clean_a = str(skill_a_name).strip()
    clean_b = str(skill_b_name).strip()
    
    chance_data = calculate_fusion_chance(character, clean_a, clean_b)
    success_chance = 100 if karrick_override else chance_data["final_chance"]
    
    roll = forced_roll if forced_roll is not None else random.randint(1, 100)
    
    a_tokens = clean_a.split() if clean_a else []
    b_tokens = clean_b.split() if clean_b else []
    a_part = a_tokens[0] if a_tokens else "Alpha"
    b_part = b_tokens[-1] if b_tokens else "Omega"
    default_name = f"{a_part}-{b_part} Convergence"
    clean_fused = str(custom_fused_name).strip() if custom_fused_name else default_name
    
    mastery_ledger = character.setdefault("skill_mastery_1000", {})
    m_a = chance_data["mastery_a"]
    m_b = chance_data["mastery_b"]
    
    # Check outcomes
    is_crit = (roll <= 10) or (roll <= max(1, int(success_chance * 0.15))) or karrick_override
    is_success = (roll <= success_chance) or karrick_override
    
    if is_success:
        # Clear pity residue on successful fusion
        character["unstable_glitch_residue"] = max(0, int(character.get("unstable_glitch_residue", 0)) - 1)
        
        # Calculate combined mastery
        base_combined = max(m_a, m_b) + max(25, min(m_a, m_b) // 2)
        if is_crit:
            combined_mastery = min(1000, base_combined + 150)
            rank_str = "Rank V (Sovereign Anomaly Mutation — 1000/1000)"
            rank_bonus = 10
            ap_cost_note = "Reduced by -1 AP (Sovereign Efficiency)"
            title_prefix = "[Sovereign Fusion]"
        else:
            combined_mastery = min(1000, base_combined)
            if combined_mastery >= 1000:
                rank_str, rank_bonus = "Rank V (Sovereign Transcendence)", 10
            elif combined_mastery >= 750:
                rank_str, rank_bonus = "Rank IV (Grandmaster)", 7
            elif combined_mastery >= 500:
                rank_str, rank_bonus = "Rank III (Master)", 5
            else:
                rank_str, rank_bonus = "Rank II (Adept)", 4
            ap_cost_note = "Standard AP"
            title_prefix = "[Fusion]"
            
        fused_key = f"{title_prefix} {clean_fused}"
        mastery_ledger[fused_key] = combined_mastery
        
        # Archive base skills safely
        archived = character.setdefault("archived_base_skills", {})
        for c_name, c_mast in ((clean_a, m_a), (clean_b, m_b)):
            archived[c_name] = {
                "name": c_name,
                "previous_mastery": c_mast,
                "fused_into": fused_key
            }
            
        new_skill = {
            "name": fused_key,
            "short_tag": "[HYBRID_FUSION]",
            "rank": rank_str,
            "rank_bonus": rank_bonus,
            "mastery_1000": combined_mastery,
            "components": [clean_a, clean_b],
            "effect": (
                f"Harmonic synthesis of <{clean_a}> + <{clean_b}>: +{rank_bonus} Roll Bonus, "
                f"{ap_cost_note}, -2 Enemy DT, and Dual-Trigger Chain Cancel."
            ),
            "is_critical_mutation": is_crit
        }
        character.setdefault("skills", []).append(new_skill)
        
        outcome_label = "CRITICAL SOVEREIGN MUTATION" if is_crit else "STABLE CONVERGENCE"
        return {
            "success": True,
            "is_critical": is_crit,
            "outcome": outcome_label,
            "roll": roll,
            "success_chance": success_chance,
            "chance_data": chance_data,
            "fused_skill": new_skill,
            "log": (
                f"✨ **[SKILL FUSION: {outcome_label}!]** Rolled `{roll}` against `{success_chance}%` Success Chance!\n"
                f"• Components: `{clean_a}` ({m_a}/1000) + `{clean_b}` ({m_b}/1000)\n"
                f"• Newly Forged: **`{fused_key}`** ({rank_str}, `+{rank_bonus}` Bonus)\n"
                f"• {ap_cost_note}."
            )
        }
    else:
        # Failure: Safely preserve skills, grant pity token
        current_pity = int(character.get("unstable_glitch_residue", 0)) + 1
        character["unstable_glitch_residue"] = current_pity
        
        return {
            "success": False,
            "is_critical": False,
            "outcome": "RESONANCE COLLAPSE",
            "roll": roll,
            "success_chance": success_chance,
            "chance_data": chance_data,
            "fused_skill": None,
            "pity_tokens": current_pity,
            "log": (
                f"⚠️ **[SKILL FUSION: RESONANCE COLLAPSE]** Rolled `{roll}` (Needed `<={success_chance}%`).\n"
                f"• The harmonic frequency between `{clean_a}` and `{clean_b}` destabilized into phase jitter!\n"
                f"• **Safety Protocol Active**: Your base skills are completely intact and were NOT lost!\n"
                f"• Gained **+1 Unstable Glitch Residue** (Current: `{current_pity}`). Grants **+15% Pity Bonus** to your next attempt!"
            )
        }


# =============================================================================
# 4. PATHLESS CLASS MODULAR LEVEL-UP ENGINE
# =============================================================================
def execute_pathless_level_up(
    character: Dict[str, Any],
    active_choice_id: str,
    passive_choice_id: str,
    hp_points: int = 4,
    sta_points: int = 3,
    mp_points: int = 3,
    attr_surge: Optional[str] = None
) -> Dict[str, Any]:
    """
    Executes a complete, seamless level-up advancement for a Pathless character:
      1. Validates and enforces 10 Vitals Allocation Points (HP x10, STA x5, MP x5).
      2. Increments character level by 1.
      3. Slots the chosen active technique from the Master Draft Pool.
      4. Slots the chosen passive resonance node from the Master Draft Pool.
      5. Applies vitals and heals current resource pools.
      6. Applies Attribute Surge (+2) if eligible or chosen.
      7. Records progress in character['pathless_level_up_history'].
    """
    active_tech = PATHLESS_ACTIVE_DRAFT_POOL.get(active_choice_id)
    if not active_tech:
        raise ValueError(f"Unknown Active Technique ID: '{active_choice_id}'")
        
    passive_node = PATHLESS_PASSIVE_DRAFT_POOL.get(passive_choice_id)
    if not passive_node:
        raise ValueError(f"Unknown Passive Node ID: '{passive_choice_id}'")
        
    total_pts = hp_points + sta_points + mp_points
    if total_pts != 10:
        raise ValueError(f"Vitals allocation must equal exactly 10 points (Received {total_pts}: HP={hp_points}, STA={sta_points}, MP={mp_points})")

    old_lvl = int(character.get("level", 1))
    new_lvl = old_lvl + 1
    character["level"] = new_lvl

    # 1. Apply Vitals Allocation
    hp_gain = hp_points * 10
    sta_gain = sta_points * 5
    mp_gain = mp_points * 5
    
    character["hp_max"] = int(character.get("hp_max", 60)) + hp_gain
    character["sta_max"] = int(character.get("sta_max", 140)) + sta_gain
    character["mp_max"] = int(character.get("mp_max", 49)) + mp_gain
    
    # Immediate somatic infusion: heal by gained amounts
    character["hp"] = min(character["hp_max"], int(character.get("hp", 60)) + hp_gain)
    character["sta"] = min(character["sta_max"], int(character.get("sta", 140)) + sta_gain)
    character["mp"] = min(character["mp_max"], int(character.get("mp", 49)) + mp_gain)

    # 2. Add Active Technique to Skills
    new_active_skill = {
        "name": active_tech["name"],
        "short_tag": f"[{active_tech['sphere']}]",
        "rank": "Rank II (Adept)",
        "rank_bonus": 3,
        "cost": active_tech["cost"],
        "effect": active_tech["effect"],
        "damage": active_tech.get("damage", "N/A"),
        "source": f"Pathless Draft Lv.{new_lvl}"
    }
    character.setdefault("skills", []).append(new_active_skill)
    character.setdefault("skill_mastery_1000", {})[active_tech["name"]] = 350

    # 3. Add Passive Resonance Node
    new_passive = {
        "name": passive_node["name"],
        "sphere": passive_node["sphere"],
        "perk": passive_node["perk"],
        "source": f"Pathless Draft Lv.{new_lvl}"
    }
    character.setdefault("passive_features", []).append(new_passive)

    # 4. Attribute Surge (+2 on multiples of 4 or user choice)
    surge_log = ""
    if attr_surge and attr_surge.upper() in character.get("attributes", {}):
        attr_key = attr_surge.upper()
        character["attributes"][attr_key] = int(character["attributes"].get(attr_key, 10)) + 2
        surge_log = f"\n• 📈 **Attribute Surge (+2)**: `{attr_key}` -> `{character['attributes'][attr_key]}`"

    # 5. Record History Ledger
    record = {
        "level": new_lvl,
        "active_drafted": active_tech["name"],
        "passive_drafted": passive_node["name"],
        "hp_gained": hp_gain,
        "sta_gained": sta_gain,
        "mp_gained": mp_gain,
        "attribute_surge": attr_surge
    }
    character.setdefault("pathless_level_up_history", []).append(record)

    log = (
        f"🌌 **[PATHLESS ADVANCEMENT CONFIRMED: LEVEL {new_lvl}!]**\n"
        f"• ⚡ **Drafted Active Technique**: `{active_tech['name']}` ({active_tech['cost']}) — *{active_tech['brief']}*\n"
        f"• 🛡️ **Drafted Passive Node**: `{passive_node['name']}` — *{passive_node['perk']}*\n"
        f"• ❤️ **Vitals Expanded**: `+{hp_gain} HP` (Max: {character['hp_max']}) | `+{sta_gain} STA` (Max: {character['sta_max']}) | `+{mp_gain} MP` (Max: {character['mp_max']})"
        f"{surge_log}"
    )

    return {
        "success": True,
        "new_level": new_lvl,
        "active_skill": new_active_skill,
        "passive_node": new_passive,
        "vitals_gained": {"hp": hp_gain, "sta": sta_gain, "mp": mp_gain},
        "log": log
    }
