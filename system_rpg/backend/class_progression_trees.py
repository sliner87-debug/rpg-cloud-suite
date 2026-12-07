"""
20-Level Progression-Based Class Architecture (D&D / Tabletop RPG Standard).
Covers all 9 Base Classes from Level 1 to Level 20:
- WARRIOR (Kinetic Vanguard)
- MAGE (Arcane Ley-Weaver)
- ROGUE (Glitch-Infiltrator)
- CLERIC (Covenant Templar)
- RUNESMITH (Elder Futhark Engraver / Tech-Forgemaster)
- RANGER (Wildland Marksman)
- PALADIN (Oath-Bound Crusader)
- PSIONIC (Thought-Weft Manifester)
- PATHLESS (The Unbound System-Breaker)

RULE COMPLIANCE:
Features and abilities are grounded in universal archetypal class doctrine,
and are NOT based on specific people unless the class directly calls for such.
"""

from typing import Dict, Any, List, Optional


def _prof_bonus(lvl: int) -> int:
    if lvl <= 4:
        return 2
    elif lvl <= 8:
        return 3
    elif lvl <= 12:
        return 4
    elif lvl <= 16:
        return 5
    return 6


def get_proficiency_bonus(lvl: int) -> int:
    """Calculates D&D standard proficiency bonus for level 1-20."""
    return _prof_bonus(max(1, min(20, int(lvl))))


# ==============================================================================
# 1. WARRIOR: 20-LEVEL PROGRESSION (KINETIC VANGUARD)
# ==============================================================================
WARRIOR_TREE: Dict[str, Any] = {
    "class_key": "WARRIOR",
    "title": "Warrior (Kinetic Vanguard)",
    "hit_die": "d10",
    "stamina_die": "d12",
    "primary_attributes": ["STR", "CON"],
    "saving_throws": ["STR", "CON"],
    "armor_proficiencies": ["Light Armor", "Medium Armor", "Heavy Armor", "Shields", "Exo-Rigs"],
    "weapon_proficiencies": ["Simple Weapons", "Martial Weapons", "Heavy Two-Handed Weapons"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Fighting Style Discipline",
                    "type": "CHOICE",
                    "desc": "Adopt a specialized martial combat doctrine.",
                    "choices": [
                        {"name": "Great Weapon Combat", "effect": "Reroll 1s and 2s on damage dice with two-handed heavy melee weapons."},
                        {"name": "Vanguard Bastion Defense", "effect": "+1 permanent armor Damage Threshold (DT) while wearing armor."},
                        {"name": "Dual-Weapon Agility", "effect": "Add full ability modifier to off-hand weapon attacks."},
                        {"name": "Interception Guard", "effect": "Reaction: Reduce incoming damage to an adjacent ally by 1d10 + STR."},
                    ],
                },
                {
                    "name": "Second Wind",
                    "type": "ACTIVE",
                    "desc": "Tap into internal reserve stamina to recover vitality in the heat of battle.",
                    "effect": "Bonus Action: Restore 1d10 + Level HP once per encounter; refunds +10 Stamina.",
                    "cost": {"ap": 1, "sta": 0},
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Action Surge",
                    "type": "ACTIVE",
                    "desc": "Push your physical envelope beyond limits for a brief instant.",
                    "effect": "Gain +1 Action Point (AP) on your turn. Recharges on Short Rest / Encounter Reset.",
                    "cost": {"ap": 0, "sta": 10},
                },
                {
                    "name": "Kinetic Impact",
                    "type": "PASSIVE",
                    "desc": "Heavy melee strikes harness kinetic acceleration, ignoring 2 points of enemy Damage Threshold (DT).",
                },
            ]
        },
        3: {
            "features": [
                {
                    "name": "Martial Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Commit to an elite specialization: Juggernaut Berserker, Slag Shieldmaster, or Arms Tactician.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Vanguard Tactical Stance",
                    "type": "CHOICE",
                    "desc": "Choose your primary combat stance technique.",
                    "choices": [
                        {"name": "Sundering Vault-Cleave", "effect": "2 AP: Leap 20 ft and strike for 2d10 + STR damage; DC 14 CON save or knocked Prone."},
                        {"name": "Shield-Ram Concussion", "effect": "2 AP: Slam with shield for 1d10 + STR damage; pushes target 15 ft and Staggers."},
                        {"name": "Sweeping Bladework", "effect": "2 AP: Strike up to 3 adjacent targets for 1d12 + STR damage each."},
                    ],
                },
            ]
        },
        4: {
            "features": [
                {
                    "name": "Attribute Score Improvement / Martial Feat",
                    "type": "ASI_FEAT",
                    "desc": "Increase one attribute by +2, or two attributes by +1, or select 1 Martial Feat.",
                }
            ]
        },
        5: {
            "features": [
                {
                    "name": "Extra Attack (I)",
                    "type": "PASSIVE",
                    "desc": "You can attack twice whenever you take the Attack action on your turn.",
                },
                {
                    "name": "Breaching Momentum",
                    "type": "PASSIVE",
                    "desc": "Parrying or deflecting a melee attack immediately grants Advantage on your next strike.",
                },
            ]
        },
        6: {
            "features": [
                {
                    "name": "Iron Shell Bulwark",
                    "type": "REACTION",
                    "desc": "Anchor your footing and lock your chassis against incoming devastation.",
                    "effect": "Reaction: Gain +4 Temporary DT against an incoming physical attack; immune to knockback.",
                    "cost": {"reaction": 1, "sta": 10},
                },
                {
                    "name": "Martial Conditioning",
                    "type": "PASSIVE",
                    "desc": "+10 Max Stamina, and movement speed increases by +10 ft in heavy armor.",
                },
            ]
        },
        7: {
            "features": [
                {
                    "name": "Subclass Archetype Feature (Level 7)",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Unlocks specialized advanced technique based on your chosen archetype.",
                }
            ]
        },
        8: {
            "features": [
                {
                    "name": "Attribute Score Improvement / Martial Feat",
                    "type": "ASI_FEAT",
                    "desc": "Increase one attribute by +2, or two attributes by +1, or select 1 Martial Feat.",
                }
            ]
        },
        9: {
            "features": [
                {
                    "name": "Indomitable (1 Use)",
                    "type": "ACTIVE",
                    "desc": "Reroll a failed saving throw or resist an involuntary stagger. Recharges on Rest.",
                }
            ]
        },
        10: {
            "features": [
                {
                    "name": "Subclass Archetype Feature (Level 10)",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Advanced combat feature from your chosen specialization.",
                },
                {
                    "name": "Heavy Weapon Mastery",
                    "type": "PASSIVE",
                    "desc": "Critical hits with heavy weapons add your full CON modifier as true crushing damage.",
                },
            ]
        },
        11: {
            "features": [
                {
                    "name": "Extra Attack (II)",
                    "type": "PASSIVE",
                    "desc": "You can attack three times whenever you take the Attack action on your turn.",
                },
                {
                    "name": "Armor-Cracking Shockwave",
                    "type": "ACTIVE",
                    "desc": "Slam the ground or armor plate, stripping 3 DT from all enemies within 15 ft for 2 turns.",
                    "cost": {"ap": 1, "sta": 15},
                },
            ]
        },
        12: {
            "features": [
                {
                    "name": "Attribute Score Improvement / Martial Feat",
                    "type": "ASI_FEAT",
                    "desc": "Increase one attribute by +2, or two attributes by +1, or select 1 Martial Feat.",
                }
            ]
        },
        13: {
            "features": [
                {
                    "name": "Indomitable (2 Uses)",
                    "type": "PASSIVE",
                    "desc": "You can reroll failed saving throws twice between rests.",
                },
                {
                    "name": "Unshakable Vanguard",
                    "type": "PASSIVE",
                    "desc": "Advantage on all saving throws against being Stunned, Prone, or Disarmed.",
                },
            ]
        },
        14: {
            "features": [
                {
                    "name": "Subclass Archetype Feature (Level 14)",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Penultimate specialization masterwork technique.",
                }
            ]
        },
        15: {
            "features": [
                {
                    "name": "Relentless Assault",
                    "type": "PASSIVE",
                    "desc": "Landing a Critical Hit immediately refunds 1 Action Point (AP).",
                }
            ]
        },
        16: {
            "features": [
                {
                    "name": "Attribute Score Improvement / Martial Feat",
                    "type": "ASI_FEAT",
                    "desc": "Increase one attribute by +2, or two attributes by +1, or select 1 Martial Feat.",
                }
            ]
        },
        17: {
            "features": [
                {
                    "name": "Action Surge (2 Uses)",
                    "type": "PASSIVE",
                    "desc": "Action Surge can be used twice per encounter (once per turn maximum).",
                },
                {
                    "name": "Indomitable (3 Uses)",
                    "type": "PASSIVE",
                    "desc": "Three uses of Indomitable between rests.",
                },
            ]
        },
        18: {
            "features": [
                {
                    "name": "Subclass Capstone (Level 18)",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "The ultimate technique of your chosen archetype.",
                }
            ]
        },
        19: {
            "features": [
                {
                    "name": "Attribute Score Improvement / Epic Boon Feat",
                    "type": "ASI_FEAT",
                    "desc": "Increase one attribute by +2, or choose an Epic Martial Boon.",
                }
            ]
        },
        20: {
            "features": [
                {
                    "name": "Avatar of War (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You have attained the pinnacle of mortal martial supremacy.",
                    "effect": "Permanent +4 STR and +4 CON (can exceed 20, max 24). You gain Extra Attack (III), striking four times per attack action. You are completely immune to critical hits and involuntary displacement.",
                }
            ]
        },
    },
}

# ==============================================================================
# 2. MAGE: 20-LEVEL PROGRESSION (ARCANE LEY-WEAVER)
# ==============================================================================
MAGE_TREE: Dict[str, Any] = {
    "class_key": "MAGE",
    "title": "Mage (Arcane Ley-Weaver)",
    "hit_die": "d6",
    "stamina_die": "d8",
    "primary_attributes": ["INT", "WIS"],
    "saving_throws": ["INT", "WIS"],
    "armor_proficiencies": ["Robes", "Light Hazard-Weave", "Aetheric Conduit Rigs"],
    "weapon_proficiencies": ["Daggers", "Quarterstaves", "Light Crossbows", "Runic Foci"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Arcane Spellcasting & Ley-Geometry",
                    "type": "PASSIVE",
                    "desc": "Cast spells drawn from the Arcane Tradition using Mana (MP).",
                },
                {
                    "name": "Aetheric Ward",
                    "type": "ACTIVE",
                    "desc": "Manifest a shimmering barrier of geometric force absorbing damage equal to twice your Mage level + INT.",
                    "cost": {"ap": 1, "mp": 6},
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Aetheric Overcharge (Mana Forking)",
                    "type": "PASSIVE",
                    "desc": "Spells have a 30% chance to trigger Mana Forking, duplicating the effect against a second target within 20 ft for 0 additional MP.",
                },
                {
                    "name": "Font of Aether",
                    "type": "ACTIVE",
                    "desc": "Convert 20 Stamina into 10 MP once per short rest.",
                },
            ]
        },
        3: {
            "features": [
                {
                    "name": "Arcane Tradition Archetype",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Arcane Elementalist, Spatial Warp-Weaver, or Aether Ley-Channeler.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Level 2 Spellcasting Mastery",
                    "type": "CHOICE",
                    "desc": "Select signature 2nd-tier arcane evocation.",
                    "choices": [
                        {"name": "Crystalline Rail-Lance", "effect": "2 AP, 12 MP: 40-ft piercing beam dealing 2d8 + INT Force, ignoring 4 DT."},
                        {"name": "Cryo-Stasis Glaze", "effect": "2 AP, 10 MP: 20-ft cone dealing 2d6 Cold and rooting targets for 1 turn."},
                        {"name": "Voltaic Chain-Arc", "effect": "2 AP, 12 MP: Jump across 3 targets for 2d6 + INT Lightning."},
                    ],
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Spell Feat", "type": "ASI_FEAT", "desc": "+2 to INT, or +1 to two attributes, or 1 Metamagic Feat."}
            ]
        },
        5: {
            "features": [
                {
                    "name": "Tier 3 High Evocations",
                    "type": "PASSIVE",
                    "desc": "Unlock 3rd-tier spells (Fireball, Ley-Lightning, Counter-Disruption).",
                },
                {
                    "name": "Arcane Spell Piercing",
                    "type": "PASSIVE",
                    "desc": "All offensive spells ignore 4 points of armor Damage Threshold.",
                },
            ]
        },
        6: {
            "features": [
                {
                    "name": "Phase-Blink Refraction",
                    "type": "REACTION",
                    "desc": "Reaction: 15-ft micro-blink upon being targeted; attacker has Disadvantage and damage is halved.",
                    "cost": {"reaction": 1, "mp": 8},
                },
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Specialization school boon."},
            ]
        },
        7: {
            "features": [
                {"name": "Ley-Line Attunement", "type": "PASSIVE", "desc": "Recover +3 MP per turn passively while conscious."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Spell Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Arcane Feat."}
            ]
        },
        9: {
            "features": [
                {
                    "name": "Arcane Counter-Matrix",
                    "type": "REACTION",
                    "desc": "Reaction: Counter an enemy ability or spell within 60 ft; DC 14 INT check to neutralize completely.",
                    "cost": {"reaction": 1, "mp": 12},
                }
            ]
        },
        10: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Mastery feature of your school."},
                {"name": "Empowered Evocation", "type": "PASSIVE", "desc": "Add INT modifier to all damage rolls of arcane spells."},
            ]
        },
        11: {
            "features": [
                {
                    "name": "Sixth-Tier Arcanum",
                    "type": "PASSIVE",
                    "desc": "Unlock high arcanum spells: Disintegrate, Continental Ley-Sunder, Contingency.",
                }
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Spell Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Arcane Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Aetheric Shielding Matrix", "type": "PASSIVE", "desc": "Resistance to Arcane, Fire, Cold, and Lightning damage."}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "High specialization power."}
            ]
        },
        15: {
            "features": [
                {
                    "name": "Spell Mastery (Tier 1 & 2)",
                    "type": "PASSIVE",
                    "desc": "Select one Tier-1 spell and one Tier-2 spell to cast at 0 MP cost indefinitely.",
                }
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Spell Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Arcane Feat."}
            ]
        },
        17: {
            "features": [
                {
                    "name": "Ninth-Tier Reality Arcanum",
                    "type": "PASSIVE",
                    "desc": "Unlock ultimate spells: Time Stop, Reality Tear, Meteor Swarm.",
                }
            ]
        },
        18: {
            "features": [
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Pinnacle school masterwork."}
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Arcane Boon or +2 INT."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Archmage of the Ley-Veins (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You become a living nexus of planetary mana.",
                    "effect": "Permanent +4 INT and +4 WIS (can exceed 20, max 24). Once per encounter, you can double-cast any spell for 0 MP with instant resolution. You are completely immune to magical silence and Counterspell.",
                }
            ]
        },
    },
}

# ==============================================================================
# 3. ROGUE: 20-LEVEL PROGRESSION (GLITCH-INFILTRATOR)
# ==============================================================================
ROGUE_TREE: Dict[str, Any] = {
    "class_key": "ROGUE",
    "title": "Rogue (Glitch-Infiltrator)",
    "hit_die": "d8",
    "stamina_die": "d10",
    "primary_attributes": ["DEX", "INT"],
    "saving_throws": ["DEX", "INT"],
    "armor_proficiencies": ["Light Armor", "Stealth Hazard Vests"],
    "weapon_proficiencies": ["Simple Weapons", "Hand Crossbows", "Longswords", "Rapiers", "Shortswords", "SMGs"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Sneak / Exploit Attack (+1d6)",
                    "type": "PASSIVE",
                    "desc": "Deal an extra 1d6 damage to targets you have Advantage against, or that are engaged with an ally.",
                },
                {
                    "name": "Expertise (I)",
                    "type": "PASSIVE",
                    "desc": "Double proficiency bonus on two chosen skills (e.g. Stealth, Lockpicking, Perception).",
                },
                {
                    "name": "Exploit Vulnerability",
                    "type": "PASSIVE",
                    "desc": "Critical hit threat range expands to 19–20 on D20 rolls.",
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Cunning Action",
                    "type": "ACTIVE",
                    "desc": "Dash, Disengage, or Hide as a 0 AP Free Action / Bonus Action on each of your turns.",
                }
            ]
        },
        3: {
            "features": [
                {
                    "name": "Roguish Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Shadow Assassin, Saboteur Engineer, or Glitch-Stalker Splicer.",
                    "archetype_unlock": True,
                },
                {"name": "Sneak Attack (+2d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +2d6."},
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Mobility Feat", "type": "ASI_FEAT", "desc": "+2 DEX, or +1 to two attributes, or 1 Stealth Feat."}
            ]
        },
        5: {
            "features": [
                {
                    "name": "Uncanny Dodge",
                    "type": "REACTION",
                    "desc": "Reaction: Halve incoming attack damage from an attacker you can see.",
                    "cost": {"reaction": 1, "sta": 6},
                },
                {"name": "Sneak Attack (+3d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +3d6."},
            ]
        },
        6: {
            "features": [
                {"name": "Expertise (II)", "type": "PASSIVE", "desc": "Double proficiency bonus on two additional skills."},
                {
                    "name": "Smoke-Veil Vanish",
                    "type": "REACTION",
                    "desc": "Reaction: Detonate electromagnetic smoke bead to break line of sight, gain Concealment and +4 to next action.",
                    "cost": {"reaction": 1, "sta": 8},
                },
            ]
        },
        7: {
            "features": [
                {
                    "name": "Evasion",
                    "type": "PASSIVE",
                    "desc": "Upon successful DEX saving throw against area effects, take 0 damage; take half on failure.",
                },
                {"name": "Sneak Attack (+4d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +4d6."},
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/INT, or 1 Feat."}
            ]
        },
        9: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 9)", "type": "SUBCLASS_FEATURE", "desc": "Advanced archetype feature."},
                {"name": "Sneak Attack (+5d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +5d6."},
            ]
        },
        10: {
            "features": [
                {"name": "Bonus Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "Bonus ASI or Feat at Level 10."}
            ]
        },
        11: {
            "features": [
                {
                    "name": "Reliable Talent",
                    "type": "PASSIVE",
                    "desc": "Whenever you make an ability check with proficiency, treat any d20 roll of 1–9 as a 10.",
                },
                {"name": "Sneak Attack (+6d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +6d6."},
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/INT, or 1 Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 13)", "type": "SUBCLASS_FEATURE", "desc": "High-tier archetype technique."},
                {"name": "Sneak Attack (+7d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +7d6."},
            ]
        },
        14: {
            "features": [
                {
                    "name": "Blindsense",
                    "type": "PASSIVE",
                    "desc": "Aware of the exact location of any hidden or invisible creatures within 30 ft, provided you can hear.",
                }
            ]
        },
        15: {
            "features": [
                {
                    "name": "Slippery Mind",
                    "type": "PASSIVE",
                    "desc": "Gain proficiency in WIS saving throws; immune to mind-control and psychic tracking.",
                },
                {"name": "Sneak Attack (+8d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +8d6."},
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/INT, or 1 Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "Subclass Capstone (Level 17)", "type": "SUBCLASS_FEATURE", "desc": "Archetype capstone ability."},
                {"name": "Sneak Attack (+9d6)", "type": "PASSIVE", "desc": "Sneak attack damage increases to +9d6."},
            ]
        },
        18: {
            "features": [
                {
                    "name": "Elusive",
                    "type": "PASSIVE",
                    "desc": "No attack roll can ever have Advantage against you as long as you aren't incapacitated.",
                }
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Infiltration Boon or +2 DEX."},
                {"name": "Sneak Attack (+10d6)", "type": "PASSIVE", "desc": "Sneak attack damage reaches peak +10d6."},
            ]
        },
        20: {
            "features": [
                {
                    "name": "Stroke of Genius / Ghost in the Shell (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You operate beyond the sensor limits of reality.",
                    "effect": "Permanent +4 DEX and +4 INT (can exceed 20, max 24). Once per short rest, you can turn any missed attack roll or failed ability check into a guaranteed Natural 20 Critical Hit. Your critical threat range is permanently 18–20.",
                }
            ]
        },
    },
}

# ==============================================================================
# 4. CLERIC: 20-LEVEL PROGRESSION (COVENANT TEMPLAR)
# ==============================================================================
CLERIC_TREE: Dict[str, Any] = {
    "class_key": "CLERIC",
    "title": "Cleric (Covenant Templar)",
    "hit_die": "d8",
    "stamina_die": "d10",
    "primary_attributes": ["WIS", "CHA"],
    "saving_throws": ["WIS", "CHA"],
    "armor_proficiencies": ["Light Armor", "Medium Armor", "Heavy Armor", "Shields"],
    "weapon_proficiencies": ["Simple Weapons", "Warhammers", "Maces", "Flails"],
    "levels": {
        1: {
            "features": [
                {"name": "Divine Covenant Spellcasting", "type": "PASSIVE", "desc": "Cast divine rites and prayers using MP."},
                {
                    "name": "Sanctuary Beacon",
                    "type": "PASSIVE",
                    "desc": "Emits a 20-ft aura granting all allies +1 DT and +2 to Tenacity/Saving throws.",
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Channel Divinity (1 Use)",
                    "type": "ACTIVE",
                    "desc": "Channel divine energy to Turn Undead/Aberrations or execute Sacred Covenant Burst (15-ft radius, 2d8 Radiant).",
                    "cost": {"ap": 1, "mp": 8},
                }
            ]
        },
        3: {
            "features": [
                {
                    "name": "Covenant Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Runesmith Theurge, Radiant Life-Warden, or Judicator Templar.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Level 2 Divine Rites",
                    "type": "CHOICE",
                    "desc": "Select signature 2nd-tier divine rite.",
                    "choices": [
                        {"name": "Radiant Judgement Smite", "effect": "2 AP, 10 MP: 1d10 + WIS Radiant + 1d6 Fire damage; doubles vs glitch/undead."},
                        {"name": "Covenant Aegis Shell", "effect": "1 AP, 8 MP: Manifest 15 HP ward shield on ally or self."},
                        {"name": "Purifying Dawnwave", "effect": "1 AP, 8 MP: Cleanse all poisons, bleeds, and debuffs within 20 ft."},
                    ],
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Holy Feat", "type": "ASI_FEAT", "desc": "+2 to WIS, or +1 to two attributes, or 1 Divine Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Destroy Aberrations / Revivify", "type": "PASSIVE", "desc": "Channel Divinity instantly destroys minor constructs below threshold."},
                {"name": "Hand of Salvation", "type": "REACTION", "desc": "Reaction: Absorb up to 16 incoming damage to an ally and heal 10 HP.", "cost": {"reaction": 1, "mp": 10}},
            ]
        },
        6: {
            "features": [
                {"name": "Channel Divinity (2 Uses)", "type": "PASSIVE", "desc": "Two uses of Channel Divinity between rests."},
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Covenant order feature."},
            ]
        },
        7: {
            "features": [
                {"name": "Radiant Aura Fortification", "type": "PASSIVE", "desc": "Sanctuary Beacon radius expands to 30 ft and grants +2 DT to allies."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Holy Feat", "type": "ASI_FEAT", "desc": "+2 to WIS/CHA, or 1 Divine Feat."},
                {"name": "Blessed Strike", "type": "PASSIVE", "desc": "+1d8 Radiant damage once per turn on weapon attacks."},
            ]
        },
        9: {
            "features": [
                {"name": "Holy Restoration Rites", "type": "PASSIVE", "desc": "Unlock Greater Restoration, Mass Cure, and Flame Strike."}
            ]
        },
        10: {
            "features": [
                {
                    "name": "Divine Intervention",
                    "type": "ACTIVE",
                    "desc": "Call upon your cosmic covenant patron. Roll d100: if roll <= Cleric Level, patron directly intervenes.",
                },
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Sacred masterwork feature."},
            ]
        },
        11: {
            "features": [
                {"name": "Sunbeam & Word of Recall", "type": "PASSIVE", "desc": "Access Tier-6 divine miracles."}
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Holy Feat", "type": "ASI_FEAT", "desc": "+2 to WIS/CHA, or 1 Holy Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Hallowed Bastion Dome", "type": "ACTIVE", "desc": "Erect 30-ft dome of pure radiant force repelling all hostile planar entities.", "cost": {"ap": 2, "mp": 20}}
            ]
        },
        14: {
            "features": [
                {"name": "Blessed Strike Improvement (+2d8)", "type": "PASSIVE", "desc": "Weapon strikes deal +2d8 Radiant damage."},
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "Advanced sacred doctrine."},
            ]
        },
        15: {
            "features": [
                {"name": "Holy Aura", "type": "PASSIVE", "desc": "Allies in your beacon have Advantage on all saving throws and attackers have Disadvantage."}
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Holy Feat", "type": "ASI_FEAT", "desc": "+2 to WIS/CHA, or 1 Holy Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "True Resurrection & Mass Heal", "type": "PASSIVE", "desc": "Access Tier-9 ultimate divine miracles."}
            ]
        },
        18: {
            "features": [
                {"name": "Channel Divinity (3 Uses)", "type": "PASSIVE", "desc": "Three uses of Channel Divinity between rests."},
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Archetype pinnacle ability."},
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Covenant Boon or +2 WIS."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Avatar of the Covenant (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You are the living incarnation of divine covenant on Earth.",
                    "effect": "Permanent +4 WIS and +4 CHA (can exceed 20, max 24). Divine Intervention succeeds automatically 100% of the time without a roll. You emit a permanent 30-ft radiant halo dealing 25 Radiant damage to enemies and restoring 15 HP to allies every turn.",
                }
            ]
        },
    },
}

# ==============================================================================
# 5. RUNESMITH: 20-LEVEL PROGRESSION (ELDER FUTHARK ENGRAVER)
# ==============================================================================
RUNESMITH_TREE: Dict[str, Any] = {
    "class_key": "RUNESMITH",
    "title": "Runesmith (Elder Futhark Engraver)",
    "hit_die": "d10",
    "stamina_die": "d10",
    "primary_attributes": ["INT", "STR"],
    "saving_throws": ["INT", "CON"],
    "armor_proficiencies": ["Light Armor", "Medium Armor", "Heavy Armor", "Shields", "Artificer Panoplies"],
    "weapon_proficiencies": ["Simple Weapons", "Warhammers", "Double-Bit Axes", "Bec-de-Corbin Picks", "Polearms"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Elder Futhark Inscription Artifice",
                    "type": "PASSIVE",
                    "desc": "Carve single-stave Elder Futhark runes into metal, bone, and bedrock.",
                },
                {
                    "name": "Master Inscriber (+1 Free Rune Slot, +25% Potency)",
                    "type": "PASSIVE",
                    "desc": "All equipped weapons and armor gain +1 free Rune Slot. Inscribed runes function with +25% potency and zero risk of misfire.",
                },
                {
                    "name": "Thurisaz Kinetic Discharge",
                    "type": "ACTIVE",
                    "desc": "15-ft cone strike: 2d8 Force + 1d6 Voltaic damage; strips 3 points of enemy DT.",
                    "cost": {"ap": 2, "sta": 8, "mp": 6},
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Runic Energy Pool",
                    "type": "PASSIVE",
                    "desc": "Maintain a pool of Runic Charges (equal to Runesmith Level + INT) to power glyphs without draining mana.",
                },
                {
                    "name": "Uruz Adrenal Infusion",
                    "type": "ACTIVE",
                    "desc": "Activate ox-rune in weapon: Next strike adds +2d8 Force damage and knocks target back 15 ft.",
                    "cost": {"ap": 1, "sta": 8},
                },
            ]
        },
        3: {
            "features": [
                {
                    "name": "Runecraft Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Dvergr Artificer, Runic Juggernaut, or Seidr Glyphicist.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Algiz Aegis Warding",
                    "type": "REACTION",
                    "desc": "Reaction: Manifest shimmering elk-rune barrier absorbing up to 20 damage; unspent barrier energy converted to +5 bonus damage on next attack.",
                    "cost": {"reaction": 1, "mp": 8},
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Artificer Feat", "type": "ASI_FEAT", "desc": "+2 to INT/STR, or 1 Inscription Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Extra Attack (I)", "type": "PASSIVE", "desc": "Attack twice per Attack action."},
                {
                    "name": "Bindrune Synthesis (Dual-Staves)",
                    "type": "PASSIVE",
                    "desc": "Combine 2 compatible runes on polar or orthogonal grids into a unified bindrune.",
                },
            ]
        },
        6: {
            "features": [
                {"name": "Runic Hardening", "type": "PASSIVE", "desc": "All inscribed armor grants +2 additional passive Damage Threshold."},
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Specialized craft technique."},
            ]
        },
        7: {
            "features": [
                {"name": "Runic Resonance Field", "type": "PASSIVE", "desc": "Allies within 15 ft of you gain +1 DT and +2 damage to weapon attacks."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Artificer Feat", "type": "ASI_FEAT", "desc": "+2 to INT/STR, or 1 Feat."}
            ]
        },
        9: {
            "features": [
                {
                    "name": "Sowilo Solar Sunder",
                    "type": "ACTIVE",
                    "desc": "Strike with blinding sun-rune: 3d10 Radiant/Voltaic damage; strips 5 DT and blinds target for 1 turn.",
                    "cost": {"ap": 2, "sta": 12, "mp": 10},
                }
            ]
        },
        10: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Master smith feature."},
                {"name": "Tri-Bindrune Convergence (Three Staves)", "type": "PASSIVE", "desc": "Carve 3 staves into a single anchor with zero energetic friction."},
            ]
        },
        11: {
            "features": [
                {"name": "Runic Overcharge Discharge", "type": "ACTIVE", "desc": "Detonate a carved rune into a 30-ft shockwave dealing 5d10 Force damage and Staggering all hostiles.", "cost": {"ap": 2, "sta": 15}}
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Artificer Feat", "type": "ASI_FEAT", "desc": "+2 to INT/STR, or 1 Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Runic Earthshaper", "type": "ACTIVE", "desc": "Raise walls of magnetized basalt or slag pillars as tactical full-cover barriers.", "cost": {"ap": 1, "sta": 10}}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "Masterwork smith feature."}
            ]
        },
        15: {
            "features": [
                {"name": "Living Runic Armor", "type": "PASSIVE", "desc": "Inscribed armor regenerates 5 HP per turn and absorbs 1 critical hit per combat encounter."}
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Artificer Feat", "type": "ASI_FEAT", "desc": "+2 to INT/STR, or 1 Feat."}
            ]
        },
        17: {
            "features": [
                {
                    "name": "World-Tree Yggdrasil Inscription",
                    "type": "ACTIVE",
                    "desc": "Carve root-staves of Yggdrasil into reality: heals entire squad for 50 HP and cleanses all systemic debuffs.",
                    "cost": {"ap": 2, "mp": 25},
                }
            ]
        },
        18: {
            "features": [
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Pinnacle runecrafting feature."}
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Artificer Boon or +2 INT."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Prime Artificer of the Nine Realms (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "Your hammer can re-forge the foundational code of reality.",
                    "effect": "Permanent +4 INT and +4 STR (can exceed 20, max 24). All equipped gear gains +2 additional free Rune Slots. Inscribed bindrunes function with +50% potency. You can carve or re-tune runes in active combat as a Free Action.",
                }
            ]
        },
    },
}

# ==============================================================================
# 6. RANGER: 20-LEVEL PROGRESSION (WILDLAND MARKSMAN)
# ==============================================================================
RANGER_TREE: Dict[str, Any] = {
    "class_key": "RANGER",
    "title": "Ranger (Wildland Marksman)",
    "hit_die": "d10",
    "stamina_die": "d10",
    "primary_attributes": ["DEX", "WIS"],
    "saving_throws": ["DEX", "STR"],
    "armor_proficiencies": ["Light Armor", "Medium Armor", "Shields", "Camouflage Ghillie Rigs"],
    "weapon_proficiencies": ["Simple Weapons", "Martial Weapons", "Sniper Rifles", "Hunting Bows", "Daggers"],
    "levels": {
        1: {
            "features": [
                {"name": "Favored Enemy & Terrain Analysis", "type": "PASSIVE", "desc": "Advantage on tracking, surveying, and recalling lore regarding beasts, constructs, and aberrant anomalies."},
                {
                    "name": "Apex Predator's Eye",
                    "type": "PASSIVE",
                    "desc": "Identify enemy vulnerabilities, resistances, and remaining HP as a Free Action. Ranged attacks beyond 30 feet gain +2 to Hit.",
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Ranger Fighting Style",
                    "type": "CHOICE",
                    "desc": "Choose your primary ranged or skirmish doctrine.",
                    "choices": [
                        {"name": "Archery / Marksmanship", "effect": "+2 bonus to all ranged weapon attack rolls."},
                        {"name": "Two-Weapon Skirmishing", "effect": "Add ability modifier to off-hand melee attacks."},
                        {"name": "Close-Quarters Shooting", "effect": "No Disadvantage when making ranged attacks within 5 ft."},
                    ],
                },
                {"name": "Hunter's Mark / Tactical Quarry", "type": "ACTIVE", "desc": "Mark target: Weapon attacks deal an extra 1d6 damage to the quarry.", "cost": {"ap": 1, "sta": 6}},
            ]
        },
        3: {
            "features": [
                {
                    "name": "Ranger Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Marksman Ghost-Sniper, Beast-Binder Pack Master, or Appalachian Survivalist.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Twin-Fang Pinning Shot",
                    "type": "ACTIVE",
                    "desc": "Ranged attack dealing 1d10 + DEX damage; target must pass DC 14 STR save or be Immobilized for 1 turn.",
                    "cost": {"ap": 2, "sta": 12},
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Marksman Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/WIS, or 1 Sniper Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Extra Attack (I)", "type": "PASSIVE", "desc": "Attack twice per Attack action."},
                {
                    "name": "Tether-Line Disengage",
                    "type": "REACTION",
                    "desc": "Reaction: Grappling wire vaults 30 ft backward or to high ground away from melee attackers without provoking opportunity attacks.",
                    "cost": {"reaction": 1, "sta": 6},
                },
            ]
        },
        6: {
            "features": [
                {"name": "Greater Natural Explorer", "type": "PASSIVE", "desc": "Party cannot become lost non-magically; ignore difficult terrain."},
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Specialized ranger trait."},
            ]
        },
        7: {
            "features": [
                {"name": "Defensive Tactics / Evasion", "type": "PASSIVE", "desc": "Add +2 to AC/DT against consecutive attacks from the same target."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/WIS, or 1 Feat."},
                {"name": "Land's Stride", "type": "PASSIVE", "desc": "Moving through non-magical briars, rubble, and slag costs no extra movement."},
            ]
        },
        9: {
            "features": [
                {"name": "Lightning Arrow / Conjure Barrage", "type": "ACTIVE", "desc": "Fire projectile that detonates for 4d8 Lightning damage in a 20-ft radius.", "cost": {"ap": 2, "sta": 14, "mp": 8}}
            ]
        },
        10: {
            "features": [
                {"name": "Hide in Plain Sight & Nature's Veil", "type": "ACTIVE", "desc": "Turn completely invisible until the start of your next turn as a Bonus Action.", "cost": {"ap": 1, "sta": 10}},
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Master tracker ability."},
            ]
        },
        11: {
            "features": [
                {"name": "Multiattack Barrage", "type": "ACTIVE", "desc": "Make ranged attacks against any number of distinct enemies within 15 ft of a point.", "cost": {"ap": 2, "sta": 18}}
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/WIS, or 1 Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Vanish", "type": "PASSIVE", "desc": "Hide as a Free Action on your turn; cannot be tracked non-magically."}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "High specialization feature."}
            ]
        },
        15: {
            "features": [
                {"name": "Uncanny Senses", "type": "PASSIVE", "desc": "You cannot be blinded, surprised, or deceived by illusions within 60 ft."}
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to DEX/WIS, or 1 Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "Swift Quiver / Master Volley", "type": "PASSIVE", "desc": "Make two additional ranged attacks as a Bonus Action on each of your turns."}
            ]
        },
        18: {
            "features": [
                {"name": "Feral Senses", "type": "PASSIVE", "desc": "Attacking invisible creatures imposes no Disadvantage."},
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Archetype capstone ability."},
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Hunter Boon or +2 DEX."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Foe Slayer / Apex Sovereign Hunter (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You are the undisputed apex predator of broken Earth.",
                    "effect": "Permanent +4 DEX and +4 WIS (can exceed 20, max 24). Add your full WIS modifier to all attack and damage rolls with ranged and finesse weapons. Once per turn, a missed attack can be rerolled with a +10 bonus to Hit.",
                }
            ]
        },
    },
}

# ==============================================================================
# 7. PALADIN: 20-LEVEL PROGRESSION (OATH-BOUND CRUSADER)
# ==============================================================================
PALADIN_TREE: Dict[str, Any] = {
    "class_key": "PALADIN",
    "title": "Paladin (Oath-Bound Crusader)",
    "hit_die": "d10",
    "stamina_die": "d10",
    "primary_attributes": ["STR", "CHA"],
    "saving_throws": ["WIS", "CHA"],
    "armor_proficiencies": ["All Armor", "Shields", "Aegis Plate"],
    "weapon_proficiencies": ["Simple Weapons", "Martial Weapons", "Warhammers", "Bastard Swords"],
    "levels": {
        1: {
            "features": [
                {"name": "Divine Sense", "type": "ACTIVE", "desc": "Detect presence of aberrations, fiends, celestial, and glitch corruptions within 60 ft."},
                {"name": "Lay on Hands", "type": "ACTIVE", "desc": "Healing pool equal to 5 x Paladin level; can cure poisons and diseases.", "cost": {"ap": 1, "sta": 0}},
                {
                    "name": "Aura of the Sovereign Oath",
                    "type": "PASSIVE",
                    "desc": "While in the frontline vanguard, grants all allies within 30 ft +2 to Attack rolls and immunity to Fear and Panic.",
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Paladin Fighting Style",
                    "type": "CHOICE",
                    "desc": "Choose your sworn combat doctrine.",
                    "choices": [
                        {"name": "Blessed Warrior", "effect": "Learn 2 sacred cantrips; +1 DT while wearing heavy armor."},
                        {"name": "Great Weapon Fighting", "effect": "Reroll 1s and 2s on two-handed weapon damage."},
                        {"name": "Defense Protection", "effect": "+1 permanent armor DT."},
                    ],
                },
                {
                    "name": "Divine Smite",
                    "type": "PASSIVE",
                    "desc": "Upon hitting with a melee weapon, expend MP to deal an extra 2d8 Radiant damage (+1d8 per additional MP tier; +1d8 extra vs aberrations).",
                },
            ]
        },
        3: {
            "features": [
                {
                    "name": "Sacred Oath Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Citadel Aegis Sentinel, Solar Vengeance Inquisitor, or Dawnbringer Beacon Paragon.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Divine Health",
                    "type": "PASSIVE",
                    "desc": "Immunity to all biological diseases, atmospheric toxins, and viral parasites.",
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Oath Feat", "type": "ASI_FEAT", "desc": "+2 to STR/CHA, or 1 Holy Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Extra Attack (I)", "type": "PASSIVE", "desc": "Attack twice per Attack action."},
                {
                    "name": "Wrath of the Dawnbringer",
                    "type": "ACTIVE",
                    "desc": "15-ft arc strike dealing 2d10 + STR Physical + 1d8 Holy Solar; forces hit targets to focus hostility on the Paladin (DC 13 CHA Taunt).",
                    "cost": {"ap": 2, "sta": 10, "mp": 8},
                },
            ]
        },
        6: {
            "features": [
                {
                    "name": "Aura of Protection",
                    "type": "PASSIVE",
                    "desc": "Add your full CHA modifier to all saving throws for yourself and allies within 10 ft.",
                }
            ]
        },
        7: {
            "features": [
                {"name": "Subclass Oath Feature (Level 7)", "type": "SUBCLASS_FEATURE", "desc": "Sacred oath guardian feature."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to STR/CHA, or 1 Feat."}
            ]
        },
        9: {
            "features": [
                {
                    "name": "Divine Retribution Bulwark",
                    "type": "REACTION",
                    "desc": "Reaction: Interpose shield against strike; 100% of blocked damage reflected back to attacker as Radiant retaliation.",
                    "cost": {"reaction": 1, "sta": 10},
                }
            ]
        },
        10: {
            "features": [
                {"name": "Aura of Courage", "type": "PASSIVE", "desc": "Self and allies within 10 ft cannot be frightened."}
            ]
        },
        11: {
            "features": [
                {
                    "name": "Improved Divine Smite",
                    "type": "PASSIVE",
                    "desc": "All melee weapon strikes passively deal an extra +1d8 Radiant damage on every hit.",
                }
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to STR/CHA, or 1 Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Cleansing Touch", "type": "ACTIVE", "desc": "End one ongoing spell or status effect on yourself or a willing creature.", "cost": {"ap": 1, "sta": 8}}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Oath Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "Advanced oath authority."}
            ]
        },
        15: {
            "features": [
                {
                    "name": "Undying Sentinel",
                    "type": "PASSIVE",
                    "desc": "When reduced to 0 HP, drop to 1 HP instead once per long rest.",
                }
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to STR/CHA, or 1 Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "Destructive Smite & Holy Wave", "type": "PASSIVE", "desc": "Access Tier-5 oath smites."}
            ]
        },
        18: {
            "features": [
                {
                    "name": "Aura Expansion (30 ft)",
                    "type": "PASSIVE",
                    "desc": "Aura of Protection, Aura of Courage, and Oath Auras expand to 30-ft radius.",
                },
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Pinnacle oath transformation."},
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Crusader Boon or +2 CHA."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Living Holy Bastion / Solar Crusader Avatar (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You become a living avatar of sacred order and righteous wrath.",
                    "effect": "Permanent +4 STR and +4 CHA (can exceed 20, max 24). Once per day for 1 minute, you manifest radiant solar wings: recover 15 HP per turn, attacks deal +2d8 Radiant damage, and enemies in your aura have Disadvantage on all saves.",
                }
            ]
        },
    },
}

# ==============================================================================
# 8. PSIONIC: 20-LEVEL PROGRESSION (THOUGHT-WEFT MANIFESTER)
# ==============================================================================
PSIONIC_TREE: Dict[str, Any] = {
    "class_key": "PSIONIC",
    "title": "Psionic (Thought-Weft Manifester)",
    "hit_die": "d8",
    "stamina_die": "d8",
    "primary_attributes": ["INT", "WIS"],
    "saving_throws": ["INT", "WIS"],
    "armor_proficiencies": ["Light Armor", "Astral Weave Rigs", "Resonance Plating"],
    "weapon_proficiencies": ["Simple Weapons", "Mind Blades", "Foci", "Quarterstaves", "Ultrasonic Resonators"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Psionic Focus Discipline",
                    "type": "PASSIVE",
                    "desc": "Maintaining Psionic Focus grants +2 to Concentration saves; expending focus empowers strikes with +2d6 Telepathic/Force damage.",
                },
                {
                    "name": "Mind Thrust Concussion",
                    "type": "ACTIVE",
                    "desc": "30-ft blast dealing 2d8 + INT pure Psionic Force; DC 14 WIS save or Stunned; completely bypasses physical armor DT.",
                    "cost": {"ap": 2, "mp": 10},
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Psi Power Points Reservoir",
                    "type": "PASSIVE",
                    "desc": "Maintain internal Psi Point pool (equal to Psionic Level x 2 + INT) for augmenting powers.",
                },
                {"name": "Telekinetic Shove & Pull", "type": "ACTIVE", "desc": "Reposition a target or object up to 30 ft with pure mental force.", "cost": {"ap": 1, "mp": 6}},
            ]
        },
        3: {
            "features": [
                {
                    "name": "Psionic Discipline Archetype",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Thought-Weft Savant, Soulblade Duelist, or Psychic Warrior.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Inertial Thought Barrier",
                    "type": "REACTION",
                    "desc": "Reaction: Telekinetic dampening field absorbing up to 18 incoming damage and repelling melee attackers 10 ft.",
                    "cost": {"reaction": 1, "mp": 8},
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Psionic Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Psychic Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Psionic Surge", "type": "PASSIVE", "desc": "All psionic powers gain +1 die of damage; ignore mental resistance."},
                {"name": "Synaptic Overload", "type": "ACTIVE", "desc": "Shatter neural pathways of target: 3d10 Psychic damage and Disadvantage for 2 turns.", "cost": {"ap": 2, "mp": 14}},
            ]
        },
        6: {
            "features": [
                {"name": "Cognitive Penetration", "type": "PASSIVE", "desc": "Your mental strikes cannot be deflected by physical DT or mundane cover."},
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Specialized mental discipline."},
            ]
        },
        7: {
            "features": [
                {"name": "Astral Projection & Levitation", "type": "ACTIVE", "desc": "Gain a flying speed of 40 ft for 10 minutes.", "cost": {"ap": 1, "mp": 10}}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Feat."}
            ]
        },
        9: {
            "features": [
                {"name": "Psychic Crush", "type": "ACTIVE", "desc": "40-ft area telekinetic crush: 4d10 Force damage and knocks all targets Prone.", "cost": {"ap": 2, "mp": 16}}
            ]
        },
        10: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Master psychic feature."},
                {"name": "Thought Shield", "type": "PASSIVE", "desc": "Mind cannot be read; whenever you take psychic damage, attacker takes the same damage."},
            ]
        },
        11: {
            "features": [
                {"name": "Ultrasonic Neural Resonance", "type": "PASSIVE", "desc": "Crits with psionic attacks permanently Stun targets for 1 turn."}
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Telekinetic Armor Bastion", "type": "PASSIVE", "desc": "+3 permanent DT from continuous telekinetic deflection field."}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "High specialization feature."}
            ]
        },
        15: {
            "features": [
                {"name": "Cognitive Stasis Matrix", "type": "ACTIVE", "desc": "Freeze a target in absolute temporal stasis for 1 round (no saves).", "cost": {"ap": 2, "mp": 22}}
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Feat", "type": "ASI_FEAT", "desc": "+2 to INT/WIS, or 1 Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "Psionic Singularity", "type": "ACTIVE", "desc": "Collapse space into a singularity dealing 8d10 Force damage and pulling all targets 30 ft inward.", "cost": {"ap": 2, "mp": 26}}
            ]
        },
        18: {
            "features": [
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Pinnacle psychic masterwork."}
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Psionic Boon or +2 INT."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "Ascended Overmind / Pure Will Incarnate (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "Your conscious thought operates as a fundamental physical force.",
                    "effect": "Permanent +4 INT and +4 WIS (can exceed 20, max 24). Spend 0 Psi Points on 1st–3rd tier powers. You possess continuous 360-degree telepathic radar across 500 meters. Once per encounter, discharge an Astral Singularity dealing 10d10 True Force damage in a 30-ft sphere.",
                }
            ]
        },
    },
}

# ==============================================================================
# 9. PATHLESS: 20-LEVEL PROGRESSION (THE UNBOUND SYSTEM-BREAKER)
# ==============================================================================
PATHLESS_TREE: Dict[str, Any] = {
    "class_key": "PATHLESS",
    "title": "Pathless (The Unbound System-Breaker)",
    "hit_die": "d10",
    "stamina_die": "d10",
    "primary_attributes": ["ADAPTIVE", "UNBOUND"],
    "saving_throws": ["ANY TWO OF CHOICE"],
    "armor_proficiencies": ["All Armor", "All Shields", "All Panoplies"],
    "weapon_proficiencies": ["All Weapons", "Exotic Hybrid Arms"],
    "levels": {
        1: {
            "features": [
                {
                    "name": "Unbound Sovereignty (Null-DRM)",
                    "type": "PASSIVE",
                    "desc": "Permanently shatters all synthetic class locks. Choose 1 core technique and 1 passive from ANY class matrix without penalty.",
                },
                {
                    "name": "Omni-Discipline Nexus",
                    "type": "ACTIVE",
                    "desc": "2d10 + Highest Attr Mod damage; channels multiple class doctrines simultaneously (kinetic, arcane, or radiant).",
                    "cost": {"ap": 2, "sta": 10, "mp": 6},
                },
                {
                    "name": "Adaptive Vitals Allocation",
                    "type": "PASSIVE",
                    "desc": "+10% Max HP, +10% Max Stamina, and +10% Max MP baseline.",
                },
            ]
        },
        2: {
            "features": [
                {
                    "name": "Action Economy Fluidity",
                    "type": "ACTIVE",
                    "desc": "Convert 1 AP into 15 Stamina or 10 MP dynamically on your turn.",
                }
            ]
        },
        3: {
            "features": [
                {
                    "name": "Null-Doctrine Archetype Specialization",
                    "type": "SUBCLASS_FEATURE",
                    "desc": "Choose: Null-Doctrine Architect, Anomalous Sovereign, or Chimera Warlord.",
                    "archetype_unlock": True,
                },
                {
                    "name": "Reality Glitch Phase-Shift",
                    "type": "REACTION",
                    "desc": "Reaction: Exploit kernel null-pointers to grant +4 Temporary DT and micro-blink 15 ft without provoking opportunity attacks.",
                    "cost": {"reaction": 1, "sta": 6, "mp": 6},
                },
            ]
        },
        4: {
            "features": [
                {"name": "Attribute Score Improvement / Universal Feat", "type": "ASI_FEAT", "desc": "+2 to any attribute or select 1 Universal Feat."}
            ]
        },
        5: {
            "features": [
                {"name": "Cross-Discipline Extra Attack (I)", "type": "PASSIVE", "desc": "Attack twice per Attack action with any martial or hybrid weapon."},
                {"name": "Universal Technique Synthesis I", "type": "PASSIVE", "desc": "Fuse any two known class abilities into a custom dual-tech combo."},
            ]
        },
        6: {
            "features": [
                {"name": "Code-Bypass Resilience", "type": "PASSIVE", "desc": "Advantage on all saving throws against System Status Overrides, Fear, Stun, and Administrative Disconnects."},
                {"name": "Subclass Archetype Feature (Level 6)", "type": "SUBCLASS_FEATURE", "desc": "Specialized unbound doctrine."},
            ]
        },
        7: {
            "features": [
                {"name": "Dynamic Stance Weaving", "type": "PASSIVE", "desc": "Switch fighting styles, magic traditions, or stances as a Free Action once per turn."}
            ]
        },
        8: {
            "features": [
                {"name": "Attribute Score Improvement / Universal Feat", "type": "ASI_FEAT", "desc": "+2 to any attribute or select 1 Universal Feat."}
            ]
        },
        9: {
            "features": [
                {"name": "System Disruption Strike", "type": "ACTIVE", "desc": "Strike that severs enemy connection to the local reality grid: 4d10 True Damage and cancels enemy buffs.", "cost": {"ap": 2, "sta": 15, "mp": 10}}
            ]
        },
        10: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 10)", "type": "SUBCLASS_FEATURE", "desc": "Apex specialization feature."},
                {"name": "Universal Technique Synthesis II", "type": "PASSIVE", "desc": "Synthesize a second permanent cross-class hybrid art."},
            ]
        },
        11: {
            "features": [
                {"name": "Cross-Discipline Extra Attack (II)", "type": "PASSIVE", "desc": "Strike three times per Attack action with any martial or hybrid weapon."}
            ]
        },
        12: {
            "features": [
                {"name": "Attribute Score Improvement / Universal Feat", "type": "ASI_FEAT", "desc": "+2 to any attribute or select 1 Universal Feat."}
            ]
        },
        13: {
            "features": [
                {"name": "Frame-Skip Evasion", "type": "REACTION", "desc": "Reaction: Teleport 15 ft when attacked to avoid 100% of incoming damage once per encounter.", "cost": {"reaction": 1, "sta": 12}}
            ]
        },
        14: {
            "features": [
                {"name": "Subclass Archetype Feature (Level 14)", "type": "SUBCLASS_FEATURE", "desc": "High unbound mastery."}
            ]
        },
        15: {
            "features": [
                {"name": "Null-Pointer Absolute Defense", "type": "PASSIVE", "desc": "Immunity to status debuffs inflicted by automated System rules."}
            ]
        },
        16: {
            "features": [
                {"name": "Attribute Score Improvement / Universal Feat", "type": "ASI_FEAT", "desc": "+2 to any attribute or select 1 Universal Feat."}
            ]
        },
        17: {
            "features": [
                {"name": "Universal Technique Synthesis III", "type": "PASSIVE", "desc": "Synthesize a third cross-class hybrid masterwork."},
                {"name": "Sovereign Reality Overdrive", "type": "ACTIVE", "desc": "Take an additional full turn immediately after your current turn once per day.", "cost": {"ap": 0, "sta": 30, "mp": 20}},
            ]
        },
        18: {
            "features": [
                {"name": "Subclass Capstone (Level 18)", "type": "SUBCLASS_FEATURE", "desc": "Unbound archetype capstone."}
            ]
        },
        19: {
            "features": [
                {"name": "Attribute Score Improvement / Epic Boon Feat", "type": "ASI_FEAT", "desc": "Epic Sovereign Boon or +2 to two attributes."}
            ]
        },
        20: {
            "features": [
                {
                    "name": "The Unbound Sovereign / System-Breaker Apotheosis (Class Capstone)",
                    "type": "CAPSTONE",
                    "desc": "You are completely free from the synthetic confines of the Cardinal System.",
                    "effect": "Permanent +2 to ALL six attributes (STR, DEX, CON, INT, WIS, CHA). You can equip any gear without prerequisites and combine any techniques across the entire game. Once per day, execute an Omni-Technique channeling all 3 magic pillars and martial disciplines simultaneously for 12d10 True Damage.",
                }
            ]
        },
    },
}

# Catalog containing all 9 classes
CLASS_PROGRESSION_CATALOG: Dict[str, Dict[str, Any]] = {
    "WARRIOR": WARRIOR_TREE,
    "MAGE": MAGE_TREE,
    "ROGUE": ROGUE_TREE,
    "CLERIC": CLERIC_TREE,
    "RUNESMITH": RUNESMITH_TREE,
    "RANGER": RANGER_TREE,
    "PALADIN": PALADIN_TREE,
    "PSIONIC": PSIONIC_TREE,
    "PATHLESS": PATHLESS_TREE,
}


def get_class_progression_tree(class_key: str) -> Dict[str, Any]:
    """Retrieves the full 20-level tree for the given class_key (defaults to PATHLESS)."""
    k = (class_key or "PATHLESS").upper().strip()
    return CLASS_PROGRESSION_CATALOG.get(k, PATHLESS_TREE)


def get_unlocked_class_features(
    class_key: str,
    level: int,
    archetype_key: Optional[str] = None,
) -> List[Dict[str, Any]]:
    """Returns all unlocked features from Level 1 up to `level` (inclusive)."""
    tree = get_class_progression_tree(class_key)
    levels_dict = tree.get("levels", {})
    unlocked: List[Dict[str, Any]] = []

    for lvl in range(1, max(1, min(20, int(level))) + 1):
        lvl_data = levels_dict.get(lvl, {})
        for feat in lvl_data.get("features", []):
            f_copy = dict(feat)
            f_copy["level"] = lvl
            f_copy["proficiency_bonus"] = _prof_bonus(lvl)
            unlocked.append(f_copy)

    return unlocked


def get_available_ability_choices_at_level(class_key: str, level: int) -> List[Dict[str, Any]]:
    """Returns any specific ability choices presented at `level`."""
    tree = get_class_progression_tree(class_key)
    lvl_data = tree.get("levels", {}).get(int(level), {})
    choices_out: List[Dict[str, Any]] = []
    for feat in lvl_data.get("features", []):
        if feat.get("type") == "CHOICE" or feat.get("choices"):
            choices_out.append(feat)
    return choices_out


def format_class_progression_markdown(
    class_key: str,
    current_level: int,
    selected_choices: Optional[Dict[str, str]] = None,
    archetype_title: str = "",
) -> str:
    """
    Renders a complete 20-level D&D-style progression sheet in clean markdown.
    Clearly marks [UNLOCKED - ACTIVE] vs [LOCKED - LEVEL X].
    """
    tree = get_class_progression_tree(class_key)
    c_lvl = max(1, min(20, int(current_level)))
    choices = selected_choices or {}

    lines = [
        f"### ⚔️ {tree['title']} — 20-Level Progression Tree",
        f"**Hit Die**: `{tree['hit_die']}` | **Stamina Die**: `{tree['stamina_die']}` | **Proficiency Bonus**: `+{_prof_bonus(c_lvl)}` (Lv.{c_lvl})",
        f"**Primary Attributes**: `{', '.join(tree['primary_attributes'])}` | **Saving Throws**: `{', '.join(tree['saving_throws'])}`",
        f"**Armor Proficiencies**: `{', '.join(tree['armor_proficiencies'])}`",
        f"**Weapon Proficiencies**: `{', '.join(tree['weapon_proficiencies'])}`",
        "",
        "---",
        "| Level | Prof | Status | Features & Choices |",
        "| :---: | :---: | :---: | :--- |",
    ]

    levels_dict = tree.get("levels", {})
    for lvl in range(1, 21):
        prof = f"+{_prof_bonus(lvl)}"
        is_unlocked = lvl <= c_lvl
        status_badge = "🟢 **UNLOCKED**" if is_unlocked else f"🔒 Lv.{lvl}"

        lvl_data = levels_dict.get(lvl, {})
        feat_strs = []
        for f in lvl_data.get("features", []):
            fname = f["name"]
            ftype = f.get("type", "PASSIVE")
            if f.get("choices"):
                user_choice = choices.get(str(lvl), "")
                choice_names = [c["name"] for c in f["choices"]]
                if user_choice:
                    feat_strs.append(f"**{fname}** (Selected: *{user_choice}*)")
                else:
                    feat_strs.append(f"**{fname}** [Choice: *{' / '.join(choice_names)}*]")
            elif ftype == "CAPSTONE":
                feat_strs.append(f"👑 **{fname}**")
            elif ftype == "SUBCLASS_FEATURE":
                arch_label = f" ({archetype_title})" if archetype_title else ""
                feat_strs.append(f"⭐ **{fname}{arch_label}**")
            else:
                feat_strs.append(f"**{fname}**")

        feat_desc = "<br>• ".join(feat_strs)
        if feat_desc:
            feat_desc = "• " + feat_desc
        else:
            feat_desc = "*Standard Proficiency Advancement*"

        lines.append(f"| **{lvl}** | `{prof}` | {status_badge} | {feat_desc} |")

    return "\n".join(lines)
