"""
backend/detangling_event_engine.py
Authoritative Worldwide Detangling Wave, Character Reset, and Level 5 Base Class Selection Engine.
Adheres strictly to EVENT_SPECIFICATION.md and PROJECT.md.
"""

from __future__ import annotations
import copy
from dataclasses import dataclass, field
from datetime import datetime
import hashlib
import json
import logging
import math
import os
import random
import re
import time
from typing import Any, Dict, List, Optional, Tuple, Union

# ==============================================================================
# Canonical Constants & Base Class Matrix
# ==============================================================================

BASELINE_LEVEL_1_RESOURCES: Dict[str, int] = {
    "hp_max": 28,
    "sta_max": 100,
    "mp_max": 25,
}

BASE_LEVEL_5_HP: int = 60
BASE_LEVEL_5_STA: int = 140
BASE_LEVEL_5_MP: int = 49

LEVEL_5_PROGRESSION: Dict[str, int] = {
    "level_ups": 4,
    "xp_grant": 3100,
    "xp_current": 3100,
    "xp_next": 4100,
    "hp_gain": 32,      # 4 * 8
    "sta_gain": 40,     # 4 * 10
    "mp_gain": 24,      # 4 * 6
    "attr_pts": 8,      # 4 * 2
    "skill_tokens": 4,  # 4 * 1
}

AVAILABLE_BASE_CLASSES: Dict[str, Dict[str, Any]] = {
    "WARRIOR": {
        "title": "Warrior (Kinetic Vanguard)",
        "full_title": "Warrior (Kinetic Vanguard / Ironclad Centurion)",
        "primary_attrs": ["STR", "CON"],
        "passive": "Unstoppable Momentum (Bypasses 2 DT, +5 STA on Parry)",
        "passive_detail": "Heavy melee weapon attacks ignore 2 points of enemy Damage Threshold (DT). Successful parries refund 5 Stamina.",
        "active_ability": "Sundering Vault-Cleave",
        "defensive_reaction": "Iron Shell Bulwark",
        "abilities": ["Sundering Vault-Cleave", "Iron Shell Bulwark"],
        "ability_details": {
            "Sundering Vault-Cleave": {
                "type": "Active",
                "cost": {"ap": 2, "sta": 15},
                "range": "20 ft leap / 10 ft shockwave",
                "damage": "2d10 + STR (Crushing/Slashing)",
                "effect": "Targets must succeed on a DC 13 CON save or be knocked Prone."
            },
            "Iron Shell Bulwark": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "sta": 10},
                "effect": "Gain +4 Temporary DT against incoming physical attack; completely immune to knockback or repositioning."
            }
        },
        "hp_mod": 1.15,
        "sta_mod": 1.20,
        "mp_mod": 1.00,
        "synergies": ["Two-handed felling axes", "Bec-de-Corbin pole-hammers", "Tower shields", "Heavy reinforced exo-rigs"],
        "thematic_role": "Heavy frontline breaker who harnesses raw kinetic force, reinforced plate armor, and physical momentum to shatter chitinous armor and breach enemy lines."
    },
    "MAGE": {
        "title": "Mage (Arcane Ley-Weaver)",
        "full_title": "Mage (Arcane Ley-Weaver / Aether-Geometrician)",
        "primary_attrs": ["INT", "WIS"],
        "passive": "Aetheric Overcharge (30% Mana Forking)",
        "passive_detail": "Spells have a 30% chance to trigger Mana Forking, duplicating the spell effect against a second nearby target within 20 feet for 0 additional MP.",
        "active_ability": "Crystalline Rail-Lance",
        "defensive_reaction": "Phase-Blink Refraction",
        "abilities": ["Crystalline Rail-Lance", "Phase-Blink Refraction"],
        "ability_details": {
            "Crystalline Rail-Lance": {
                "type": "Active",
                "cost": {"ap": 2, "mp": 12},
                "range": "40 ft straight line",
                "damage": "2d8 + INT (Arcane Force)",
                "effect": "Piercing beam of condensed aether, ignoring 4 points of armor DT."
            },
            "Phase-Blink Refraction": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "mp": 8},
                "effect": "Instantaneous 15-ft micro-blink; attacker suffers Disadvantage on attack roll and incoming damage is halved."
            }
        },
        "hp_mod": 0.90,
        "sta_mod": 1.00,
        "mp_mod": 1.30,
        "synergies": ["Runic foci", "Aether-geometry staves", "Conduit spines", "Light hazard-weave robes"],
        "thematic_role": "Master of aetheric vectoring and ley-geometry who weaves fractured atmospheric mana into piercing energy lances and defensive phase-shifts."
    },
    "ROGUE": {
        "title": "Rogue (Glitch-Infiltrator)",
        "full_title": "Rogue (Glitch-Infiltrator / Shadow Stalker)",
        "primary_attrs": ["DEX", "INT"],
        "passive": "Exploit Vulnerability (Crit 19-20, +2d6 Sneak Dmg)",
        "passive_detail": "Critical hit threat range expands to 19–20 on D20 rolls. Attacks against flanked, surprised, or incapacitated targets inflict +2d6 Sneak/Exploit Damage.",
        "active_ability": "Phantom Wire Flurry",
        "defensive_reaction": "Smoke-Veil Vanish",
        "abilities": ["Phantom Wire Flurry", "Smoke-Veil Vanish"],
        "ability_details": {
            "Phantom Wire Flurry": {
                "type": "Active",
                "cost": {"ap": 2, "sta": 12},
                "range": "Melee / Point-blank suppressed",
                "damage": "1d8 + DEX (Slashing/Ballistic)",
                "effect": "Inflicts Severed Sinew (-50% movement speed, -2 to enemy hit rolls for 1 turn)."
            },
            "Smoke-Veil Vanish": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "sta": 8},
                "effect": "Detonate electromagnetic smoke bead to break line-of-sight instantly; grants Concealment and +4 Bonus to next stealth/surprise action."
            }
        },
        "hp_mod": 1.00,
        "sta_mod": 1.25,
        "mp_mod": 1.00,
        "movement_mod": 10,
        "synergies": ["Hel-Typer SMGs", "High-frequency vibro-blades", "Monofilament wire", "Stealth hazard vests"],
        "thematic_role": "Covert operative who exploits errors in the local reality kernel, slipping through sensor dead-zones and delivering devastating critical strikes to structural weak-points."
    },
    "CLERIC": {
        "title": "Cleric (Covenant Templar)",
        "full_title": "Cleric (Covenant Templar / Divine Sanctifier)",
        "primary_attrs": ["WIS", "CHA"],
        "passive": "Sanctuary Beacon (+1 DT & +2 Saves to Allies Aura)",
        "passive_detail": "Emits a continuous 20-ft aura granting all allies +1 DT and +2 to Tenacity/Saving throws. Smites and healing grant +10 Devotion.",
        "active_ability": "Radiant Judgement Smite",
        "defensive_reaction": "Hand of Salvation",
        "abilities": ["Radiant Judgement Smite", "Hand of Salvation"],
        "ability_details": {
            "Radiant Judgement Smite": {
                "type": "Active",
                "cost": {"ap": 2, "mp": 10},
                "range": "Melee or Firearm burst",
                "damage": "1d10 + WIS (Radiant) + 1d6 (Fire)",
                "effect": "Undead and aberrant glitch constructs suffer double damage."
            },
            "Hand of Salvation": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "mp": 10},
                "effect": "Channel radiant grace to ally or self upon taking damage, absorbing up to 16 damage and restoring 10 HP."
            }
        },
        "hp_mod": 1.05,
        "sta_mod": 1.00,
        "mp_mod": 1.15,
        "synergies": ["Warhammers", "Shields", "Sanctuary domes", "Holy anointing salves", "Covenant talismans"],
        "thematic_role": "Devout channeler of cosmic patron covenants who anchors sanctuary domes, cleanses biological toxins, and strikes with searing radiant judgment."
    },
    "RUNESMITH": {
        "title": "Runesmith (Elder Futhark Engraver)",
        "full_title": "Runesmith (Elder Futhark Engraver / Tech-Forgemaster)",
        "primary_attrs": ["INT", "STR"],
        "passive": "Master Inscriber (+1 Free Rune Slot, +25% Potency)",
        "passive_detail": "All equipped weapons and armor gain +1 free Rune Slot. Inscribed bindrunes function with +25% potency and zero risk of misfire.",
        "active_ability": "Thurisaz Kinetic Discharge",
        "defensive_reaction": "Algiz Aegis Warding",
        "abilities": ["Thurisaz Kinetic Discharge", "Algiz Aegis Warding"],
        "ability_details": {
            "Thurisaz Kinetic Discharge": {
                "type": "Active",
                "cost": {"ap": 2, "sta": 8, "mp": 6},
                "range": "15 ft cone",
                "damage": "2d8 Force + 1d6 Voltaic",
                "effect": "Strikes in a 15-ft cone, detonating an explosive thorn-rune and stripping 3 points of enemy DT."
            },
            "Algiz Aegis Warding": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "mp": 8},
                "effect": "Manifest shimmering elk-rune barrier absorbing up to 20 damage; unspent barrier energy converted to +5 bonus damage on next attack."
            }
        },
        "hp_mod": 1.05,
        "sta_mod": 1.10,
        "mp_mod": 1.00,
        "synergies": ["Bec-de-Corbin hammers", "Double-bit woodsman axes", "Lisbeth modular forges", "Dvergr alloy plates"],
        "thematic_role": "Arcane artificer who carves sacred Elder Futhark bindrunes into metal, flesh, and bedrock, fusing ancient Norse seidr with modern post-apocalyptic technology.",
        "folded_into": "CLERIC",
        "archetype_id": "RUNESMITH_THEURGE"
    },
    "RANGER": {
        "title": "Ranger (Wildland Marksman)",
        "full_title": "Ranger (Wildland Marksman / Apex Beast-Stalker)",
        "primary_attrs": ["DEX", "WIS"],
        "passive": "Apex Predator's Eye (Free Weak-Point Recon, +2 Hit >30ft)",
        "passive_detail": "Identify enemy vulnerabilities, resistances, and remaining HP as a Free Action. Ranged attacks beyond 30 feet gain +2 to Hit.",
        "active_ability": "Twin-Fang Pinning Shot",
        "defensive_reaction": "Tether-Line Disengage",
        "abilities": ["Twin-Fang Pinning Shot", "Tether-Line Disengage"],
        "ability_details": {
            "Twin-Fang Pinning Shot": {
                "type": "Active",
                "cost": {"ap": 2, "sta": 12},
                "range": "Ranged weapon range",
                "damage": "1d10 + DEX (Piercing)",
                "effect": "Pinning shot: DC 14 STR save or immobilized for 1 turn."
            },
            "Tether-Line Disengage": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "sta": 6},
                "effect": "Pneumatic grappling wire vaults 30 ft backward or to high ground away from melee attackers without provoking opportunity attacks."
            }
        },
        "hp_mod": 1.00,
        "sta_mod": 1.20,
        "mp_mod": 1.00,
        "synergies": ["High-caliber sniper rifles", "Compound hunting bows", "Ghillie mesh", "Beast-calling whistles (familiar coordination with Ormundr)"],
        "thematic_role": "Wilderness survivalist who reads the broken terrain of Earth, taming monstrous familiars and eliminating high-threat targets from extreme range."
    },
    "PALADIN": {
        "title": "Paladin (Oath-Bound Crusader)",
        "full_title": "Paladin (Oath-Bound Crusader / Aegis Sentinel)",
        "primary_attrs": ["STR", "CHA"],
        "passive": "Aura of the Sovereign Oath (+2 Attack & Fear Immunity Aura)",
        "passive_detail": "While standing in the frontline vanguard, grants all allies within 30 feet +2 to Attack rolls and absolute immunity to Fear and Panic debuffs.",
        "active_ability": "Wrath of the Dawnbringer",
        "defensive_reaction": "Divine Retribution Bulwark",
        "abilities": ["Wrath of the Dawnbringer", "Divine Retribution Bulwark"],
        "ability_details": {
            "Wrath of the Dawnbringer": {
                "type": "Active",
                "cost": {"ap": 2, "sta": 10, "mp": 8},
                "range": "15 ft arc",
                "damage": "2d10 + STR (Physical) + 1d8 (Holy Solar)",
                "effect": "Forces all targets hit to focus hostility on the Paladin (DC 13 CHA Taunt)."
            },
            "Divine Retribution Bulwark": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "sta": 10},
                "effect": "Interpose shield/blade against incoming strike; 100% of blocked damage reflected back to attacker as Radiant retaliation damage."
            }
        },
        "hp_mod": 1.25,
        "sta_mod": 1.10,
        "mp_mod": 1.00,
        "synergies": ["Bastard swords", "Heavy warhammers", "Reinforced aegis plate", "Broadcast hype loudspeakers"],
        "thematic_role": "Armored paragon sworn to sacred civic and metaphysical oaths, anchoring the defensive perimeter of the Slag-Citadel with divine wrath and unbreakable authority."
    },
    "PSIONIC": {
        "title": "Psionic (Thought-Weft Manifester)",
        "full_title": "Psionic (Thought-Weft Manifester / Mind-Blade Savant)",
        "primary_attrs": ["INT", "WIS"],
        "passive": "Psionic Focus Surge (Empowers Powers & Strikes)",
        "passive_detail": "Maintaining Psionic Focus grants +2 to Concentration saves and saves against mental disruption. Expending Focus empowers psionic attacks or reactions with +2d6 Telepathic/Force damage.",
        "active_ability": "Mind Thrust Concussion",
        "defensive_reaction": "Inertial Thought Barrier",
        "abilities": ["Mind Thrust Concussion", "Inertial Thought Barrier"],
        "ability_details": {
            "Mind Thrust Concussion": {
                "type": "Active",
                "cost": {"ap": 2, "mp": 10},
                "range": "30 ft line-of-sight",
                "damage": "2d8 + INT (Pure Psionic Force)",
                "effect": "Overloads target neural pathways; DC 14 WIS save or Stunned for 1 turn. Completely bypasses physical armor DT."
            },
            "Inertial Thought Barrier": {
                "type": "Defensive Reaction",
                "cost": {"reaction": 1, "mp": 8},
                "effect": "Erects a telekinetic kinetic dampening field absorbing up to 18 incoming damage and repelling melee attackers 10 feet."
            }
        },
        "hp_mod": 1.00,
        "sta_mod": 1.10,
        "mp_mod": 1.20,
        "synergies": ["Crystalline foci", "Mind blades", "Ultrasonic psionic resonators", "Aegis astral plating"],
        "thematic_role": "Master of internal cognitive discipline and externalized will, shaping pure mental energy into telekinetic force-lances, razor-sharp mind blades, and kinetic inertia barriers."
    },
    "PATHLESS": {
        "title": "Pathless (The Unbound System-Breaker)",
        "full_title": "Pathless (The Unbound System-Breaker / Null-Doctrine Sovereign)",
        "primary_attrs": ["ADAPTIVE", "UNBOUND"],
        "passive": "Unbound Sovereignty (Cross-Class Feature Synthesis & Null-DRM)",
        "passive_detail": "Permanently shatters all Syndicate class locks. At every level, the Pathless chooses 1 Core Technique, 1 Passive Resonance Node, and custom vitals allocation from ANY class matrix in existence without penalty.",
        "active_ability": "Omni-Discipline Nexus",
        "defensive_reaction": "Reality Glitch Phase-Shift",
        "abilities": ["Omni-Discipline Nexus", "Reality Glitch Phase-Shift"],
        "ability_details": {
            "Omni-Discipline Nexus": {
                "type": "Active / Modular",
                "cost": {"ap": 2, "sta": 10, "mp": 6},
                "range": "Adaptive (Melee / 40 ft Ranged / Aetheric)",
                "damage": "2d10 + Highest Attr Mod (Adaptive Physical/Aetheric/Radiant)",
                "effect": "Channels multiple class doctrines simultaneously; can infuse kinetic strikes with arcane piercing, radiant smite, or runic detonation."
            },
            "Reality Glitch Phase-Shift": {
                "type": "Defensive Reaction / Modular",
                "cost": {"reaction": 1, "sta": 6, "mp": 6},
                "effect": "Exploits kernel null-pointer exceptions to slip between reality frames, granting +4 Temporary DT and micro-blinking 15 ft without provoking opportunity attacks."
            }
        },
        "hp_mod": 1.15,
        "sta_mod": 1.15,
        "mp_mod": 1.15,
        "synergies": ["Any weapon/armor combination", "Cross-class hybrid conduits", "All artifact relics", "Universal panoplies"],
        "thematic_role": "An unbound combatant who rejects the Cardinal Syndicate's commercial class licensing DRM, forging a bespoke class path every level by synthesizing the strongest features of warriors, mages, rogues, clerics, runesmiths, rangers, and paladins into an uncounterable hybrid art.",
        "is_pathless": True,
    },
}

# The Standard Player Base Classes for UI presentation
STANDARD_BASE_CLASSES: List[str] = [
    "PATHLESS", "WARRIOR", "MAGE", "ROGUE", "CLERIC", "RANGER", "PALADIN", "PSIONIC"
]

# ==============================================================================
# Base Class Archetypes (At least 3 distinct specializations per Base Class)
# Note: Runesmith is folded under Cleric as RUNESMITH_THEURGE
# ==============================================================================
BASE_CLASS_ARCHETYPES: Dict[str, Dict[str, Dict[str, Any]]] = {
    "PATHLESS": {
        "NULL_DOCTRINE_ARCHITECT": {
            "name": "Null-Doctrine Architect",
            "title": "Pathless // Null-Doctrine Architect",
            "description": "Deconstructs system code in real-time, synthesizing cross-class techniques into impossible dual-tech combos with zero friction.",
            "passive": "Synergy Resonance: +15% damage and healing when chaining abilities from two different class origins in the same round.",
            "perk": "Custom progression slot at every level; gains +1 free cross-class technique slot every 3 levels.",
            "stat_bias": {"INT": 2, "WIS": 1},
        },
        "ANOMALOUS_SOVEREIGN": {
            "name": "Anomalous Sovereign",
            "title": "Pathless // Anomalous Sovereign",
            "description": "Harnesses the 84.6% Apex Anomaly Soul-Core Density to assert unyielding mortal willpower against divine, alien, or syndicate interference.",
            "passive": "Kernel Override Immunity: +3 to all saving throws vs System Status Overrides, Fear, Stun, and Administrative Disconnects.",
            "perk": "Equip heavy vanguard armor and high-yield firearms simultaneously with zero movement or dexterity penalty.",
            "stat_bias": {"STR": 1, "INT": 1, "WIS": 1},
        },
        "CHIMERA_WARLORD": {
            "name": "Chimera Warlord",
            "title": "Pathless // Chimera Warlord",
            "description": "Bridges frontline kinetic vanguard brutality with occult runic weaving, ballistic fire, and draconic pack coordination.",
            "passive": "Apex Chimera: +2 DT to self and bonded familiar, +10% max STA/MP pool.",
            "perk": "All active abilities can be co-channeled through familiar (Ormundr) as a dual-tech reaction or breath-attack infusion.",
            "stat_bias": {"STR": 1, "CON": 1, "INT": 1},
        },
    },
    "WARRIOR": {
        "JUGGERNAUT_BERSERKER": {
            "name": "Juggernaut Berserker",
            "title": "Warrior // Juggernaut Berserker",
            "description": "Unchecked physical momentum fueled by rage and pain. Hits harder as HP drops.",
            "passive": "Blood-Fueled Momentum: When below 50% HP, gain +3 flat physical damage and ignore difficult terrain.",
            "perk": "+10 Max STA, +1 Physical DT when charging",
            "stat_bias": {"STR": 2, "CON": 1},
        },
        "SLAG_SHIELDMASTER": {
            "name": "Slag Shieldmaster",
            "title": "Warrior // Slag Shieldmaster",
            "description": "Immovable defensive anchor specializing in tower shields, deflection geometry, and counter-strikes.",
            "passive": "Bastion Wall: Blocking an attack with a shield generates 3 Kinetic Charge points, convertible into stun-slams.",
            "perk": "+2 Shield DT Bonus, +15 Max HP",
            "stat_bias": {"CON": 2, "STR": 1},
        },
        "ARMS_TACTICIAN": {
            "name": "Arms Tactician",
            "title": "Warrior // Arms Tactician",
            "description": "Calculated combatant who reads enemy attack rhythms and exploits weapon-reach advantages.",
            "passive": "Flaw Analysis: Melee attacks against previously parried enemies gain +3 to Hit and ignore 2 enemy DT.",
            "perk": "+1 Action Point on initial combat turn, +5 Max STA",
            "stat_bias": {"STR": 1, "DEX": 1, "INT": 1},
        },
    },
    "MAGE": {
        "ARCANE_ELEMENTALIST": {
            "name": "Arcane Elementalist",
            "title": "Mage // Arcane Elementalist",
            "description": "Channels raw pyretic, cryogenic, and voltaic energy bursts across the battlefield.",
            "passive": "Elemental Flux: Casting an elemental spell increases opposite-element damage by +20% for 2 turns.",
            "perk": "+12 Max MP, +10% Spell Critical Chance",
            "stat_bias": {"INT": 2, "WIS": 1},
        },
        "SPATIAL_WARP_WEAVER": {
            "name": "Spatial Warp-Weaver",
            "title": "Mage // Spatial Warp-Weaver",
            "description": "Manipulates local coordinate vectors, fold-spaces, and micro-wormholes to reposition allies and foes.",
            "passive": "Tether Slip: Teleportation and blink reactions leave behind a spatial distortion field that slows enemies by 50%.",
            "perk": "-2 MP cost on phase-blinks, +10 ft Teleport Range",
            "stat_bias": {"INT": 2, "DEX": 1},
        },
        "AETHER_LEY_CHANNELER": {
            "name": "Aether Ley-Channeler",
            "title": "Mage // Aether Ley-Channeler",
            "description": "Taps directly into planetary mana veins to sustain perpetual spell loops and ward arrays.",
            "passive": "Ley Syphon: Eliminating an enemy or overloading a construct refunds 25% of the spent spell's MP cost.",
            "perk": "+2 MP regeneration per turn, +8 Max MP",
            "stat_bias": {"INT": 1, "WIS": 2},
        },
    },
    "ROGUE": {
        "SHADOW_ASSASSIN": {
            "name": "Shadow Assassin",
            "title": "Rogue // Shadow Assassin",
            "description": "Lethal executioner strikes from unseen angles, turning concealment into fatal damage.",
            "passive": "Death Mark: First strike made from stealth or smoke guarantees a critical hit on targets with full HP.",
            "perk": "+3 Critical Multiplier, +10 Max STA",
            "stat_bias": {"DEX": 2, "INT": 1},
        },
        "SABOTEUR_ENGINEER": {
            "name": "Saboteur Engineer",
            "title": "Rogue // Saboteur Engineer",
            "description": "Combat trapper and device specialist deploying magnetic tripwires, sonic grenades, and corrosive traps.",
            "passive": "Shrapnel Primer: Deployed traps detonate with +30% blast radius and inflict 2 stacks of Bleed/Corrosion.",
            "perk": "+3 Trap Detection / Disarm DC, +2 Free Grenades/Traps per Rest",
            "stat_bias": {"DEX": 1, "INT": 2},
        },
        "GLITCH_STALKER_SPLICER": {
            "name": "Glitch-Stalker Splicer",
            "title": "Rogue // Glitch-Stalker Splicer",
            "description": "Exploits Cardinal System telemetry leaks to phase through solid obstacles and clip behind targets.",
            "passive": "Buffer Desync: Moving through enemy threat zones has a 50% chance to trigger an ephemeral desync, avoiding attacks of opportunity.",
            "perk": "+10 ft Base Movement, +2 Initiative",
            "stat_bias": {"DEX": 2, "WIS": 1},
        },
    },
    "CLERIC": {
        "RUNESMITH_THEURGE": {
            "name": "Runesmith Theurge",
            "title": "Cleric // Runesmith Theurge",
            "description": "The folded Elder Futhark artificer doctrine. Inscribes divine bindrunes into steel, bone, and bedrock.",
            "passive": "Master Inscriber (+1 Free Rune Slot, +25% Potency): All equipped weapons and armor gain +1 free Rune Slot. Inscribed bindrunes function with +25% potency and zero risk of misfire.",
            "perk": "Unlocks Elder Futhark Inscription bench; +10 Max STA, +8 Max MP, +1 Rune Slot on all gear",
            "stat_bias": {"INT": 2, "STR": 1, "WIS": 1},
        },
        "RADIANT_LIFE_WARDEN": {
            "name": "Radiant Life-Warden",
            "title": "Cleric // Radiant Life-Warden",
            "description": "Dedicated healer and trauma medic anchoring biological restoration and anti-toxin fields.",
            "passive": "Vital Conduit: Healing an ally also restores 30% of the healed amount to yourself and cleanses 1 minor status condition.",
            "perk": "+15 Max HP, +10 Max MP, +20% Outgoing Healing Potency",
            "stat_bias": {"WIS": 2, "CON": 1},
        },
        "JUDICATOR_TEMPLAR": {
            "name": "Judicator Templar",
            "title": "Cleric // Judicator Templar",
            "description": "Militant covenant inquisitor delivering righteous solar smites and punishing heretical constructs.",
            "passive": "Zealot's Brand: Smites inflict Brand of Judgement; branded targets take +3 Radiant damage from all ally attacks.",
            "perk": "+2 Melee Attack with Warhammers, +10 Max STA",
            "stat_bias": {"STR": 1, "WIS": 1, "CHA": 1},
        },
    },
    "RANGER": {
        "MARKSMAN_GHOST_SNIPER": {
            "name": "Marksman Ghost-Sniper",
            "title": "Ranger // Marksman Ghost-Sniper",
            "description": "Extreme-range ballistics expert eliminating high-value targets before enemy engagement lines close.",
            "passive": "Zeroed In: Stationary turns grant +2 Attack and +4 Flat Damage to next ranged projectile attack.",
            "perk": "+40 ft Effective Range on Firearms and Bows, +2 to Hit >30ft",
            "stat_bias": {"DEX": 2, "WIS": 1},
        },
        "BEAST_BINDER_PACK_MASTER": {
            "name": "Beast-Binder Pack Master",
            "title": "Ranger // Beast-Binder Pack Master",
            "description": "Symbiotic bond with apex familiars (like Ormundr the Winter Wolf), commanding coordinated flanking strikes.",
            "passive": "Pack Coordination: Attacking a target engaged by your animal companion grants Advantage on attack rolls.",
            "perk": "+20% Companion Max HP and Damage, Shared Threat Awareness",
            "stat_bias": {"WIS": 2, "CHA": 1},
        },
        "APPALACHIAN_SURVIVALIST": {
            "name": "Appalachian Survivalist",
            "title": "Ranger // Appalachian Survivalist",
            "description": "Rugged mountainous tracker skilled in natural foraging, terrain navigation, and improvised field gear.",
            "passive": "High-Country Conditioning: Immune to environmental cold/frostbite and receives double rations/foraging yield.",
            "perk": "+15 Max STA, +1 Natural Armor DT in wildlands",
            "stat_bias": {"CON": 1, "WIS": 1, "DEX": 1},
        },
    },
    "PALADIN": {
        "CITADEL_AEGIS_SENTINEL": {
            "name": "Citadel Aegis Sentinel",
            "title": "Paladin // Citadel Aegis Sentinel",
            "description": "The ultimate defensive vanguard for bastions and settlements, taking damage on behalf of comrades.",
            "passive": "Martyr's Redoubt: Intercept 50% of incoming damage directed at adjacent allies, converting absorbed damage into Divine Favor.",
            "perk": "+20 Max HP, +2 Base Armor DT while guarding allies",
            "stat_bias": {"CON": 2, "STR": 1},
        },
        "SOLAR_VENGEANCE_INQUISITOR": {
            "name": "Solar Vengeance Inquisitor",
            "title": "Paladin // Solar Vengeance Inquisitor",
            "description": "Aggressive crusader channeler of solar fire who turns blocked hits into blinding retaliatory blasts.",
            "passive": "Solar Flare Retaliation: Blocking an attack emits a blinding flash that imposes Disadvantage on enemy attacks for 1 turn.",
            "perk": "+8 Max MP, +1d6 Holy Solar Damage on critical smites",
            "stat_bias": {"STR": 1, "CHA": 2},
        },
        "DAWNBREAKER_BEACON_PARAGON": {
            "name": "Dawnbringer Beacon Paragon",
            "title": "Paladin // Dawnbringer Beacon Paragon",
            "description": "Inspirational commander whose radiant presence rallies shaken defenders and drives back demonic hordes.",
            "passive": "Rallying Radiance: When casting an aura or rally shout, all squad members recover 10 STA and gain +2 on Morale saves.",
            "perk": "+2 Aura Radius (+10 ft), +10 Max STA, +5 Max HP",
            "stat_bias": {"CHA": 2, "WIS": 1},
        },
    },
    "PSIONIC": {
        "PSIONIC_SAVANT": {
            "name": "Psionic (Thought-Weft Savant)",
            "title": "Psionic // Thought-Weft Savant",
            "description": "Pure discipline manifester who channels mental power points and telekinetic geometry directly into devastating neural shocks and force manipulation.",
            "passive": "Overchannel Resonator: Spells and psionic powers gain +25% potency. Maintaining Psionic Focus reduces all manifestation costs by 2 MP.",
            "perk": "+16 Max MP, +2 Spell/Power DC, Free Telekinetic Grab Free Action",
            "stat_bias": {"INT": 2, "WIS": 1},
        },
        "SOULBLADE": {
            "name": "Soulblade (Mind-Blade Duelist)",
            "title": "Psionic // Soulblade Duelist",
            "description": "Weaponizes personal psychic consciousness into semi-solid blades of coherent light and telepathic force, slicing armor and minds simultaneously.",
            "passive": "Psychic Strike: Striking with a manifested Mind Blade discharges stored psychic charge for +2d8 Telepathic damage that ignores physical armor DT.",
            "perk": "+12 Max STA, +10 Max MP, Free Mind Blade Manifestation, +2 Melee Attack",
            "stat_bias": {"DEX": 2, "WIS": 1},
        },
        "PSYCHIC_WARRIOR": {
            "name": "Psychic Warrior (Astral Juggernaut)",
            "title": "Psionic // Psychic Warrior",
            "description": "Fuses heavy frontline melee combat and martial weapon arts with bio-feedback psionic augmentation, astral armor hardening, and kinetic shockwaves.",
            "passive": "Biofeedback Hardening: When taking physical or ballistic damage, your subconscious mind hardens your flesh, granting +3 Temporary DT and +5 STA.",
            "perk": "+18 Max HP, +12 Max STA, +1 Base Armor DT, Heavy Armor & Martial Weapon Proficiency",
            "stat_bias": {"STR": 2, "CON": 1},
        },
    },
}

# ==============================================================================
# Past Life System: Pre-Collapse Earth Backgrounds
# Adapted from V2 Chat Creator into pure Cardinal System mechanics
# ==============================================================================
PAST_LIVES_CATALOG: Dict[str, Dict[str, Any]] = {
    "TRAUMA_PARAMEDIC": {
        "name": "Trauma Paramedic / EMT",
        "title": "Trauma Paramedic (Pre-Collapse Earth)",
        "lore": "Trained in the high-stress urban trauma bays and ambulance sirens of pre-collapse Earth. You know how the human machine breaks and how to hold it together when seconds count.",
        "stat_bonuses": {"WIS": 2, "CON": 1},
        "resource_bonuses": {"hp": 8, "sta": 10, "mp": 5},
        "passive": "Tourniquet Protocol: Healing and medical stabilization actions consume 50% fewer supplies and restore +5 extra HP.",
        "system_boon": "Triage Instinct: Automatically detect ally HP thresholds and bleeding states as an innate HUD overlay.",
        "starting_item": "Pre-Collapse Emergency Hemostatic Pack (3 charges, stops mortal bleed)"
    },
    "MILITARY_COMBAT_VET": {
        "name": "Military Combat Veteran",
        "title": "Military Combat Veteran (Pre-Collapse Earth)",
        "lore": "Served in forward tactical units before reality collapsed. Muscle memory for fire-and-movement drills, room-clearing, and situational alertness never left your bones.",
        "stat_bonuses": {"STR": 1, "DEX": 1, "CON": 1},
        "resource_bonuses": {"hp": 10, "sta": 15, "mp": 0},
        "passive": "Battlefield Drill Reflex: You cannot be surprised on the first turn of combat and gain +2 to Initiative rolls.",
        "system_boon": "Suppressing Fire Rhythm: Firearm bursts inflict -1 to target hit rolls for 1 round.",
        "starting_item": "Surplus Kevlar Tactical Rigging (+1 Armor DT, 2 quick-draw pouches)"
    },
    "HEAVY_INDUSTRIAL_MACHINIST": {
        "name": "Heavy Industrial Machinist",
        "title": "Heavy Industrial Machinist (Pre-Collapse Earth)",
        "lore": "Decades running CNC mills, hydraulic presses, and heavy fabrication shops. You understand stress fractures, torque limits, and the raw durability of tempered alloys.",
        "stat_bonuses": {"STR": 2, "INT": 1},
        "resource_bonuses": {"hp": 6, "sta": 12, "mp": 4},
        "passive": "Structural Assessment: Melee bludgeoning attacks against constructs, exoskeletons, and barricades ignore 2 points of DT.",
        "system_boon": "Field Maintenance: Equipped weapons and armor degrade 35% slower and repair costs at forges are discounted 25%.",
        "starting_item": "Machinist's Monofilament Calipers & Tungsten Punch (Tool / +2 Crafting)"
    },
    "WILDERNESS_SURVIVALIST": {
        "name": "Wilderness Survivalist / Forest Ranger",
        "title": "Wilderness Survivalist (Pre-Collapse Earth)",
        "lore": "Lived off the grid in the deep Appalachian ridges and national parks. You can read broken twigs, water run-offs, and animal habits with zero technology required.",
        "stat_bonuses": {"WIS": 2, "DEX": 1},
        "resource_bonuses": {"hp": 8, "sta": 14, "mp": 2},
        "passive": "Wildland Wayfinder: Double foraging yields and complete immunity to natural environmental hypothermia or poison ivy flora.",
        "system_boon": "Stalker's Step: Moving through brush, rubble, or unpaved terrain produces zero acoustic audio signature.",
        "starting_item": "Weathered Carbon-Steel Bushcraft Machete (1d6+STR, +2 Survival)"
    },
    "QUANTUM_PHYSICIST": {
        "name": "Quantum Physicist / Logic Researcher",
        "title": "Quantum Physicist (Pre-Collapse Earth)",
        "lore": "Researched high-energy particle collisions and quantum computing nodes. While others see pure magic, you recognize the Cardinal System's subatomic mathematical syntax.",
        "stat_bonuses": {"INT": 2, "WIS": 1},
        "resource_bonuses": {"hp": 4, "sta": 4, "mp": 16},
        "passive": "Algorithmic Intuition: Gain +10% Spell Critical Hit chance and +2 to saving throws against mental/psychic intrusion.",
        "system_boon": "Dimensional Decoupling: Once per long rest, negate a single magic or energy attack completely through coordinate phase cancellation.",
        "starting_item": "Pre-Collapse Micro-Spectrometer (Scans enemy elemental affinities)"
    },
    "WALL_STREET_BROKER": {
        "name": "Corporate Negotiator / Wall Street Broker",
        "title": "Corporate Negotiator (Pre-Collapse Earth)",
        "lore": "Thrived in high-stakes financial arbitrage and corporate takeovers. You know that survival in any reality comes down to trade margins, logistics supply, and knowing everyone's price.",
        "stat_bonuses": {"CHA": 2, "WIS": 1},
        "resource_bonuses": {"hp": 4, "sta": 8, "mp": 10},
        "passive": "Extortion Bypass: Automated System vending hubs and NPC merchants offer a permanent 20% discount on purchases.",
        "system_boon": "Silver Tongue: Once per social encounter, turn an initial hostile negotiation state into a cautious ceasefire.",
        "starting_item": "Pre-Collapse Titanium Ledger & Silver Cufflinks (Worth 150 Credits to collectors)"
    },
    "UNDERGROUND_GEARHEAD": {
        "name": "Underground Gearhead / Street Tuner",
        "title": "Underground Gearhead (Pre-Collapse Earth)",
        "lore": "Built turbocharged engines, illegal street rigs, and hot-wired electrical harnesses in abandoned warehouses. You know how to push any motor or circuit past its redline.",
        "stat_bonuses": {"DEX": 2, "INT": 1},
        "resource_bonuses": {"hp": 6, "sta": 16, "mp": 2},
        "passive": "Overclock Reflex: Sprinting and vehicle operations gain +25% top speed; dodging hazards grants a burst of 5 temporary stamina.",
        "system_boon": "Hotwire Expertise: Instantly jumpstart or repair abandoned civilian vehicles and battery power banks.",
        "starting_item": "Custom Insulated Wire-Stripper & Nitro Injector Nozzle"
    },
    "UNION_CIVIC_ORGANIZER": {
        "name": "Civic Organizer / Labor Union Leader",
        "title": "Union Civic Organizer (Pre-Collapse Earth)",
        "lore": "Organized community strikes, neighborhood defense, and mutual aid cooperatives during economic recessions. You know that solo heroes die, but solidarity holds the line.",
        "stat_bonuses": {"CHA": 1, "CON": 1, "WIS": 1},
        "resource_bonuses": {"hp": 12, "sta": 10, "mp": 6},
        "passive": "Solidarity Aura: Standing within 15 feet of 2 or more squad members grants everyone in the radius +1 DT and +1 on all attack rolls.",
        "system_boon": "Rally the Commons: Fort and fortification construction / repair activities by allies gain +25% structural output.",
        "starting_item": "Reinforced Megaphone & Pre-Collapse First Aid Kit"
    }
}

# ==============================================================================
# Gear Re-Fit & Mortal Masterwork Restructuring System
# ==============================================================================

MORTAL_GEAR_BOUNDS: Dict[str, Any] = {
    "max_weapon_flat_bonus": 5,        # Mortal weapons top out at +5 Masterwork
    "max_armor_base_dt": 6,            # Exo-rigs / heavy armor cap at Base DT 6
    "max_shield_dt_bonus": 4,          # Shields / accessories cap at +3 to +4 DT
    "max_durability": 200,             # Mortal materials cap at 200 durability
    "godly_keywords": [
        "godly", "divine overlord", "omnipotent", "infinite hp", "infinite damage",
        "one-hit kill", "planetary destruction", "invulnerable", "immortal blade",
    ],
}


def is_artifact_gear(item: Dict[str, Any]) -> bool:
    """Detects whether an item is an Artifact, Relic, or Unique item."""
    tier = str(item.get("tier", "")).lower()
    rarity = str(item.get("rarity", "")).lower()
    name = str(item.get("name", "")).lower()
    cat = str(item.get("category", "")).lower()
    return any(k in tier or k in rarity or k in name or k in cat for k in ["artifact", "relic", "[la-unique]", "legendary"])


def refit_gear_item(item: Dict[str, Any]) -> Tuple[Dict[str, Any], bool, str]:
    """
    Restructures an equipment or inventory item from synthetic 'godly' bloat to
    balanced mortal masterwork calibration, enforcing:
      1. Not a wipe! All items, descriptions, and intrinsic traits are preserved.
      2. Artifacts remain Artifacts! They keep their Artifact rarity/tier, lore, and
         signature passives/reactions, but godly/broken numerical extremes are calibrated
         to mortal masterwork standards (gods hold godly items; mortals wield masterworks).
      3. Standard/Field gear is verified compliant or re-aligned to Level 5 standards.

    Returns:
        (refitted_item, was_mutated, change_log)
    """
    refitted = copy.deepcopy(item)
    mutated = False
    logs = []

    is_art = is_artifact_gear(refitted)
    stats_str = str(refitted.get("stats", ""))
    name_str = str(refitted.get("name", ""))

    # Check for explicit "Godly" / infinite bloat
    has_godly_terms = any(term in stats_str.lower() or term in name_str.lower() for term in MORTAL_GEAR_BOUNDS["godly_keywords"])

    if is_art:
        # Guarantee Artifact identity
        if "artifact" not in str(refitted.get("tier", "")).lower() and "relic" not in str(refitted.get("tier", "")).lower():
            refitted["tier"] = "Tier 3 Mortal Artifact Relic"
            mutated = True
            logs.append("Confirmed Artifact tier classification.")

        # If it has godly terms or extreme values, restructure
        if has_godly_terms:
            mutated = True
            cleaned_stats = stats_str
            for term in MORTAL_GEAR_BOUNDS["godly_keywords"]:
                cleaned_stats = re.sub(re.escape(term), "Mortal Masterwork", cleaned_stats, flags=re.IGNORECASE)
            refitted["stats"] = cleaned_stats
            logs.append("Normalized godly vanity keywords to Mortal Masterwork.")

    # Check and clamp excessive DT in stats (e.g. DT 15 -> DT 6)
    m_dt = re.search(r"\bDT\s*(\d{2,})\b", stats_str, re.IGNORECASE)
    if m_dt:
        dt_val = int(m_dt.group(1))
        if dt_val > MORTAL_GEAR_BOUNDS["max_armor_base_dt"]:
            mutated = True
            new_dt = MORTAL_GEAR_BOUNDS["max_armor_base_dt"]
            refitted["stats"] = re.sub(r"\bDT\s*\d{2,}\b", f"DT {new_dt} (Mortal Cap)", refitted["stats"], flags=re.IGNORECASE)
            logs.append(f"Restructured excessive DT from {dt_val} to mortal cap DT {new_dt}.")

    # Check and clamp extreme flat plus (e.g. +10 to +99 on weapons/armor)
    m_plus = re.search(r"\+(\d{2,})\s*(to all|to damage|damage|dt|armor)", stats_str, re.IGNORECASE)
    if m_plus:
        plus_val = int(m_plus.group(1))
        if plus_val > MORTAL_GEAR_BOUNDS["max_weapon_flat_bonus"]:
            mutated = True
            refitted["stats"] = re.sub(r"\+\d{2,}(\s*(?:to all|to damage|damage|dt|armor))", f"+5\\1 (Mortal Cap)", refitted["stats"], flags=re.IGNORECASE)
            logs.append(f"Restructured excessive bonus +{plus_val} to +5 mortal masterwork cap.")

    # Check durability bounds
    dur_str = str(refitted.get("durability", ""))
    m_dur = re.match(r"(\d+)\s*/\s*(\d+)", dur_str)
    if m_dur:
        cur_d = int(m_dur.group(1))
        max_d = int(m_dur.group(2))
        if max_d > MORTAL_GEAR_BOUNDS["max_durability"]:
            mutated = True
            new_max_d = 150 if is_art else 100
            new_cur_d = min(cur_d, new_max_d)
            refitted["durability"] = f"{new_cur_d}/{new_max_d}"
            logs.append(f"Restructured durability from {dur_str} to mortal baseline {refitted['durability']}.")

    if mutated:
        refitted["refit_status"] = "Restructured Mortal Calibration"

    change_msg = "; ".join(logs) if logs else "Compliant with Level 5 mortal standards."
    return refitted, mutated, change_msg


def execute_character_gear_refit(character: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Executes the Gear Re-Fit protocol across character['equipment'] and character['inventory'].
    Guarantees:
      - 100% item retention (NO WIPE).
      - Artifacts remain genuine Artifacts with active traits and lore.
      - Out-of-bounds godly stats calibrated to Level 5 mortal masterwork standards.
    """
    updated = copy.deepcopy(character)
    equipment = updated.get("equipment", [])
    inventory = updated.get("inventory", [])

    refitted_equipment = []
    refitted_inventory = []

    eq_logs = []
    inv_logs = []
    total_mutations = 0
    artifacts_found = 0

    for item in equipment:
        refitted_item, mutated, msg = refit_gear_item(item)
        if is_artifact_gear(refitted_item):
            artifacts_found += 1
        if mutated:
            total_mutations += 1
            eq_logs.append(f"{item.get('name', 'Item')}: {msg}")
        refitted_equipment.append(refitted_item)

    for item in inventory:
        refitted_item, mutated, msg = refit_gear_item(item)
        if is_artifact_gear(refitted_item):
            artifacts_found += 1
        if mutated:
            total_mutations += 1
            inv_logs.append(f"{item.get('name', 'Item')}: {msg}")
        refitted_inventory.append(refitted_item)

    updated["equipment"] = refitted_equipment
    updated["inventory"] = refitted_inventory
    updated["gear_refit_applied"] = True
    updated["gear_refit_timestamp"] = time.time()

    summary = {
        "event": "GEAR_REFIT_RESTRUCTURING",
        "total_items_processed": len(refitted_equipment) + len(refitted_inventory),
        "total_items_retained": len(refitted_equipment) + len(refitted_inventory),
        "artifacts_preserved": artifacts_found,
        "items_restructured": total_mutations,
        "equipment_changes": eq_logs,
        "inventory_changes": inv_logs,
        "mortal_doctrine": "Artifacts remain Artifacts. Godly extremes relinquished to cosmic pantheons.",
    }
    return updated, summary


# ==============================================================================
# Core Character Reset State Machine
# ==============================================================================

def execute_character_detangling_reset(character: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Executes the authoritative Worldwide Detangling Wave character reset state machine.
    
    Invariants Enforced:
    1. character['level'] == 5 (advanced from Level 1 baseline via 3,100 XP grant).
    2. character['xp_current'] == 3100 and character['xp_next'] == 4100.
    3. character['skills'][*]['rank'] == 'Rank I' (discrete ranks normalized to baseline with rank_bonus = 3).
    4. character['skill_mastery_1000'] remains 100% unchanged (continuous masteries preserved).
    5. character['equipment'], consumables, ammo, and bindrunes remain 100% unchanged.
    6. Exactly +8 attribute points and +4 skill evolution tokens added to unspent_upgrades.
    7. Maximum resources reflect baseline + Level 5 growth (+32 HP, +40 STA, +24 MP).
    8. character['unrestricted_base_class_pending'] == True.
    9. character['detangling_wave_reset'] == True.

    Returns:
        Tuple[Dict[str, Any], Dict[str, Any]]:
            - updated: The fully mutated character dictionary.
            - summary: The detailed audit log and telemetry report of the reset.
    """
    updated = copy.deepcopy(character)
    now = time.time()
    
    prior_level = int(updated.get("level", 1))
    prior_injuries = list(updated.get("injuries", []))
    prior_cooldowns = dict(updated.get("cooldowns", {}))

    # 1. Capture Invariants
    preserved_equipment = updated.get("equipment", [])
    preserved_consumables = updated.get("consumables", {})
    preserved_ammo = updated.get("hel_typer_ammo", {})
    preserved_bindrunes = updated.get("bindrunes", [])
    preserved_mastery_1000 = updated.get("skill_mastery_1000", {})
    preserved_broadcast = updated.get("broadcast", {})
    
    # Preserve Familiar Reserve Blood-MP if present (e.g. Ormundr 10/22)
    res_prior = updated.get("resources", {})
    preserved_blood_mp_cur = res_prior.get("ormundr_blood_mp_current")
    preserved_blood_mp_max = res_prior.get("ormundr_blood_mp_max")

    # 2. Reset Discrete Skills to Rank I Initiate Baseline
    normalized_skills = []
    for sk in updated.get("skills", []):
        sk_copy = dict(sk)
        sk_copy["rank"] = "Rank I"
        sk_copy["rank_bonus"] = 3
        
        name_low = sk_copy.get("name", "").lower()
        if "runology" in name_low:
            sk_copy["effect"] = "Adds INT modifier to Elder Futhark inscriptions and runic analysis."
        elif "blood-weaving" in name_low or "seidr" in name_low:
            sk_copy["effect"] = "Channels Ormundr Blood-MP to cast single-aspect Norse chants."
        elif "marksmanship" in name_low or "ballistic" in name_low:
            sk_copy["effect"] = "Adds DEX modifier to ranged firearms and reduces recoil penalties."
        elif "heuristics" in name_low or "systems" in name_low:
            sk_copy["effect"] = "Allows field repairs and technical analysis of machinery."
        elif "bushcraft" in name_low or "butcher" in name_low:
            sk_copy["effect"] = "Reveals biological weak points and increases harvest yields."
        elif "cleave" in name_low or "rage" in name_low:
            sk_copy["effect"] = "Adds INT modifier to heavy melee strikes and leap attacks."
        elif "pack-leader" in name_low:
            sk_copy["effect"] = "Grants +2 Hit/DT to familiars and enables joint maneuvers."
        elif "ramming" in name_low:
            sk_copy["effect"] = "Reduces vehicular collision damage by 50% and adds +2 to ramming checks."
        elif "fulcrum" in name_low or "rip" in name_low:
            sk_copy["effect"] = "Deals +50% rending damage when wrenching pinned or tethered limbs."
        elif "crowd-worker" in name_low or "fourth-wall" in name_low:
            sk_copy["effect"] = "Grants 10% discount at System Kiosks and engages audience hype."
        else:
            sk_copy["effect"] = "Initiate baseline proficiency and fundamental combat execution."
        if "Initiate proficiency" not in sk_copy["effect"]:
            sk_copy["effect"] = f"[Initiate proficiency] {sk_copy['effect']}"
        normalized_skills.append(sk_copy)
    updated["skills"] = normalized_skills

    # 3. Establish Level 1 Baseline Resources & Advance to Level 5
    base_hp_max = BASELINE_LEVEL_1_RESOURCES["hp_max"]
    base_sta_max = BASELINE_LEVEL_1_RESOURCES["sta_max"]
    base_mp_max = BASELINE_LEVEL_1_RESOURCES["mp_max"]
    level_ups = LEVEL_5_PROGRESSION["level_ups"]

    res = updated.setdefault("resources", {})
    res["metabolic_strain_pct"] = 0
    res["hp_max"] = base_hp_max + (level_ups * 8)    # 28 + 32 = 60 HP
    res["hp_current"] = res["hp_max"]
    res["sta_max"] = base_sta_max + (level_ups * 10) # 100 + 40 = 140 STA
    res["sta_current"] = res["sta_max"]
    res["mp_max"] = base_mp_max + (level_ups * 6)    # 25 + 24 = 49 MP
    res["mp_current"] = res["mp_max"]
    
    if preserved_blood_mp_max is not None:
        res["ormundr_blood_mp_current"] = preserved_blood_mp_cur
        res["ormundr_blood_mp_max"] = preserved_blood_mp_max

    # Anchor pristine Level 5 base resources for idempotent class selection
    updated["base_resources_l5"] = {
        "hp": BASE_LEVEL_5_HP,
        "sta": BASE_LEVEL_5_STA,
        "mp": BASE_LEVEL_5_MP,
    }

    # 4. Advance Level & XP
    updated["level"] = 5
    updated["xp_current"] = LEVEL_5_PROGRESSION["xp_current"]
    updated["xp_next"] = LEVEL_5_PROGRESSION["xp_next"]

    # 5. Upgrades Bank: +8 Attribute Points & +4 Skill Evolution Tokens
    upgrades = updated.setdefault("unspent_upgrades", {})
    upgrades["attribute_points"] = int(upgrades.get("attribute_points", 0)) + LEVEL_5_PROGRESSION["attr_pts"]
    upgrades["skill_evolution_tokens"] = int(upgrades.get("skill_evolution_tokens", 0)) + LEVEL_5_PROGRESSION["skill_tokens"]

    # 6. Re-assert Preserved Invariants & Apply Gear Re-Fit
    updated["equipment"] = preserved_equipment
    updated["consumables"] = preserved_consumables
    updated["hel_typer_ammo"] = preserved_ammo
    updated["bindrunes"] = preserved_bindrunes
    updated["skill_mastery_1000"] = preserved_mastery_1000
    updated["broadcast"] = preserved_broadcast
    updated["injuries"] = []  # Cleansed by the wave
    updated["cooldowns"] = {}
    updated["skill_cooldowns"] = {}

    # Gear Re-Fit: Retain all gear, preserve Artifacts, normalize godly parameters to mortal masterwork
    updated, gear_refit_summary = execute_character_gear_refit(updated)

    # 7. Set Event Flags
    updated["detangling_wave_reset"] = True
    updated["detangling_wave_timestamp"] = now
    updated["unrestricted_base_class_pending"] = True

    # 8. Compile Detailed Reset Summary Audit
    summary = {
        "event": "WORLDWIDE_DETANGLING_WAVE_RESET",
        "timestamp": now,
        "prior_level": prior_level,
        "new_level": 5,
        "xp_granted": LEVEL_5_PROGRESSION["xp_grant"],
        "xp_current": updated["xp_current"],
        "xp_next": updated["xp_next"],
        "stat_growth": {
            "hp_gain": LEVEL_5_PROGRESSION["hp_gain"],
            "sta_gain": LEVEL_5_PROGRESSION["sta_gain"],
            "mp_gain": LEVEL_5_PROGRESSION["mp_gain"],
            "attribute_points_granted": LEVEL_5_PROGRESSION["attr_pts"],
            "skill_evolution_tokens_granted": LEVEL_5_PROGRESSION["skill_tokens"],
        },
        "resource_anchors": {
            "level_1_base": BASELINE_LEVEL_1_RESOURCES,
            "level_5_result": {
                "hp_max": res["hp_max"],
                "sta_max": res["sta_max"],
                "mp_max": res["mp_max"],
            },
            "metabolic_strain_pct": 0,
        },
        "skills_normalized_count": len(normalized_skills),
        "injuries_cleared": prior_injuries,
        "cooldowns_cleared": prior_cooldowns,
        "preserved_invariants": {
            "equipment_count": len(preserved_equipment),
            "consumables_keys": list(preserved_consumables.keys()),
            "ammo_drum": preserved_ammo.get("current_drum", 0),
            "bindrunes_count": len(preserved_bindrunes),
            "skill_mastery_keys": list(preserved_mastery_1000.keys()),
            "wallet_bc": preserved_broadcast.get("bc_wallet", 0),
        },
        "gear_refit": gear_refit_summary,
        "unrestricted_base_class_pending": True,
        "detangling_wave_reset": True,
    }

    return updated, summary


def execute_character_detangling_reset_dict(character: Dict[str, Any]) -> Dict[str, Any]:
    """Convenience wrapper returning only the mutated character dict."""
    char, _ = execute_character_detangling_reset(character)
    return char

# ==============================================================================
# Unrestricted Base Class Selection (Idempotent)
# ==============================================================================

def select_unrestricted_base_class(
    character: Dict[str, Any],
    class_key: str,
    archetype_key: Optional[str] = None
) -> Dict[str, Any]:
    """
    Applies the chosen Base Class (and optional Archetype) to the character sheet upon the Detangling Wave event.
    
    Guarantees:
    1. Idempotent stat re-anchoring from pristine Level 5 base (60 HP, 140 STA, 49 MP),
       preventing compounding multipliers on successive or repeated calls.
    2. Idempotent archetype formatting, preventing compounding 'Class // Class // Original'.
    3. Detangled resonance and 100% retention of equipped weapons, armor, bindrunes, and masteries.
    4. Strict validation raising ValueError on invalid or non-string class_key.
    5. Support for Archetypes: If archetype_key is provided or selected, sets archetype passive/traits.
    6. Runesmith Folded Support: If class_key is 'RUNESMITH', folds into CLERIC with Runesmith Theurge archetype.
    
    Args:
        character: Character dictionary to update.
        class_key: Key of the class to select (case-insensitive: 'WARRIOR', 'MAGE', etc.).
        archetype_key: Optional archetype key (e.g. 'RUNESMITH_THEURGE', 'JUGGERNAUT_BERSERKER').
        
    Returns:
        Deep-copied and updated character dictionary.
        
    Raises:
        ValueError: If class_key is invalid, empty, or not in AVAILABLE_BASE_CLASSES.
    """
    if not isinstance(class_key, str) or not class_key.strip():
        raise ValueError(f"Invalid Base Class '{class_key}'. Available: {list(AVAILABLE_BASE_CLASSES.keys())}")
    
    key_upper = class_key.upper().strip()
    if key_upper not in AVAILABLE_BASE_CLASSES:
        raise ValueError(f"Invalid Base Class '{class_key}'. Available: {list(AVAILABLE_BASE_CLASSES.keys())}")
        
    cls_data = AVAILABLE_BASE_CLASSES[key_upper]
    updated = copy.deepcopy(character)
    
    # Check if this class is folded (e.g. RUNESMITH -> CLERIC)
    is_folded_runesmith = False
    if cls_data.get("folded_into") and not archetype_key:
        is_folded_runesmith = True
        archetype_key = cls_data.get("archetype_id", "RUNESMITH_THEURGE")
        
    # 1. Idempotent Archetype String Synthesis & Prefix Stripping
    curr_arch = updated.get("archetype", "Survivor")
    changed = True
    while changed:
        changed = False
        # Strip any existing archetype prefixes (e.g. "Cleric // Runesmith Theurge // ")
        for c_dict in BASE_CLASS_ARCHETYPES.values():
            for a_info in c_dict.values():
                a_title = a_info["title"]
                if curr_arch.startswith(f"{a_title} // "):
                    curr_arch = curr_arch[len(f"{a_title} // "):]
                    changed = True
                    break
            if changed:
                break
        if changed:
            continue
        for c_info in AVAILABLE_BASE_CLASSES.values():
            t = c_info["title"]
            if curr_arch.startswith(f"{t} // "):
                curr_arch = curr_arch[len(f"{t} // "):]
                changed = True
                break
            elif curr_arch == t:
                curr_arch = "Survivor"
                changed = True
                break
        if not changed:
            for k in AVAILABLE_BASE_CLASSES.keys():
                if curr_arch.upper().startswith(f"{k} // "):
                    curr_arch = curr_arch[len(f"{k} // "):]
                    changed = True
                    break
                elif curr_arch.upper() == k:
                    curr_arch = "Survivor"
                    changed = True
                    break

    if "original_archetype" not in updated or not updated["original_archetype"]:
        updated["original_archetype"] = curr_arch if curr_arch else "Survivor"

    orig_arch = updated["original_archetype"]
    
    # Archetype resolution
    arch_info = None
    target_class_for_arch = cls_data.get("folded_into", key_upper)
    if archetype_key:
        arch_lookup = BASE_CLASS_ARCHETYPES.get(target_class_for_arch, {})
        arch_info = arch_lookup.get(archetype_key.upper().strip())
    
    if arch_info and not is_folded_runesmith:
        updated["archetype"] = f"{arch_info['title']} // {orig_arch}"
        updated["class_archetype"] = arch_info["name"]
        updated["archetype_id"] = archetype_key.upper().strip()
        updated["archetype_passive"] = arch_info["passive"]
        updated["archetype_perk"] = arch_info["perk"]
    elif is_folded_runesmith:
        # For legacy compatibility, title remains Runesmith (Elder Futhark Engraver)
        updated["archetype"] = f"{cls_data['title']} // {orig_arch}"
        updated["class_archetype"] = "Runesmith Theurge"
        updated["archetype_id"] = "RUNESMITH_THEURGE"
        updated["archetype_passive"] = BASE_CLASS_ARCHETYPES["CLERIC"]["RUNESMITH_THEURGE"]["passive"]
        updated["archetype_perk"] = BASE_CLASS_ARCHETYPES["CLERIC"]["RUNESMITH_THEURGE"]["perk"]
    else:
        updated["archetype"] = f"{cls_data['title']} // {orig_arch}"
    
    # 2. Update Class Identity & Flags
    updated["base_class"] = key_upper
    updated["class_title"] = cls_data["title"]
    updated["class_passive"] = cls_data["passive"]
    updated["class_abilities"] = cls_data["abilities"]
    updated["primary_attributes"] = cls_data["primary_attrs"]
    updated["active_ability"] = cls_data.get("active_ability", cls_data["abilities"][0])
    updated["defensive_reaction"] = cls_data.get("defensive_reaction", cls_data["abilities"][1])
    updated["unrestricted_base_class_pending"] = False
    updated["base_class_selected"] = True
    
    # 3. Idempotent Stat Re-anchoring from Pristine Level 5 Base (60 HP, 140 STA, 49 MP)
    res = updated.setdefault("resources", {})
    base_l5 = updated.setdefault("base_resources_l5", {
        "hp": BASE_LEVEL_5_HP,
        "sta": BASE_LEVEL_5_STA,
        "mp": BASE_LEVEL_5_MP,
    })
    
    base_hp = base_l5.get("hp", BASE_LEVEL_5_HP)
    base_sta = base_l5.get("sta", BASE_LEVEL_5_STA)
    base_mp = base_l5.get("mp", BASE_LEVEL_5_MP)
    
    hp_mod = cls_data.get("hp_mod", 1.0)
    sta_mod = cls_data.get("sta_mod", 1.0)
    mp_mod = cls_data.get("mp_mod", 1.0)
    
    res["hp_max"] = round(base_hp * hp_mod)
    res["hp_current"] = res["hp_max"]
    res["sta_max"] = round(base_sta * sta_mod)
    res["sta_current"] = res["sta_max"]
    res["mp_max"] = round(base_mp * mp_mod)
    res["mp_current"] = res["mp_max"]
    
    # 4. Detangled Resonance: Cross-Class Equipment Invariance Assurance
    updated.setdefault("detangled_resonance", {
        "active": True,
        "cross_class_penalty": False,
        "stat_lockout_immune": True,
    })

    # 5. Full 20-Level Progression Tree Integration (D&D Standard)
    try:
        from backend.class_progression_trees import get_class_progression_tree, get_unlocked_class_features
        tree = get_class_progression_tree(key_upper)
        if tree:
            char_level = updated.get("level", 5)
            updated["class_progression_tree"] = tree
            updated["unlocked_class_features"] = get_unlocked_class_features(key_upper, char_level)
    except Exception:
        pass
    
    return updated

def select_past_life(
    character: Dict[str, Any],
    past_life_key: str
) -> Dict[str, Any]:
    """
    Applies a Pre-Collapse Earth Past Life background to the character.
    
    Guarantees:
    1. Idempotent: If a past life was previously applied, previous bonuses are safely replaced.
    2. Attribute bonuses are added cleanly to character['attributes'].
    3. Resource bonuses (HP, STA, MP) are added to max and current resources.
    4. Records past_life_key, past_life_title, past_life_passive, past_life_boon, and starting_item.
    5. Appends the starting item to inventory without duplicates.
    
    Args:
        character: Character dictionary.
        past_life_key: Key in PAST_LIVES_CATALOG (e.g. 'TRAUMA_PARAMEDIC', 'MILITARY_COMBAT_VET').
        
    Returns:
        Deep-copied and updated character dictionary.
        
    Raises:
        ValueError: If past_life_key is invalid or empty.
    """
    if not isinstance(past_life_key, str) or not past_life_key.strip():
        raise ValueError(f"Invalid Past Life '{past_life_key}'. Available: {list(PAST_LIVES_CATALOG.keys())}")
        
    key_upper = past_life_key.upper().strip()
    if key_upper not in PAST_LIVES_CATALOG:
        raise ValueError(f"Invalid Past Life '{past_life_key}'. Available: {list(PAST_LIVES_CATALOG.keys())}")
        
    bg_data = PAST_LIVES_CATALOG[key_upper]
    updated = copy.deepcopy(character)
    
    # 1. Revert previous past life if applied previously (idempotence)
    prev_bg = updated.get("past_life")
    if prev_bg and prev_bg in PAST_LIVES_CATALOG:
        old_data = PAST_LIVES_CATALOG[prev_bg]
        attrs = updated.setdefault("attributes", {})
        for stat, val in old_data.get("stat_bonuses", {}).items():
            if stat in attrs:
                attrs[stat] = max(1, attrs[stat] - val)
        res = updated.setdefault("resources", {})
        for r_k, r_val in old_data.get("resource_bonuses", {}).items():
            max_k = f"{r_k}_max"
            cur_k = f"{r_k}_current"
            if max_k in res:
                res[max_k] = max(1, res[max_k] - r_val)
            if cur_k in res:
                res[cur_k] = min(res.get(max_k, res[cur_k]), res[cur_k])

    # 2. Apply new past life attributes
    attrs = updated.setdefault("attributes", {})
    for stat, val in bg_data.get("stat_bonuses", {}).items():
        attrs[stat] = attrs.get(stat, 10) + val
        
    # 3. Apply resource bonuses
    res = updated.setdefault("resources", {})
    for r_k, r_val in bg_data.get("resource_bonuses", {}).items():
        max_k = f"{r_k}_max"
        cur_k = f"{r_k}_current"
        res[max_k] = res.get(max_k, 50) + r_val
        res[cur_k] = res.get(cur_k, 50) + r_val
        
    # 4. Record metadata
    updated["past_life"] = key_upper
    updated["past_life_title"] = bg_data["title"]
    updated["past_life_name"] = bg_data["name"]
    updated["past_life_lore"] = bg_data["lore"]
    updated["past_life_passive"] = bg_data["passive"]
    updated["past_life_boon"] = bg_data["system_boon"]
    updated["past_life_starting_item"] = bg_data["starting_item"]
    
    # 5. Add starting item to inventory if not already present
    inv = updated.setdefault("inventory", [])
    item_str = bg_data["starting_item"]
    has_item = any(
        (isinstance(it, dict) and it.get("name") == item_str) or it == item_str 
        for it in inv
    )
    if not has_item:
        inv.append({
            "name": item_str,
            "tier": "Mortal Relic",
            "type": "Past Life Boon",
            "description": f"Pre-collapse artifact preserved from your life as a {bg_data['name']}."
        })
        
    return updated

# ==============================================================================
# World Event Transition & Persistence Pipeline
# ==============================================================================

def trigger_worldwide_detangling_wave(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """
    Orchestrates the Worldwide Detangling Wave state transition across character and world state.
    
    Returns:
        Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
            - reset_character: The character advanced to Level 5 with pending class selection.
            - updated_world_state: World state with event active, 180m prep countdown, and Fort stats.
            - event_summary: Full audit log of the transition.
    """
    reset_char, char_summary = execute_character_detangling_reset(character)
    
    w_updated = copy.deepcopy(world_state)
    w_updated["event_active"] = True
    w_updated["event_phase"] = "THREE_HOUR_PREP"
    w_updated["prep_time_remaining_seconds"] = 10800  # 180 minutes = 3 hours
    w_updated["current_wave"] = 0
    w_updated["wave_active"] = False
    
    # Establish Slag-Citadel Fort Defense baseline at 100 Belvidere Ave
    w_updated["fort_citadel"] = {
        "name": "100 Belvidere Ave Slag-Citadel",
        "citadel_name": "100 Belvidere Ave Slag-Citadel",
        "location": "Sector 0 / Washington Municipal Core (40.7584° N, 74.9793° W)",
        "core_level": 2,
        "structural_integrity_pct": 88,
        "citadel_integrity_pct": 88.0,
        "structural_integrity": 88,
        "ward_capacity_pct": 94,
        "ward_charge_pct": 94.0,
        "ward_capacitor": 94,
        "defense_rating": 78,
        "garrison_morale": 94,
        "protected_civilians": 110,
        "slag_scrap": 120,
        "runic_flux": 45,
        "active_dome": "Tier-2.5 Slag-Bedrock Dome (Base DT 12, +2 DT Courtyard Aura)",
        "garrison_count": 126,
        "evacuation_status": "PENDING_PROTOCOL_ALPHA",
        "acoustic_seismic_grid_active": False,
        "gear_tuning_active": False,
        "courtyard_breached": False,
        "citadel_collapsed": False,
        "tactical_advantages": [],
    }
    w_updated["fort_state"] = w_updated["fort_citadel"]
    
    # Update Tri-System authority: Cardinal Syndicate collapse, Yggdrasil surge
    tri = w_updated.setdefault("tri_system_state", {})
    tri["jurisdiction"] = {
        "SYNDICATE": 5,        # Collapsed from 30%
        "YGGDRASIL": 80,       # Primordial root resonance surge
        "GLITCH_3R0R": 15,     # Feral monster psychosis vector
    }
    tri["friction_index"] = 85  # Elevated metaphysical friction during degaussing

    event_summary = {
        "event_name": "WORLDWIDE_DETANGLING_WAVE",
        "phase": "THREE_HOUR_PREP",
        "prep_countdown_seconds": 10800,
        "character_reset": char_summary,
        "citadel_defense": w_updated["fort_citadel"],
        "tri_system_jurisdiction": tri["jurisdiction"],
    }

    return reset_char, w_updated, event_summary


def execute_detangling_wave_and_persist(
    base_dir: str,
    campaign_id: str,
) -> Dict[str, Any]:
    """
    Atomic end-to-end event execution and database persistence pipeline:
    1. Loads active campaign bundle from SQLite WAL database.
    2. Creates an atomic pre-reset snapshot in `snapshots` table for rollback protection.
    3. Executes `trigger_worldwide_detangling_wave`.
    4. Formats a canonical 4-block turn log ([KERNEL TELEMETRY], [THE ANNOUNCER], NARRATIVE, [SYSTEM HUD]).
    5. Saves updated character, world state, squad, and turn log via `save_campaign_state`.
    6. Returns execution audit report with snapshot_id.
    """
    from backend.database import load_campaign_bundle, create_snapshot, save_campaign_state
    from backend.mechanics_engine import format_system_hud_block

    bundle = load_campaign_bundle(base_dir, campaign_id)
    char = bundle["character"]
    world = bundle["world_state"]
    squad = bundle["squad"]
    turns = bundle.get("turns", [])
    current_turn = max([int(t.get("turn_index", 1)) for t in turns] or [1])

    # 1. Point-in-Time Pre-Reset Snapshot
    snap_id = create_snapshot(base_dir, campaign_id, f"Auto-Snapshot Pre-Detangling Wave (Turn #{current_turn})")

    # 2. Execute Event Transitions
    reset_char, updated_world, event_summary = trigger_worldwide_detangling_wave(char, world)

    # 3. Build Canonical 4-Block Turn Log
    kernel_block = (
        f"[KERNEL TELEMETRY]\n"
        f"• Operational Event: WORLDWIDE DETANGLING WAVE DEGAUSSING HARMONIC\n"
        f"• Metaphysical Impact: ERR_CLERICAL_TYPO_9901 Cardinal Reality Overlay Dissolved\n"
        f"• Character Level Transition: Level {char.get('level', 6)} -> Level 1 (Baseline Re-anchoring) -> Level 5 (3,100 XP Injection)\n"
        f"• Resource Adjustments: HP 28 -> 60 | STA 100 -> 140 | MP 25 -> 49 | Metabolic Strain: 0%\n"
        f"• Discrete Skills: All Ranks Normalized to Rank I (+3 Proficiency Baseline)\n"
        f"• Invariants Retained: Equipment, Consumables, Ammunition, Bindrunes, Somatic Masteries (1-1000), Broadcast Wallet\n"
        f"• Unspent Upgrades Granted: +8 Attribute Points | +4 Skill Evolution Tokens\n"
        f"• Tactical Status: Unrestricted Base Class Selection Pending | 180-Minute Preparation Countdown Initiated"
    )

    # 3. Dynamic Narrative Generation (KoboldCPP Port 5001 or Deterministic Fallback)
    ign_narrative_data = generate_deterministic_event_fallback(
        event_context_or_phase="EVENT_IGNITION",
        character=reset_char,
        world_state=updated_world,
    )
    model_used = "detangling_event_engine:deterministic_offline_kernel"
    try:
        from backend.ai_router import generate_event_narrative_koboldcpp
        prompt_payload = {
            "prompt": f"Worldwide Detangling Wave collapses Cardinal reality overlay. {char.get('name', 'Jarl Banki')} resets to Level 1, receives 3,100 XP, unlocks Level 5 Base Classes.",
            "character": reset_char,
            "world_state": updated_world,
        }
        res_payload, is_fallback = generate_event_narrative_koboldcpp(
            prompt_payload=prompt_payload,
            event_phase="EVENT_IGNITION",
            world_state=updated_world,
            character=reset_char,
        )
        if res_payload and res_payload.get("narrative_execution"):
            ign_narrative_data = res_payload
            model_used = res_payload.get("model_used", model_used)
    except Exception:
        pass

    announcer_block = ign_narrative_data.get("announcer_commentary") or (
        f"«BROADCAST OVERLAY // EMERGENCY INTERRUPT»\n"
        f"[TRANSMISSION LOSS: CENTRAL SYNDICATE CARRIER SIGNAL DROPPED]\n"
        f"[ALERT: THE ARTIFICIAL SCALING CEILING HAS COLLAPSED. SYSTEM DRM REMOVED.]\n"
        f"[SECTOR 07882: YGGDRASIL SOVEREIGNTY RE-ASSERTED. SELECT YOUR BASE CLASS!]"
    )

    narrative_block = ign_narrative_data.get("narrative_execution") or (
        f"1. **[THE DEGAUSSING WAVE IMPACTS]**: A silent, iridescent indigo-violet harmonic sweeps outward from the shattered "
        f"core of the Route 31/57 Crossroads Spire. Across Washington Borough and the Pohatcong ridges, the synthetic amber "
        f"broadcast static dissolves into crystalline vapor. You feel an immense metaphysical weight lift from your lungs and marrow; "
        f"the artificial level throttles imposed by the Cardinal Syndicate shatter like thin glass.\n\n"
        f"2. **[SOMATIC RE-ANCHORING & LEVELED ADVANCEMENT]**: Your body snaps to authentic physical reality before surging with "
        f"3,100 XP of untamed Yggdrasil ley-currents. Your muscles, tendons, and mind expand to Level 5 potency—granting 8 Unspent "
        f"Attribute Points and 4 Skill Evolution Tokens. The tools of your trade—Hel-Typer, Weaver-Breaker, and the Dvergr panoply—"
        f"remain securely slung, humming in resonance with your core.\n\n"
        f"3. **[UNRESTRICTED CLASS SELECTION UNLOCKED]**: With the Syndicate's licensing DRM incinerated, the foundational paths of "
        f"martial and arcane sovereignty open before you. Whether Kinetic Vanguard, Arcane Ley-Weaver, or Elder Futhark Runesmith, "
        f"the choice is yours.\n\n"
        f"4. **[THE THREE-HOUR COUNTDOWN BEGINS]**: Down the valley, feral screeching echoes through the culverts as severed monster "
        f"signals convulse in withdrawal. Ormundr uncoils atop the Slag-Citadel cupola, his frostfire breath cutting the twilight. "
        f"You have exactly 180 minutes to secure 100 Belvidere Ave before the first assault wave strikes.\n\n"
        f"⚠️ [1-TURN THREAT TELEGRAPH]: Protocol Alpha civil evacuation and Mack Anthem V-choke barricading must commence immediately!"
    )

    hud_block = format_system_hud_block(reset_char, updated_world)

    new_turn = {
        "turn_index": current_turn + 1,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S EST"),
        "player_action": "[WORLDWIDE DETANGLING WAVE // CARDINAL REALITY OVERLAY COLLAPSE]",
        "kernel_block": kernel_block,
        "announcer_block": announcer_block,
        "narrative_block": narrative_block,
        "hud_block": hud_block,
        "model_used": model_used,
        "tokens_used": int(ign_narrative_data.get("tokens_used", 0)),
        "image_path": None,
    }

    # 4. Commit to Persistence
    save_campaign_state(base_dir, campaign_id, reset_char, updated_world, squad, new_turn)

    return {
        "status": "SUCCESS",
        "snapshot_id": snap_id,
        "turn_index": new_turn["turn_index"],
        "campaign_id": campaign_id,
        "character": reset_char,
        "world_state": updated_world,
        "event_summary": event_summary,
    }


# ==============================================================================
# Milestone 3: 3-Hour Countdown & 5-Wave Assault Engine at Fort
# ==============================================================================

TOTAL_PREP_SECONDS: int = 10800  # 180 minutes = 3.0 hours

PROTOCOL_PHASES: Dict[str, Dict[str, Any]] = {
    "PROTOCOL_ALPHA": {
        "title": "Protocol Alpha: Subterranean Evacuation & Civil Hardening",
        "time_window": "T-180m to T-135m",
        "start_seconds": 10800,
        "end_seconds": 8100,
        "description": "Evacuating 110+ civilians to bedrock blast vaults; activating Town Hall Med-Matrix (+5 HP/hr).",
    },
    "PROTOCOL_BETA": {
        "title": "Protocol Beta: Perimeter Fortification & Gate Choke-Points",
        "time_window": "T-135m to T-90m",
        "start_seconds": 8100,
        "end_seconds": 5400,
        "description": "Positioning Mack Anthem #1 & #2 V-hull barricades; welding carapace plates; calibrating rooftop Ley-Turrets.",
    },
    "PROTOCOL_GAMMA": {
        "title": "Protocol Gamma: Dvergr Forge Calibration & Weapon Tuning",
        "time_window": "T-90m to T-45m",
        "start_seconds": 5400,
        "end_seconds": 2700,
        "description": "Hydraulic Armor-Press re-torquing panoplies; etching Bindrune #4; weapon overhauls; feeding Ormundr slag to 22/22 Blood-MP.",
    },
    "PROTOCOL_DELTA": {
        "title": "Protocol Delta: Forward Recon Sorties & Perimeter Kill-Zones",
        "time_window": "T-45m to T-0m",
        "start_seconds": 2700,
        "end_seconds": 0,
        "description": "Recon along Shabbecong Creek; planting seismic sensors; manning outer, middle, and inner kill-zones.",
    },
}

FORT_BASELINE_DEFENSE: Dict[str, Any] = {
    "citadel_name": "100 Belvidere Ave Slag-Citadel",
    "name": "100 Belvidere Ave Slag-Citadel",
    "location": "Sector 0 / Washington Municipal Core (40.7584° N, 74.9793° W)",
    "core_level": 2,
    "defense_rating": 78,
    "garrison_morale": 94,
    "protected_civilians": 110,
    "garrison_count": 126,
    "structural_integrity_pct": 88.0,
    "citadel_integrity_pct": 88.0,      # Synchronized alias
    "structural_integrity": 88.0,        # Synchronized alias
    "ward_capacity_pct": 94.0,
    "ward_charge_pct": 94.0,            # Synchronized alias
    "ward_capacitor": 94.0,             # Synchronized alias
    "slag_scrap": 120,
    "runic_flux": 45,
    "active_dome": "Tier-2.5 Slag-Bedrock Dome (Base DT 12, +2 DT Courtyard Aura)",
    "evacuation_status": "PROTOCOL_ALPHA_IN_PROGRESS",
    "acoustic_seismic_grid_active": False,
    "gear_tuning_active": False,
    "courtyard_breached": False,
    "citadel_collapsed": False,
    "tactical_advantages": [],
}

PREPARATION_ACTIVITIES: Dict[str, Dict[str, Any]] = {
    "SCAVENGE_PERIMETER": {
        "key": "SCAVENGE_PERIMETER",
        "title": "Scavenge Fort Perimeter",
        "duration_seconds": 1800,  # 30 minutes
        "sta_cost": 15,
        "mp_cost": 0,
        "scrap_cost": 0,
        "flux_cost": 0,
        "scrap_yield": 30,
        "flux_yield": 12,
        "integrity_yield": 0.0,
        "ward_yield": 0.0,
        "defense_yield": 0,
        "morale_yield": 1,
    },
    "TUNE_WARD": {
        "key": "TUNE_WARD",
        "title": "Tune Ley-Line Ward",
        "duration_seconds": 1800,  # 30 minutes
        "sta_cost": 0,
        "mp_cost": 12,
        "scrap_cost": 0,
        "flux_cost": 15,
        "scrap_yield": 0,
        "flux_yield": 0,
        "integrity_yield": 0.0,
        "ward_yield": 6.0,  # Capped at 100.0%
        "defense_yield": 2,
        "morale_yield": 1,
    },
    "REINFORCE_SLAG_WALL": {
        "key": "REINFORCE_SLAG_WALL",
        "title": "Reinforce Outer Slag-Wall",
        "duration_seconds": 2700,  # 45 minutes
        "sta_cost": 20,
        "mp_cost": 0,
        "scrap_cost": 25,
        "flux_cost": 0,
        "scrap_yield": 0,
        "flux_yield": 0,
        "integrity_yield": 6.0,  # Capped at 100.0%
        "ward_yield": 0.0,
        "defense_yield": 3,
        "morale_yield": 2,
    },
    "SCOUT_APPROACHES": {
        "key": "SCOUT_APPROACHES",
        "title": "Scout Approaches",
        "duration_seconds": 1800,  # 30 minutes
        "sta_cost": 10,
        "mp_cost": 0,
        "scrap_cost": 0,
        "flux_cost": 0,
        "scrap_yield": 0,
        "flux_yield": 0,
        "integrity_yield": 0.0,
        "ward_yield": 0.0,
        "defense_yield": 1,
        "morale_yield": 1,
        "tactical_flag": "acoustic_seismic_grid_active",
        "tactical_benefit": "+2 Initiative / Surprise Resistance on Wave 1",
    },
    "EQUIP_TUNE_GEAR": {
        "key": "EQUIP_TUNE_GEAR",
        "title": "Equip & Tune Gear",
        "duration_seconds": 2700,  # 45 minutes
        "sta_cost": 10,
        "mp_cost": 8,
        "scrap_cost": 10,
        "flux_cost": 10,
        "scrap_yield": 0,
        "flux_yield": 0,
        "integrity_yield": 0.0,
        "ward_yield": 0.0,
        "defense_yield": 1,
        "morale_yield": 4,  # Morale +4% (94 -> 98%)
        "gear_tuning_flag": "gear_tuning_active",
        "refill_ormundr_blood_mp": True,
        "player_temp_dt": 1,
    },
}

TABLE_6_2_FORT_EROSION: Dict[int, Dict[str, Any]] = {
    1: {
        "wave": 1,
        "threat_name": "Unkilled Chitin Crawler (Acidic Spittle)",
        "base_damage": 1.0,
        "base_erosion_pct": 1.0,
        "ward_impact": -1.0,
        "integrity_impact": -0.0,
        "collapsed_impact": -1.0,
        "cascade": "Minor perimeter drain; zapped by outer slag fence",
    },
    2: {
        "wave": 2,
        "threat_name": "Sapper Drone (Thermic Sapping Channel)",
        "base_damage": 4.0,
        "base_erosion_pct": 4.0,
        "ward_impact": -3.0,
        "integrity_impact": -1.0,
        "collapsed_impact": -4.0,
        "cascade": "Breach in outer slag ditch; -5 Citadel Defense Rating",
    },
    3: {
        "wave": 3,
        "threat_name": "Line-Wraith (Substation Siphon Channel)",
        "base_damage": 8.0,
        "base_erosion_pct": 8.0,
        "ward_impact": -6.0,
        "integrity_impact": -2.0,
        "collapsed_impact": -8.0,
        "cascade": "Broadcast Recon Array damaged (-15% Sabotage protection)",
    },
    4: {
        "wave": 4,
        "threat_name": "Behemoth Dorsal Mortar / Gate Ram",
        "base_damage": 20.0,
        "base_erosion_pct": 20.0,
        "ward_impact": -15.0,
        "integrity_impact": -5.0,
        "collapsed_impact": -20.0,
        "cascade": "Main Gate buckle! If Integrity < 50%, Courtyard breached",
    },
    5: {
        "wave": 5,
        "threat_name": "Malakor Mach-4 Rail-Beam / Singularity",
        "base_damage": 32.0,
        "base_erosion_pct": 32.0,
        "ward_impact": -24.0,
        "integrity_impact": -8.0,
        "collapsed_impact": -32.0,
        "cascade": "Total Cataclysm! If Integrity reaches 0%, Citadel Core collapses",
    },
}

WAVE_TEMPLATES: Dict[int, Dict[str, Any]] = {
    1: {
        "wave_number": 1,
        "title": "Wave 1: Scouting Swarms (Recon Infiltration)",
        "tactical_theme": "Rapid subterranean culvert infiltration through Shabbecong Creek drainage ducts",
        "total_ehp": 144,
        "duration_bounds": [2, 3],
        "rewards": {
            "bc": 400,
            "xp": 250,
            "loot": ["Culvert Scouting Telemetry Cache", "Chitin Salvage x8"],
        },
        "spawns": [
            {
                "archetype": "CHITIN_CRAWLER",
                "count": 6,
                "hp": 16,
                "ac": 11,
                "dt": "1 (Brittle Carapace)",
                "dt_int": 1,
                "atk": "+3 to hit",
                "dmg": "1d6+1 Piercing (4 dmg)",
                "role": "Culvert Infiltrator & Barricade Gnawer",
                "location": "North-West Drainage Culvert (40 Feet from Fort Outer Wall)",
                "actions": [
                    {
                        "name": "Mandible Snap",
                        "attack_bonus": "+3 to hit",
                        "damage": "1d6+1 Piercing (4 dmg)",
                        "effect": "Inflicts -1 AC on next incoming physical attack",
                    },
                    {
                        "name": "Acidic Spittle",
                        "attack_bonus": "+3 to hit (Range 30 ft)",
                        "damage": "1d4 Acid",
                        "effect": "Deals 1% base siege erosion (Active Ward: -1% Ward / -0% Integrity; Collapsed: -1% Integrity)",
                    },
                ],
                "cooldowns": "Acidic Spittle: READY",
                "telegraph": "[Chitin Scuttle]: Scurrying in an erratic serpentine arc toward the sandbag embrasure, mandibles dripping caustic green bile!",
                "vulnerabilities": "Blunt/Crushing (x1.5 Damage), Cryo/Frost (-15 ft movement penalty)",
                "harvestable_loot": "1x Chitin Carapace Plate, 1x Volatile Acid Gland, +30 BC, +25 XP",
            },
            {
                "archetype": "PHASE_VOLT_HOUND",
                "count": 2,
                "hp": 24,
                "ac": 12,
                "dt": "2 (Phase-Flicker Coat — 50% resistance to unaugmented kinetic ranged)",
                "dt_int": 2,
                "atk": "+4 to hit",
                "dmg": "1d8+2 Piercing/Voltaic (6 dmg)",
                "role": "Pack Coordinator & Kinetic Blink Skirmisher",
                "location": "Belvidere Ave Centerline (60 Feet North)",
                "actions": [
                    {
                        "name": "Phase-Bite",
                        "attack_bonus": "+4 to hit",
                        "damage": "1d8+2 Piercing/Voltaic (6 dmg)",
                        "effect": "DC 12 DEX save or shocked for -2 STA",
                    },
                    {
                        "name": "Electrostatic Howl",
                        "attack_bonus": "Auto (AoE 40 ft)",
                        "damage": "None",
                        "effect": "Grants +2 Attack to all active Chitin Crawlers for 1 turn",
                    },
                    {
                        "name": "Phase-Blink",
                        "attack_bonus": "Auto (Bonus Action)",
                        "damage": "None",
                        "effect": "20-ft teleport behind cover (2-turn cooldown)",
                    },
                ],
                "cooldowns": "Phase-Blink: READY (20-ft teleport behind cover)",
                "telegraph": "⚡ [VOLTAIC BRISTLE]: Violet sparks erupt along Hound's spine as it coils its haunches, locking onto defender flank!",
                "vulnerabilities": "Grounded Earth/Arcane (+50% Break Dmg), Sonic/Concussive (negates Phase-Blink for 2 turns)",
                "harvestable_loot": "1x Phase-Capacitor Spleen, 2x Voltaic Fangs, +100 BC, +50 XP",
            },
        ],
    },
    2: {
        "wave_number": 2,
        "title": "Wave 2: Vanguard Breakers (Defensive Breach)",
        "tactical_theme": "Heavy frontline shock troops deployed to rupture outer Slag-Wall perimeter",
        "total_ehp": 184,
        "duration_bounds": [3, 4],
        "rewards": {
            "bc": 800,
            "xp": 450,
            "loot": ["Bronze Sponsor Supply Crate", "Silt Ley-Cores x2"],
        },
        "spawns": [
            {
                "archetype": "ARC_STALKER",
                "count": 4,
                "hp": 32,
                "ac": 13,
                "dt": "2 (Insulated Copper-Chitin — 50% Lightning Resistance)",
                "dt_int": 2,
                "atk": "+5 to hit",
                "dmg": "1d8+3 Slashing/Electric (7 dmg)",
                "role": "Perimeter Hunter & Laser-Wire Tether Anchor",
                "location": "Belvidere Ave Left/Right Curbs (40 Feet North)",
                "actions": [
                    {
                        "name": "Copper Blade Scythe",
                        "attack_bonus": "+5 to hit",
                        "damage": "1d8+3 Slashing/Electric (7 dmg)",
                        "effect": "Deals half damage through armor on glancing hit",
                    },
                    {
                        "name": "Laser-Wire Clothesline",
                        "attack_bonus": "+5 to hit (Synchronized sweep)",
                        "damage": "2d6+2 Lightning across 20-ft sweep",
                        "effect": "DC 13 STR save or knocked Prone",
                    },
                ],
                "cooldowns": "20-Ft High-Voltage Laser-Wire: ACTIVE",
                "telegraph": "⚡ [HIGH-VOLTAGE TETHER SWEEP]: Sprinting in tandem to snap a glowing 20-ft mono-filament wire across the defenders' line!",
                "vulnerabilities": "Heavy Impact / True Damage (Weaver-Breaker DT bypass), Cryo/Frost",
                "harvestable_loot": "1x Refined Voltaic Stalker Core, 2x Copper-Chitin Blades, 15-ft Insulated Laser-Wire, +150 BC, +80 XP",
            },
            {
                "archetype": "SAPPER_DRONE",
                "count": 2,
                "hp": 28,
                "ac": 12,
                "dt": "3 (Reinforced Cast-Iron Bore Shell)",
                "dt_int": 3,
                "atk": "+4 to hit",
                "dmg": "2d6 Piercing (7 dmg)",
                "role": "Wall-Borer & Kinetic Demolition Unit",
                "location": "Anchored to Base of Outer Slag Wall (North-East Bastion)",
                "actions": [
                    {
                        "name": "Pneumatic Chisel Drill",
                        "attack_bonus": "+4 to hit",
                        "damage": "2d6 Piercing (7 dmg)",
                        "effect": "Deals triple damage against static fortifications",
                    },
                    {
                        "name": "Thermic Sapping Channel",
                        "attack_bonus": "Automatic Channel",
                        "damage": "Fortress Damage",
                        "effect": "Deals 4% base siege damage per turn if unintercepted (-3% Ward / -1% Integrity; Collapsed: -4% Integrity)",
                    },
                ],
                "cooldowns": "Thermic Sapping Channel: CHANNELING (Turn 1/2)",
                "telegraph": "⚠️ [THERMIC BORE CHANNEL]: Magnetic clamps locked into slag masonry! Diamond drill-head spinning at 15,000 RPM!",
                "vulnerabilities": "Overload Lightning (drill backfires for 15 damage), Ormundr Thermal-Shock",
                "harvestable_loot": "1x Pneumatic Sapper Drillhead, 1x Pressurized Thermic Fuel Cell, +120 BC, +65 XP",
            },
        ],
    },
    3: {
        "wave_number": 3,
        "title": "Wave 3: Airborne Skirmish (Flank Attack)",
        "tactical_theme": "Aerial assault swooping from Pohatcong Ridge, bypassing ground barricades",
        "total_ehp": 194,
        "duration_bounds": [3, 5],
        "rewards": {
            "bc": 1200,
            "xp": 700,
            "loot": ["Silver Sponsor Supply Crate", "Superconductor Inductor Coils x2"],
        },
        "spawns": [
            {
                "archetype": "LINE_WRAITH",
                "count": 3,
                "hp": 38,
                "ac": 14,
                "dt": "3 (Dielectric Plasma Sheath — Halves non-magical kinetic damage)",
                "dt_int": 3,
                "atk": "+6 to hit",
                "dmg": "1d10+3 Lightning (8 dmg)",
                "role": "Substation Siphoner & Aerial Arc Striker",
                "location": "Hovering 25 Feet Above Courtyard Infirmary Roof",
                "actions": [
                    {
                        "name": "50kV Arc Discharge",
                        "attack_bonus": "+6 to hit (Range 50 ft)",
                        "damage": "1d10+3 Lightning (8 dmg)",
                        "effect": "Arcs to 1 adjacent friendly unit for 1d6 secondary damage",
                    },
                    {
                        "name": "Substation Siphon",
                        "attack_bonus": "Automatic (Range 30 ft from Capacitor Tap)",
                        "damage": "Ward Drain",
                        "effect": "Deals 8% base siege damage (-6% Ward / -2% Integrity, healing Line-Wraith for 10 HP; Collapsed: -8% Integrity)",
                    },
                ],
                "cooldowns": "Substation Siphon: READY (1 Turn Channel)",
                "telegraph": "⚡ [CORONA DISCHARGE]: Violet plasma halo expands to 15-foot diameter above infirmary roof, ozone scent saturating air!",
                "vulnerabilities": "Grounded Ranged Physical (Hel-Typer copper ammunition deals +50% damage), Runic Algiz Barriers",
                "harvestable_loot": "1x 50kV Dielectric Core, 2x Vitreous Plasma Filaments, +200 BC, +100 XP",
            },
            {
                "archetype": "NULL_WASP",
                "count": 4,
                "hp": 20,
                "ac": 13,
                "dt": "2 (Aerodynamic Carbon Wings — Evasion +2 to melee DC)",
                "dt_int": 2,
                "atk": "+5 to hit",
                "dmg": "1d6+2 Piercing (5 dmg)",
                "role": "Anti-Caster Interceptor & Neural Harasser",
                "location": "Swooping 30 Feet Above Citadel Command Bunker",
                "actions": [
                    {
                        "name": "Neuro-Disruption Stinger",
                        "attack_bonus": "+5 to hit (Dive-Bomb)",
                        "damage": "1d6+2 Piercing (5 dmg)",
                        "effect": "DC 13 CON save or lose 1 Action next turn due to neural static",
                    },
                    {
                        "name": "Anti-Magic EMP Pulse",
                        "attack_bonus": "AoE 20-ft Burst",
                        "damage": "Mana / Shield Burn",
                        "effect": "Drains 10 MP from defenders in radius or reduces Ward Capacitor by 3%",
                    },
                ],
                "cooldowns": "EMP Pulse: ON COOLDOWN (1 Turn Remaining)",
                "telegraph": "⚠️ [DIVE VECTOR LOCK]: Wings buzzing at 12,000 RPM in a shrieking ultrasonic dive, stinger tip glowing viridian!",
                "vulnerabilities": "Area Spells, Ormundr Thermal-Shock Breath (instant grounding)",
                "harvestable_loot": "1x Bio-Mechanical Null Stinger, 2x Ultralight Carbon Wing Ribs, +120 BC, +60 XP",
            },
        ],
    },
    4: {
        "wave_number": 4,
        "title": "Wave 4: Elite Citadel Siege (Wall Assault)",
        "tactical_theme": "Colossal siege battering engine and arcane sappers smashing primary Belvidere Ave gates",
        "total_ehp": 197,
        "duration_bounds": [4, 6],
        "rewards": {
            "bc": 2000,
            "xp": 1000,
            "loot": ["Gold Sponsor Supply Crate", "Heavy Ley-Capacitor Core"],
        },
        "spawns": [
            {
                "archetype": "DREAD_BEHEMOTH",
                "count": 1,
                "hp": 95,
                "ac": 15,
                "dt": "3 (Ablative Slag-Crust & Dense Exoskeleton)",
                "dt_int": 3,
                "break_gauge": 100,
                "is_staggered": False,
                "atk": "+7 to hit",
                "dmg": "2d8+4 Bludgeoning/Force (13 dmg)",
                "role": "Locomotive Gate-Crusher & Heavy Artillery Platform",
                "location": "Main Citadel Gate Approach (30 Feet Outside Gate)",
                "actions": [
                    {
                        "name": "Hydraulic Battering Ram",
                        "attack_bonus": "+7 to hit",
                        "damage": "2d8+4 Bludgeoning/Force (13 dmg)",
                        "effect": "Knockback 20 ft and DC 14 STR save vs Stun (deals 25 damage to Fort Gates)",
                    },
                    {
                        "name": "Dorsal Siege Mortar",
                        "attack_bonus": "+5 to hit (Range 120 ft)",
                        "damage": "2d10 Fire/Force (15 dmg)",
                        "effect": "Deals 20% base siege damage on direct hit (-15% Ward / -5% Integrity; Collapsed: -20% Integrity)",
                    },
                    {
                        "name": "Earth-Tremor Stomp",
                        "attack_bonus": "AoE 30-ft radius",
                        "damage": "2d6+2 Bludgeoning",
                        "effect": "DC 13 DEX save or fall Prone",
                    },
                ],
                "cooldowns": "Dorsal Siege Mortar: READY",
                "telegraph": "⚡ [SEISMIC SIEGE CHARGE]: Lowering hydraulic battering horn, locomotive steam venting as tracks charge Main Gate!",
                "vulnerabilities": "100-pt Break Stagger (Takes 35 Break Dmg from Heavy Weapons, 50 on Crit; Stagger opens +50 True Damage Finisher), Fulcrum Rip",
                "harvestable_loot": "1x Masterwork Dread-Carapace Plate, 1x Hydraulic Siege Piston Core, +400 BC, +300 XP",
            },
            {
                "archetype": "ARCANE_SAPPER",
                "count": 3,
                "hp": 34,
                "ac": 13,
                "dt": "2 (Arcane Conduit Mail)",
                "dt_int": 2,
                "atk": "+5 to hit",
                "dmg": "1d10+2 Piercing/Arcane (7 dmg)",
                "role": "Ward Inverter & Defensive Disrupter",
                "location": "Flanking Behemoth's Treads (20 Feet from Gate)",
                "actions": [
                    {
                        "name": "Runic Arc-Pike",
                        "attack_bonus": "+5 to hit",
                        "damage": "1d10+2 Piercing/Arcane (7 dmg)",
                        "effect": "Bypasses 2 points of target DT",
                    },
                    {
                        "name": "Drive Ward-Inversion Spike",
                        "attack_bonus": "Ground Action (1 Turn)",
                        "damage": "Ley-Disruption",
                        "effect": "Drives inverted cold-iron spike into courtyard ley-line; while active, prevents Ward from absorbing damage and drains 6% Ward/turn",
                    },
                    {
                        "name": "Aegis Projection Field",
                        "attack_bonus": "Passive Aura (15-ft range)",
                        "damage": "Buff",
                        "effect": "Grants +1 DT to Dread-Carapace Behemoth while within 15 ft",
                    },
                ],
                "cooldowns": "Ward-Inversion Spike: READY",
                "telegraph": "⚠️ [WARD-SPIKE HAMMERING]: Sapper hoists cold-iron runic spike over cracked ley-conduit, heavy sledge raised!",
                "vulnerabilities": "Flank Ambush, Disruptive Spells",
                "harvestable_loot": "1x Inverted Cold-Iron Ward Spike, 1x Arcane Conduit Capacitor, +150 BC, +90 XP",
            },
        ],
    },
    5: {
        "wave_number": 5,
        "title": "Wave 5: Apex Boss Encounter — Malakor the Detangled Archon",
        "tactical_theme": "Sovereign Quarantine Overlord assault with 300 HP and 3-Phase Break Gauge",
        "total_ehp": 300,
        "duration_bounds": [6, 9],
        "rewards": {
            "bc": 5000,
            "xp": 2500,
            "relic": "[LA-01] Aegis of the Detangled Archon",
        },
        "spawns": [],
    },
}

LA_01_AEGIS_ARCHON: Dict[str, Any] = {
    "id": "relic_la_01_aegis_detangled_archon",
    "name": "[LA-01] Aegis of the Detangled Archon",
    "slot": "Relic Accessory (1-of-1 Last Attack Boss Drop | Level 5 Masterwork +5)",
    "tier": "Tier 3 Legendary Relic",
    "rarity": "[LA-Unique]",
    "category": "Shield / Ward Focus",
    "description": (
        "Forged from the shattered tesseract sternum and stabilized reality-lattice of Malakor, "
        "the Sovereign Quarantine Overlord. The degaussed code within does not bind reality—"
        "it liberates the bearer from Cardinal constraint."
    ),
    "stats": (
        "Base DT +3 | +3 to all Saving Throws & Tenacity | +15% Max Ward Capacitor | "
        "2d6 True Damage on Crits/Heavy Strikes | Passive Aura: -2 Enemy DT within 30 ft | "
        "1x/Encounter Reaction: 40 Break Dmg Retaliation"
    ),
    "passive_resonance": {
        "armor_dt_bonus": 3,
        "saving_throw_bonus": 3,
        "ward_capacitor_bonus_pct": 15,
        "true_impulse_damage": "2d6 True Damage on Crits or Heavy Strikes",
        "passive_aura": "-2 Target Enemy DT within 30 ft",
        "encounter_reaction": "1x/Encounter Stagger Reaction (Inflicts 40 Break Dmg to Charging Bosses)",
    },
    "bindrune_compatibility": [
        "Bindrune #1 (Víðarr's Immovable Carapace Ward)",
        "Bindrune #4 ('The Juggernaut War-Rig')",
        "Algiz-Shield Wards",
    ],
    "durability": "150/150 Eternal Relic (Non-Degrading / Indestructible)",
    "market_value_bc": 50000,
    "provenance": {
        "boss_slain": "Malakor the Detangled Archon",
        "location": "100 Belvidere Ave Slag-Citadel Courtyard (Sector 0)",
        "timestamp": "2026-10-25T19:32:50 EST",
        "slayer": "Jarl Banki (Brett Marrus)",
        "unique_serial": "LA-01-ARCHON-07882",
    },
    "unique": True,
}


def get_fort_baseline_defense() -> Dict[str, Any]:
    """Returns a deep copy of canonical Fort Defense baseline metrics."""
    return copy.deepcopy(FORT_BASELINE_DEFENSE)


def sync_fort_defense_metrics(fort: Dict[str, Any]) -> Dict[str, Any]:
    """
    Synchronizes aliases and clamps integrity and ward values:
      - citadel_integrity_pct == structural_integrity_pct == structural_integrity
      - ward_charge_pct == ward_capacity_pct == ward_capacitor
    """
    si = fort.get("structural_integrity")
    sip = fort.get("structural_integrity_pct")
    cip = fort.get("citadel_integrity_pct")

    i_vals = [float(v) for v in (si, sip, cip) if v is not None]
    if not i_vals:
        cur_integ = 88.0
    elif len(set(i_vals)) == 1:
        cur_integ = i_vals[0]
    else:
        # Check if one was explicitly modified from baseline 88.0
        non_base = [float(v) for v in (si, cip, sip) if v is not None and float(v) != 88.0]
        if non_base:
            cur_integ = non_base[0]
        else:
            cur_integ = i_vals[0]

    wc = fort.get("ward_capacitor")
    wch = fort.get("ward_charge_pct")
    wcp = fort.get("ward_capacity_pct")

    w_vals = [float(v) for v in (wc, wch, wcp) if v is not None]
    if not w_vals:
        cur_ward = 94.0
    elif len(set(w_vals)) == 1:
        cur_ward = w_vals[0]
    else:
        # Check if one was explicitly modified from baseline 94.0
        non_base_w = [float(v) for v in (wc, wch, wcp) if v is not None and float(v) != 94.0]
        if non_base_w:
            cur_ward = non_base_w[0]
        else:
            cur_ward = w_vals[0]

    cur_integ = max(0.0, min(100.0, round(cur_integ, 2)))
    cur_ward = max(0.0, min(100.0, round(cur_ward, 2)))

    fort["structural_integrity_pct"] = cur_integ
    fort["citadel_integrity_pct"] = cur_integ
    fort["structural_integrity"] = cur_integ

    fort["ward_capacity_pct"] = cur_ward
    fort["ward_charge_pct"] = cur_ward
    fort["ward_capacitor"] = cur_ward

    fort.setdefault("citadel_name", "100 Belvidere Ave Slag-Citadel")
    fort.setdefault("name", fort["citadel_name"])
    fort.setdefault("defense_rating", 78)
    fort.setdefault("garrison_morale", 94)
    fort.setdefault("protected_civilians", 110)
    fort.setdefault("slag_scrap", 120)
    fort.setdefault("runic_flux", 45)
    fort.setdefault("active_dome", "Tier-2.5 Slag-Bedrock Dome (Base DT 12, +2 DT Courtyard Aura)")
    fort.setdefault("garrison_count", 126)
    fort.setdefault("evacuation_status", "PROTOCOL_ALPHA_IN_PROGRESS")
    fort.setdefault("acoustic_seismic_grid_active", False)
    fort.setdefault("gear_tuning_active", False)
    fort.setdefault("courtyard_breached", cur_integ < 50.0)
    fort.setdefault("citadel_collapsed", cur_integ <= 0.0)
    fort.setdefault("tactical_advantages", [])

    return fort


def _sync_fort_ref(world_state: Dict[str, Any]) -> Dict[str, Any]:
    """Ensures world_state['fort_state'] and world_state['fort_citadel'] both exist and reference the synchronized fort."""
    if "fort_citadel" in world_state:
        fort = world_state["fort_citadel"]
    elif "fort_state" in world_state:
        fort = world_state["fort_state"]
    else:
        fort = get_fort_baseline_defense()
        world_state["fort_citadel"] = fort

    sync_fort_defense_metrics(fort)
    world_state["fort_citadel"] = fort
    world_state["fort_state"] = fort
    return fort


def get_prep_countdown_status(world_state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Returns complete countdown status, current protocol metadata, and synchronized fort defense stats.
    """
    fort = _sync_fort_ref(world_state)
    event_active = bool(world_state.get("event_active", False))
    event_phase = str(world_state.get("event_phase", "PRE_EVENT"))
    rem_sec = max(0.0, float(world_state.get("prep_time_remaining_seconds", 0.0)))

    if rem_sec > 8100.0:
        current_protocol = "PROTOCOL_ALPHA"
    elif rem_sec > 5400.0:
        current_protocol = "PROTOCOL_BETA"
    elif rem_sec > 2700.0:
        current_protocol = "PROTOCOL_GAMMA"
    elif rem_sec > 0.0:
        current_protocol = "PROTOCOL_DELTA"
    else:
        current_protocol = "PREP_COMPLETED"

    proto_info = PROTOCOL_PHASES.get(current_protocol, {
        "title": "Preparation Countdown Concluded",
        "time_window": "T-0m",
        "description": "Monster assault wave currently active at fort perimeter.",
        "start_seconds": 0,
        "end_seconds": 0,
    })

    if current_protocol in PROTOCOL_PHASES:
        p_start = proto_info["start_seconds"]
        p_end = proto_info["end_seconds"]
        p_window = p_start - p_end
        p_elapsed = p_start - rem_sec
        proto_prog = round(max(0.0, min(100.0, (p_elapsed / p_window) * 100.0)), 1)
    else:
        proto_prog = 100.0

    total_prog = round(max(0.0, min(100.0, ((TOTAL_PREP_SECONDS - rem_sec) / TOTAL_PREP_SECONDS) * 100.0)), 1)

    total_sec = int(rem_sec)
    hh = total_sec // 3600
    mm = (total_sec % 3600) // 60
    ss = total_sec % 60

    return {
        "event_active": event_active,
        "event_phase": event_phase,
        "prep_time_remaining_seconds": rem_sec,
        "prep_time_remaining_minutes": round(rem_sec / 60.0, 1),
        "prep_time_formatted": f"{hh:02d}:{mm:02d}:{ss:02d}",
        "current_protocol": current_protocol,
        "protocol_title": proto_info["title"],
        "protocol_time_window": proto_info["time_window"],
        "protocol_description": proto_info["description"],
        "protocol_progress_pct": proto_prog,
        "total_prep_progress_pct": total_prog,
        "fort_defense": copy.deepcopy(fort),
        "available_activities": list(PREPARATION_ACTIVITIES.keys()),
        "phase_transition_ready": rem_sec <= 0.0,
    }


def advance_event_timer(
    world_state: Dict[str, Any],
    elapsed_seconds: float,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """
    Advances preparation countdown timer by elapsed_seconds.
    Emits protocol transition notifications when passing 8100s, 5400s, and 2700s.
    Auto-transitions event_phase to ASSAULT_WAVE_1, current_wave = 1, wave_active = True when timer reaches 0s.
    """
    w_updated = copy.deepcopy(world_state)
    fort = _sync_fort_ref(w_updated)
    notifications: List[Dict[str, Any]] = []

    elapsed = max(0.0, float(elapsed_seconds))
    prior_rem = float(w_updated.get("prep_time_remaining_seconds", TOTAL_PREP_SECONDS))
    new_rem = max(0.0, prior_rem - elapsed)
    w_updated["prep_time_remaining_seconds"] = new_rem

    # Protocol transition checks
    if prior_rem > 8100.0 and new_rem <= 8100.0 and new_rem > 0:
        proto_data = generate_deterministic_event_fallback("PROTOCOL_BETA", world_state=w_updated)
        notifications.append({
            "type": "PROTOCOL_TRANSITION",
            "protocol": "PROTOCOL_BETA",
            "message": "Protocol Beta Initiated: Positioning Mack Anthem #1 & #2 V-hull barricades and calibrating Ley-Turrets.",
            "narrative_execution": proto_data["narrative_execution"],
            "announcer_commentary": proto_data["announcer_commentary"],
        })
    if prior_rem > 5400.0 and new_rem <= 5400.0 and new_rem > 0:
        proto_data = generate_deterministic_event_fallback("PROTOCOL_GAMMA", world_state=w_updated)
        notifications.append({
            "type": "PROTOCOL_TRANSITION",
            "protocol": "PROTOCOL_GAMMA",
            "message": "Protocol Gamma Initiated: Dvergr Hydraulic Armor-Press active; forge tuning and Ormundr slag feeding.",
            "narrative_execution": proto_data["narrative_execution"],
            "announcer_commentary": proto_data["announcer_commentary"],
        })
    if prior_rem > 2700.0 and new_rem <= 2700.0 and new_rem > 0:
        proto_data = generate_deterministic_event_fallback("PROTOCOL_DELTA", world_state=w_updated)
        notifications.append({
            "type": "PROTOCOL_TRANSITION",
            "protocol": "PROTOCOL_DELTA",
            "message": "Protocol Delta Initiated: Shabbecong Creek recon sorties and 3-tier perimeter kill-zones staged.",
            "narrative_execution": proto_data["narrative_execution"],
            "announcer_commentary": proto_data["announcer_commentary"],
        })

    # Countdown zero transition
    if new_rem <= 0.0 and prior_rem > 0.0:
        w_updated["prep_time_remaining_seconds"] = 0.0
        w_updated["event_phase"] = "ASSAULT_WAVE_1"
        w_updated["current_wave"] = 1
        w_updated["wave_active"] = True
        wave_data = generate_deterministic_event_fallback("WAVE_1_START", wave_number=1, world_state=w_updated)
        notifications.append({
            "type": "PHASE_TRANSITION",
            "event": "PREPARATION_COUNTDOWN_EXPIRED_WAVE_1_START",
            "event_phase": "ASSAULT_WAVE_1",
            "current_wave": 1,
            "message": "⚠️ [PREPARATION COUNTDOWN EXPIRED]: Culvert seismic grid triggered! Wave 1 scouting swarms are breaching perimeter kill-zones!",
            "narrative_execution": wave_data["narrative_execution"],
            "announcer_commentary": wave_data["announcer_commentary"],
        })
    elif new_rem <= 0.0:
        w_updated["prep_time_remaining_seconds"] = 0.0
        if w_updated.get("event_phase") == "THREE_HOUR_PREP":
            w_updated["event_phase"] = "ASSAULT_WAVE_1"
            w_updated["current_wave"] = 1
            w_updated["wave_active"] = True

    return w_updated, notifications


def advance_event_turns(
    world_state: Dict[str, Any],
    turns: int = 1,
    seconds_per_turn: float = 300.0,
) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """Advances preparation timer by simulated exploration turns (default 300s = 5 min / turn)."""
    elapsed = max(0, int(turns)) * max(0.0, float(seconds_per_turn))
    return advance_event_timer(world_state, elapsed)


def execute_fort_preparation_activity(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    activity_key: str,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """
    Executes one of five Fort Preparation activities:
      - SCAVENGE_PERIMETER: 30m (1800s), -15 STA -> +30 Scrap, +12 Flux, +1 Morale
      - TUNE_WARD: 30m (1800s), -12 MP, -15 Flux -> +6.0% Ward, +2 Defense, +1 Morale
      - REINFORCE_SLAG_WALL: 45m (2700s), -20 STA, -25 Scrap -> +6.0% Integrity, +3 Defense, +2 Morale
      - SCOUT_APPROACHES: 30m (1800s), -10 STA -> +1 Defense, +1 Morale, activates seismic grid (+2 Initiative Wave 1)
      - EQUIP_TUNE_GEAR: 45m (2700s), -10 STA, -8 MP, -10 Scrap, -10 Flux -> +1 Defense, +4 Morale, tops Ormundr Blood-MP to 22/22, +1 Temp DT
    Automatically decrements prep countdown by activity duration.
    """
    key_clean = activity_key.upper().strip()
    alias_map = {
        "SCAVENGE_FORT_PERIMETER": "SCAVENGE_PERIMETER",
        "TUNE_LEY_LINE_WARD": "TUNE_WARD",
        "REINFORCE_OUTER_SLAG_WALL": "REINFORCE_SLAG_WALL",
        "EQUIP_AND_TUNE_GEAR": "EQUIP_TUNE_GEAR",
    }
    canonical_key = alias_map.get(key_clean, key_clean)

    if canonical_key not in PREPARATION_ACTIVITIES:
        raise ValueError(f"Unknown fort preparation activity '{activity_key}'. Valid: {list(PREPARATION_ACTIVITIES.keys())}")

    act = PREPARATION_ACTIVITIES[canonical_key]
    char_copy = copy.deepcopy(character)
    w_copy = copy.deepcopy(world_state)
    fort = _sync_fort_ref(w_copy)

    # Check phase
    rem_sec = float(w_copy.get("prep_time_remaining_seconds", 0.0))
    if rem_sec <= 0.0:
        raise ValueError("Cannot execute preparation activity: Preparation Countdown has expired (0s remaining).")

    res = char_copy.setdefault("resources", {})
    cur_sta = res.get("sta_current", 140)
    cur_mp = res.get("mp_current", 49)
    cur_scrap = fort.get("slag_scrap", 120)
    cur_flux = fort.get("runic_flux", 45)

    sta_cost = act["sta_cost"]
    mp_cost = act["mp_cost"]
    scrap_cost = act["scrap_cost"]
    flux_cost = act["flux_cost"]

    # Resource validations
    if cur_sta < sta_cost:
        raise ValueError(f"Insufficient Stamina for {act['title']} (requires {sta_cost} STA, has {cur_sta})")
    if cur_mp < mp_cost:
        raise ValueError(f"Insufficient MP for {act['title']} (requires {mp_cost} MP, has {cur_mp})")
    if cur_scrap < scrap_cost:
        raise ValueError(f"Insufficient Slag Scrap for {act['title']} (requires {scrap_cost} Scrap, has {cur_scrap})")
    if cur_flux < flux_cost:
        raise ValueError(f"Insufficient Runic Flux for {act['title']} (requires {flux_cost} Flux, has {cur_flux})")

    # Apply character deductions
    res["sta_current"] = cur_sta - sta_cost
    res["mp_current"] = cur_mp - mp_cost

    # Apply fort deductions & yields
    fort["slag_scrap"] = cur_scrap - scrap_cost + act["scrap_yield"]
    fort["runic_flux"] = cur_flux - flux_cost + act["flux_yield"]

    if act.get("integrity_yield", 0.0) > 0:
        new_i = min(100.0, round(float(fort["structural_integrity"]) + act["integrity_yield"], 2))
        fort["structural_integrity"] = new_i
        fort["structural_integrity_pct"] = new_i
        fort["citadel_integrity_pct"] = new_i
    if act.get("ward_yield", 0.0) > 0:
        new_w = min(100.0, round(float(fort["ward_capacitor"]) + act["ward_yield"], 2))
        fort["ward_capacitor"] = new_w
        fort["ward_capacity_pct"] = new_w
        fort["ward_charge_pct"] = new_w

    fort["defense_rating"] = int(fort.get("defense_rating", 78)) + act["defense_yield"]
    fort["garrison_morale"] = min(100, int(fort.get("garrison_morale", 94)) + act["morale_yield"])

    # Specific flags
    tactical_perks: List[str] = []
    if act.get("tactical_flag"):
        fort[act["tactical_flag"]] = True
        tactical_perks.append(act.get("tactical_benefit", "Tactical grid active"))
        fort.setdefault("tactical_advantages", []).append(act["tactical_flag"])

    if act.get("gear_tuning_flag"):
        fort[act["gear_tuning_flag"]] = True
        fort.setdefault("tactical_advantages", []).append(act["gear_tuning_flag"])

    if act.get("refill_ormundr_blood_mp"):
        res["ormundr_blood_mp_current"] = res.get("ormundr_blood_mp_max", 22)
        tactical_perks.append("Ormundr Blood-MP topped to 22/22")

    if act.get("player_temp_dt"):
        char_copy.setdefault("detangled_resonance", {})["player_temp_dt"] = act["player_temp_dt"]
        tactical_perks.append(f"+{act['player_temp_dt']} Temporary DT from gear tuning")

    sync_fort_defense_metrics(fort)

    # Advance timer
    updated_world, timer_notifications = advance_event_timer(w_copy, act["duration_seconds"])

    activity_report = {
        "activity_key": canonical_key,
        "title": act["title"],
        "duration_seconds": act["duration_seconds"],
        "sta_spent": sta_cost,
        "mp_spent": mp_cost,
        "scrap_spent": scrap_cost,
        "flux_spent": flux_cost,
        "scrap_gained": act["scrap_yield"],
        "flux_gained": act["flux_yield"],
        "integrity_gained": act["integrity_yield"],
        "ward_gained": act["ward_yield"],
        "defense_gained": act["defense_yield"],
        "morale_gained": act["morale_yield"],
        "new_integrity": fort["structural_integrity"],
        "new_ward": fort["ward_capacitor"],
        "new_defense_rating": fort["defense_rating"],
        "new_morale": fort["garrison_morale"],
        "tactical_perks": tactical_perks,
        "timer_notifications": timer_notifications,
        "time_remaining_seconds": updated_world["prep_time_remaining_seconds"],
        "fort_defense": fort,
    }

    prep_narrative = generate_deterministic_event_fallback(
        event_context_or_phase=f"FORT_PREP_ACTIVITY_{canonical_key}",
        character=char_copy,
        world_state=updated_world,
        activity_key=canonical_key,
    )
    activity_report["narrative_execution"] = prep_narrative["narrative_execution"]
    activity_report["announcer_commentary"] = prep_narrative["announcer_commentary"]
    activity_report["next_threat_telegraph"] = prep_narrative["next_threat_telegraph"]

    return char_copy, updated_world, activity_report


def apply_fort_siege_damage(
    fort_citadel: Dict[str, Any],
    base_siege_damage: float = 0.0,
    **kwargs: Any,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Applies siege damage to fort in accordance with Table 6.2 and the strict Shield Absorption Law:
      - Active Ward (Ward > 0%): Absorbs 75%, 25% penetrates to Structural Integrity.
      - Partial Ward: Absorbs remaining ward to 0%, unabsorbed remainder spills over to Integrity.
      - Collapsed Ward (Ward == 0%): 100% damage impacts Integrity; -10% Garrison Morale penalty.
      - Clamps values between 0.0% and 100.0%.
      - Flags Courtyard Breach (<50% Integrity) and Citadel Collapse (<=0% Integrity).
    """
    fort = copy.deepcopy(fort_citadel)
    sync_fort_defense_metrics(fort)

    eff_base = kwargs.get("base_damage", base_siege_damage)
    base_dmg = max(0.0, float(eff_base))
    cur_w = float(fort["ward_capacitor"])
    cur_i = float(fort["structural_integrity"])
    initial_shield_active = cur_w > 0.0

    ward_absorbed = 0.0
    integ_penetrated = 0.0
    spillover = 0.0
    cascades: List[str] = []

    if initial_shield_active:
        if base_dmg == 1.0:
            target_w = 1.0
            target_i = 0.0
        else:
            target_w = float(round(base_dmg * 0.75, 2))
            target_i = float(round(base_dmg * 0.25, 2))

        if cur_w >= target_w:
            ward_absorbed = target_w
            integ_penetrated = target_i
            new_w = round(cur_w - ward_absorbed, 2)
            new_i = round(cur_i - integ_penetrated, 2)
        else:
            ward_absorbed = cur_w
            spillover = round(target_w - cur_w, 2)
            new_w = 0.0
            integ_penetrated = round(target_i + spillover, 2)
            new_i = round(cur_i - integ_penetrated, 2)
            cascades.append("⚡ [SHIELD BREACH COLLAPSE]: Ward Capacitor drained to 0%! Remaining siege energy spilled over into masonry!")
    else:
        ward_absorbed = 0.0
        integ_penetrated = round(base_dmg, 2)
        new_w = 0.0
        new_i = round(cur_i - integ_penetrated, 2)
        fort["garrison_morale"] = max(0, int(fort.get("garrison_morale", 94)) - 10)
        cascades.append("⚠️ [SHIELD OFFLINE PENALTY]: Citadel unshielded; 100% of siege damage impacted walls directly! Garrison Morale -10%.")

    new_w = max(0.0, round(new_w, 2))
    new_i = max(0.0, round(new_i, 2))

    if new_i < 50.0 and cur_i >= 50.0:
        fort["defense_rating"] = max(0, int(fort.get("defense_rating", 78)) - 5)
        fort["courtyard_breached"] = True
        cascades.append("⚠️ [COURTYARD BREACH]: Structural Integrity dropped below 50%! Outer barricade breached (-5 Citadel Defense).")

    if new_i <= 0.0:
        fort["citadel_collapsed"] = True
        cascades.append("💥 [CITADEL CORE COLLAPSE]: Structural Integrity reached 0.0%! The Slag-Citadel has fallen. TOTAL MISSION DEFEAT.")

    fort["ward_capacitor"] = new_w
    fort["ward_capacity_pct"] = new_w
    fort["ward_charge_pct"] = new_w
    fort["structural_integrity"] = new_i
    fort["structural_integrity_pct"] = new_i
    fort["citadel_integrity_pct"] = new_i

    breakdown = {
        "base_damage": base_dmg,
        "shield_active_prior": initial_shield_active,
        "ward_absorbed": ward_absorbed,
        "integrity_penetrated": integ_penetrated,
        "spillover_damage": spillover,
        "pre_ward": cur_w,
        "post_ward": new_w,
        "pre_integrity": cur_i,
        "post_integrity": new_i,
        "cascades": cascades,
        "courtyard_breached": bool(fort.get("courtyard_breached", False)),
        "citadel_collapsed": bool(fort.get("citadel_collapsed", False)),
        "catastrophe_triggered": bool(new_i <= 0.0 or fort.get("citadel_collapsed", False)),
    }

    return fort, breakdown


def execute_emergency_fort_action(
    arg1: Dict[str, Any],
    arg2: Any,
    action_key: Optional[str] = None,
) -> Any:
    """
    Executes an emergency garrison intervention during fort assault:
      - OVERCHARGE_WARD: 15 Runic Flux -> +8% Ward, +2 Defense Rating
      - PATCH_SLAG_MASONRY: 25 Slag Scrap -> +6% Structural Integrity
      - POHATCONG_AMBUSH_PATROL: 30 Slag Scrap -> -20% minion pressure
      - SUBSTATION_CAPACITOR_SURGE: Consumes 10% Ward -> 30 Lightning AoE (DC 14 STR save vs Stun, 1x/assault)
    Supports both signatures:
      execute_emergency_fort_action(character, fort_citadel, action_key) -> (char, fort, msg)
      execute_emergency_fort_action(fort_citadel, action_key) -> (fort, report)
    """
    if action_key is None:
        char_copy: Dict[str, Any] = {}
        fort = copy.deepcopy(arg1)
        act_key = str(arg2)
        two_arg = True
    else:
        char_copy = copy.deepcopy(arg1)
        fort = copy.deepcopy(arg2)
        act_key = str(action_key)
        two_arg = False

    sync_fort_defense_metrics(fort)
    act_upper = act_key.upper().strip()

    if act_upper in ("OVERCHARGE_WARD", "OVERCHARGE_WARD_CAPACITOR"):
        cost_flux = 15
        if fort.get("runic_flux", 0) < cost_flux:
            raise ValueError(f"Insufficient Runic Flux (requires {cost_flux}, has {fort.get('runic_flux', 0)})")
        fort["runic_flux"] -= cost_flux
        cur_w = fort["ward_capacitor"]
        new_w = min(100.0, round(cur_w + 8.0, 2))
        fort["ward_capacitor"] = new_w
        fort["ward_capacity_pct"] = new_w
        fort["ward_charge_pct"] = new_w
        fort["defense_rating"] = int(fort.get("defense_rating", 78)) + 2
        msg = f"Overcharged Ward Capacitor (+8% Ward -> {new_w}%, +2 Defense Rating -> {fort['defense_rating']})."
        if two_arg:
            return fort, {"flux_spent": cost_flux, "ward_added": 8.0, "message": msg}
        return char_copy, fort, msg

    elif act_upper in ("PATCH_SLAG_MASONRY", "PATCH_MASONRY"):
        cost_scrap = 25
        if fort.get("slag_scrap", 0) < cost_scrap:
            raise ValueError(f"Insufficient Slag Scrap (requires {cost_scrap}, has {fort.get('slag_scrap', 0)})")
        fort["slag_scrap"] -= cost_scrap
        cur_i = fort["structural_integrity"]
        new_i = min(100.0, round(cur_i + 6.0, 2))
        fort["structural_integrity"] = new_i
        fort["structural_integrity_pct"] = new_i
        fort["citadel_integrity_pct"] = new_i
        msg = f"Patched Slag Masonry (+6% Structural Integrity -> {new_i}%)."
        if two_arg:
            return fort, {"scrap_spent": cost_scrap, "integrity_added": 6.0, "message": msg}
        return char_copy, fort, msg

    elif act_upper in ("POHATCONG_AMBUSH_PATROL", "DEPLOY_AMBUSH"):
        cost_scrap = 30
        if fort.get("slag_scrap", 0) < cost_scrap:
            raise ValueError(f"Insufficient Slag Scrap (requires {cost_scrap}, has {fort.get('slag_scrap', 0)})")
        fort["slag_scrap"] -= cost_scrap
        fort.setdefault("tactical_advantages", []).append("POHATCONG_AMBUSH_PATROL")
        msg = "Deployed Pohatcong Ambush Patrol claymores along ridge (-20% minion pressure)."
        if two_arg:
            return fort, {"scrap_spent": cost_scrap, "message": msg}
        return char_copy, fort, msg

    elif act_upper in ("SUBSTATION_CAPACITOR_SURGE", "SUBSTATION_SURGE"):
        if fort["ward_capacitor"] < 10.0:
            raise ValueError("Insufficient Ward Capacitor for Substation Surge (requires 10% Ward).")
        if fort.get("substation_surge_used", False):
            raise ValueError("Substation Capacitor Surge already expended this assault.")
        fort["ward_capacitor"] = round(fort["ward_capacitor"] - 10.0, 2)
        fort["ward_capacity_pct"] = fort["ward_capacitor"]
        fort["ward_charge_pct"] = fort["ward_capacitor"]
        fort["substation_surge_used"] = True
        msg = "Discharged Substation Capacitor Surge! 30 Lightning Damage dealt to all courtyard hostiles (DC 14 STR save vs Stun)."
        if two_arg:
            return fort, {"ward_spent": 10.0, "message": msg}
        return char_copy, fort, msg

    else:
        raise ValueError(f"Unknown fort emergency action '{act_key}'. Valid: OVERCHARGE_WARD, PATCH_SLAG_MASONRY, POHATCONG_AMBUSH_PATROL, SUBSTATION_CAPACITOR_SURGE.")


def apply_fort_repair_action(
    world_state: Dict[str, Any],
    action_name: str,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Wrapper executing fort repairs directly on world_state.
    """
    w_copy = copy.deepcopy(world_state)
    fort = _sync_fort_ref(w_copy)
    dummy_char = {"resources": {}}

    try:
        _, updated_fort, msg = execute_emergency_fort_action(dummy_char, fort, action_name)
        w_copy["fort_citadel"] = updated_fort
        w_copy["fort_state"] = updated_fort
        report = {
            "success": True,
            "action": action_name,
            "message": msg,
            "new_ward": updated_fort["ward_capacitor"],
            "new_integrity": updated_fort["structural_integrity"],
            "defense_rating": updated_fort.get("defense_rating", 78),
        }
        return w_copy, report
    except ValueError as err:
        return world_state, {"success": False, "reason": str(err)}


def get_fort_wave_assault_state(world_state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Returns an aggregated tactical overview of the ongoing wave assault and fort condition.
    """
    fort = _sync_fort_ref(world_state)
    curr_wave = int(world_state.get("current_wave", 0))
    wave_active = bool(world_state.get("wave_active", False))
    enemies = world_state.get("enemy_subagents", [])
    active_enemies = [e for e in enemies if e.get("active", True)]

    return {
        "event_active": bool(world_state.get("event_active", False)),
        "event_phase": str(world_state.get("event_phase", "PRE_EVENT")),
        "prep_time_remaining_seconds": float(world_state.get("prep_time_remaining_seconds", 0.0)),
        "current_wave": curr_wave,
        "wave_active": wave_active,
        "active_enemy_count": len(active_enemies),
        "total_enemy_count": len(enemies),
        "fort_integrity": fort["structural_integrity"],
        "fort_defense": fort,
        "enemies": enemies,
        "fort_metrics": {
            "structural_integrity": fort["structural_integrity"],
            "ward_capacitor": fort["ward_capacitor"],
            "defense_rating": fort.get("defense_rating", 78),
            "garrison_morale": fort.get("garrison_morale", 94),
            "slag_scrap": fort.get("slag_scrap", 120),
            "runic_flux": fort.get("runic_flux", 45),
            "shield_status": "ACTIVE" if fort["ward_capacitor"] > 0 else "COLLAPSED",
        },
    }


def spawn_event_wave(
    wave_number: int,
    fort_state: Optional[Dict[str, Any]] = None,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """
    Spawns the exact enemy list and metadata envelope for a specified wave number (1 to 5).
    Calibrated specifically for Level 5 defenders at 100 Belvidere Ave Slag-Citadel.
    """
    if wave_number not in (1, 2, 3, 4, 5):
        raise ValueError(f"Invalid wave_number {wave_number}. Expected integer between 1 and 5.")

    if wave_number == 5:
        malakor = spawn_malakor_boss()
        metadata = {
            "wave_number": 5,
            "title": "Wave 5: Apex Boss Encounter — Malakor the Detangled Archon",
            "tactical_theme": "Sovereign Quarantine Overlord assault with 300 HP and 3-Phase Break Gauge",
            "tactical_envelope": "Wave 5: Apex Boss Encounter — Malakor the Detangled Archon (Sovereign Quarantine Overlord assault with 300 HP and 3-Phase Break Gauge)",
            "total_ehp": 300,
            "duration_bounds": [6, 9],
            "enemy_count": 1,
            "rewards": {
                "bc": 5000,
                "xp": 2500,
                "relic": "[LA-01] Aegis of the Detangled Archon",
            },
            "fort_base_hit": TABLE_6_2_FORT_EROSION[5]["base_damage"],
        }
        return [malakor], metadata

    template = WAVE_TEMPLATES[wave_number]
    enemies: List[Dict[str, Any]] = []

    for sp in template["spawns"]:
        count = sp["count"]
        arch = sp["archetype"]
        for idx in range(1, count + 1):
            enemy_id = f"enemy_subagent_w{wave_number}_{arch.lower()}_{idx:02d}"
            name_label = f"[<Sy-ERR0R!> {sp['role'].split('&')[0].strip()} {idx:02d}]"

            if arch == "PHASE_VOLT_HOUND":
                name_label = f"[<Sy-ERR0R!> Phase-Volt Hound {'Alpha' if idx == 1 else 'Prowler'}]"
            elif arch == "DREAD_BEHEMOTH":
                name_label = "[<Sy-ERR0R!> Dread-Carapace Behemoth]"
                enemy_id = "enemy_subagent_dread_behemoth"
            elif arch == "ARC_STALKER":
                name_label = f"[<Sy-ERR0R!> Vanguard Arc-Stalker 0{idx}]"
            elif arch == "LINE_WRAITH":
                name_label = f"[<Sy-ERR0R!> JCP&L 50kV Line-Wraith 0{idx}]"
            elif arch == "SAPPER_DRONE":
                name_label = f"[<Sy-ERR0R!> Fort-Breaker Sapper Drone 0{idx}]"
            elif arch == "ARCANE_SAPPER":
                name_label = f"[<Sy-ERR0R!> Arcane Siege Sapper 0{idx}]"

            enm: Dict[str, Any] = {
                "id": enemy_id,
                "name": name_label,
                "category": sp.get("role", "Hostile Unit"),
                "tier": f"Wave {wave_number} Encounter",
                "encounter_rating": "Level 5 Equivalent",
                "hp": f"{sp['hp']}/{sp['hp']}",
                "hp_max": sp["hp"],
                "hp_current": sp["hp"],
                "ac": sp["ac"],
                "dt": sp["dt"],
                "dt_int": sp.get("dt_int", 1),
                "attack_bonus": sp["atk"],
                "damage": sp["dmg"],
                "location": sp["location"],
                "actions": copy.deepcopy(sp["actions"]),
                "cooldowns": sp["cooldowns"],
                "telegraph": sp["telegraph"],
                "vulnerabilities": sp["vulnerabilities"],
                "harvestable_loot": sp["harvestable_loot"],
                "active": True,
            }
            if "break_gauge" in sp:
                enm["break_gauge"] = sp["break_gauge"]
                enm["is_staggered"] = False
            enemies.append(enm)

    metadata = {
        "wave_number": wave_number,
        "title": template["title"],
        "tactical_theme": template["tactical_theme"],
        "tactical_envelope": f"{template['title']} — {template['tactical_theme']}",
        "total_ehp": template["total_ehp"],
        "duration_bounds": template["duration_bounds"],
        "enemy_count": len(enemies),
        "rewards": template["rewards"],
        "fort_base_hit": TABLE_6_2_FORT_EROSION[wave_number]["base_damage"],
    }

    wave_intro = generate_deterministic_event_fallback(
        event_context_or_phase=f"WAVE_{wave_number}_SPAWN_INTRO",
        wave_number=wave_number,
        world_state={"current_wave": wave_number, "fort_citadel": fort_state or {}},
    )
    metadata["narrative_intro"] = wave_intro["narrative_execution"]
    metadata["announcer_commentary"] = wave_intro["announcer_commentary"]
    metadata["next_threat_telegraph"] = wave_intro["next_threat_telegraph"]

    return enemies, metadata


def resolve_wave_fort_erosion(
    world_state: Dict[str, Any],
    wave_number: int,
    defender_performance: Optional[Dict[str, Any]] = None,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Resolves Fort Erosion for a completed or progressing wave in accordance with Table 6.2
    and the strict 75% Ward / 25% Integrity Shield Absorption Law.
    """
    if wave_number not in TABLE_6_2_FORT_EROSION:
        raise ValueError(f"Invalid wave_number {wave_number}. Expected 1 through 5.")

    w_copy = copy.deepcopy(world_state)
    fort = _sync_fort_ref(w_copy)
    table_entry = TABLE_6_2_FORT_EROSION[wave_number]

    base_dmg = float(table_entry["base_damage"])
    if defender_performance:
        if "custom_base_damage" in defender_performance:
            base_dmg = float(defender_performance["custom_base_damage"])
        elif "uncountered_siege_hits" in defender_performance:
            hits = int(defender_performance["uncountered_siege_hits"])
            base_dmg = base_dmg * max(1, hits)
        if "mitigation_pct" in defender_performance:
            mit = float(defender_performance["mitigation_pct"])
            base_dmg = max(0.0, base_dmg * (1.0 - mit))

    updated_fort, breakdown = apply_fort_siege_damage(fort, base_dmg)
    w_copy["fort_citadel"] = updated_fort
    w_copy["fort_state"] = updated_fort

    erosion_narr = generate_deterministic_event_fallback(
        event_context_or_phase=f"WAVE_{wave_number}_SIEGE_REPORT",
        wave_number=wave_number,
        world_state=w_copy,
    )

    report = {
        "wave_number": wave_number,
        "threat_name": table_entry["threat_name"],
        "table_consequence": table_entry["cascade"],
        "narrative_execution": erosion_narr["narrative_execution"],
        "announcer_commentary": erosion_narr["announcer_commentary"],
        **breakdown,
    }

    return w_copy, report


def spawn_malakor_boss() -> Dict[str, Any]:
    """
    Spawns Wave 5 Apex Boss: Malakor the Detangled Archon.
    Calibrated against authoritative reconciled Milestone 1 parameters:
    - 300 HP, AC 16.
    - 3-Phase Break Gauge:
      * Phase 1: 300 -> 200 HP, DT 6 (Runic Bulwark)
      * Phase 2: 200 -> 100 HP, DT 4 (Aetheric Core Exposed)
      * Phase 3: 100 -> 0 HP, DT 2 (Desperation Meltdown, 1.0x taken, 2.0x dealt)
    - 100-point Break Gauge (Clean: 25, Heavy: 35, Crit: 50).
    - Desperation Gate: Clamps Phase 2 burst damage at 100 HP.
    - Legendary Action threshold: HP <= 30.
    - QTE Finisher threshold: HP <= 15 or 0.
    - Guaranteed 1-of-1 LA-01 Relic drop.
    """
    return {
        "id": "enemy_subagent_malakor_archon",
        "name": "[<Sy-ERR0R! 3R0R1010> Malakor the Detangled Archon]",
        "title": "Sovereign Quarantine Overlord of Sector 0",
        "category": "Apex System Boss",
        "tier": "Tier 3 Apex (CR 6.0)",
        "encounter_rating": "Level 5 Apex",
        "hp": 300,
        "hp_max": 300,
        "hp_current": 300,
        "ac": 16,
        "dt": 6,
        "effective_dt": 6,
        "break_gauge": 100,
        "break_gauge_max": 100,
        "is_staggered": False,
        "stagger_turns_remaining": 0,
        "boss_phase": 1,
        "phase_title": "Phase 1: Runic Bulwark (300 -> 200 HP)",
        "phase_dt": {1: 6, 2: 4, 3: 2},
        "phase_thresholds": {1: (300, 200), 2: (200, 100), 3: (100, 0)},
        "damage_taken_multiplier": 1.0,
        "outgoing_damage_multiplier": 1.0,
        "phase_step_reaction_available": False,
        "meltdown_singularity_active": False,
        "legendary_action_triggered": False,
        "legendary_reaction_available": True,
        "qte_finisher_available": False,
        "qte_finisher_executed": False,
        "location": "100 Belvidere Ave Slag-Citadel Courtyard Gates",
        "actions": [
            {
                "name": "Cardinal Cleave",
                "attack_bonus": "+8 to hit",
                "damage": "2d10+4 Force/Slashing (15 dmg)",
                "effect": "180-degree frontal cone; deals half damage on glance",
            },
            {
                "name": "Sovereign Tether",
                "attack_bonus": "+7 to hit",
                "damage": "1d6 System Burn / turn",
                "effect": "Tethers 2 defenders (-10 ft movement; requires DC 14 STR or 20 dmg to sever)",
            },
        ],
        "telegraph": (
            "⚡ [TELEGRAPH // SOVEREIGN TETHER EXECUTION]: Malakor drives both fists into the courtyard "
            "pavement; high-voltage code-ribbons flare outward. Next turn, three 10-ft geysers of corrupted "
            "system plasma will erupt under defenders (3d8 Force, DC 14 Reflex for half)!"
        ),
        "vulnerabilities": "100-pt Break Stagger (Takes 25 Break Dmg from Clean Hits, 35 from Heavy, 50 on Crit), Fulcrum Rip (100% DT Bypass)",
        "harvestable_loot": "1x Fractured Sovereign Crown, 1x Detangled Archon-Matrix Core, +5,000 BC, +2,500 XP",
        "relic_drop": copy.deepcopy(LA_01_AEGIS_ARCHON),
        "active": True,
        "is_alive": True,
    }


def resolve_malakor_phase_transition(
    boss_state: Dict[str, Any],
    damage_taken: int,
    break_damage: int = 0,
    is_heavy: bool = False,
    is_crit: bool = False,
    is_true_damage: bool = False,
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Resolves combat damage intake, Break Gauge status, and Phase Transitions for Malakor.

    Mechanics:
    1. Effective DT application (bypassed if staggered or is_true_damage).
    2. Break Gauge reduction (25 clean, 35 heavy, 50 crit). Triggers 1-turn Stagger at 0.
    3. Desperation Gate: Clamps Phase 2 burst damage at 100 HP to prevent skipping Phase 3.
    4. Phase 1 (300 -> 200 HP, DT 6) -> Phase 2 (200 -> 100 HP, DT 4) -> Phase 3 (100 -> 0 HP, DT 2, 1.0x taken, 2.0x dealt).
    5. Legendary Action Threshold: Unlocks when HP <= 30.
    6. QTE Finisher Threshold: Unlocks when HP <= 15 or 0.
    """
    boss = copy.deepcopy(boss_state)
    prior_phase = boss.get("boss_phase", 1)
    prior_hp = boss.get("hp", 300)

    # 1. Effective DT
    if boss.get("is_staggered", False) or is_true_damage:
        eff_dt = 0
    else:
        eff_dt = boss.get("dt", 6)

    # 2. Net damage calculation
    if is_true_damage or boss.get("is_staggered", False):
        net_dmg = max(0, damage_taken)
    else:
        net_dmg = max(0, damage_taken - eff_dt)

    net_dmg = int(net_dmg * boss.get("damage_taken_multiplier", 1.0))

    # 3. Desperation Gate: Clamps Phase 2 damage at 100 HP
    if prior_phase == 2 and (prior_hp - net_dmg) < 100 and prior_hp > 100:
        net_dmg = prior_hp - 100

    new_hp = max(0, prior_hp - net_dmg)
    boss["hp"] = new_hp
    boss["hp_current"] = new_hp

    # 4. Break Gauge & Stagger Processing
    if break_damage == 0 and not is_true_damage:
        if is_crit:
            break_damage = 50
        elif is_heavy:
            break_damage = 35
        elif damage_taken > 0:
            break_damage = 25

    if not boss.get("is_staggered", False):
        boss["break_gauge"] = max(0, boss.get("break_gauge", 100) - break_damage)
        if boss["break_gauge"] <= 0:
            boss["is_staggered"] = True
            boss["stagger_turns_remaining"] = 1
            boss["effective_dt"] = 0

    # 5. Check Phase Transitions
    phase_transition_occurred = False
    transition_type = None

    if new_hp <= 100 and prior_phase < 3:
        boss["boss_phase"] = 3
        boss["phase_title"] = "Phase 3: Desperation Meltdown & Singularity (100 -> 0 HP)"
        boss["dt"] = 2
        boss["effective_dt"] = 0 if boss.get("is_staggered", False) else 2
        boss["damage_taken_multiplier"] = 1.0  # Standard 1.0x taken
        boss["outgoing_damage_multiplier"] = 2.0  # 2.0x dealt
        boss["meltdown_singularity_active"] = True
        boss["phase_step_reaction_available"] = False
        boss["break_gauge"] = 100
        boss["is_staggered"] = False
        boss["actions"] = [
            {
                "name": "Meltdown Nova Aura",
                "attack_bonus": "Auto (AoE 30-ft)",
                "damage": "1d8 Corrupted Energy",
                "effect": "Radiates corrupted system pulse at start of each turn",
            },
            {
                "name": "Detangled Extinction Flurry",
                "attack_bonus": "+8 to hit (4 strikes)",
                "damage": "1d10+3 per strike (avg 34 total dmg)",
                "effect": "Berserk rapid assault against nearest defenders",
            },
        ]
        boss["telegraph"] = (
            "⚡ [TELEGRAPH // DETANGLED EXTINCTION SINGULARITY]: Malakor collapses inward into a swirling "
            "vortex of black-and-gold code; 1 turn until total gravitational detonation (4d10 True Damage "
            "to Fort and all defenders)! FINISH HIM NOW!"
        )
        phase_transition_occurred = True
        transition_type = "PHASE_3_TRANSITION"

    elif new_hp <= 200 and prior_phase < 2 and new_hp > 100:
        boss["boss_phase"] = 2
        boss["phase_title"] = "Phase 2: Aetheric Core Exposed (200 -> 100 HP)"
        boss["dt"] = 4
        boss["effective_dt"] = 0 if boss.get("is_staggered", False) else 4
        boss["phase_step_reaction_available"] = True
        boss["break_gauge"] = 100
        boss["is_staggered"] = False
        boss["actions"] = [
            {
                "name": "Mach-4 Rail-Arc Beam",
                "attack_bonus": "+7 to hit (Range 120 ft)",
                "damage": "3d10+6 Dielectric Lightning (22 dmg)",
                "effect": "Pierces walls; deals 32% base siege damage to Citadel (Active Ward: -24% Ward / -8% Integrity)",
            },
            {
                "name": "Dimensional Rift Blades",
                "attack_bonus": "+6 to hit",
                "damage": "2d8+5 Spatial Slicing (14 dmg)",
                "effect": "Bypasses 50% defender DT",
            },
            {
                "name": "Summon Detangled Glitch-Sprites",
                "attack_bonus": "Summon Action",
                "damage": "None",
                "effect": "Summons 2x Glitch-Sprites (25 HP each, DT 1, 1d6 dmg) to harass defenders",
            },
        ]
        boss["telegraph"] = (
            "⚡ [TELEGRAPH // MACH-4 RAIL-ARC CONVERGENCE]: Malakor's dorsal wings lock forward into an "
            "artillery focal rail; high-pitched magnetic hum reaches 140 dB, targeting the Citadel Command "
            "Bunker (3d10+6 Dielectric Beam next turn)!"
        )
        phase_transition_occurred = True
        transition_type = "PHASE_2_TRANSITION"

    # 6. Legendary Action (LA) Threshold Check (HP <= 30)
    if 0 < new_hp <= 30 and not boss.get("legendary_action_triggered", False):
        boss["legendary_action_triggered"] = True
        boss["telegraph"] = (
            "⚡ [TELEGRAPH // DETANGLED EXTINCTION SINGULARITY]: Malakor collapses inward into a swirling "
            "vortex of black-and-gold code; 1 turn until total gravitational detonation (4d10 True Damage "
            "to Fort and all defenders)! FINISH HIM NOW!"
        )

    # 7. QTE Finisher Window Check (HP <= 15 or 0)
    if new_hp <= 15:
        boss["qte_finisher_available"] = True

    if new_hp == 0:
        boss["is_alive"] = False
        boss["active"] = False

    phase_narr = generate_deterministic_event_fallback(
        event_context_or_phase=f"MALAKOR_PHASE_{boss['boss_phase']}",
        wave_number=5,
        malakor_state=boss,
    )

    transition_event = {
        "prior_hp": prior_hp,
        "new_hp": new_hp,
        "net_damage": net_dmg,
        "break_damage": break_damage,
        "break_gauge": boss["break_gauge"],
        "is_staggered": boss["is_staggered"],
        "prior_phase": prior_phase,
        "current_phase": boss["boss_phase"],
        "phase_transition_occurred": phase_transition_occurred,
        "transition_type": transition_type,
        "legendary_action_triggered": boss["legendary_action_triggered"],
        "qte_finisher_available": boss["qte_finisher_available"],
        "telegraph": boss.get("telegraph", ""),
        "narrative_execution": phase_narr["narrative_execution"],
        "announcer_commentary": phase_narr["announcer_commentary"],
    }

    return boss, transition_event


def execute_malakor_qte_finisher(
    character: Dict[str, Any],
    boss_state: Dict[str, Any],
    action_choice: str = "DETANGLED_SEVERANCE_STRIKE",
    forced_d20: Optional[int] = None,
) -> Tuple[Dict[str, Any], Dict[str, Any], Dict[str, Any]]:
    """
    Executes interactive QTE Finisher against Malakor.
    Triggered when Malakor HP <= 15, HP == 0, or during Stagger / LA window (HP <= 30).
    DC 13 check:
      - Success (>= 13): 0 recoil, clean cinematic, bonus loot (+500 XP, +1,000 BC).
      - Failure (< 13): 10 recoil damage (clamped min 1 HP), Malakor still defeated, base rewards.
    Guaranteed 1-of-1 LA-01 Relic drop: [LA-01] Aegis of the Detangled Archon.
    Persisted into character['equipment'] and character['trophy_vault'].
    """
    char = copy.deepcopy(character)
    boss = copy.deepcopy(boss_state)

    choice_upper = action_choice.upper().strip()

    # Determine highest attribute modifier
    attrs = char.get("attributes", {"STR": 14, "DEX": 14, "INT": 18})
    str_mod = (attrs.get("STR", 10) - 10) // 2
    dex_mod = (attrs.get("DEX", 10) - 10) // 2
    int_mod = (attrs.get("INT", 10) - 10) // 2
    best_mod = max(str_mod, dex_mod, int_mod)

    d20 = forced_d20 if forced_d20 is not None else random.randint(1, 20)
    total_roll = d20 + best_mod

    dc = 13
    is_success = total_roll >= dc
    recoil_damage = 0

    if "SEVERANCE" in choice_upper:
        finisher_name = "Detangled Severance Strike"
        finisher_damage = 100
        if is_success:
            recoil_damage = 0
            bonus_xp = 500
            bonus_bc = 1000
            narrative = (
                "⚡ [CRITICAL QTE SUCCESS // DETANGLED SEVERANCE STRIKE]: You channel the unbridled "
                "Yggdrasil ley-currents through your blade, carving through Malakor's golden tesseract "
                "sternum in a blinding geometric flash! The Cardinal Sovereign collapses into dissolving "
                "amber code, releasing the cosmic grip on Sector 0 forever!"
            )
        else:
            recoil_damage = 10
            bonus_xp = 0
            bonus_bc = 0
            narrative = (
                "⚠️ [COSTLY QTE RESOLUTION // SINGULARITY BACKFIRE]: You sever the tesseract core, but "
                "the destabilizing code backfires in a concussive electrostatic discharge—inflicting "
                "10 recoil damage before Malakor's shattered chassis disintegrates into harmless ash!"
            )
    elif "HORIZONTAL" in choice_upper:
        finisher_name = "Horizontal Square — Four-Fold Starmetal Severance"
        finisher_damage = 45
        recoil_damage = 0 if is_success else 6
        bonus_xp = 300 if is_success else 0
        bonus_bc = 500 if is_success else 0
        narrative = "⚔️ [SWORD SKILL FINISHER]: 4-hit geometric rhombic slash severing Malakor's limbs!"
    elif "FULCRUM" in choice_upper:
        finisher_name = "Savage Fulcrum — Hydraulic Spine-Breaker"
        finisher_damage = 50
        recoil_damage = 0 if is_success else 8
        bonus_xp = 350 if is_success else 0
        bonus_bc = 600 if is_success else 0
        narrative = "🪓 [KINETIC FINISHER]: Anchors Double-Bit Felling Axe into neural core and wrenches spinal column free!"
    elif "SINGULARITY" in choice_upper:
        finisher_name = "Overcharge Singularity Rail-Lance"
        finisher_damage = 55
        recoil_damage = 0 if is_success else 8
        bonus_xp = 400 if is_success else 0
        bonus_bc = 700 if is_success else 0
        narrative = "🔮 [ARCANE FINISHER]: Compresses Arcane Flux into a dielectric hyper-velocity beam punching through the tesseract core!"
    elif "GINNUNGAGAP" in choice_upper or "WYRM" in choice_upper:
        finisher_name = "Ormundr & Banki — Ginnungagap Extinction Jaw"
        finisher_damage = 60
        recoil_damage = 0 if is_success else 10
        bonus_xp = 500 if is_success else 0
        bonus_bc = 1000 if is_success else 0
        narrative = "🐉 [DUAL-TECH FINISHER]: Ormundr flash-freezes chassis with cryo-plasma while Banki delivers the execution shatter!"
    else:
        finisher_name = "Detangled Severance Strike"
        finisher_damage = 100
        recoil_damage = 0 if is_success else 10
        bonus_xp = 500 if is_success else 0
        bonus_bc = 1000 if is_success else 0
        narrative = "⚡ [QTE FINISHER EXECUTED]: Sovereign Quarantine Overlord vanquished!"

    # Apply recoil damage
    res = char.setdefault("resources", {})
    if recoil_damage > 0:
        cur_hp = res.get("hp_current", 60)
        res["hp_current"] = max(1, cur_hp - recoil_damage)

    # Finalize boss
    boss["hp"] = 0
    boss["hp_current"] = 0
    boss["is_alive"] = False
    boss["active"] = False
    boss["qte_finisher_executed"] = True
    boss["qte_finisher_success"] = is_success

    # Mint guaranteed 1-of-1 LA-01 Relic drop
    relic = copy.deepcopy(LA_01_AEGIS_ARCHON)
    equipment = char.setdefault("equipment", [])
    if not any(eq.get("id") == relic["id"] or eq.get("name") == relic["name"] for eq in equipment):
        equipment.append(relic)

    trophy_vault = char.setdefault("trophy_vault", [])
    relic_trophy_str = f"{relic['name']} (1-of-1 Last Attack Relic Drop | Unique Serial: {relic['provenance']['unique_serial']})"
    if relic_trophy_str not in trophy_vault:
        trophy_vault.append(relic_trophy_str)

    # Base & bonus rewards
    base_xp = 2500
    base_bc = 5000
    total_xp_awarded = base_xp + bonus_xp
    total_bc_awarded = base_bc + bonus_bc

    char["xp_current"] = char.get("xp_current", 3100) + total_xp_awarded
    broadcast = char.setdefault("broadcast", {})
    broadcast["bc_wallet"] = broadcast.get("bc_wallet", 0) + total_bc_awarded

    # Synchronize Level 6 advancement when QTE finisher grants XP exceeding Level 6 threshold (4,100 XP)
    level_6_unlocked = False
    if int(char.get("level", 5)) < 6 and int(char.get("xp_current", 3100)) >= 4100:
        char["level"] = 6
        char["xp_next"] = 5100
        upgrades = char.setdefault("unspent_upgrades", {})
        upgrades["attribute_points"] = int(upgrades.get("attribute_points", 0)) + 2
        upgrades["skill_evolution_tokens"] = int(upgrades.get("skill_evolution_tokens", 0)) + 1
        res = char.setdefault("resources", {})
        res["hp_max"] = int(res.get("hp_max", 60)) + 8
        res["sta_max"] = int(res.get("sta_max", 140)) + 10
        res["mp_max"] = int(res.get("mp_max", 49)) + 6
        level_6_unlocked = True
    elif int(char.get("level", 5)) >= 6:
        level_6_unlocked = True

    qte_summary = {
        "finisher_name": finisher_name,
        "d20_roll": d20,
        "attribute_modifier": best_mod,
        "total_roll": total_roll,
        "dc": dc,
        "success": is_success,
        "recoil_damage": recoil_damage,
        "damage_dealt_to_boss": finisher_damage,
        "boss_defeated": True,
        "relic_awarded": relic["name"],
        "relic_serial": relic["provenance"]["unique_serial"],
        "level_6_unlocked": level_6_unlocked,
        "base_xp_granted": base_xp,
        "bonus_xp_granted": bonus_xp,
        "total_xp_granted": total_xp_awarded,
        "base_bc_granted": base_bc,
        "bonus_bc_granted": bonus_bc,
        "total_bc_granted": total_bc_awarded,
        "narrative": narrative,
    }

    finisher_narr_data = generate_qte_finisher_narrative(
        EventNarrativeContext(
            event_phase="QTE_FINISHER",
            character=char,
            world_state={"fort_citadel": {}},
            malakor_state=boss,
            qte_choice=choice_upper,
        ),
        is_success=is_success,
        recoil_damage=recoil_damage,
        total_roll=total_roll,
        dc=dc,
    )
    qte_summary["narrative_execution"] = finisher_narr_data["narrative_execution"]
    qte_summary["announcer_commentary"] = finisher_narr_data["announcer_commentary"]
    qte_summary["next_threat_telegraph"] = finisher_narr_data["next_threat_telegraph"]

    return char, boss, qte_summary


# ==============================================================================
# Milestone 4: Deterministic Offline Narrative Fallback Kernel (EVENT_SPECIFICATION §7.5)
# ==============================================================================

class EventNarrativeResult(tuple):
    """
    Tuple[Dict[str, Any], bool] subclass that allows:
    1. Unpacking as a 2-tuple: payload, fallback_flag = generate_event_narrative_koboldcpp(...)
    2. Direct dictionary access: res["narrative_execution"] or res.get("announcer_commentary")
    3. Dict membership and iteration: "narrative_execution" in res
    4. Indexing: res[0] (payload) and res[1] (fallback_triggered bool)
    """
    def __new__(cls, payload: Any, fallback_triggered: bool = False):
        if isinstance(payload, tuple) and len(payload) == 2:
            payload_dict, fb = payload
            payload_copy = dict(payload_dict)
            fallback_triggered = fb
        else:
            payload_copy = dict(payload)
        payload_copy["fallback_triggered"] = bool(fallback_triggered)
        return super().__new__(cls, (payload_copy, bool(fallback_triggered)))

    def __getitem__(self, item: Any) -> Any:
        if isinstance(item, str):
            return self[0][item]
        return super().__getitem__(item)

    def get(self, key: str, default: Any = None) -> Any:
        return self[0].get(key, default)

    def __contains__(self, key: Any) -> bool:
        return key in self[0]

    def keys(self):
        return self[0].keys()

    def values(self):
        return self[0].values()

    def items(self):
        return self[0].items()


@dataclass
class EventNarrativeContext:
    """Complete parameter envelope for deterministic event narrative generation."""
    event_phase: str = "EVENT_IGNITION"
    character: Optional[Dict[str, Any]] = None
    world_state: Optional[Dict[str, Any]] = None
    kernel_telemetry: Optional[Dict[str, Any]] = None
    wave_number: int = 0
    protocol_key: Optional[str] = None
    activity_key: Optional[str] = None
    malakor_state: Optional[Dict[str, Any]] = None
    qte_choice: Optional[str] = None
    prep_action: Optional[str] = None
    forced_variant_index: Optional[int] = None
    extra_instructions: Optional[str] = None
    prompt: Optional[str] = None


def _get_variant_seed(context: EventNarrativeContext, pool_size: int) -> int:
    """Produces a deterministic, reproducible integer index [0, pool_size - 1]."""
    if context.forced_variant_index is not None:
        return context.forced_variant_index % max(1, pool_size)
    world = context.world_state or {}
    camp_id = str(world.get("campaign_id", "default_campaign"))
    turn_idx = str(world.get("turn_index", 1))
    phase = str(context.event_phase)
    wave = str(context.wave_number)
    proto = str(context.protocol_key or "")
    seed_str = f"{camp_id}:{turn_idx}:{phase}:{wave}:{proto}"
    digest = hashlib.sha256(seed_str.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % max(1, pool_size)


def generate_event_ignition_narrative(context: EventNarrativeContext) -> Dict[str, Any]:
    """Module 1: Event Ignition Generator (Degaussing pulse, Level 1 reset, 3,100 XP grant, unrestricted class unlock)."""
    char = context.character or {}
    world = context.world_state or {}
    fort = world.get("fort_citadel", {})
    char_name = char.get("name", "Jarl Banki")
    weapon = (char.get("equipment", [{}])[0].get("name") if char.get("equipment") else "Hel-Typer M1928A1") or "Hel-Typer M1928A1"
    masteries = char.get("skill_mastery_1000", {})
    mastery_str = ", ".join(f"{k.replace('_', ' ').title()} {v}/1000" for k, v in list(masteries.items())[:2]) if masteries else "Heavy Cleave 520/1000, Runology 540/1000"
    civilians = fort.get("protected_civilians", fort.get("civilians_sheltered", 110))

    announcer = (
        "«BROADCAST OVERLAY // EMERGENCY INTERRUPT» // SECTOR-07882\n"
        "[TRANSMISSION SEVERED: CENTRAL SYNDICATE CARRIER DROPPED]\n"
        "[ERROR CODE: ERR_CLERICAL_TYPO_9901 NULLIFIED BY DEGAUSSING HARMONIC]\n"
        "[ATTENTION COMBATANTS: ALL SYNTHETIC LEVEL SCALING HAS COLLAPSED. YGGDRASIL ROOT ACTIVE. SOVEREIGNTY RESTORED!]"
    )

    narrative = (
        f"1. **[THE DEGAUSSING WAVE IMPACTS]**: At 16:32:50 EST, an iridescent indigo-violet harmonic sweeps "
        f"across the skies of Sub-Node_Terra_07882_Prime. The synthetic amber scan-lines of the Cardinal Syndicate's commercial "
        f"broadcast shatter like brittle tempered glass. You, **{char_name}**, stand in the courtyard of **100 Belvidere Ave Slag-Citadel**, "
        f"feeling an oppressive metaphysical vice dissolve from your lungs, spine, and soul-core. The artificial level cap "
        f"and bloated pay-per-view multipliers dissolve into vapor.\n\n"
        f"2. **[SOMATIC INVARIANCE & 3,100 XP LEVELED SURGE]**: The wave respects authentic physical matter and lived experience. "
        f"Your hands still grip **{weapon}**; your armor panoply and ammunition remain completely intact. Lived somatic "
        f"masteries—etched into bone and muscle ({mastery_str})—survive 100% unaltered, while discrete skill ranks normalize "
        f"to baseline Rank I (+3). Then, 3,100 XP of primordial Yggdrasil ley-energy rushes through your marrow, elevating you "
        f"instantly to **Level 5** with +8 Attribute Points and +4 Skill Evolution Tokens!\n\n"
        f"3. **[UNRESTRICTED CLASS SELECTION GRANTED]**: With the Cardinal DRM incinerated, all class-locking constraints are void. "
        f"The foundational paths of martial and arcane mastery unlock simultaneously. You stand poised to declare your true "
        f"Base Class without syndicate restriction.\n\n"
        f"4. **[SIGNAL-WITHDRAWAL CONVERGENCE & COUNTDOWN IGNITION]**: Beyond the slag walls, a maddened, multi-ton subterranean roar "
        f"reverberates through the Musconetcong river valley. Over 400 feral monstrosities, driven into violent neurological psychosis "
        f"by the severed broadcast signal, are converging on the sole remaining structured aether beacon: **100 Belvidere Ave**. "
        f"Chief Rossi and Sarah Miller confirm all **{civilians} rescued civilians** are staging for shelter. You have exactly "
        f"**180 minutes (3.0 hours)** to fortify the Citadel before Wave 1 impacts!\n\n"
        f"⚠️ [1-TURN THREAT TELEGRAPH]: Three-Hour Preparation Countdown initiated (T-180m). Protocol Alpha civil evacuation and sally-port barricading must begin immediately!"
    )

    return {
        "announcer_commentary": announcer,
        "narrative_execution": narrative,
        "announcer_block": announcer,
        "narrative_block": narrative,
        "next_threat_telegraph": "Three-Hour Prep Phase active (T-180m). Seal civilians and stage V-hull barricades.",
        "hp_delta": 0,
        "sta_delta": 0,
        "mp_delta": 0,
        "blood_mp_delta": 0,
        "strain_delta": -100,
        "bc_delta": 0,
        "xp_delta": 3100,
        "new_injury": None,
        "updated_location": "100 Belvidere Ave Slag-Citadel (Courtyard)",
        "telemetry": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.00,
        },
        "model_used": "deterministic_offline_kernel",
        "tokens_used": 0,
        "estimated_cost_usd": 0.00,
        "fallback_triggered": True,
        "latency_ms": 0,
        "event_phase": context.event_phase,
    }


def generate_prep_protocol_narrative(context: EventNarrativeContext) -> Dict[str, Any]:
    """Module 2: Preparation Protocols Generator (Alpha, Beta, Gamma, Delta, T-15m Final Muster)."""
    proto = context.protocol_key
    world = context.world_state or {}
    fort = world.get("fort_citadel", {})
    char = context.character or {}
    char_name = char.get("name", "Jarl Banki")
    weapon = (char.get("equipment", [{}])[0].get("name") if char.get("equipment") else "Hel-Typer M1928A1") or "Hel-Typer M1928A1"

    time_rem = float(world.get("prep_time_remaining_seconds", 10800.0))
    mins_rem = int(time_rem // 60)

    if not proto:
        phase_str = str(context.event_phase).upper()
        if "BETA" in phase_str:
            proto = "PROTOCOL_BETA"
        elif "GAMMA" in phase_str:
            proto = "PROTOCOL_GAMMA"
        elif "DELTA" in phase_str:
            proto = "PROTOCOL_DELTA"
        elif "ALPHA" in phase_str:
            proto = "PROTOCOL_ALPHA"
        elif time_rem > 8100.0:
            proto = "PROTOCOL_ALPHA"
        elif time_rem > 5400.0:
            proto = "PROTOCOL_BETA"
        elif time_rem > 2700.0:
            proto = "PROTOCOL_GAMMA"
        else:
            proto = "PROTOCOL_DELTA"

    ward = float(fort.get("ward_capacitor", fort.get("ward_capacity_pct", 94.0)))
    integ = float(fort.get("structural_integrity", fort.get("structural_integrity_pct", 88.0)))
    morale = int(fort.get("garrison_morale", 94))
    civilians = fort.get("protected_civilians", fort.get("civilians_sheltered", 110))

    if proto == "PROTOCOL_ALPHA":
        announcer = (
            f"«BROADCAST OVERLAY // SECTOR-07882 PREPARATION LOG»\n"
            f"\"CITADEL SECURITY AUDIT: PROTOCOL ALPHA IN PROGRESS. 110 NON-COMBATANT SOULS TRANSFERRED TO BEDROCK DEPTHS! "
            f"Sarah Miller's Town Hall Med-Matrix is broadcasting at 100% capacity!\""
        )
        beat1 = (
            f"1. **[PROTOCOL ALPHA // BEDROCK VAULT SEALING]**: Down in the historic brick-and-slag foundations 25 feet beneath "
            f"Borough Hall, you oversee the civil evacuation. Chief Rossi and Officer Danbury guide the 68 ShopRite survivors "
            f"and local families into the reinforced civil-defense shelter. The heavy 8-inch steel vault doors are dogged down, "
            f"isolating all **{civilians} civilians** behind bomb-proof seals."
        )
        beat2 = (
            f"2. **[INNER SANCTUM & RELIQUARY ANCHOR]**: Amanda Howey, children Nathaniel (6) and Alarah (5), Jessica Karrick, "
            f"Robert (16), coworker Keith, and the Soul-Anchor Reliquary Urn of Alan & Paul are safely positioned in the deepest "
            f"structural redoubt, buffered by three concentric layers of slag-masonry."
        )
        beat3 = (
            f"3. **[MED-MATRIX & LIFE SUPPORT HARDENING]**: Pharmacist Sarah Miller and CDL co-driver Kenny power up the "
            f"Town Hall Med-Matrix. A soft cerulean regenerative field permeates the garrison barracks (+5 HP/hour passive healing). "
            f"Hector Morales switches the NBC air scrubbers to auxiliary diesel power."
        )
        beat4 = (
            f"4. **[CITADEL DEFENSIVE STATUS (T-{mins_rem}m)]**: With civil protection secured, garrison morale stabilizes at "
            f"**{morale}%**. Structural Integrity stands at **{integ:.1f}%**, with the Runic Ward Capacitor humming at **{ward:.1f}%**.\n\n"
            f"⚠️ [1-TURN THREAT TELEGRAPH]: Protocol Alpha complete. Proceed to Protocol Beta: stage twin Mack Anthems at the western sally-port!"
        )
        telegraph = "Protocol Alpha complete. Proceed to Protocol Beta: stage twin Mack Anthems at western sally-port!"
    elif proto == "PROTOCOL_BETA":
        announcer = (
            f"«BROADCAST OVERLAY // SECTOR-07882 PREPARATION LOG»\n"
            f"\"PERIMETER CHOKE ESTABLISHED! Big Mike and Sal have locked the 40-ton Mack Anthem V-Hull Fortress across Belvidere Ave! "
            f"Rooftop Ley-Turrets are sweeping a 360-degree kill-grid!\""
        )
        beat1 = (
            f"1. **[PROTOCOL BETA // MACK ANTHEM V-HULL FORTRESS]**: CDL War-Driver Big Mike maneuvers **Mack Anthem #1 ('The Iron Chariot')** "
            f"into the western sally-port on Belvidere Ave, angling its welded 50,000-volt porcelain stag-antler bull-bar outward. "
            f"Sal swings **Mack Anthem #2 ('The Slag-Hauler')** in tandem, forming an interlocking 40-ton V-shaped mechanical kill-choke "
            f"(-50% collision recoil, +2 Structural DT)."
        )
        beat2 = (
            f"2. **[CARAPACE PLATING & ACID WIRE]**: Tommy 'Torch' Kowalski, Marcus 'Mac' Vance, and Carlos 'Rey' Reyes work with "
            f"oxy-acetylene torches and Dvergr arc-welders, tacking hardened beetle-elytra carapace plates across pedestrian fences. "
            f"Triple-strand razor wire soaked in viridian neuro-acid is staked across drainage culverts."
        )
        beat3 = (
            f"3. **[ROOFTOP LEY-TURRET CALIBRATION]**: Atop the Borough Hall copper cupola, Brianna Gallagher and Hector Morales align "
            f"the focusing prisms of the 2x Automated Ley-Turrets. Target vectors are programmed for a continuous 360-degree arc covering "
            f"Route 57, Belvidere Ave, and the Shabbecong Creek gully."
        )
        beat4 = (
            f"4. **[CITADEL DEFENSIVE STATUS (T-{mins_rem}m)]**: Fort defenses solidify. Structural Integrity: **{integ:.1f}%**, "
            f"Ward Capacitor: **{ward:.1f}%**, Morale: **{morale}%**. The western gate is now a lethal bottleneck.\n\n"
            f"⚠️ [1-TURN THREAT TELEGRAPH]: Protocol Beta complete. Transition to Protocol Gamma: fire up the Dvergr Hydraulic Armor-Press!"
        )
        telegraph = "Protocol Beta complete. Transition to Protocol Gamma: fire up the Dvergr Hydraulic Armor-Press!"
    elif proto == "PROTOCOL_GAMMA":
        announcer = (
            f"«BROADCAST OVERLAY // SECTOR-07882 PREPARATION LOG»\n"
            f"\"ARMORY FORGE FIRING AT FULL PRESSURE! Jarl Banki has etched Bindrune #4 across all 12 Veteran Panoplies! "
            f"Ormundr's Blood-MP vessel is topped to 22/22!\""
        )
        beat1 = (
            f"1. **[PROTOCOL GAMMA // DVERGR HYDRAULIC ARMOR-PRESS]**: In the Borough Hall maintenance bay, you fire up the "
            f"Tier-2 Dvergr Mobile Armory. The 12 Veteran Raiders cycle through in pairs. Hydraulic rams re-torque their standardized "
            f"black-and-green brigandines (Base DT 5), while grinding wheels hone their Breaching Halberds ($2d6+2$) to razor sharpness."
        )
        beat2 = (
            f"2. **[BINDRUNE #4 ETCHING & HARMONIC NETWORK]**: Using an aetheric stylus dipped in consecrated dragon-ash blót, you etch "
            f"**Bindrune #4 (The Juggernaut War-Rig)** directly into each raider's chestplate. The runes flash emerald-gold, linking the "
            f"16 defenders into a shared neural network (+1 DT within 30 ft, +2 vs Fear/Lag, 120-ft Galdr telepathy)."
        )
        beat3 = (
            f"3. **[WEAPON OVERHAULS & ORMUNDR'S BLOOD-MP REFILL]**: You field-strip **{weapon}**, ensuring the ammo quantizer cycles with zero "
            f"friction. Julian prepares 6x 40mm thermobaric shells. Maya coats her sniper cartridges in shadow-viper venom. Feeding "
            f"Ormundr three refined slag ingots, the shadow-wyrm's scales pulse with molten magma, restoring him to full **22/22 Blood-MP**."
        )
        beat4 = (
            f"4. **[CITADEL DEFENSIVE STATUS (T-{mins_rem}m)]**: Gear tuning grants all defenders +1 Temporary DT. Garrison Morale leaps "
            f"to **{morale}%**. Ward Capacitor: **{ward:.1f}%**, Structural Integrity: **{integ:.1f}%**.\n\n"
            f"⚠️ [1-TURN THREAT TELEGRAPH]: Protocol Gamma complete. Advance to Protocol Delta: deploy forward scouts and stage kill-zones!"
        )
        telegraph = "Protocol Gamma complete. Advance to Protocol Delta: deploy forward scouts and stage kill-zones!"
    else:  # PROTOCOL_DELTA / T-15m
        announcer = (
            f"«BROADCAST OVERLAY // SECTOR-07882 FINAL MUSTER»\n"
            f"\"ALL HANDS TO BATTLE STATIONS! Seismic arrays are redlining! The Pohatcong swarm has broken containment! "
            f"Scouting swarm impact in T-minus {mins_rem} minutes!\""
        )
        beat1 = (
            f"1. **[PROTOCOL DELTA // FORWARD RECON SORTIE]**: Maya Lin-Vance, wrapped in her Viridian Shadow-Weave Carapace (+6 Stealth), "
            f"slips back from the northern ditch. Her acoustic vibration probes along Shabbecong Creek confirm hundreds of burrowing chitinous "
            f"signatures ascending from the culverts."
        )
        beat2 = (
            f"2. **[WATER TOWER OVERWATCH & THREE-TIER KILL-ZONES]**: High atop the Washington water tower, Julian Karrick flags target "
            f"telemetry via thermal visor. The Three-Tier Kill-Zone is hot: Outer (300 yds, Ley-Turret artillery), Middle (150 yds, claymores "
            f"and electrified wire), and Inner (50 yds, the Mack Anthem V-choke phalanx)."
        )
        beat3 = (
            f"3. **[PHALANX MUSTER AT SALLY-PORT]**: Officer Miller locks his DT 9 Jötunn-Breaker tower shield into Mack Anthem #1's wheel hub. "
            f"The 12 Veteran Raiders lock halberds in a bristling iron wall behind him. Ormundr coils along the roof parapet, jaws glowing "
            f"with sub-zero frostfire."
        )
        beat4 = (
            f"4. **[T-15m FINAL ALARM // CITADEL PRIMED]**: Air-raid sirens wail over Washington Borough as the sky turns deep violet. "
            f"All {civilians} civilians are silent in the bedrock vaults. Ward: **{ward:.1f}%**, Integrity: **{integ:.1f}%**, Morale: **{morale}%**. "
            f"The perimeter ground trembles.\n\n"
            f"⚠️ [1-TURN THREAT TELEGRAPH]: Wave 1 Infiltration imminent! Chitin Crawlers and Phase Hounds emerging at North-West drainage culverts!"
        )
        telegraph = "Wave 1 Infiltration imminent! Chitin Crawlers and Phase Hounds emerging at North-West drainage culverts!"

    narrative = f"{beat1}\n\n{beat2}\n\n{beat3}\n\n{beat4}"

    return {
        "announcer_commentary": announcer,
        "narrative_execution": narrative,
        "announcer_block": announcer,
        "narrative_block": narrative,
        "next_threat_telegraph": telegraph,
        "hp_delta": 0,
        "sta_delta": -5,
        "mp_delta": 0,
        "blood_mp_delta": 0,
        "strain_delta": 0,
        "bc_delta": 100,
        "xp_delta": 50,
        "new_injury": None,
        "updated_location": "100 Belvidere Ave Slag-Citadel",
        "telemetry": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.00,
        },
        "model_used": "deterministic_offline_kernel",
        "tokens_used": 0,
        "estimated_cost_usd": 0.00,
        "fallback_triggered": True,
        "latency_ms": 0,
        "event_phase": context.event_phase,
    }


def generate_wave_assault_narrative(context: EventNarrativeContext) -> Dict[str, Any]:
    """Module 3: Assault Waves 1-4 & Fort Siege Erosion Generator (adhering to Table 6.2 and 75/25 Shield Absorption Law)."""
    wave = max(1, min(4, context.wave_number or 1))
    char = context.character or {}
    world = context.world_state or {}
    fort = world.get("fort_citadel", {})
    telem = context.kernel_telemetry or {}
    char_name = char.get("name", "Jarl Banki")
    weapon = (char.get("equipment", [{}])[0].get("name") if char.get("equipment") else "Hel-Typer M1928A1") or "Hel-Typer M1928A1"

    d20 = telem.get("d20_roll", 15)
    badge = telem.get("outcome_badge", "[CLEAN SUCCESS]")
    formula = telem.get("formula_str", f"1d20+7 = {d20+7} vs DC 13")
    combat_ledger = telem.get("enemy_combat_summary", f"Wave {wave} hostiles engaged squarely.")
    fam_action = telem.get("familiar_co_action", {}).get("telemetry_line", "Ormundr unleashes Ginnungagap frostfire!")

    ward = float(fort.get("ward_capacitor", fort.get("ward_capacity_pct", 94.0)))
    integ = float(fort.get("structural_integrity", fort.get("structural_integrity_pct", 88.0)))
    morale = int(fort.get("garrison_morale", 94))

    if wave == 1:
        wave_title = "WAVE 1: SCOUTING SWARMS"
        intro_threat = (
            "From the darkened drainage culverts along Shabbecong Creek, six feral Chitin Crawlers burst into the open, "
            "their brittle carapaces clicking in frenzied agitation. Behind them, two Phase-Volt Hounds flicker in and out of "
            "spatial phase along the Belvidere Ave centerline, violet sparks arcing across their spines!"
        )
        telegraph_footer = "⚠️ [1-TURN THREAT TELEGRAPH]: Phase-Volt Hound Alpha coils haunches for a 20-ft teleport-bite! Crawlers targeting sandbags!"
        telegraph = "Phase-Volt Hound Alpha coils haunches for a 20-ft teleport-bite! Crawlers targeting sandbags!"
    elif wave == 2:
        wave_title = "WAVE 2: VANGUARD BREAKERS"
        intro_threat = (
            "Twin Vanguard Arc-Stalkers charge in synchronized formation down Belvidere Ave, dragging a taut 20-foot "
            "high-voltage laser-wire between them. Behind them, two Fort-Breaker Sapper Drones magnetic-clamp to the outer "
            "slag wall, diamond-tipped bore drills spinning at 15,000 RPM into the masonry!"
        )
        telegraph_footer = "⚠️ [1-TURN THREAT TELEGRAPH]: Arc-Stalkers executing high-voltage laser-wire clothesline! Sapper Drone 01 channeling thermic bore!"
        telegraph = "Arc-Stalkers executing high-voltage laser-wire clothesline! Sapper Drone 01 channeling thermic bore!"
    elif wave == 3:
        wave_title = "WAVE 3: AIRBORNE SKIRMISH"
        intro_threat = (
            "Diving in shrieking formation from Pohatcong Ridge, three JCP&L 50kV Line-Wraiths descend wrapped in violet corona halos. "
            "Flanking them, two Bio-Mechanical Null-Wasps buzz at 12,000 RPM, locking their radioactive viridian stingers onto the "
            "Citadel Command Bunker!"
        )
        telegraph_footer = "⚠️ [1-TURN THREAT TELEGRAPH]: Line-Wraith Alpha channeling Substation Siphon on Ward tap! Null-Wasp diving at 60 MPH!"
        telegraph = "Line-Wraith Alpha channeling Substation Siphon on Ward tap! Null-Wasp diving at 60 MPH!"
    else:  # Wave 4
        wave_title = "WAVE 4: ELITE CITADEL SIEGE"
        intro_threat = (
            "Asphalt pulverizes beneath hydraulic steel treads as the Dread-Carapace Behemoth rumbles forward. Dorsal steam vents "
            "from its siege mortar as it lowers a 10-ton hydraulic battering ram directly aligned with the main gates! Flanking its "
            "treads, two Arcane Siege Sappers hoist cold-iron ward-inversion spikes!"
        )
        telegraph_footer = "⚠️ [1-TURN THREAT TELEGRAPH]: Behemoth dorsal siege mortar firing 40mm explosive shells! Sapper Prime driving cold-iron spike!"
        telegraph = "Behemoth dorsal siege mortar firing 40mm explosive shells! Sapper Prime driving cold-iron spike!"

    if ward > 0:
        fort_beat = (
            f"4. **[CITADEL SHIELD ABSORPTION // WARD ACTIVE]**: The Slag-Citadel's Tier-2.5 Bedrock Ward flares brilliantly! "
            f"Obeying the Shield Absorption Law, the barrier absorbs 75% of incoming siege shock, leaving Ward at **{ward:.1f}%**. "
            f"Only 25% concussive vibration penetrates to Structural Integrity (**{integ:.1f}%**). Garrison Morale holds firm at **{morale}%**."
        )
    else:
        fort_beat = (
            f"4. **[CITADEL EROSION // SHIELD COLLAPSED]**: With the Ward Capacitor at 0.0%, incoming siege artillery hammers raw "
            f"structural slag masonry directly! Granite fissures shudder across the walls; Structural Integrity drops to **{integ:.1f}%**! "
            f"Garrison Morale suffers a -10% shock to **{morale}%**."
        )

    announcer = (
        f"«BROADCAST OVERLAY // SECTOR-07882 // {wave_title}»\n"
        f"\"THE SIEGE INTENSIFIES AT 100 BELVIDERE! {char_name} engages with [{weapon}] ({formula} -> {badge})! "
        f"Garrison Morale: {morale}% | Fort Integrity: {integ:.1f}%!\""
    )

    narrative = (
        f"1. **[{wave_title} // TACTICAL ENGAGEMENT]**: {intro_threat} You step into the breach at the western sally-port, "
        f"leveling **{weapon}** to meet the assault head-on. Roll: `{formula}` -> **{badge}**!\n\n"
        f"2. **[WEAPON & COMBAT RESOLUTION]**: Your strike detonates across the enemy frontline (`{combat_ledger}`). "
        f"Heavy rounds and kinetic shock chew through enemy carapaces, shearing mechanical limbs and venting hydraulic fluid "
        f"across the smoking pavement.\n\n"
        f"3. **[ORMUNDR SOUL-LINKED CO-ACTION]**: Sharing your nervous system through Bindrune #4, Ormundr sweeps across the "
        f"defensive lane: **{fam_action}** Molten magma and glacial rime shatter flanking hostiles before they can exploit the gap.\n\n"
        f"{fort_beat}\n\n"
        f"{telegraph_footer}"
    )

    return {
        "announcer_commentary": announcer,
        "narrative_execution": narrative,
        "announcer_block": announcer,
        "narrative_block": narrative,
        "next_threat_telegraph": telegraph,
        "hp_delta": int(telem.get("suggested_deltas", {}).get("hp_delta", 0)),
        "sta_delta": int(telem.get("suggested_deltas", {}).get("sta_delta", -8)),
        "mp_delta": int(telem.get("suggested_deltas", {}).get("mp_delta", 0)),
        "blood_mp_delta": -4 if telem.get("use_ormundr_blood_mp") else 0,
        "strain_delta": 0,
        "bc_delta": 400 + (wave * 200),
        "xp_delta": 250 + (wave * 150),
        "new_injury": None,
        "updated_location": "100 Belvidere Ave Slag-Citadel",
        "telemetry": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.00,
        },
        "model_used": "deterministic_offline_kernel",
        "tokens_used": 0,
        "estimated_cost_usd": 0.00,
        "fallback_triggered": True,
        "latency_ms": 0,
        "event_phase": context.event_phase,
    }


def generate_malakor_boss_narrative(context: EventNarrativeContext) -> Dict[str, Any]:
    """Module 4: Wave 5 Malakor Boss Phases Generator (Phase 1 DT 6, Phase 2 DT 4, Desperation Gate clamp at 100 HP, Phase 3 DT 2 Meltdown Singularity, LA threshold <= 30 HP)."""
    boss = context.malakor_state or {}
    char = context.character or {}
    world = context.world_state or {}
    telem = context.kernel_telemetry or {}
    char_name = char.get("name", "Jarl Banki")
    weapon = (char.get("equipment", [{}])[0].get("name") if char.get("equipment") else "Hel-Typer M1928A1") or "Hel-Typer M1928A1"

    hp = int(boss.get("hp", boss.get("hp_current", 300)))
    phase = int(boss.get("boss_phase", 1))
    break_val = int(boss.get("break_gauge", 100))
    is_staggered = bool(boss.get("is_staggered", False) or break_val <= 0)
    la_triggered = bool(boss.get("legendary_action_triggered", False) or hp <= 30)
    qte_ready = bool(boss.get("qte_finisher_available", False) or hp <= 15)

    d20 = telem.get("d20_roll", 16)
    badge = telem.get("outcome_badge", "[CLEAN SUCCESS]")
    formula = telem.get("formula_str", f"1d20+8 = {d20+8} vs DC 15")
    combat_ledger = telem.get("enemy_combat_summary", "Clean strike dealt to Malakor's chassis.")
    fam_action = telem.get("familiar_co_action", {}).get("telemetry_line", "Ormundr unleashes Ginnungagap frost-magma breath!")

    if phase == 1:
        phase_title = "PHASE 1: RUNIC BULWARK"
        phase_desc = (
            f"Malakor stands at the shattered courtyard gates, an 11-foot colossus clad in interlocking golden-viridian "
            f"Syndicate plate. His Runic Lattice Bulwark radiates heavy administrative authority (DT 6), deflecting glancing "
            f"firearms rounds with metallic clatter. Golden code-ribbons writhe from his gauntlets, preparing his Sovereign Tether to bind your limbs!"
        )
        telegraph = (
            "⚡ [TELEGRAPH // SOVEREIGN TETHER EXECUTION]: Malakor drives both fists into the courtyard pavement; "
            "three 10-ft geysers of corrupted system plasma will erupt under defenders next turn (3d8 Force, DC 14 Reflex)!"
        )
    elif phase == 2:
        phase_title = "PHASE 2: AETHERIC CORE EXPOSED"
        phase_desc = (
            f"Cherenkov radiation floods the courtyard! Malakor's outer plate has shattered away, exposing a rapidly spinning "
            f"tesseract core in his chest cavity (DT 4). He shifts through space in 30-foot micro-blinks (`Phase-Step`), his dual "
            f"dorsal wings folding forward into a massive magnetic artillery rail aimed straight at the Command Bunker!"
        )
        telegraph = (
            "⚡ [TELEGRAPH // MACH-4 RAIL-ARC CONVERGENCE]: High-pitched magnetic whine hits 140 dB! Malakor is targeting the "
            "Citadel Bunker with a Mach-4 Dielectric Beam next turn (3d10+6 Lightning, 32% Fort siege damage)!"
        )
    else:  # Phase 3
        phase_title = "PHASE 3: DESPERATION MELTDOWN"
        phase_desc = (
            f"CONTAINMENT COLLAPSE! The Desperation Gate fractures as reality itself buckles around Malakor! Red error strings "
            f"(`3R0R1010-KERNEL_PANIC`) bleed from his chassis. His armor DT drops to 2, but his frame glows blinding radioactive "
            f"white as ALL OUTGOING DAMAGE IS DOUBLED! A corrosive Meltdown Nova Aura pulses outward with every heartbeat!"
        )
        if la_triggered or qte_ready or hp <= 30:
            telegraph = (
                "⚡ [TELEGRAPH // DETANGLED EXTINCTION SINGULARITY]: Malakor collapses inward into a swirling vortex of black-and-gold code! "
                "1 turn until total gravitational detonation (4d10 True Damage)! VISCERAL QTE FINISHER WINDOW UNLOCKED — FINISH HIM NOW!"
            )
        else:
            telegraph = (
                "⚡ [TELEGRAPH // EXTINCTION BERSERK]: Malakor is spooling a 4-strike Detangled Extinction Flurry (avg 34 damage)! "
                "Break his gauge or trigger the finisher!"
            )

    eff_dt = 0 if is_staggered else (boss.get("effective_dt") or (6 if phase == 1 else (4 if phase == 2 else 2)))
    announcer = (
        f"«BROADCAST OVERLAY // APEX BOSS SHOWDOWN // {phase_title}»\n"
        f"\"MALAKOR THE DETANGLED ARCHON IS AT {hp}/300 HP! Break Gauge: {break_val}/100! "
        f"{'STAGGER ACTIVE! ZERO DT!' if is_staggered else f'Effective DT: {eff_dt}'}! "
        f"Jarl Banki drives {weapon} into the core!\""
    )

    stagger_note = (
        "**[BREAK GAUGE SHATTERED // 1-TURN STAGGER]**: Malakor's stance shatters! His phase-shield collapses to DT 0, "
        "leaving him completely defenseless to all incoming strikes!"
        if is_staggered
        else f"Malakor's Break Gauge absorbs the impact, dropping to **{break_val}/100**."
    )

    narrative = (
        f"1. **[APEX CLASH // {phase_title}]**: {phase_desc}\n\n"
        f"2. **[WEAPON RESOLUTION & BREAK IMPACT]**: You commit your attack using **{weapon}** (`{formula}` -> **{badge}**). "
        f"Your strike impacts the boss's chassis (`{combat_ledger}`). {stagger_note}\n\n"
        f"3. **[ORMUNDR APEX INTERCEPT]**: Ormundr swoops from the slag ramparts with thunderous speed: **{fam_action}** "
        f"The shadow-wyrm's obsidian tail-spikes shatter Malakor's balance, keeping his rail-emitters deflected away from the blast vaults!\n\n"
        f"4. **[CITADEL DEFENSIVE STATUS]**: The Slag-Citadel stands behind you. 110 souls hold their breath in the bedrock deeps. "
        f"Malakor's remaining vitality: **{hp}/300 HP**.\n\n"
        f"{telegraph}"
    )

    return {
        "announcer_commentary": announcer,
        "narrative_execution": narrative,
        "announcer_block": announcer,
        "narrative_block": narrative,
        "next_threat_telegraph": telegraph.replace("⚡ [TELEGRAPH // ", "").replace("]: ", " — "),
        "hp_delta": int(telem.get("suggested_deltas", {}).get("hp_delta", 0)),
        "sta_delta": -10,
        "mp_delta": -5 if "Mage" in str(char.get("archetype", "")) else 0,
        "blood_mp_delta": -6 if telem.get("use_ormundr_blood_mp") else 0,
        "strain_delta": 5,
        "bc_delta": 1000,
        "xp_delta": 500,
        "new_injury": None,
        "updated_location": "100 Belvidere Ave Slag-Citadel Courtyard Gates",
        "telemetry": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.00,
        },
        "model_used": "deterministic_offline_kernel",
        "tokens_used": 0,
        "estimated_cost_usd": 0.00,
        "fallback_triggered": True,
        "latency_ms": 0,
        "event_phase": context.event_phase,
    }


def generate_qte_finisher_narrative(
    context: EventNarrativeContext,
    is_success: Optional[bool] = None,
    recoil_damage: Optional[int] = None,
    total_roll: Optional[int] = None,
    dc: int = 13,
) -> Dict[str, Any]:
    """Module 5: QTE Finisher Climax & 1-of-1 Relic Bestowal Generator (5 finishers, DC 13 check, 0 recoil vs 10 recoil, guaranteed minting of [LA-01] Aegis of the Detangled Archon)."""
    choice = (context.qte_choice or "DETANGLED_SEVERANCE_STRIKE").upper()
    char = context.character or {}
    char_name = char.get("name", "Jarl Banki")
    relic_name = "[LA-01] Aegis of the Detangled Archon"
    relic_serial = "LA-ARCHON-07882-001"

    if is_success is None:
        roll_val = total_roll if total_roll is not None else 17
        is_success = roll_val >= dc
    if total_roll is None:
        total_roll = 17 if is_success else 11
    if recoil_damage is None:
        recoil_damage = 0 if is_success else 10

    if "HORIZONTAL" in choice:
        finisher_title = "HORIZONTAL SQUARE — FOUR-FOLD STARMETAL SEVERANCE"
        finisher_move = "a rapid 4-hit geometric rhombic slash that shears Malakor's limbs cleanly along fractured chitin seams"
    elif "FULCRUM" in choice:
        finisher_title = "SAVAGE FULCRUM — HYDRAULIC SPINE-BREAKER"
        finisher_move = "driving your blade deep behind the neural core, using kinetic leverage to wrench the spinal column free"
    elif "SINGULARITY" in choice or "LANCE" in choice:
        finisher_title = "OVERCHARGE SINGULARITY RAIL-LANCE"
        finisher_move = "compressing stored Arcane Flux into a dielectric hyper-velocity beam that punches clean through the tesseract core"
    elif "GINNUNGAGAP" in choice or "WYRM" in choice:
        finisher_title = "ORMUNDR & BANKI — GINNUNGAGAP EXTINCTION JAW"
        finisher_move = "Ormundr flash-freezing the archon's chassis in sub-zero cryo-plasma while you deliver a shattering downward execution blow"
    else:
        finisher_title = "DETANGLED SEVERANCE STRIKE"
        finisher_move = "channeling the raw unbridled Yggdrasil ley-currents straight through the archon's golden sternum"

    if is_success:
        result_badge = "[CRITICAL QTE SUCCESS // PERFECT FINISHER]"
        climax_beat = (
            f"1. **{result_badge}**: With lightning reflexes (Roll: `{total_roll}` vs DC `{dc}`), you execute **{finisher_title}**! "
            f"You commit to {finisher_move}. The strike connects with flawless mathematical precision—bypassing 100% of remaining DT "
            f"and cleaving through the glowing tesseract sternum. Zero recoil is suffered as the blade glides through severed code!"
        )
        collapse_beat = (
            "2. **[THE ARCHON'S EXTINCTION & DISSOLUTION]**: Malakor stiffens. An ear-splitting crystalline chord reverberates through "
            "the twilight air. Golden-amber glyphs fracture across his chassis, peeling away like burning parchment into the indigo sky. "
            "With a final, hollow digital groan, the Sovereign Quarantine Overlord of Sector 0 collapses into harmless runic ash!"
        )
        xp_gain = 3000
        bc_gain = 6000
    else:
        result_badge = "[COSTLY QTE RESOLUTION // SINGULARITY BACKFIRE]"
        climax_beat = (
            f"1. **{result_badge}**: Under extreme gravitational strain (Roll: `{total_roll}` vs DC `{dc}`), you force through "
            f"**{finisher_title}**! You commit to {finisher_move}. The core is severed, but the collapsing singularity destabilizes "
            f"in a concussive electrostatic shockwave—flinging you backward into the Mack Anthem's bull-bar for **{recoil_damage} recoil damage**!"
        )
        collapse_beat = (
            "2. **[RECOVERY & OVERLORD COLLAPSE]**: You roll back to your feet, spitting ozone and dust. Through the smoke, Malakor's "
            "severed frame buckles to its knees. The gravitational vortex collapses in on itself, crushing the remaining chassis into "
            "inert slag. Sector 0's quarantine is broken!"
        )
        xp_gain = 2500
        bc_gain = 5000

    relic_beat = (
        f"3. **[1-OF-1 LA RELIC CLAIM // {relic_name}]**: In the smoking crater where the tesseract core detonated, a pulsing "
        f"crystalline aegis rests upon the scorched asphalt. You reach down and claim **{relic_name}** (+5 Level 5 Masterwork Relic | "
        f"Unique Serial: `{relic_serial}`). As you clasp it to your breastplate, a permanent protective aura (-2 Enemy DT within 30 ft, "
        f"+3 Saving Throws) locks into your character sheet!"
    )

    victory_beat = (
        f"4. **[VICTORY OVER SECTOR 0 // ADVANCEMENT TO LEVEL 6]**: Down in the bedrock vaults, the heavy steel doors open. "
        f"All 110 civilians emerge into the twilight to witness the liberated sky. A massive injection of **+{xp_gain} XP** advances "
        f"you to **Level 6**! Broadcast wallet surges by **+{bc_gain} BC**! 100 Belvidere Ave Slag-Citadel stands triumphant!\n\n"
        f"⚠️ [WORLD EVENT COMPLETED]: Sector 0 Detangling Wave successfully repelled. All 5 Assault Waves defeated. Citadel secured!"
    )

    announcer = (
        f"«BROADCAST OVERLAY // SECTOR-07882 // THE FINISHER CLIMAX»\n"
        f"\"DOWN GOES THE SOVEREIGN OVERLORD! {char_name} EXECUTES {finisher_title}! "
        f"MALAKOR IS DESTROYED! THE 1-OF-1 RELIC {relic_name} HAS BEEN MINTED! "
        f"LEVEL 6 ADVANCEMENT CONFIRMED! THE SLAG-CITADEL HOLDS!\""
    )

    return {
        "announcer_commentary": announcer,
        "narrative_execution": f"{climax_beat}\n\n{collapse_beat}\n\n{relic_beat}\n\n{victory_beat}",
        "announcer_block": announcer,
        "narrative_block": f"{climax_beat}\n\n{collapse_beat}\n\n{relic_beat}\n\n{victory_beat}",
        "next_threat_telegraph": "Worldwide Detangling Wave Event Completed. All 5 assault waves cleared. Citadel holds.",
        "hp_delta": -recoil_damage,
        "sta_delta": -15,
        "mp_delta": 0,
        "blood_mp_delta": 0,
        "strain_delta": 0,
        "bc_delta": bc_gain,
        "xp_delta": xp_gain,
        "new_injury": None,
        "updated_location": "100 Belvidere Ave Slag-Citadel (Sovereign Victory)",
        "telemetry": {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
            "estimated_cost_usd": 0.00,
        },
        "model_used": "deterministic_offline_kernel",
        "tokens_used": 0,
        "estimated_cost_usd": 0.00,
        "fallback_triggered": True,
        "latency_ms": 0,
        "event_phase": context.event_phase,
    }


def generate_deterministic_event_fallback(
    event_context_or_phase: Union[Dict[str, Any], EventNarrativeContext, str] = "EVENT_IGNITION",
    *args: Any,
    wave_number: int = 0,
    prep_action: str = "",
    character: Optional[Dict[str, Any]] = None,
    kernel_telemetry: Optional[Dict[str, Any]] = None,
    world_state: Optional[Dict[str, Any]] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    High-fidelity deterministic offline narrative fallback kernel conforming strictly to EVENT_SPECIFICATION.md §7.5.
    100% offline, zero external cloud tokens, zero API dependencies.
    """
    # Parse positional *args if supplied
    if args:
        if isinstance(args[0], int):
            wave_number = args[0]
            if len(args) > 1 and isinstance(args[1], str):
                prep_action = args[1]
            if len(args) > 2 and isinstance(args[2], dict) and character is None:
                character = args[2]
            if len(args) > 3 and isinstance(args[3], dict) and kernel_telemetry is None:
                kernel_telemetry = args[3]
            if len(args) > 4 and isinstance(args[4], dict) and world_state is None:
                world_state = args[4]
        elif isinstance(args[0], dict):
            if character is None:
                character = args[0]
            if len(args) > 1 and isinstance(args[1], dict) and world_state is None:
                world_state = args[1]
        elif isinstance(args[0], str) and not prep_action:
            prep_action = args[0]

    if "wave_number" in kwargs:
        wave_number = int(kwargs["wave_number"])
    if "character" in kwargs and kwargs["character"] is not None:
        character = kwargs["character"]
    if "world_state" in kwargs and kwargs["world_state"] is not None:
        world_state = kwargs["world_state"]
    if "prep_action" in kwargs and kwargs["prep_action"]:
        prep_action = str(kwargs["prep_action"])

    if isinstance(event_context_or_phase, EventNarrativeContext):
        context = event_context_or_phase
    elif isinstance(event_context_or_phase, dict):
        d = event_context_or_phase
        context = EventNarrativeContext(
            event_phase=str(d.get("event_phase", "EVENT_IGNITION")),
            character=d.get("character") or character,
            world_state=d.get("world_state") or world_state,
            kernel_telemetry=d.get("kernel_telemetry") or kernel_telemetry,
            wave_number=int(d.get("wave_number", wave_number or 0)),
            protocol_key=d.get("protocol_key") or kwargs.get("protocol_key"),
            activity_key=d.get("activity_key") or kwargs.get("activity_key"),
            malakor_state=d.get("malakor_state") or kwargs.get("malakor_state"),
            qte_choice=d.get("qte_choice") or kwargs.get("qte_choice"),
            prep_action=str(d.get("prep_action") or prep_action or ""),
            forced_variant_index=kwargs.get("forced_variant_index"),
            extra_instructions=kwargs.get("extra_instructions"),
            prompt=kwargs.get("prompt"),
        )
    else:
        context = EventNarrativeContext(
            event_phase=str(event_context_or_phase),
            character=character,
            world_state=world_state,
            kernel_telemetry=kernel_telemetry,
            wave_number=wave_number,
            protocol_key=kwargs.get("protocol_key"),
            activity_key=kwargs.get("activity_key"),
            malakor_state=kwargs.get("malakor_state"),
            qte_choice=kwargs.get("qte_choice"),
            prep_action=prep_action,
            forced_variant_index=kwargs.get("forced_variant_index"),
            extra_instructions=kwargs.get("extra_instructions"),
            prompt=kwargs.get("prompt"),
        )

    phase_clean = str(context.event_phase).upper().strip()

    if "IGNITION" in phase_clean or "DETANGLING_WAVE" in phase_clean:
        return generate_event_ignition_narrative(context)
    elif "QTE" in phase_clean or "FINISHER" in phase_clean:
        return generate_qte_finisher_narrative(
            context,
            is_success=kwargs.get("is_success"),
            recoil_damage=kwargs.get("recoil_damage"),
            total_roll=kwargs.get("total_roll"),
            dc=kwargs.get("dc", 13),
        )
    elif "MALAKOR" in phase_clean or (context.wave_number == 5 and "PREP" not in phase_clean):
        return generate_malakor_boss_narrative(context)
    elif "PREP" in phase_clean or "PROTOCOL" in phase_clean or context.protocol_key or context.activity_key or "ACTIVITY" in phase_clean:
        return generate_prep_protocol_narrative(context)
    else:
        return generate_wave_assault_narrative(context)

