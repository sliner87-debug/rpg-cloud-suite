"""
Bestiary & Encounter Expansion Module for The Fractured Overlay (SAO TTRPG V2)
==============================================================================
Contains `ATLAS_BESTIARY` (75 complete monster & apex boss combat stat blocks across
Levels 1–99 and 5 progression brackets) covering the 7 canonical Book IX entities
plus every major monster, multi-universe aberration, and raid sovereign across the
58 zones of the 100-Mile Washington, NJ World Atlas.

Also implements mutable `active_debuffs` state tracking (`step_166.md` Part II/III)
so permanent Dual-Tech armor/DR shreds (such as Dr. Alistair Thorne's *Corrosive
Slag-Shatter* dissolving DR to 0 and Titus Sterling's *Foundry Hydraulic Overdrive*
permanently shredding AC by -4) persist across all subsequent combat rounds.
"""

import copy
import random

# ==============================================================================
# SECTION 1: ATLAS_BESTIARY (LEVELS 1–99 ACROSS 5 PROGRESSION BRACKETS)
# ==============================================================================

ATLAS_BESTIARY = {
    # ==========================================================================
    # BRACKET 1: LV 1–15 — SECTOR 1: WARREN COUNTY, POHATCONG & OXFORD MINES
    # ==========================================================================
    "frenzy_boar": {
        "id": "frenzy_boar",
        "name": "Frenzy Boar",
        "level": 1,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Mutated Beast (SAO Starter Fauna)",
        "size_category": "Large",
        "height_ft": 4.5,
        "height_formatted": "4\'6\"",
        "weight_lbs": 650.0,
        "space_ft": 10.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Pohatcong Mountain Ridge",
            "Roaring Rock Park",
            "Brass Castle Foothills",
            "Washington Borough Perimeter"
        ],
        "hp": 22,
        "max_hp": 22,
        "ac": 12,
        "dr_physical": 0,
        "break_gauge_max": 30,
        "stats": {"STR": 14, "DEX": 10, "CON": 13, "INT": 3, "WIS": 10, "CHA": 5},
        "speed_ft": 40,
        "immunities": [],
        "resistances": [],
        "vulnerabilities": ["Fire", "Piercing"],
        "active_debuffs": [],
        "tactical_ai": (
            "Opens combat by pawing the earth for 1.5 seconds (telegraphed red glow along its dorsal bristles) "
            "before executing a straight-line 20-ft Rush Charge at the nearest vanguard. If sidestepped into "
            "trees or boulders, suffers self-stagger for 1 round."
        ),
        "actions": [
            {
                "name": "Razor-Tusk Gore",
                "type": "melee_attack",
                "atk_bonus": 4,
                "save_dc": None,
                "damage": "1d6+2 Slashing",
                "effect": "Basic tusk upward slash."
            },
            {
                "name": "Crimson Rush Charge",
                "type": "telegraphed_charge",
                "atk_bonus": 5,
                "save_dc": 12,
                "damage": "2d6+2 Bludgeoning",
                "effect": "Requires 15-ft straight run-up. Target must pass DC 12 STR save or be knocked Prone. Missing against solid cover inflicts -15 Break Gauge to the boar."
            }
        ],
        "phases": [],
        "harvestable_graft": "chimeric_beast_claws",
        "drops": [
            {"item": "Raw Boar Flank", "chance": 0.85, "grade": 1},
            {"item": "Cracked Boar Tusk", "chance": 0.50, "grade": 1},
            {"item": "Bristled Hide Scrap", "chance": 0.40, "grade": 1}
        ],
        "xp_reward": 35,
        "col_reward": 45
    },

    "debug_corrupted_dire_wolf": {
        "id": "debug_corrupted_dire_wolf",
        "name": "Debug-Corrupted Dire Wolf",
        "level": 2,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Glitch-Beast",
        "size_category": "Medium",
        "height_ft": 4.0,
        "height_formatted": "4\'0\"",
        "weight_lbs": 220.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Roaring Rock Park",
            "Pohatcong Gorge",
            "Morris Canal Towpath",
            "Scotts Mountain Foothills"
        ],
        "hp": 34,
        "max_hp": 34,
        "ac": 13,
        "dr_physical": 1,
        "break_gauge_max": 40,
        "stats": {"STR": 15, "DEX": 15, "CON": 14, "INT": 4, "WIS": 12, "CHA": 6},
        "speed_ft": 50,
        "immunities": [],
        "resistances": ["Cold"],
        "vulnerabilities": ["Fire", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Hunts in synchronized pairs or trios using Pack Tactics. Its hindquarters flicker with exposed "
            "wireframe polygons; when an ally is engaged in melee, it circles to the flank for Advantage and "
            "attempts to hamstring lightly armored companions like Ren Sasaki."
        ),
        "actions": [
            {
                "name": "Jagged Wireframe Bite",
                "type": "melee_attack",
                "atk_bonus": 5,
                "save_dc": 12,
                "damage": "1d8+3 Piercing",
                "effect": "Gains Advantage if an allied wolf is within 5 ft of the target. DC 12 STR save or knocked Prone."
            },
            {
                "name": "Frame-Skip Lunge",
                "type": "mobility_strike",
                "atk_bonus": 5,
                "save_dc": None,
                "damage": "1d6+3 Slashing + 1d4 Force",
                "effect": "Stutters 10 ft through collision geometry without provoking opportunity attacks and slashes the target's Achilles tendon (-10 ft speed for 1 turn)."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Wolf Marrow", "chance": 0.75, "grade": 1},
            {"item": "Glitch-Torn Dire Pelt", "chance": 0.55, "grade": 1},
            {"item": "Mutated Sinew Cord", "chance": 0.40, "grade": 1}
        ],
        "xp_reward": 65,
        "col_reward": 80
    },

    "crystalline_dire_wolf": {
        "id": "crystalline_dire_wolf",
        "name": "Crystalline Dire Wolf",
        "level": 3,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Aether-Mutated Beast",
        "size_category": "Medium",
        "height_ft": 4.2,
        "height_formatted": "4\'2\"",
        "weight_lbs": 280.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Pohatcong Labyrinth Perimeter",
            "Roaring Rock Upper Crags",
            "Merrill Creek Shoreline",
            "Belvidere Confluence Woods"
        ],
        "hp": 48,
        "max_hp": 48,
        "ac": 14,
        "dr_physical": 2,
        "break_gauge_max": 50,
        "stats": {"STR": 16, "DEX": 15, "CON": 15, "INT": 5, "WIS": 13, "CHA": 7},
        "speed_ft": 50,
        "immunities": [],
        "resistances": ["Cold", "Radiant"],
        "vulnerabilities": ["Bludgeoning", "Thunder"],
        "active_debuffs": [],
        "tactical_ai": (
            "Alpha pack predator with quartz-encrusted shoulder ridge plates that refract ambient mana. "
            "Uses Howl of the Quartz Ridge on Round 1 to buff nearby packmates, then targets spellcasters "
            "or ranged support with Frost-Shard Pounce. Heavy bludgeoning strikes crack its quartz coat."
        ),
        "actions": [
            {
                "name": "Quartz-FangRend",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": 13,
                "damage": "2d6+3 Piercing + 1d4 Cold",
                "effect": "Inflicts [Hemorrhage] (2 bleed/turn for 2 turns) and forces DC 13 STR save vs Knockdown."
            },
            {
                "name": "Refractive Shard Howl",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 13,
                "damage": "2d6 Cold/Slashing",
                "effect": "15-ft cone of vibrating crystal splinters; DC 13 CON save for half damage. Grants allied wolves +1 AC for 2 rounds."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Wolf Marrow", "chance": 0.80, "grade": 1},
            {"item": "Roaring Rock Dire-Wolf Alpha Pelt", "chance": 0.30, "grade": 2},
            {"item": "Refractive Quartz Fang", "chance": 0.60, "grade": 2}
        ],
        "xp_reward": 100,
        "col_reward": 120
    },

    "nepenthes": {
        "id": "nepenthes",
        "name": "Nepenthes Pitcher Construct",
        "level": 3,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Botanical Construct (SAO Flora)",
        "size_category": "Medium",
        "height_ft": 6.5,
        "height_formatted": "6\'6\"",
        "weight_lbs": 320.0,
        "space_ft": 5.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Musconetcong Marshlands",
            "Pohatcong Creek Ravines",
            "Spruce Run Wetlands",
            "Merrill Creek Bog"
        ],
        "hp": 42,
        "max_hp": 42,
        "ac": 12,
        "dr_physical": 1,
        "break_gauge_max": 40,
        "stats": {"STR": 14, "DEX": 8, "CON": 16, "INT": 2, "WIS": 11, "CHA": 4},
        "speed_ft": 15,
        "immunities": ["Poison"],
        "resistances": ["Bludgeoning", "Water"],
        "vulnerabilities": ["Fire", "Slashing"],
        "active_debuffs": [],
        "tactical_ai": (
            "Stationary ambush predator disguised as bioluminescent marsh flora. Waits until a target steps "
            "within 15 ft, lashes out with barbed tendril vines to pull them into its digestive pitcher, "
            "and sprays corrosive enzyme mist when reduced below 50% HP."
        ),
        "actions": [
            {
                "name": "Barbed Vine Lash",
                "type": "melee_attack",
                "atk_bonus": 5,
                "save_dc": 13,
                "damage": "1d8+2 Slashing",
                "effect": "15-ft reach. On hit, target must pass DC 13 STR save or be pulled 10 ft closer and [Grappled]."
            },
            {
                "name": "Digestive Acid Spray",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 13,
                "damage": "2d6 Acid",
                "effect": "10-ft radius mist. DC 13 DEX save or take 2d6 Acid damage and suffer -2 weapon durability."
            }
        ],
        "phases": [],
        "harvestable_graft": "basilisk_venom_gland",
        "drops": [
            {"item": "Wild Aether-Herbs", "chance": 0.75, "grade": 1},
            {"item": "Nepenthes Digestive Sac", "chance": 0.55, "grade": 1},
            {"item": "Salted Moss", "chance": 0.65, "grade": 1}
        ],
        "xp_reward": 90,
        "col_reward": 110
    },

    "sonar_fanged_ironwing_bat": {
        "id": "sonar_fanged_ironwing_bat",
        "name": "Sonar-Fanged Ironwing Bat",
        "level": 4,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Subterranean Chiropteran",
        "size_category": "Small",
        "height_ft": 3.0,
        "height_formatted": "3\'0\"",
        "weight_lbs": 45.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Oxford Mine Adits",
            "Pohatcong Labyrinth Entry",
            "Morris Canal Inclined Planes",
            "Hibernia Outer Shafts"
        ],
        "hp": 38,
        "max_hp": 38,
        "ac": 15,
        "dr_physical": 1,
        "break_gauge_max": 35,
        "stats": {"STR": 12, "DEX": 18, "CON": 12, "INT": 3, "WIS": 15, "CHA": 5},
        "speed_ft": 60,
        "immunities": ["Blinded"],
        "resistances": ["Piercing"],
        "vulnerabilities": ["Thunder", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Roosts upside-down on magnetized iron ore ceiling veins. Uses high-decibel acoustic pulses "
            "to disorient torch-bearers and spellcasters before diving in hit-and-run Flyby swoops. "
            "Acoustic overload (440 Hz tuning forks or Thunder damage) scrambles its blindsight."
        ),
        "actions": [
            {
                "name": "Ferrous Wing-Razor Swoop",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": None,
                "damage": "1d8+4 Slashing",
                "effect": "Flyby: Does not provoke opportunity attacks when flying out of reach."
            },
            {
                "name": "Piezoelectric Sonar Shriek",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 13,
                "damage": "2d6 Thunder",
                "effect": "20-ft cone. DC 13 CON save or be [Disoriented] (-2 to attack rolls and concentration checks for 1 round)."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Ironwing Acoustic Membrane", "chance": 0.65, "grade": 1},
            {"item": "Magnetite Guano Dust", "chance": 0.50, "grade": 1},
            {"item": "Scrap Iron Plate", "chance": 0.35, "grade": 1}
        ],
        "xp_reward": 125,
        "col_reward": 140
    },

    "primeval_owlbear": {
        "id": "primeval_owlbear",
        "name": "Primeval Owlbear",
        "level": 5,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Monstrosity (D&D / PF2E Hybrid)",
        "size_category": "Large",
        "height_ft": 9.0,
        "height_formatted": "9\'0\"",
        "weight_lbs": 1200.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Pohatcong Mountain Old-Growth",
            "Delaware Water Gap Lower Gorge",
            "Bushkill Falls Perimeter",
            "Jenny Jump Ridge"
        ],
        "hp": 68,
        "max_hp": 68,
        "ac": 14,
        "dr_physical": 2,
        "break_gauge_max": 65,
        "stats": {"STR": 20, "DEX": 12, "CON": 17, "INT": 3, "WIS": 13, "CHA": 7},
        "speed_ft": 40,
        "immunities": ["Frightened"],
        "resistances": ["Cold"],
        "vulnerabilities": ["Fire"],
        "active_debuffs": [],
        "tactical_ai": (
            "Hyper-territorial apex forest predator. Opens with a Blood-Curdling Screech to rattle party "
            "resolve, then barrels directly into the heaviest frontline combatant to crush them in a "
            "Bear-Hug Grapple. Fights to the death once bloodied."
        ),
        "actions": [
            {
                "name": "Hooked Beak & Obsidian Talons",
                "type": "multiattack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "1d10+5 Piercing + 2d8+5 Slashing",
                "effect": "Two attacks (Beak + Claws). If both hit the same target, triggers automatic Crushing Embrace (2d6 bludgeoning and Grappled, Escape DC 15)."
            },
            {
                "name": "Blood-Curdling Screech",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 13,
                "damage": "1d8 Thunder",
                "effect": "30-ft radius. Creatures must succeed on a DC 13 WIS save or become [Frightened] for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "chimeric_beast_claws",
        "drops": [
            {"item": "Owlbear Hooked Beak", "chance": 0.70, "grade": 2},
            {"item": "Dense Feathered Hide", "chance": 0.65, "grade": 2},
            {"item": "Rendered Chimera Marrow", "chance": 0.50, "grade": 2}
        ],
        "xp_reward": 180,
        "col_reward": 210
    },

    "route_31_rust_monster": {
        "id": "route_31_rust_monster",
        "name": "Route 31 Rust Monster",
        "level": 6,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Aberration / Ferrous Scavenger (D&D / PF2E)",
        "size_category": "Medium",
        "height_ft": 4.5,
        "height_formatted": "4\'6\"",
        "weight_lbs": 240.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Route 31 Data-Trench Pileups",
            "Oxford Furnace Slag Heaps",
            "Interstate 80 Chasm",
            "Phoenixville Foundry Yard"
        ],
        "hp": 58,
        "max_hp": 58,
        "ac": 15,
        "dr_physical": 3,
        "break_gauge_max": 55,
        "stats": {"STR": 13, "DEX": 14, "CON": 15, "INT": 2, "WIS": 13, "CHA": 6},
        "speed_ft": 40,
        "immunities": ["Acid"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Lightning", "Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Senses ferrous metal within 90 ft across the Route 31 highway Data-Trench. Ignores unarmored "
            "combatants tobee-line directly toward heavy plate wearers, Golem Reborn, or Titus Sterling, "
            "sweeping its feathery antennae to oxidize weapon and chest armor durability."
        ),
        "actions": [
            {
                "name": "Oxidizing Antenna Touch",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": 14,
                "damage": "1d8+2 Acid",
                "effect": "Corrodes target's equipped metal armor or weapon for -20 Durability (DC 14 DEX save halves durability loss to -10). Bog-Iron and Mythic Grade 6 gear are immune."
            },
            {
                "name": "Chitinous Propeller Tail Slam",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": None,
                "damage": "2d6+3 Bludgeoning",
                "effect": "Follow-up tail strike that knocks the target back 5 ft."
            }
        ],
        "phases": [],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Rust Monster Feeler Whip", "chance": 0.60, "grade": 2},
            {"item": "Oxidized Ferrous Slag", "chance": 0.85, "grade": 2},
            {"item": "Hardened Chitin Plates", "chance": 0.55, "grade": 2}
        ],
        "xp_reward": 230,
        "col_reward": 260
    },

    "scrap_skitter_automaton": {
        "id": "scrap_skitter_automaton",
        "name": "Scrap-Skitter Automaton",
        "level": 6,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "MageTech Construct",
        "size_category": "Tiny",
        "height_ft": 1.5,
        "height_formatted": "1\'6\"",
        "weight_lbs": 12.0,
        "space_ft": 2.5,
        "reach_ft": 0.0,
        "carrying_capacity_mult": 0.5,
        "zone_habitats": [
            "Oxford Mine Adits",
            "Meiji Scrap Dump",
            "Morris Canal Lock Ruins",
            "Route 57 Viaduct"
        ],
        "hp": 52,
        "max_hp": 52,
        "ac": 16,
        "dr_physical": 3,
        "break_gauge_max": 50,
        "stats": {"STR": 15, "DEX": 16, "CON": 14, "INT": 6, "WIS": 10, "CHA": 3},
        "speed_ft": 35,
        "immunities": ["Poison", "Psychic", "Exhaustion"],
        "resistances": ["Piercing", "Slashing"],
        "vulnerabilities": ["Lightning", "Bludgeoning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Six-legged pre-Integration mining spider-drone repurposed by the Cardinal System. Skitters "
            "along tunnel walls and ceilings, firing arc-welding sparks before dropping onto wounded "
            "targets. Enters Self-Destruct Capacitor Overload at 10% HP."
        ),
        "actions": [
            {
                "name": "Pneumatic Rotary Saw-Claw",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": None,
                "damage": "2d6+3 Slashing",
                "effect": "High-RPM saw blade; ignores 1 point of target DR."
            },
            {
                "name": "Arc-Welder Discharge",
                "type": "ranged_attack",
                "atk_bonus": 6,
                "save_dc": 13,
                "damage": "2d6 Lightning",
                "effect": "Range 30 ft. On hit, DC 13 CON save or target cannot take Reactions until next turn."
            }
        ],
        "phases": [],
        "harvestable_graft": "spring_loaded_golem_greaves",
        "drops": [
            {"item": "Frayed Copper Wiring", "chance": 0.80, "grade": 2},
            {"item": "Corroded Micro-Capacitor", "chance": 0.60, "grade": 2},
            {"item": "Titanium Wire Scrap", "chance": 0.45, "grade": 2}
        ],
        "xp_reward": 220,
        "col_reward": 275
    },

    "rust_scorpion": {
        "id": "rust_scorpion",
        "name": "Oxford Slag Rust-Scorpion",
        "level": 7,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Armored Arachnid Construct-Beast",
        "size_category": "Large",
        "height_ft": 8.0,
        "height_formatted": "8\'0\"",
        "weight_lbs": 750.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Route 31 Data-Trench",
            "Oxford Furnace Slag Pits",
            "Interstate 80 Chasm",
            "Pequest Furnace Ruins"
        ],
        "hp": 66,
        "max_hp": 66,
        "ac": 16,
        "dr_physical": 3,
        "break_gauge_max": 60,
        "stats": {"STR": 17, "DEX": 13, "CON": 16, "INT": 2, "WIS": 12, "CHA": 4},
        "speed_ft": 35,
        "immunities": ["Poison"],
        "resistances": ["Fire", "Slashing"],
        "vulnerabilities": ["Bludgeoning", "Cold"],
        "active_debuffs": [],
        "tactical_ai": (
            "Burrows beneath hot pig-iron slag and shattered asphalt in the highway Data-Trenches. "
            "Ambushes travelers by clamping up to two targets in its serrated iron chelae, then repeatedly "
            "driving its tetanus-venom tail stinger into grappled prey."
        ),
        "actions": [
            {
                "name": "Slag-Iron Pincer Vise",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "1d10+4 Bludgeoning",
                "effect": "Target is [Grappled] (Escape DC 14). While grappled, the scorpion has Advantage on Stinger attacks against it."
            },
            {
                "name": "Molten Tetanus Stinger",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "1d8+4 Piercing + 2d6 Poison/Fire",
                "effect": "DC 14 CON save or [Poisoned] for 2 rounds."
            }
        ],
        "phases": [],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Hardened Chitin Plates", "chance": 0.75, "grade": 2},
            {"item": "Scorched Scorpion Stinger", "chance": 0.55, "grade": 2},
            {"item": "Scrap Iron Plate", "chance": 0.65, "grade": 2}
        ],
        "xp_reward": 275,
        "col_reward": 310
    },

    "razor_hound": {
        "id": "razor_hound",
        "name": "Barony Perimeter Razor-Hound",
        "level": 7,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Bio-Mechanical Predator",
        "size_category": "Medium",
        "height_ft": 3.8,
        "height_formatted": "3\'10\"",
        "weight_lbs": 195.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Washington Barony Outer Perimeter",
            "Scotts Mountain Glitch-Faults",
            "Brass Castle Road",
            "Belvidere Road Corridor"
        ],
        "hp": 62,
        "max_hp": 62,
        "ac": 15,
        "dr_physical": 2,
        "break_gauge_max": 55,
        "stats": {"STR": 16, "DEX": 17, "CON": 15, "INT": 5, "WIS": 14, "CHA": 6},
        "speed_ft": 55,
        "immunities": [],
        "resistances": ["Slashing"],
        "vulnerabilities": ["Lightning", "Acid"],
        "active_debuffs": [],
        "tactical_ai": (
            "Sleek, spine-plated bio-mechanical mastiff with mono-molecular dorsal blades. Sprints at "
            "55 ft/round to run down fleeing targets or isolate backline companions. Uses Whirling "
            "Spine-Slash when surrounded by multiple melee fighters."
        ),
        "actions": [
            {
                "name": "Mono-Edge Jaw Snap",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": None,
                "damage": "2d6+4 Piercing",
                "effect": "Inflicts [Hemorrhage] (3 bleed/turn for 2 turns). Critical hit on 19–20."
            },
            {
                "name": "Dorsal Razor Cyclone",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 14,
                "damage": "3d6 Slashing",
                "effect": "All creatures within 5 ft must pass DC 14 DEX save or take 3d6 Slashing damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Alpha Razor-Hound Plated Skull", "chance": 0.25, "grade": 3},
            {"item": "Mono-Serrated Dorsal Fin", "chance": 0.65, "grade": 2},
            {"item": "Wolf Marrow", "chance": 0.70, "grade": 2}
        ],
        "xp_reward": 280,
        "col_reward": 325
    },

    "pohatcong_gelatinous_cube": {
        "id": "pohatcong_gelatinous_cube",
        "name": "Pohatcong Gelatinous Cube",
        "level": 7,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Ooze (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 10.0,
        "height_formatted": "10\'0\"",
        "weight_lbs": 15000.0,
        "space_ft": 10.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Pohatcong Labyrinth Depths",
            "Morris Canal Subterranean Culverts",
            "Oxford Mine Sump Tunnels"
        ],
        "hp": 84,
        "max_hp": 84,
        "ac": 8,
        "dr_physical": 2,
        "break_gauge_max": 70,
        "stats": {"STR": 16, "DEX": 3, "CON": 20, "INT": 1, "WIS": 6, "CHA": 1},
        "speed_ft": 15,
        "immunities": ["Acid", "Blinded", "Charmed", "Deafened", "Exhaustion", "Prone"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Fire", "Force"],
        "active_debuffs": [],
        "tactical_ai": (
            "Nearly transparent 10x10x10-ft cube of alchemical gel that scours dungeon corridors clean of "
            "organic matter, leaving suspended skeletons and undigested brass relics floating inside its "
            "mass. Requires DC 15 Perception (or Ren's Debug Mesh Overwatch) to spot before walking into it."
        ),
        "actions": [
            {
                "name": "Pseudopod Slam",
                "type": "melee_attack",
                "atk_bonus": 6,
                "save_dc": None,
                "damage": "3d6 Acid",
                "effect": "Corrosive protoplasm lash."
            },
            {
                "name": "Engulf & Dissolve",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 14,
                "damage": "4d6 Acid",
                "effect": "Moves up to 15 ft into creatures' spaces. Targets must pass DC 14 DEX save or be [Engulfed] (Restrained, suffocating, taking 4d6 Acid at start of each turn, Escape DC 14 STR)."
            }
        ],
        "phases": [],
        "harvestable_graft": "basilisk_venom_gland",
        "drops": [
            {"item": "Aetheric Repair Flux", "chance": 0.75, "grade": 2},
            {"item": "Undigested Adventurer's Relic Cache", "chance": 0.45, "grade": 2},
            {"item": "Concentrated Ooze Vitriol", "chance": 0.80, "grade": 2}
        ],
        "xp_reward": 290,
        "col_reward": 350
    },

    "black_river_magnetite_crab": {
        "id": "black_river_magnetite_crab",
        "name": "Black-River Magnetite Crab",
        "level": 8,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Mineral Crustacean",
        "size_category": "Medium",
        "height_ft": 5.0,
        "height_formatted": "5\'0\"",
        "weight_lbs": 310.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Hacklebarney Black River Gorge",
            "Raritan South Branch (Clinton)",
            "Musconetcong River Rapids",
            "Oxford Mine Flooded Adits"
        ],
        "hp": 76,
        "max_hp": 76,
        "ac": 18,
        "dr_physical": 4,
        "break_gauge_max": 75,
        "stats": {"STR": 18, "DEX": 10, "CON": 18, "INT": 2, "WIS": 11, "CHA": 3},
        "speed_ft": 30,
        "immunities": ["Poison"],
        "resistances": ["Slashing", "Piercing", "Cold"],
        "vulnerabilities": ["Lightning", "Bludgeoning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Carapace fused with natural lodestone and black magnetite from the Hacklebarney iron mines. "
            "Generates a localized magnetic field that imposes -2 to attacks made with steel weapons "
            "unless shattered with a Trench Hammer or overloaded with Lightning."
        ),
        "actions": [
            {
                "name": "Lodestone Guillotine Claw",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "2d8+4 Bludgeoning/Slashing",
                "effect": "Magnetically locks onto metal weapons or shields; DC 14 STR save or target cannot move away from the crab."
            },
            {
                "name": "Magnetic Pulse Pull",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 14,
                "damage": "2d6 Force",
                "effect": "20-ft radius. Creatures wearing metal armor must pass DC 14 STR save or be pulled 15 ft into the river current and knocked Prone."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Magnetite Shell Plate", "chance": 0.80, "grade": 2},
            {"item": "Refined Aether-Alloy", "chance": 0.40, "grade": 3},
            {"item": "Black River Pearl", "chance": 0.30, "grade": 2}
        ],
        "xp_reward": 340,
        "col_reward": 390
    },

    "hacklebarney_phase_spider": {
        "id": "hacklebarney_phase_spider",
        "name": "Hacklebarney Phase Spider",
        "level": 8,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Monstrosity (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 8.5,
        "height_formatted": "8\'6\"",
        "weight_lbs": 550.0,
        "space_ft": 10.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Hacklebarney State Park Gorge",
            "Camp Evans Bunkers",
            "Hopewell Skarn Mines",
            "Lost River Caverns"
        ],
        "hp": 64,
        "max_hp": 64,
        "ac": 15,
        "dr_physical": 2,
        "break_gauge_max": 50,
        "stats": {"STR": 15, "DEX": 17, "CON": 14, "INT": 6, "WIS": 13, "CHA": 6},
        "speed_ft": 40,
        "immunities": ["Web", "Restrained"],
        "resistances": ["Force", "Poison"],
        "vulnerabilities": ["Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Shifts between the Border Ethereal and the hemlock-shadowed boulders of Hacklebarney Gorge. "
            "Materializes behind the lowest-AC party member, delivers a venomous bite, and uses Ethereal "
            "Jaunt as a Bonus Action. Vintage Polaroid Camera flash or Aether-Resonant Ocular anchors it in reality!"
        ),
        "actions": [
            {
                "name": "Dimensional Fang Bite",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "1d10+3 Piercing + 3d6 Poison",
                "effect": "Target must make a DC 14 CON save, taking 3d6 Poison damage on a failure or half on a success. If Poison reduces target to 0 HP, target is stable but Paralyzed for 1 hour."
            },
            {
                "name": "Ethereal Jaunt & Web-Snare",
                "type": "ranged_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "1d6 Force",
                "effect": "Fires phase-silk (Range 30/60 ft) Restraining the target (Escape DC 14), then shifts into the Ethereal Plane until the start of its next turn."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Phase Spider Ethereal Spinneret", "chance": 0.60, "grade": 3},
            {"item": "Spool of Phase-Silk", "chance": 0.70, "grade": 2},
            {"item": "Venomous Fang Sac", "chance": 0.55, "grade": 2}
        ],
        "xp_reward": 360,
        "col_reward": 410
    },

    "jenny_jump_displacer_beast": {
        "id": "jenny_jump_displacer_beast",
        "name": "Jenny Jump Displacer Beast",
        "level": 9,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Monstrosity (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 9.0,
        "height_formatted": "9\'0\"",
        "weight_lbs": 700.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Jenny Jump State Forest",
            "Ghost Lake & Shades of Death Road",
            "Ricketts Glen",
            "Wissahickon Gorge"
        ],
        "hp": 85,
        "max_hp": 85,
        "ac": 15,
        "dr_physical": 2,
        "break_gauge_max": 65,
        "stats": {"STR": 18, "DEX": 16, "CON": 16, "INT": 6, "WIS": 14, "CHA": 8},
        "speed_ft": 40,
        "immunities": [],
        "resistances": ["Psychic", "Necrotic"],
        "vulnerabilities": ["Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Six-legged panther-like horror prowling the mist around Ghost Lake. Projects a light-bending "
            "illusion 3 ft from its actual hitbox (imposing Disadvantage on all attack rolls against it "
            "until it is hit or Staggered during a round). Uses 10-ft barbed shoulder tentacles to stay "
            "outside standard 5-ft weapon reach."
        ),
        "actions": [
            {
                "name": "Barbed Shoulder Tentacles (Multiattack)",
                "type": "multiattack",
                "atk_bonus": 8,
                "save_dc": None,
                "damage": "2x (1d8+4 Bludgeoning + 1d6 Piercing)",
                "effect": "Reach 10 ft. Makes two tentacle strikes while keeping its displaced body out of 5-ft melee range."
            },
            {
                "name": "Refractive Displacement Veil",
                "type": "defensive_reaction",
                "atk_bonus": None,
                "save_dc": 15,
                "damage": "0",
                "effect": "All attacks against the Displacer Beast have Disadvantage until it takes damage, is hit by an AoE, or is revealed by a Polaroid Flash / Ren's Collision Scan."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Displacer Tentacle Mantle", "chance": 0.65, "grade": 3},
            {"item": "Light-Warping Panther Pelt", "chance": 0.55, "grade": 3},
            {"item": "Refractive Ocular Humour", "chance": 0.45, "grade": 2}
        ],
        "xp_reward": 450,
        "col_reward": 480
    },

    "hacklebarney_iron_bark_treant": {
        "id": "hacklebarney_iron_bark_treant",
        "name": "Hacklebarney Iron-Bark Treant",
        "level": 10,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Plant / Mineral Colossus",
        "size_category": "Huge",
        "height_ft": 24.0,
        "height_formatted": "24\'0\"",
        "weight_lbs": 18000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Hacklebarney Hemlock Ravine",
            "Voorhees State Park",
            "Pohatcong Ridge Crest",
            "Jenny Jump Boulders"
        ],
        "hp": 115,
        "max_hp": 115,
        "ac": 17,
        "dr_physical": 4,
        "break_gauge_max": 85,
        "stats": {"STR": 21, "DEX": 8, "CON": 20, "INT": 10, "WIS": 16, "CHA": 11},
        "speed_ft": 25,
        "immunities": ["Poison", "Lightning"],
        "resistances": ["Bludgeoning", "Piercing"],
        "vulnerabilities": ["Fire", "Slashing (Axes)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Ancient eastern hemlock whose roots drank deep from Hacklebarney's flooded magnetite veins, "
            "turning its bark into laminated ironwood. Entangles the party with Iron-Root Stranglehold "
            "before hurling 400-lb gneiss boulders at ranged attackers. One-Handed Axes deal +25% bonus Break damage."
        ),
        "actions": [
            {
                "name": "Ironwood Branch Crush",
                "type": "multiattack",
                "atk_bonus": 8,
                "save_dc": None,
                "damage": "2x (2d8+5 Bludgeoning)",
                "effect": "Two sweeping limb slams. Deals double damage to fortifications and shields."
            },
            {
                "name": "Magnetite Root Entanglement",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 15,
                "damage": "2d6 Piercing",
                "effect": "20-ft radius. Iron-veined roots erupt; DC 15 STR save or [Restrained] for 2 rounds."
            },
            {
                "name": "Gneiss Boulder Hurl",
                "type": "ranged_attack",
                "atk_bonus": 8,
                "save_dc": 15,
                "damage": "3d8+5 Bludgeoning",
                "effect": "Range 60/180 ft. DC 15 STR save on hit or knocked Prone."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Hacklebarney Ironwood Heart-Plank", "chance": 0.75, "grade": 3},
            {"item": "Runic Lichen", "chance": 0.80, "grade": 2},
            {"item": "Amber Leyline Sap", "chance": 0.50, "grade": 3}
        ],
        "xp_reward": 550,
        "col_reward": 600
    },

    "rust_stalker_chimera": {
        "id": "rust_stalker_chimera",
        "name": "Rust-Stalker Chimera",
        "level": 11,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Mutated Chimera",
        "size_category": "Large",
        "height_ft": 10.0,
        "height_formatted": "10\'0\"",
        "weight_lbs": 1100.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Oxford Furnace Deep Shafts",
            "Andover Iron Mine",
            "Scotts Mountain Glitch-Faults",
            "Lost River Caverns"
        ],
        "hp": 124,
        "max_hp": 124,
        "ac": 16,
        "dr_physical": 3,
        "break_gauge_max": 80,
        "stats": {"STR": 19, "DEX": 16, "CON": 18, "INT": 6, "WIS": 14, "CHA": 8},
        "speed_ft": 45,
        "immunities": ["Poison", "Acid"],
        "resistances": ["Fire", "Slashing"],
        "vulnerabilities": ["Cold", "Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Three-headed fusion of a subterranean slag-lion, an iron-horned mountain goat, and a "
            "corrosive wyvern tail bred in the Oxford smelting pits. Coordinates all three heads each turn: "
            "the goat head rams shields to break guard, the lion mauls the exposed torso, and the serpent "
            "tail spits vitriolic slag."
        ),
        "actions": [
            {
                "name": "Tri-Headed Chimeric Assault",
                "type": "multiattack",
                "atk_bonus": 8,
                "save_dc": 15,
                "damage": "1d10+4 Piercing (Lion) + 1d8+4 Bludgeoning (Goat) + 2d6 Acid (Serpent)",
                "effect": "Strikes up to two adjacent targets. Goat head hit forces DC 15 STR save vs Stagger."
            },
            {
                "name": "Vitriolic Slag Breath (Recharge 5–6)",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 15,
                "damage": "4d8 Acid/Fire",
                "effect": "15-ft cone of molten acidic slag. DC 15 DEX save for half damage; failed save inflicts -2 AC for 2 rounds."
            }
        ],
        "phases": [],
        "harvestable_graft": "chimeric_beast_claws",
        "drops": [
            {"item": "Rendered Chimera Marrow", "chance": 0.85, "grade": 3},
            {"item": "Chimeric Venom Duct", "chance": 0.55, "grade": 3},
            {"item": "Refined Aether-Alloy", "chance": 0.45, "grade": 3}
        ],
        "xp_reward": 680,
        "col_reward": 720
    },

    "glendon_strigoi": {
        "id": "glendon_strigoi",
        "name": "Glendon Strigoi Blood-Stalker",
        "level": 12,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Undead / Vampiric Predator (Witcher / PF2E)",
        "size_category": "Medium",
        "height_ft": 6.5,
        "height_formatted": "6\'6\"",
        "weight_lbs": 185.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Hugh Moore Park & Glendon Iron Ruins (Easton)",
            "Shades of Death Road (Witching Hour)",
            "Morris Canal Lock 22",
            "Waterloo Village Crypts"
        ],
        "hp": 135,
        "max_hp": 135,
        "ac": 17,
        "dr_physical": 3,
        "break_gauge_max": 75,
        "stats": {"STR": 20, "DEX": 18, "CON": 17, "INT": 11, "WIS": 14, "CHA": 12},
        "speed_ft": 50,
        "immunities": ["Necrotic", "Poison", "Exhaustion"],
        "resistances": ["Cold", "Slashing", "Piercing"],
        "vulnerabilities": ["Radiant", "Fire", "Silvered Weapons"],
        "active_debuffs": [],
        "tactical_ai": (
            "Muscular, bat-jawed vampiric fiend nesting inside the brick blast-furnace arches of Glendon "
            "along the Lehigh River. Regenerates 10 HP per round unless seared by Radiant, Fire, or Silver. "
            "Targets bleeding enemies with Exsanguinating Pounce to heal itself."
        ),
        "actions": [
            {
                "name": "Crimson Talon Flurry",
                "type": "multiattack",
                "atk_bonus": 9,
                "save_dc": None,
                "damage": "2x (2d6+5 Slashing)",
                "effect": "Inflicts [Hemorrhage] (4 bleed/turn). Gains Advantage against targets already bleeding."
            },
            {
                "name": "Exsanguinating Throat Bite",
                "type": "melee_attack",
                "atk_bonus": 9,
                "save_dc": 15,
                "damage": "2d8+5 Piercing + 3d6 Necrotic",
                "effect": "Target’s Max HP is reduced by the Necrotic damage taken until a Long Rest, and the Strigoi heals for the same amount."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Strigoi Vitae Crystal", "chance": 0.70, "grade": 3},
            {"item": "Stalker Shadow-Tendon", "chance": 0.45, "grade": 3},
            {"item": "Tarnished Silver Reliquary", "chance": 0.50, "grade": 3}
        ],
        "xp_reward": 820,
        "col_reward": 900
    },

    "silt_marrow_the_unhewn": {
        "id": "silt_marrow_the_unhewn",
        "name": "BOSS: Silt-Marrow the Unhewn",
        "level": 15,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Cavern Colossus Boss (50-Ton Runic Quarry Golem)",
        "size_category": "Gargantuan",
        "height_ft": 35.0,
        "height_formatted": "35\'0\"",
        "weight_lbs": 100000.0,
        "space_ft": 20.0,
        "reach_ft": 20.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Oxford Mine Deep Adits (Turn 33 Boss Chamber)",
            "Washington Mine Geothermal Sump"
        ],
        "hp": 240,
        "max_hp": 240,
        "ac": 18,
        "dr_physical": 5,
        "break_gauge_max": 100,
        "stats": {"STR": 24, "DEX": 7, "CON": 22, "INT": 6, "WIS": 12, "CHA": 8},
        "speed_ft": 25,
        "immunities": ["Poison", "Psychic", "Fire", "Exhaustion", "Petrified"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Cold", "Bludgeoning (Trench Hammers)"],
        "active_debuffs": [],
        "tactical_ai": (
            "The iconic 50-ton Runic Quarry Golem of the Oxford Mine Adits! Anchored by a superheated "
            "geothermal core beneath interlocking basalt carapace plates. In Phase 1, uses sweeping "
            "quarry-chain cleaves and seismic foot-stomps that shake loose ceiling shale. In Phase 2 "
            "(below 50% HP), vents scalding geothermal steam geysers and exposes its glowing heart-ventricle. "
            "Upon defeat, triggers a cascading seismic collapse requiring the Haste-Runed Minecart Escape!"
        ),
        "actions": [
            {
                "name": "50-Ton Basalt Fist Crush",
                "type": "melee_attack",
                "atk_bonus": 10,
                "save_dc": 16,
                "damage": "3d10+7 Bludgeoning",
                "effect": "Reach 10 ft. Target must succeed on a DC 16 STR save or be knocked Prone and have armor durability reduced by -15."
            },
            {
                "name": "Geothermal Steam Geyser Vent",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 15,
                "damage": "4d6 Fire",
                "effect": "15-ft radius around the golem. Superheated mineral steam erupts from its joints; DC 15 CON save for half damage and obscures vision with scalding mist."
            },
            {
                "name": "Adit-Shaking Seismic Stomp (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "4d8 Bludgeoning",
                "effect": "30-ft shockwave + falling shale ceiling hazards. DC 16 DEX save or take 4d8 Bludgeoning and be Stunned for 1 round."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Interlocked Basalt Bulwark (100%–50% HP)",
                "ac": 18,
                "dr_physical": 5,
                "effect": "Dense calcified quarry basalt deflects slashing blades; Trench Hammers or Dual-Tech Corrosive Slag-Shatter required to crack carapace."
            },
            {
                "phase": 2,
                "name": "Phase 2: Exposed Geothermal Core Overdrive (50%–0% HP)",
                "ac": 15,
                "dr_physical": 2,
                "effect": "Chest carapace splits open, venting 1d6 Fire retaliation to melee attackers and triggering unstable ceiling tremors across the Oxford Mine Adit."
            }
        ],
        "harvestable_graft": "silt_marrow_geothermal_core",
        "drops": [
            {"item": "Silt-Marrow Geothermal Core", "chance": 1.00, "grade": 4},
            {"item": "Basalt Carapace Plating (300 lbs Salvage)", "chance": 1.00, "grade": 3},
            {"item": "Refined Aether-Alloy", "chance": 0.90, "grade": 3}
        ],
        "xp_reward": 1500,
        "col_reward": 2200
    },

    # ==========================================================================
    # BRACKET 2: LV 15–35 — 20–50 MILE RING: MINES, SOURLANDS, LEHIGH & POCONOS
    # ==========================================================================
    "skaven_warlock_engineer": {
        "id": "skaven_warlock_engineer",
        "name": "Skaven Warlock-Engineer & Doomwheel",
        "level": 15,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Humanoid / Warp-Tech Construct (Warhammer Fantasy)",
        "size_category": "Medium",
        "height_ft": 5.5,
        "height_formatted": "5\'6\"",
        "weight_lbs": 145.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Morris Canal Subterranean Tunnels",
            "Camp Evans Marconi Bunkers",
            "NYC Subway Undercity",
            "Lehigh Tunnel Bore"
        ],
        "hp": 145,
        "max_hp": 145,
        "ac": 17,
        "dr_physical": 3,
        "break_gauge_max": 80,
        "stats": {"STR": 14, "DEX": 17, "CON": 16, "INT": 18, "WIS": 12, "CHA": 10},
        "speed_ft": 50,
        "immunities": ["Poison", "Disease"],
        "resistances": ["Lightning", "Acid"],
        "vulnerabilities": ["Radiant", "Bludgeoning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Manic rat-kin technomancer strapped into a gyroscopic iron-rimmed Doomwheel powered by "
            "volatile green warp-aether condensers. Careens down tunnel tracks at 50 ft/round to overrun "
            "infantry while firing Warp-Lightning arcs from his brass halberd-condenser."
        ),
        "actions": [
            {
                "name": "Doomwheel Grinding Overrun",
                "type": "telegraphed_charge",
                "atk_bonus": 9,
                "save_dc": 15,
                "damage": "3d8+4 Bludgeoning + 2d6 Lightning",
                "effect": "Moves up to 50 ft in a line through enemy spaces; DC 15 DEX save or be run over and knocked Prone."
            },
            {
                "name": "Warp-Lightning Condenser Bolt",
                "type": "ranged_spell",
                "atk_bonus": 10,
                "save_dc": 16,
                "damage": "4d8 Lightning/Necrotic",
                "effect": "Range 60 ft. Arcs to a secondary target within 15 ft for 2d8 Lightning damage. On a natural 1, backfires for 2d6 damage to the Warlock."
            }
        ],
        "phases": [],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Warp-Capacitor Halberd Core", "chance": 0.65, "grade": 3},
            {"item": "Neural Overclock Cortex", "chance": 0.35, "grade": 4},
            {"item": "Corroded Micro-Capacitor", "chance": 0.85, "grade": 3}
        ],
        "xp_reward": 1100,
        "col_reward": 1250
    },

    "marconi_spark_gap_golem": {
        "id": "marconi_spark_gap_golem",
        "name": "Marconi Spark-Gap Golem",
        "level": 16,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Electromagnetic Construct",
        "size_category": "Large",
        "height_ft": 11.0,
        "height_formatted": "11\'0\"",
        "weight_lbs": 2200.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Camp Evans ('The Diana Dish' & Marconi Ruins)",
            "Edison Ogden Mine",
            "Yards Creek Hydro-Siphon",
            "Bell Labs Horn Antenna"
        ],
        "hp": 165,
        "max_hp": 165,
        "ac": 18,
        "dr_physical": 4,
        "break_gauge_max": 90,
        "stats": {"STR": 21, "DEX": 10, "CON": 20, "INT": 8, "WIS": 12, "CHA": 5},
        "speed_ft": 30,
        "immunities": ["Lightning", "Poison", "Psychic", "Paralyzed"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Acid", "Earth/Force"],
        "active_debuffs": [],
        "tactical_ai": (
            "Constructed from copper-wound Tesla coils, porcelain insulators, and steel radio-tower struts. "
            "Absorbs any Lightning damage to restore HP. Emits a 15-ft Faraday Interference Aura that "
            "scrambles digital slates and forces concentration checks on active spells."
        ),
        "actions": [
            {
                "name": "Insulator-Pillar Slam",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": None,
                "damage": "2x (2d8+5 Bludgeoning + 1d8 Lightning)",
                "effect": "Two heavy fist strikes surging with high-voltage radio frequency arcs."
            },
            {
                "name": "100-Kilowatt Spark-Gap Arc",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "5d8 Lightning",
                "effect": "60-ft line or 20-ft radius burst. DC 16 DEX save for half damage; targets wearing metal armor roll with Disadvantage."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Marconi Copper Induction Coil", "chance": 0.80, "grade": 3},
            {"item": "Leyline Conduit Spine", "chance": 0.40, "grade": 4},
            {"item": "Refined Aether-Alloy", "chance": 0.65, "grade": 3}
        ],
        "xp_reward": 1250,
        "col_reward": 1400
    },

    "bushkill_fiend_bies": {
        "id": "bushkill_fiend_bies",
        "name": "Bushkill Fiend / Bies",
        "level": 16,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Relict / Woodland Behemoth (The Witcher)",
        "size_category": "Huge",
        "height_ft": 18.0,
        "height_formatted": "18\'0\"",
        "weight_lbs": 8500.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Bushkill Falls ('Niagara of PA')",
            "Harriman & Bear Mountain Wilds",
            "Delaware Water Gap Gorge",
            "Promised Land Dark Woods"
        ],
        "hp": 175,
        "max_hp": 175,
        "ac": 16,
        "dr_physical": 3,
        "break_gauge_max": 95,
        "stats": {"STR": 22, "DEX": 13, "CON": 20, "INT": 7, "WIS": 15, "CHA": 12},
        "speed_ft": 45,
        "immunities": ["Charmed", "Blinded"],
        "resistances": ["Cold", "Bludgeoning"],
        "vulnerabilities": ["Fire", "Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Towering stag-skulled Slavic Relict with a glowing third eye set between branching iron-hard "
            "antlers. Opens with Hypnotic Third-Eye Gaze to shrink the party's vision to pitch-black "
            "tunnel sight, then executes a trampling Gore Charge while regenerating 8 HP/turn."
        ),
        "actions": [
            {
                "name": "Antler Impale & Trample",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": 16,
                "damage": "2d10+6 Piercing + 2d8+6 Bludgeoning",
                "effect": "Flings the target 15 ft on a failed DC 16 STR save and knocks them Prone."
            },
            {
                "name": "Hypnotic Third-Eye Blackout",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "3d6 Psychic",
                "effect": "30-ft cone. DC 16 WIS save or be [Blinded] with hypnotic darkness for 2 rounds (Earth Smartphone screen glow or Polaroid flash breaks the hypnosis)."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Fiend's Hypnotic Third Eye", "chance": 0.65, "grade": 3},
            {"item": "Bies Antler Crown", "chance": 0.70, "grade": 3},
            {"item": "Mutated Relict Mutagen", "chance": 0.50, "grade": 3}
        ],
        "xp_reward": 1300,
        "col_reward": 1450
    },

    "shawangunk_archgriffin": {
        "id": "shawangunk_archgriffin",
        "name": "Shawangunk Crag Archgriffin",
        "level": 16,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Hybrid / Apex Avian Predator (The Witcher)",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 1400.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Shawangunk Quartz Cliffs & Sam's Point",
            "Mohonk Sky-Citadel Crags",
            "Delaware Water Gap Mt. Tammany",
            "Hawk Mountain Sanctuary"
        ],
        "hp": 160,
        "max_hp": 160,
        "ac": 17,
        "dr_physical": 3,
        "break_gauge_max": 85,
        "stats": {"STR": 21, "DEX": 17, "CON": 18, "INT": 6, "WIS": 16, "CHA": 10},
        "speed_ft": 80,
        "immunities": ["Prone (while airborne)"],
        "resistances": ["Acid", "Slashing"],
        "vulnerabilities": ["Lightning", "Piercing (Grounded when Staggered)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Nests on the white quartz cliffs of the Shawangunk Ridge. Swoops from 100 ft up, spraying "
            "corrosive crop-acid that dissolves shield straps and armor before raking with lion-eagle "
            "talons. Shattering its Break Gauge or hitting it with a snare/chain grounds it for 2 rounds."
        ),
        "actions": [
            {
                "name": "Supersonic Stoop & Talon Shear",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": None,
                "damage": "2d10+5 Slashing + 2d8+5 Piercing",
                "effect": "If diving at least 30 ft, deals an extra +2d8 damage and inflicts severe [Hemorrhage] (5 bleed/turn)."
            },
            {
                "name": "Corrosive Crop-Acid Glob",
                "type": "ranged_attack",
                "atk_bonus": 9,
                "save_dc": 16,
                "damage": "4d6 Acid",
                "effect": "Range 60 ft. Melts target's armor for -3 AC for 2 rounds (DC 16 DEX save negates AC penalty)."
            }
        ],
        "phases": [],
        "harvestable_graft": "chimeric_beast_claws",
        "drops": [
            {"item": "Archgriffin Acid Gland", "chance": 0.65, "grade": 3},
            {"item": "Quartz-Tipped Primary Feathers", "chance": 0.80, "grade": 3},
            {"item": "Chimeric Beast Claws", "chance": 0.45, "grade": 3}
        ],
        "xp_reward": 1280,
        "col_reward": 1420
    },

    "eastern_state_vanth": {
        "id": "eastern_state_vanth",
        "name": "Vanth Psychopomp Reaper",
        "level": 16,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Monitor / Psychopomp Outsider (Pathfinder 1E & 2E)",
        "size_category": "Medium",
        "height_ft": 6.8,
        "height_formatted": "6\'10\"",
        "weight_lbs": 190.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Eastern State Penitentiary Cellblocks",
            "Deserted Village of Feltville",
            "Fort Mifflin Casemates",
            "Waterloo Cemetery"
        ],
        "hp": 152,
        "max_hp": 152,
        "ac": 18,
        "dr_physical": 4,
        "break_gauge_max": 80,
        "stats": {"STR": 19, "DEX": 16, "CON": 17, "INT": 14, "WIS": 18, "CHA": 15},
        "speed_ft": 40,
        "immunities": ["Necrotic", "Poison", "Death Effects", "Frightened"],
        "resistances": ["Cold", "Acid", "Electricity"],
        "vulnerabilities": ["Force"],
        "active_debuffs": [],
        "tactical_ai": (
            "Stoic, vulture-winged skeletal arbiter of the Boneyard with a raven-like funerary mask and "
            "an adamantine scythe. Patrols haunted prisons to reap both rogue undead and trespassers who "
            "cheat death. Focuses its Reaper's Mark on anyone healed during combat."
        ),
        "actions": [
            {
                "name": "Adamantine Scythe Cleave",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": 16,
                "damage": "2x (2d8+5 Slashing + 1d8 Force)",
                "effect": "Adamantine edge bypasses all physical DR and hardness. On crit, inflicts [Doomed 1] (cannot be healed for 1 round)."
            },
            {
                "name": "Boneyard Fear Aura",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "2d8 Psychic",
                "effect": "20-ft emanation. DC 16 WIS save or become [Frightened] and [Slowed] for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Vanth Adamantine Shard", "chance": 0.70, "grade": 4},
            {"item": "Psychopomp Raven Mask", "chance": 0.45, "grade": 3},
            {"item": "Obsidian Soul-Feather", "chance": 0.65, "grade": 3}
        ],
        "xp_reward": 1320,
        "col_reward": 1500
    },

    "sourland_diabase_gargoyle": {
        "id": "sourland_diabase_gargoyle",
        "name": "Crystalline Diabase Gargoyle",
        "level": 17,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Elemental Construct",
        "size_category": "Medium",
        "height_ft": 5.8,
        "height_formatted": "5\'10\"",
        "weight_lbs": 380.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Sourland Mountain Devil's Half-Acre",
            "Ringing Rocks County Park",
            "Palisades Sill Cliffs",
            "Goat Hill Overlook"
        ],
        "hp": 168,
        "max_hp": 168,
        "ac": 19,
        "dr_physical": 5,
        "break_gauge_max": 90,
        "stats": {"STR": 20, "DEX": 14, "CON": 20, "INT": 7, "WIS": 13, "CHA": 7},
        "speed_ft": 50,
        "immunities": ["Poison", "Petrified", "Exhaustion"],
        "resistances": ["Slashing", "Piercing", "Fire"],
        "vulnerabilities": ["Thunder", "Bludgeoning (Trench Hammers)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Indistinguishable from the jumbled Jurassic diabase boulders of the Devil's Half-Acre until "
            "it unfurls razor-edged basalt wings. When struck by metal weapons, its high-iron olivine body "
            "rings like a bell, triggering resonant sonic shockwaves."
        ),
        "actions": [
            {
                "name": "Diabase Talon & Horn Rend",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": None,
                "damage": "2x (2d8+5 Slashing) + 1d10+5 Piercing",
                "effect": "Three strikes when diving from boulder cover."
            },
            {
                "name": "Sonorous Stone-Ring Shockwave",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "4d6 Thunder",
                "effect": "15-ft radius acoustic resonance; DC 16 CON save or be [Deafened] and [Staggered] for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Basalt Carapace Plating", "chance": 0.55, "grade": 3},
            {"item": "Sonorous Diabase Core", "chance": 0.75, "grade": 3},
            {"item": "Refined Aether-Alloy", "chance": 0.60, "grade": 3}
        ],
        "xp_reward": 1400,
        "col_reward": 1580
    },

    "trap_rock_earth_elemental": {
        "id": "trap_rock_earth_elemental",
        "name": "Trap-Rock Earth Elemental",
        "level": 17,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Elemental (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 3500.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Sourland Mountain Boulders",
            "Watchung Copper Mines",
            "Chimney Rock Quarry",
            "Round Valley Dam Dikes"
        ],
        "hp": 185,
        "max_hp": 185,
        "ac": 18,
        "dr_physical": 5,
        "break_gauge_max": 100,
        "stats": {"STR": 23, "DEX": 8, "CON": 21, "INT": 5, "WIS": 11, "CHA": 5},
        "speed_ft": 30,
        "immunities": ["Poison", "Paralyzed", "Petrified", "Unconscious"],
        "resistances": ["Slashing", "Piercing", "Lightning"],
        "vulnerabilities": ["Thunder", "Acid"],
        "active_debuffs": [],
        "tactical_ai": (
            "Uses Earth Glide to swim silently through solid trap-rock and quarry walls without disturbing "
            "the stone. Emerges directly beneath backline casters to deliver Siege Monster double-damage "
            "slams that shatter shields and fortifications."
        ),
        "actions": [
            {
                "name": "Tectonic Pillar Slam",
                "type": "multiattack",
                "atk_bonus": 11,
                "save_dc": 16,
                "damage": "2x (2d10+6 Bludgeoning)",
                "effect": "Siege Monster: Deals double damage to objects, constructs, and shields. Target must pass DC 16 STR save or be knocked Prone."
            },
            {
                "name": "Subduction Tremor",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "3d8 Bludgeoning",
                "effect": "20-ft radius groundliquefaction; area becomes difficult terrain and creatures failing DC 16 DEX save fall Prone."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Trap-Rock Geode Heart", "chance": 0.70, "grade": 3},
            {"item": "Native Watchung Copper Ore", "chance": 0.65, "grade": 3},
            {"item": "Basalt Carapace Plating", "chance": 0.45, "grade": 3}
        ],
        "xp_reward": 1450,
        "col_reward": 1620
    },

    "sourland_devil_hound": {
        "id": "sourland_devil_hound",
        "name": "Sourland Void Devil-Hound",
        "level": 18,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Fiend / Glitch-Hound",
        "size_category": "Medium",
        "height_ft": 4.5,
        "height_formatted": "4\'6\"",
        "weight_lbs": 250.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Sourland Mountain Roaring Rocks",
            "Shades of Death Road",
            "Scotts Mountain Blood-Shroud Outposts",
            "Deserted Village of Feltville"
        ],
        "hp": 162,
        "max_hp": 162,
        "ac": 17,
        "dr_physical": 3,
        "break_gauge_max": 80,
        "stats": {"STR": 19, "DEX": 18, "CON": 17, "INT": 9, "WIS": 15, "CHA": 11},
        "speed_ft": 55,
        "immunities": ["Fire", "Necrotic"],
        "resistances": ["Cold", "Slashing"],
        "vulnerabilities": ["Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Coal-black phantom mastiff with burning crimson polygon eyes that stalks the Sourland caves. "
            "Teleports up to 40 ft between boulder shadows via Shadow-Step and exhales hellfire mixed with "
            "corrupted system static."
        ),
        "actions": [
            {
                "name": "Shadow-Step Throat Tear",
                "type": "melee_attack",
                "atk_bonus": 11,
                "save_dc": None,
                "damage": "2d8+5 Piercing + 2d6 Fire/Necrotic",
                "effect": "Teleports 40 ft between shadows before striking with Advantage."
            },
            {
                "name": "Brimstone Glitch-Howl (Recharge 5–6)",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "6d6 Fire/Necrotic",
                "effect": "30-ft cone of black-and-red hellfire. DC 16 DEX save for half damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Void-Hound Ember Heart", "chance": 0.70, "grade": 3},
            {"item": "Stalker Shadow-Tendon", "chance": 0.50, "grade": 3},
            {"item": "Charred Brimstone Fang", "chance": 0.75, "grade": 3}
        ],
        "xp_reward": 1600,
        "col_reward": 1750
    },

    "knitting_betty_weaver_spider": {
        "id": "knitting_betty_weaver_spider",
        "name": "Knitting Betty's Aether-Silk Weaver",
        "level": 18,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Folklore Aberration / Arachnid",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 900.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Sourland Mountain ('Knitting Betty's Rock')",
            "Hopewell Skarn Cavern",
            "Sterling Hill Upper Adits"
        ],
        "hp": 158,
        "max_hp": 158,
        "ac": 17,
        "dr_physical": 3,
        "break_gauge_max": 75,
        "stats": {"STR": 16, "DEX": 20, "CON": 16, "INT": 14, "WIS": 16, "CHA": 12},
        "speed_ft": 45,
        "immunities": ["Poison", "Restrained", "Web"],
        "resistances": ["Piercing", "Psychic"],
        "vulnerabilities": ["Fire"],
        "active_debuffs": [],
        "tactical_ai": (
            "Born from the Revolutionary War folklore of Knitting Betty's Rock—an arachnid-fey entity that "
            "clicks two 4-ft silvered ley-line knitting needles together while stringing invisible razor-silk "
            "tripwires across the boulder overhang."
        ),
        "actions": [
            {
                "name": "Silvered Knitting-Needle Skewer",
                "type": "multiattack",
                "atk_bonus": 11,
                "save_dc": 16,
                "damage": "2x (2d8+5 Piercing + 2d6 Poison)",
                "effect": "If both needles hit, stitches the target's shadow to the ground ([Restrained] until needle is pulled out as an Action)."
            },
            {
                "name": "Aether-Silk Garrote Web",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "3d8 Slashing/Force",
                "effect": "20-ft cube of monomolecular ley-silk. Creatures moving through it take 3d8 Slashing unless they pass a DC 16 Perception/DEX check."
            }
        ],
        "phases": [],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Knitting Betty's Silvered Ley-Spindle", "chance": 0.60, "grade": 4},
            {"item": "Carbon Line Spools", "chance": 0.85, "grade": 3},
            {"item": "Subdermal Carapace Weave", "chance": 0.35, "grade": 4}
        ],
        "xp_reward": 1620,
        "col_reward": 1800
    },

    "dwemer_steam_centurion": {
        "id": "dwemer_steam_centurion",
        "name": "Dwemer Steam-Centurion of Friedensville",
        "level": 18,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "MageTech Automaton (The Elder Scrolls)",
        "size_category": "Large",
        "height_ft": 12.5,
        "height_formatted": "12\'6\"",
        "weight_lbs": 3200.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Friedensville Zinc Mines ('The President' Engine House)",
            "Scranton Steamtown Roundhouse",
            "Phoenixville Foundry & Lock 60",
            "Bethlehem Steel Blower House"
        ],
        "hp": 210,
        "max_hp": 210,
        "ac": 19,
        "dr_physical": 6,
        "break_gauge_max": 100,
        "stats": {"STR": 24, "DEX": 8, "CON": 22, "INT": 6, "WIS": 12, "CHA": 4},
        "speed_ft": 30,
        "immunities": ["Poison", "Psychic", "Exhaustion", "Charmed", "Frightened"],
        "resistances": ["Fire", "Slashing", "Piercing"],
        "vulnerabilities": ["Cold", "Acid (Corrosive Slag-Shatter)"],
        "active_debuffs": [],
        "tactical_ai": (
            "14-foot tall brass-and-zinc Cornish pumping automaton modeled on the legendary 1872 'President' "
            "steam engine of Friedensville. Right arm terminates in a revolving 300-lb forge hammer; left "
            "arm vents high-pressure 500°F boiler steam. Vulnerable to Dr. Thorne's acid vitriol or cold shock."
        ),
        "actions": [
            {
                "name": "Cornish Piston-Hammer Crush",
                "type": "melee_attack",
                "atk_bonus": 11,
                "save_dc": 17,
                "damage": "3d10+7 Bludgeoning",
                "effect": "Chips -30 Break Gauge on shields/constructs and forces DC 17 STR save vs Knockdown."
            },
            {
                "name": "Superheated Boiler Steam Blast",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "5d8 Fire",
                "effect": "25-ft cone of scalding white steam. DC 16 CON save for half damage; extinguishes non-magical flames and obscures line of sight."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Golem Hydraulic Arm", "chance": 0.50, "grade": 4},
            {"item": "Dwemer Dynamo Core", "chance": 0.75, "grade": 4},
            {"item": "Refined Aether-Alloy", "chance": 0.85, "grade": 3}
        ],
        "xp_reward": 1750,
        "col_reward": 1950
    },

    "round_valley_aboleth": {
        "id": "round_valley_aboleth",
        "name": "Round Valley Primeval Aboleth",
        "level": 18,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Aberration / Alghollthu Master (D&D 5E & PF2E)",
        "size_category": "Huge",
        "height_ft": 22.0,
        "height_formatted": "22\'0\"",
        "weight_lbs": 6500.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Round Valley Reservoir (180-ft Sunken Town of Cushhetunk)",
            "Merrill Creek Reservoir (225-ft Trench)",
            "Rosendale Flooded Widow Jane Mine"
        ],
        "hp": 195,
        "max_hp": 195,
        "ac": 17,
        "dr_physical": 4,
        "break_gauge_max": 95,
        "stats": {"STR": 21, "DEX": 9, "CON": 19, "INT": 18, "WIS": 15, "CHA": 18},
        "speed_ft": 40,
        "immunities": ["Psychic", "Charmed"],
        "resistances": ["Cold", "Acid"],
        "vulnerabilities": ["Lightning", "Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Ancient three-eyed amphibious aberration brooding among the drowned foundations of Old Lebanon "
            "at the bottom of Round Valley Reservoir. Projects phantasmal illusions of drowned townsfolk "
            "to lure divers close, infects vanguards with Mucus-Gill Transformation, and attempts to "
            "psionically Enslave the highest-STR party member."
        ),
        "actions": [
            {
                "name": "Mucus-Coated Tentacle Lash (Multiattack)",
                "type": "multiattack",
                "atk_bonus": 10,
                "save_dc": 16,
                "damage": "3x (2d6+5 Bludgeoning)",
                "effect": "Reach 15 ft. Target must succeed on a DC 16 CON save or contract [Aboleth Mucus Disease] (skin turns translucent; can only breathe underwater after 1 minute unless cured)."
            },
            {
                "name": "Phrenic Enslave & Psychic Drain",
                "type": "ranged_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "4d8 Psychic",
                "effect": "Range 60 ft. Target must pass DC 17 WIS save or be [Charmed] for 2 rounds (repeats save whenever taking damage; Earth Smartphone relic grants Advantage)."
            }
        ],
        "phases": [],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Pneuma-Filter Gill-Lung", "chance": 0.65, "grade": 4},
            {"item": "Alghollthu Psionic Mucus Gland", "chance": 0.75, "grade": 3},
            {"item": "Sunken Cushhetunk Relic Chest", "chance": 0.50, "grade": 4}
        ],
        "xp_reward": 1800,
        "col_reward": 2000
    },

    "ricketts_glen_leshen": {
        "id": "ricketts_glen_leshen",
        "name": "Ancient Leshen / Leshy Ancient",
        "level": 18,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Relict / Woodland Spirit (The Witcher & PF2E)",
        "size_category": "Large",
        "height_ft": 11.5,
        "height_formatted": "11\'6\"",
        "weight_lbs": 1600.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Ricketts Glen 22-Waterfall Gorge",
            "Jenny Jump Old-Growth",
            "NJ Pine Barrens Cedar Swamps",
            "Wissahickon Gorge"
        ],
        "hp": 180,
        "max_hp": 180,
        "ac": 17,
        "dr_physical": 4,
        "break_gauge_max": 90,
        "stats": {"STR": 20, "DEX": 14, "CON": 18, "INT": 15, "WIS": 20, "CHA": 16},
        "speed_ft": 35,
        "immunities": ["Poison", "Charmed", "Frightened"],
        "resistances": ["Piercing", "Bludgeoning", "Cold"],
        "vulnerabilities": ["Fire", "Slashing (Axes)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Towering stag-skulled woodland spirit wrapped in hemlock bark and circled by a murder of "
            "aether-crows. Never engages in direct brawling if it can avoid it: dissolves into a flock of "
            "crows to teleport across waterfalls, thrusts jagged roots up beneath ranged attackers, and "
            "summons 2 Crystalline Dire Wolves via Call of the Wild."
        ),
        "actions": [
            {
                "name": "Subterranean Root-Spike Eruption",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "4d8 Piercing/Bludgeoning",
                "effect": "40-ft line of erupting hemlock roots. DC 17 DEX save or take full damage and be [Rooted] for 1 round."
            },
            {
                "name": "Murder of Aether-Crows & Blink",
                "type": "mobility_aoe",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "3d6 Slashing/Necrotic",
                "effect": "Dissolves into a storm of crows that shred all enemies within 15 ft (DC 16 CON save or Blinded 1 turn) and reforms up to 50 ft away."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Leshen Ancient Heartwood", "chance": 0.75, "grade": 4},
            {"item": "Totem Skull of the Glen", "chance": 0.55, "grade": 4},
            {"item": "Wild Aether-Herbs", "chance": 0.90, "grade": 3}
        ],
        "xp_reward": 1850,
        "col_reward": 2050
    },

    "great_swamp_malboro": {
        "id": "great_swamp_malboro",
        "name": "Great Swamp Fen Malboro",
        "level": 19,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Botanical Aberration (Final Fantasy Series)",
        "size_category": "Huge",
        "height_ft": 18.0,
        "height_formatted": "18\'0\"",
        "weight_lbs": 7200.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Great Swamp National Wildlife Refuge (Passaic Basin)",
            "Batsto Bog-Iron Pits",
            "NJ Pine Barrens Cedar Bogs",
            "Paulinskill Wetlands"
        ],
        "hp": 205,
        "max_hp": 205,
        "ac": 15,
        "dr_physical": 3,
        "break_gauge_max": 95,
        "stats": {"STR": 21, "DEX": 8, "CON": 22, "INT": 6, "WIS": 14, "CHA": 6},
        "speed_ft": 20,
        "immunities": ["Poison", "Acid", "Blinded"],
        "resistances": ["Bludgeoning", "Water"],
        "vulnerabilities": ["Fire", "Cold"],
        "active_debuffs": [],
        "tactical_ai": (
            "Writhing mass of tentacles, yellow ocular stalks, and a cavernous maw reeking of fermented "
            "swamp gas. Grapples vanguards with its ground-tentacles so they cannot dodge its signature "
            "Bad Breath miasma. Note: Holding an Engraved Brass Zippo Lighter low detects its invisible "
            "methane aura and can ignite its gas cloud to backfire onto the Malboro!"
        ),
        "actions": [
            {
                "name": "Bad Breath Miasma (Telegraph / Recharge 5–6)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "4d8 Poison/Acid",
                "effect": "25-ft cone of fetid green vapor. Targets failing a DC 17 CON save suffer [Poisoned], [Blinded], [Silenced], and [Confused] for 2 rounds!"
            },
            {
                "name": "Bog-Tentacle Crush & Devour",
                "type": "multiattack",
                "atk_bonus": 11,
                "save_dc": 16,
                "damage": "2x (2d8+5 Bludgeoning) + 2d6 Acid",
                "effect": "Grapples target on hit (Escape DC 16) and drags them toward its maw."
            }
        ],
        "phases": [],
        "harvestable_graft": "basilisk_venom_gland",
        "drops": [
            {"item": "Malboro Bad-Breath Gland", "chance": 0.75, "grade": 4},
            {"item": "Fermented Bog-Slime Vial", "chance": 0.85, "grade": 3},
            {"item": "Basilisk Venom Gland", "chance": 0.45, "grade": 4}
        ],
        "xp_reward": 1950,
        "col_reward": 2150
    },

    "hibernia_umber_hulk": {
        "id": "hibernia_umber_hulk",
        "name": "Hibernia Magnetite Umber Hulk",
        "level": 19,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Monstrosity (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 9.5,
        "height_formatted": "9\'6\"",
        "weight_lbs": 1800.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Hibernia & Mount Hope Iron Mines",
            "Lansford No. 9 Anthracite Mine",
            "Crystal Cave (Kutztown)",
            "Andover Deep Shafts"
        ],
        "hp": 190,
        "max_hp": 190,
        "ac": 19,
        "dr_physical": 5,
        "break_gauge_max": 95,
        "stats": {"STR": 22, "DEX": 13, "CON": 20, "INT": 9, "WIS": 14, "CHA": 10},
        "speed_ft": 30,
        "immunities": ["Confused"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Thunder", "Psychic"],
        "active_debuffs": [],
        "tactical_ai": (
            "Burrows through solid Precambrian gneiss with vibranium-hard mandibles, feeling footsteps "
            "via 60-ft Tremorsense. Bursts through tunnel walls to ambush parties from behind, forcing "
            "everyone who looks at its four multifaceted eyes to save against Confusing Gaze."
        ),
        "actions": [
            {
                "name": "Mandible & Iron-Claw Rend (Multiattack)",
                "type": "multiattack",
                "atk_bonus": 11,
                "save_dc": None,
                "damage": "2x (1d10+6 Slashing) + 2d8+6 Piercing",
                "effect": "Three brutal close-quarters strikes; mandible hit shears -15 armor durability."
            },
            {
                "name": "Four-Eyed Confusing Gaze",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "2d6 Psychic",
                "effect": "Any creature starting its turn within 30 ft that can see the Umber Hulk must pass DC 16 CHA/WIS save or act randomly ([Confused]) for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Umber Hulk Multifaceted Ocular", "chance": 0.70, "grade": 4},
            {"item": "Hardened Chitin Plates", "chance": 0.85, "grade": 3},
            {"item": "Hibernia Magnetite Ore", "chance": 0.75, "grade": 3}
        ],
        "xp_reward": 2000,
        "col_reward": 2200
    },

    "lansford_master_tonberry": {
        "id": "lansford_master_tonberry",
        "name": "Master Tonberry of Lansford No. 9",
        "level": 20,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Aberration / Karma Stalker (Final Fantasy Series)",
        "size_category": "Small",
        "height_ft": 3.2,
        "height_formatted": "3\'2\"",
        "weight_lbs": 55.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Lansford No. 9 Coal Mine (800-ft Sump)",
            "Eastern State Penitentiary Solitary Wing",
            "Pohatcong Labyrinth Secret Vault",
            "Lackawanna #190 Slope"
        ],
        "hp": 220,
        "max_hp": 220,
        "ac": 18,
        "dr_physical": 4,
        "break_gauge_max": 100,
        "stats": {"STR": 16, "DEX": 16, "CON": 20, "INT": 16, "WIS": 18, "CHA": 16},
        "speed_ft": 15,
        "immunities": ["Frightened", "Charmed", "Instant Death"],
        "resistances": ["Fire", "Cold", "Lightning", "Slashing"],
        "vulnerabilities": ["Force (Push/Knockback effects)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Diminutive, hooded green amphibian wearing a ragged burlap miner's coat, carrying a glowing "
            "miner's Davy safety-lantern in one hand and a rusted chef's cleaver in the other. Walks "
            "inexorably forward at 15 ft/round (*step... step...*). Retaliates against any ranged attack "
            "with Everyone's Grudge, and if it reaches 5-ft melee range, executes Chef's Knife!"
        ),
        "actions": [
            {
                "name": "Chef's Knife (*Doink*)",
                "type": "melee_attack",
                "atk_bonus": 14,
                "save_dc": 18,
                "damage": "8d10+10 True Piercing",
                "effect": "Only usable within 5 ft after advancing for 2+ rounds. Bypasses 100% of AC and DR; target must pass DC 18 CON save or drop to 1 HP!"
            },
            {
                "name": "Everyone's Grudge (Karma Lantern)",
                "type": "ranged_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "4d8 Necrotic/Psychic",
                "effect": "Range 60 ft reaction/action. Deals bonus damage scaling with the target's total monster kill count & Infamy score (DC 17 WIS save for half)."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Tonberry Grudge Lantern", "chance": 0.80, "grade": 4},
            {"item": "Master Tonberry's Cleaver", "chance": 0.50, "grade": 4},
            {"item": "Star-Crowned Miner's Charm", "chance": 0.45, "grade": 4}
        ],
        "xp_reward": 2300,
        "col_reward": 2600
    },

    "hawk_mountain_rathalos": {
        "id": "hawk_mountain_rathalos",
        "name": "Hawk Mountain Dreadking Rathalos",
        "level": 20,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Flying Wyvern (Monster Hunter Series)",
        "size_category": "Huge",
        "height_ft": 22.0,
        "height_formatted": "22\'0\"",
        "weight_lbs": 8800.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Hawk Mountain Sanctuary (Kittatinny Ridge)",
            "Delaware Water Gap Mt. Minsi",
            "Lakehurst Hangar No. 1 Roof",
            "Bake Oven Knob"
        ],
        "hp": 235,
        "max_hp": 235,
        "ac": 18,
        "dr_physical": 4,
        "break_gauge_max": 100,
        "stats": {"STR": 23, "DEX": 17, "CON": 20, "INT": 8, "WIS": 15, "CHA": 14},
        "speed_ft": 80,
        "immunities": ["Fire"],
        "resistances": ["Slashing", "Bludgeoning"],
        "vulnerabilities": ["Lightning", "Dragon/Arcane", "Flash (Vintage Polaroid Camera)"],
        "active_debuffs": [],
        "tactical_ai": (
            "The King of the Skies riding the thermal updrafts of the Kittatinny Ridge. Dominates from "
            "the air with Napalm Fireballs and Poisoned Homing Talons. Snapping a Vintage Polaroid Camera "
            "flash while it is airborne instantly blinds it and crashes it to the rocks (-50 Break Gauge, "
            "Prone for 1 round)! Severing its tail disables its sweeping tail-spin."
        ),
        "actions": [
            {
                "name": "Homing Venom-Talon Dive",
                "type": "melee_attack",
                "atk_bonus": 11,
                "save_dc": 17,
                "damage": "3d8+6 Slashing + 2d8 Poison",
                "effect": "Lunges from mid-air; target must pass DC 17 CON save or be both [Poisoned] and [Stunned] for 1 round."
            },
            {
                "name": "Dreadking Napalm Fireball Triad",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "6d6 Fire",
                "effect": "Three 15-ft blast zones at 90-ft range that leave burning napalm pools (2d6 Fire/turn for 2 rounds)."
            }
        ],
        "phases": [],
        "harvestable_graft": "wyrm_scale_sheath",
        "drops": [
            {"item": "Rathalos Flame-Marrow Sac", "chance": 0.75, "grade": 4},
            {"item": "Rathalos Ruby Plate", "chance": 0.35, "grade": 5},
            {"item": "Wyrm-Scale Sheath", "chance": 0.55, "grade": 4}
        ],
        "xp_reward": 2400,
        "col_reward": 2800
    },

    "edison_mine_zinogre": {
        "id": "edison_mine_zinogre",
        "name": "Edison 480-Gauss Thunderlord Zinogre",
        "level": 21,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Fanged Wyvern (Monster Hunter Series)",
        "size_category": "Large",
        "height_ft": 15.5,
        "height_formatted": "15\'6\"",
        "weight_lbs": 3800.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Edison's Ogden Mine (Sparta Mountain 480-Gauss Anomaly)",
            "Yards Creek Pumped-Storage Siphon",
            "Ringing Rocks Park"
        ],
        "hp": 245,
        "max_hp": 245,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 110,
        "stats": {"STR": 22, "DEX": 19, "CON": 20, "INT": 9, "WIS": 16, "CHA": 15},
        "speed_ft": 60,
        "immunities": ["Lightning", "Paralyzed"],
        "resistances": ["Slashing", "Fire"],
        "vulnerabilities": ["Cold (Ice)", "Water"],
        "active_debuffs": [],
        "tactical_ai": (
            "Apex Fanged Wyvern that draws swarms of glowing cyan Fulgurbugs from Thomas Edison's "
            "abandoned magnetic ore separators on Sparta Mountain. Howls to accumulate charge; at full "
            "Supercharged Thunderlord State, its dorsal capacitor spikes stand on end, its speed increases "
            "by +20 ft, and its breakdancing tail-slams call down localized lightning pillars. Staggering "
            "it knocks the Fulgurbugs loose!"
        ),
        "actions": [
            {
                "name": "Thunderlord Breakdance Paw & Tail Slam",
                "type": "multiattack",
                "atk_bonus": 12,
                "save_dc": 17,
                "damage": "2x (2d10+6 Bludgeoning + 2d6 Lightning)",
                "effect": "Acrobatic 2-hit paw crush followed by a somersaulting tail slam. Inflicts [Thunderblight] (next hit has double Stun chance)."
            },
            {
                "name": "480-Gauss Fulgurbug Discharge",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "6d8 Lightning",
                "effect": "30-ft radius around Zinogre as it howls to the sky. DC 17 DEX save for half damage; enters [Supercharged State] (+2 ATK, +1d8 Lightning on all attacks)."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Zinogre Fulgur-Capacitor", "chance": 0.80, "grade": 4},
            {"item": "Zinogre Skymerald", "chance": 0.30, "grade": 5},
            {"item": "Electro-Charged Shellhorn", "chance": 0.70, "grade": 4}
        ],
        "xp_reward": 2600,
        "col_reward": 3000
    },

    "fonthill_higher_vampire": {
        "id": "fonthill_higher_vampire",
        "name": "Fonthill Castle Bruxa / Higher Vampire",
        "level": 21,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Undead / True Higher Vampire (The Witcher)",
        "size_category": "Medium",
        "height_ft": 6.2,
        "height_formatted": "6\'2\"",
        "weight_lbs": 175.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Mercer Mile Concrete Castles (Fonthill Castle, Doylestown)",
            "Hibernia Bat Caves",
            "Eastern State Penitentiary",
            "New Hope Smuggler Vaults"
        ],
        "hp": 225,
        "max_hp": 225,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 95,
        "stats": {"STR": 20, "DEX": 22, "CON": 18, "INT": 18, "WIS": 16, "CHA": 20},
        "speed_ft": 60,
        "immunities": ["Necrotic", "Poison", "Charmed", "Exhaustion"],
        "resistances": ["Slashing", "Piercing", "Cold"],
        "vulnerabilities": ["Radiant", "Silvered Weapons", "Black-Blood Alchemy"],
        "active_debuffs": [],
        "tactical_ai": (
            "Aristocratic immortal predator lairing in Henry Chapman Mercer's labyrinthine concrete "
            "castle. Turns completely invisible while clinging to vaulted Moravian-tiled ceilings, unleashes "
            "a masonry-shattering Sonic Scream to knock vanguards off balance, and dissolves into crimson "
            "mist when targeted by heavy swings."
        ),
        "actions": [
            {
                "name": "Invisible Exsanguination Blitz",
                "type": "multiattack",
                "atk_bonus": 12,
                "save_dc": 17,
                "damage": "2x (2d8+6 Slashing) + 3d8 Necrotic",
                "effect": "Turns invisible prior to striking; heals the Higher Vampire for 100% of the Necrotic damage dealt."
            },
            {
                "name": "Masonry-Shattering Bruxa Shriek",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "5d8 Thunder/Force",
                "effect": "30-ft cone. DC 17 STR/CON save or be blasted back 20 ft, knocked Prone, and Staggered."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Higher Vampire Crimson Mutagen", "chance": 0.70, "grade": 4},
            {"item": "Moravian Blood-Ward Tile", "chance": 0.65, "grade": 4},
            {"item": "Stalker Shadow-Tendon", "chance": 0.55, "grade": 4}
        ],
        "xp_reward": 2650,
        "col_reward": 3100
    },

    "sterling_hill_beholder": {
        "id": "sterling_hill_beholder",
        "name": "Sterling Hill UV-Fluorescent Beholder",
        "level": 22,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Aberration / Eye Tyrant (D&D 3.5e / 5E)",
        "size_category": "Large",
        "height_ft": 8.0,
        "height_formatted": "8\'0\"",
        "weight_lbs": 2400.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Sterling Hill & Franklin Zinc Mines ('The Rainbow Tunnel')",
            "Manhattan Undercity Vaults",
            "Lost River Caverns Deep Abyss"
        ],
        "hp": 255,
        "max_hp": 255,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 105,
        "stats": {"STR": 12, "DEX": 14, "CON": 20, "INT": 19, "WIS": 17, "CHA": 18},
        "speed_ft": 30,
        "immunities": ["Prone", "Charmed", "Paralyzed"],
        "resistances": ["Psychic", "Force", "Necrotic"],
        "vulnerabilities": ["Blinding Flash Effects (to Central Eye)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Xenophobic floating orb of willemite-green and calcite-red fluorescent mineral hide hovering "
            "20 ft up in the Sterling Hill Rainbow Tunnel. Keeps its 150-ft Central Anti-Magic Cone locked "
            "onto party spellcasters (disabling spells, Aether-Lock Carbines, and magic buffs inside the "
            "cone) while firing 3 random Short-Wave UV Eye Rays per turn at vanguards outside the cone!"
        ),
        "actions": [
            {
                "name": "Short-Wave UV Eye Ray Barrage (3 Rays)",
                "type": "ranged_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "6d8 Force / Necrotic / Petrification",
                "effect": "Fires 3 random eye rays (Range 120 ft, DC 17 DEX/CON/WIS saves): (1) Disintegration Ray (6d8 Force), (2) Telekinetic Ray (Restrained & hurled 30 ft), (3) Calcifying Willemite Ray (Restrained -> Petrified)."
            },
            {
                "name": "Central Anti-Magic UV Cone",
                "type": "aura_cone",
                "atk_bonus": None,
                "save_dc": None,
                "damage": "0",
                "effect": "150-ft cone directed at the start of each turn. Suppresses all active spells, magical buffs, and runic weapon enchantments inside the cone (including the Beholder's own Eye Rays)."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Beholder Central Anti-Magic Ocular", "chance": 0.80, "grade": 5},
            {"item": "Fluorescent Willemite Eye-Stalk", "chance": 0.75, "grade": 4},
            {"item": "Franklinite Prism Core", "chance": 0.60, "grade": 4}
        ],
        "xp_reward": 2900,
        "col_reward": 3400
    },

    "high_point_wendigo": {
        "id": "high_point_wendigo",
        "name": "High Point Obelisk Ancient Wendigo",
        "level": 22,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Fiend / Cold Mythic Horror (Pathfinder 1E & 2E)",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 850.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "High Point Monument (1,803-ft NJ Apex)",
            "Catskill High Peaks (Slide Mountain)",
            "Promised Land Frozen Pines",
            "Sam's Point Ice Caves"
        ],
        "hp": 250,
        "max_hp": 250,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 100,
        "stats": {"STR": 23, "DEX": 20, "CON": 21, "INT": 16, "WIS": 18, "CHA": 18},
        "speed_ft": 70,
        "immunities": ["Cold", "Fear", "Exhaustion"],
        "resistances": ["Slashing", "Piercing", "Necrotic"],
        "vulnerabilities": ["Fire"],
        "active_debuffs": [],
        "tactical_ai": (
            "Emaciated, 12-ft antlered spirit of winter starvation with charred, frostbitten leg stumps "
            "that rides the howling gale atop the High Point Monument. Summons a localized Glitch-Freeze "
            "Blizzard on arrival, whispers Wind-Walk psychosis into isolated companions' ears, and tries "
            "to snatch a target into the sky at 70 ft/round."
        ),
        "actions": [
            {
                "name": "Rime-Talon & Permafrost Gore",
                "type": "multiattack",
                "atk_bonus": 12,
                "save_dc": 17,
                "damage": "2x (2d8+6 Slashing + 2d6 Cold)",
                "effect": "Inflicts [Frostbite Bleed] (-10 ft speed and 5 Cold/Bleed per turn unless insulated by a Dire-Wolf Fur Mantle)."
            },
            {
                "name": "Howl of Cannibal Starvation",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "4d8 Psychic + 3d8 Cold",
                "effect": "60-ft radius. DC 17 WIS save or become [Frightened] and suffer 1 level of Cold Exhaustion (Earth Smartphone relic grants Advantage)."
            }
        ],
        "phases": [],
        "harvestable_graft": "chimeric_beast_claws",
        "drops": [
            {"item": "Wendigo Permafrost Antler", "chance": 0.80, "grade": 4},
            {"item": "Heart of Sub-Zero Starvation", "chance": 0.50, "grade": 4},
            {"item": "Chimeric Beast Claws", "chance": 0.60, "grade": 4}
        ],
        "xp_reward": 2850,
        "col_reward": 3300
    },

    "hickory_run_bulette": {
        "id": "hickory_run_bulette",
        "name": "Hickory Run Boulder Bulette",
        "level": 24,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Monstrosity ('The Landshark' — D&D / PF2E)",
        "size_category": "Huge",
        "height_ft": 18.0,
        "height_formatted": "18\'0\"",
        "weight_lbs": 9500.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Hickory Run 16-Acre Glacial Boulder Field",
            "Ringing Rocks County Park",
            "Sourland Mountain",
            "Bake Oven Knob"
        ],
        "hp": 275,
        "max_hp": 275,
        "ac": 20,
        "dr_physical": 6,
        "break_gauge_max": 115,
        "stats": {"STR": 24, "DEX": 12, "CON": 23, "INT": 3, "WIS": 13, "CHA": 6},
        "speed_ft": 40,
        "immunities": ["Prone (while burrowing)"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Acid (Corrosive Slag-Shatter)", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Armored subterranean 'Landshark' whose dorsal fin slices through the 20,000-year-old pink "
            "quartzite boulders of Hickory Run like water. Uses 60-ft Tremorsense to track heavy footsteps "
            "(especially Titus Sterling's 1,200-lb frame!), breaching 15 ft into the air for a Deadly Leap "
            "that crushes multiple party members at once."
        ),
        "actions": [
            {
                "name": "Quartzite-Crushing Maw Bite",
                "type": "melee_attack",
                "atk_bonus": 13,
                "save_dc": None,
                "damage": "4d12+7 Piercing",
                "effect": "Massive single-target jaw crush that ignores 3 points of target AC/DR."
            },
            {
                "name": "Breaching Landshark Deadly Leap",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 18,
                "damage": "4d6+7 Bludgeoning + 4d6 Slashing",
                "effect": "Erupts from beneath the boulder field onto a 15x15-ft space. Targets must pass DC 18 STR/DEX save or take full damage and be knocked Prone."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Bulette Dorsal Carapace", "chance": 0.85, "grade": 4},
            {"item": "Basalt Carapace Plating", "chance": 0.65, "grade": 4},
            {"item": "Glacial Quartzite Tooth", "chance": 0.75, "grade": 4}
        ],
        "xp_reward": 3200,
        "col_reward": 3600
    },

    "sunfish_pond_crag_linnorm": {
        "id": "sunfish_pond_crag_linnorm",
        "name": "Sunfish Pond Primeval Crag Linnorm",
        "level": 24,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Primeval Dragon (Pathfinder 1E & 2E)",
        "size_category": "Gargantuan",
        "height_ft": 45.0,
        "height_formatted": "45\'0\"",
        "weight_lbs": 42000.0,
        "space_ft": 20.0,
        "reach_ft": 20.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Sunfish Pond Glacial Tarn (Delaware Water Gap)",
            "Lehigh Gorge Rapids",
            "Sam's Point Ice Caves",
            "Catskill Kaaterskill Clove"
        ],
        "hp": 290,
        "max_hp": 290,
        "ac": 20,
        "dr_physical": 5,
        "break_gauge_max": 120,
        "stats": {"STR": 25, "DEX": 16, "CON": 22, "INT": 10, "WIS": 17, "CHA": 19},
        "speed_ft": 60,
        "immunities": ["Fire", "Curse Effects", "Paralyzed", "Restrained"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Cold-Iron Weapons"],
        "active_debuffs": [],
        "tactical_ai": (
            "Wingless, two-legged primeval Norse-Golarion dragon coiled beneath the acidic glacial waters "
            "of Sunfish Pond atop Kittatinny Ridge. Regenerates 15 HP/round unless struck by Cold-Iron "
            "(such as Oxford/Hopewell bog-iron weaponry). Beware: whomever lands the killing blow must "
            "save against the Linnorm's Death Curse of Fire!"
        ),
        "actions": [
            {
                "name": "Primeval Jaw & Constricting Tail",
                "type": "multiattack",
                "atk_bonus": 13,
                "save_dc": 18,
                "damage": "3d8+7 Piercing + 2d6 Fire + 3d6+7 Bludgeoning",
                "effect": "Bite inflicts Boiling Magma Venom (3d6 Fire/turn, DC 18 CON save); Tail automatically Grapples and Constricts."
            },
            {
                "name": "Pyroclastic Magma-Bile Breath (Recharge 5–6)",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 18,
                "damage": "8d6 Fire",
                "effect": "60-ft line of clinging volcanic magma that cools into restricting stone (DC 18 DEX save for half; failed save reduces speed by half)."
            },
            {
                "name": "Curse of Boiling Blood (On Death Trigger)",
                "type": "death_curse",
                "atk_bonus": None,
                "save_dc": 18,
                "damage": "0",
                "effect": "The creature that slays the Crag Linnorm must pass a DC 18 WIS save or gain Vulnerability to Fire until cleansed in a Safe-Zone Sanctuary."
            }
        ],
        "phases": [],
        "harvestable_graft": "wyrm_scale_sheath",
        "drops": [
            {"item": "Primeval Linnorm Curse-Heart", "chance": 0.85, "grade": 5},
            {"item": "Wyrm-Scale Sheath", "chance": 0.65, "grade": 4},
            {"item": "Sunfish Tarn Dragon-Pearl", "chance": 0.50, "grade": 4}
        ],
        "xp_reward": 3500,
        "col_reward": 4000
    },

    # ==========================================================================
    # BRACKET 3: LV 30–60 — 50–100 MILE RING: WISSAHICKON, PINE BARRENS, FOUNDRIES & COAST
    # ==========================================================================
    "bethlehem_iron_giant": {
        "id": "bethlehem_iron_giant",
        "name": "Bethlehem Blast-Furnace Iron Giant",
        "level": 32,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Armored Construct Colossus (Final Fantasy Series)",
        "size_category": "Huge",
        "height_ft": 26.0,
        "height_formatted": "26\'0\"",
        "weight_lbs": 28000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Bethlehem Steel Blast-Furnace Stacks (PA)",
            "Phoenixville Foundry & Lock 60",
            "Cornwall Iron Furnace",
            "Oxford Deep Smelting Vault"
        ],
        "hp": 340,
        "max_hp": 340,
        "ac": 21,
        "dr_physical": 7,
        "break_gauge_max": 130,
        "stats": {"STR": 26, "DEX": 10, "CON": 24, "INT": 8, "WIS": 13, "CHA": 10},
        "speed_ft": 35,
        "immunities": ["Fire", "Poison", "Psychic", "Exhaustion"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Acid (Corrosive Slag-Shatter)", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "18-foot suit of riveted Bessemer blast-furnace armor animated by a molten pig-iron soul and "
            "wielding a 12-foot structural I-beam greatsword. Winds up for 1 turn before unleashing Grand "
            "Sword (180-degree arena cleave) or Mighty Guard. Prime target for Banki + Dr. Thorne's "
            "Corrosive Slag-Shatter and Banki + Titus's Foundry Hydraulic Overdrive!"
        ),
        "actions": [
            {
                "name": "Bessemer I-Beam Greatsword Cleave",
                "type": "melee_attack",
                "atk_bonus": 14,
                "save_dc": 19,
                "damage": "4d10+8 Slashing/Bludgeoning",
                "effect": "Reach 15 ft. Cleaves up to 2 adjacent targets; DC 19 STR save or knocked Prone."
            },
            {
                "name": "Grand Sword: Molten Slag Wave (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "6d10 Slashing + 4d8 Fire",
                "effect": "30-ft frontal arc. Ignites the floor with molten pig-iron; DC 19 DEX save for half damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Golem Hydraulic Arm", "chance": 0.65, "grade": 4},
            {"item": "Bessemer Blast-Plate Ingot", "chance": 0.90, "grade": 4},
            {"item": "Leyline Conduit Spine", "chance": 0.45, "grade": 4}
        ],
        "xp_reward": 4400,
        "col_reward": 4800
    },

    "wissahickon_garnet_stalker": {
        "id": "wissahickon_garnet_stalker",
        "name": "Garnet-Schist Cliff Stalker",
        "level": 35,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Crystalline Lithic Predator",
        "size_category": "Medium",
        "height_ft": 6.5,
        "height_formatted": "6\'6\"",
        "weight_lbs": 260.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Wissahickon Valley Gorge (Philadelphia)",
            "Devil's Pool & Cresheim Creek",
            "Goat Hill Diabase Cliffs"
        ],
        "hp": 320,
        "max_hp": 320,
        "ac": 20,
        "dr_physical": 5,
        "break_gauge_max": 110,
        "stats": {"STR": 22, "DEX": 21, "CON": 20, "INT": 9, "WIS": 17, "CHA": 8},
        "speed_ft": 55,
        "immunities": ["Bleeding", "Petrified"],
        "resistances": ["Slashing", "Piercing", "Fire"],
        "vulnerabilities": ["Thunder", "Bludgeoning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Camouflaged seamlessly against the sparkling mica-schist and blood-red almandine garnet "
            "outcrops of the Wissahickon Gorge. Drops silently from 60-ft cliff overhangs onto the "
            "Forbidden Drive trail, firing pressurized garnet shrapnel from its dorsal ridges."
        ),
        "actions": [
            {
                "name": "Mica-Schist Ambush Pounce",
                "type": "multiattack",
                "atk_bonus": 14,
                "save_dc": 19,
                "damage": "2x (3d8+6 Slashing) + 2d10 Piercing",
                "effect": "Deals +3d8 bonus damage if dropping at least 20 ft from cliff walls."
            },
            {
                "name": "Almandine Garnet Flechette Volley",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "6d8 Piercing/Radiant",
                "effect": "30-ft cone of blood-red crystal shards. DC 19 DEX save for half; failed save inflicts [Garnet Bleed] (6 bleed/turn)."
            }
        ],
        "phases": [],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Faceted Almandine Garnet Cluster", "chance": 0.85, "grade": 4},
            {"item": "Subdermal Carapace Weave", "chance": 0.50, "grade": 4},
            {"item": "Wissahickon Mica-Schist Plate", "chance": 0.75, "grade": 4}
        ],
        "xp_reward": 4900,
        "col_reward": 5300
    },

    "wilderness_wraith_astronomer": {
        "id": "wilderness_wraith_astronomer",
        "name": "Society of the Wilderness Wraith-Astronomer",
        "level": 36,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Undead / Rosicrucian Occultist",
        "size_category": "Medium",
        "height_ft": 6.0,
        "height_formatted": "6\'0\"",
        "weight_lbs": 0.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Cave of Kelpius (Wissahickon Gorge)",
            "Hermitage Mansion Ruins",
            "Eastern State Penitentiary",
            "Deserted Village of Feltville"
        ],
        "hp": 295,
        "max_hp": 295,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 100,
        "stats": {"STR": 10, "DEX": 18, "CON": 18, "INT": 22, "WIS": 20, "CHA": 19},
        "speed_ft": 45,
        "immunities": ["Necrotic", "Poison", "Cold", "Grappled", "Restrained"],
        "resistances": ["Non-Magical Physical", "Psychic"],
        "vulnerabilities": ["Radiant", "Force"],
        "active_debuffs": [],
        "tactical_ai": (
            "Spectral 1694 Rosicrucian mystic of Johannes Kelpius's 'Chapter of Perfection,' still "
            "clutching a brass astrolabe and waiting for the Apocalypse in the Wissahickon woods. Phases "
            "through stone cave walls via Incorporeal Movement and casts Celestial Star-Fall and "
            "Philosopher's Stone Transmutation."
        ),
        "actions": [
            {
                "name": "Astrolabe of the Apocalypse Beam",
                "type": "ranged_spell",
                "atk_bonus": 15,
                "save_dc": 19,
                "damage": "5d10 Radiant/Necrotic",
                "effect": "Range 90 ft. Target must pass DC 19 WIS save or have their active buffs stripped."
            },
            {
                "name": "Kelpius Star-Chart Singularity",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "6d8 Force + 4d6 Cold",
                "effect": "20-ft radius cosmic void. Pulls all creatures to the center on a failed DC 19 STR save and inflicts [Astral Silence] for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Kelpius Brass Astrolabe Relic", "chance": 0.65, "grade": 4},
            {"item": "Philosopher's Silt Vial", "chance": 0.80, "grade": 4},
            {"item": "Aether-Resonant Ocular", "chance": 0.50, "grade": 4}
        ],
        "xp_reward": 5200,
        "col_reward": 5600
    },

    "cresheim_whirlpool_undine": {
        "id": "cresheim_whirlpool_undine",
        "name": "Cresheim Whirlpool Undine / Nixie",
        "level": 36,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Elemental Fey (Folklore / D&D)",
        "size_category": "Medium",
        "height_ft": 5.8,
        "height_formatted": "5\'10\"",
        "weight_lbs": 160.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Devil's Pool & Cresheim Creek (Wissahickon)",
            "Blue Hole of Winslow",
            "Delaware Water Gap Eddies",
            "Round Valley Sunken Weir"
        ],
        "hp": 310,
        "max_hp": 310,
        "ac": 19,
        "dr_physical": 4,
        "break_gauge_max": 100,
        "stats": {"STR": 18, "DEX": 21, "CON": 19, "INT": 16, "WIS": 18, "CHA": 22},
        "speed_ft": 60,
        "immunities": ["Water", "Acid", "Prone"],
        "resistances": ["Fire", "Bludgeoning", "Slashing"],
        "vulnerabilities": ["Lightning", "Cold (Freezes Whirlpool)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Siren-like elemental spirit of the bottomless Devil's Pool rock-basin. Uses Siren's Lure to "
            "walk heavily armored vanguards into deep water, then spins a 30-ft Undertow Vortex that "
            "drags victims down to drown unless frozen solid by Cold magic or Fenrir's Howl."
        ),
        "actions": [
            {
                "name": "Hydro-Cutter Whip",
                "type": "multiattack",
                "atk_bonus": 14,
                "save_dc": None,
                "damage": "2x (3d8+6 Slashing/Cold)",
                "effect": "Reach 20 ft. Pressurized water-jet lashes that slice through stone and plate."
            },
            {
                "name": "Devil's Pool Undertow Vortex",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "5d8 Bludgeoning/Cold",
                "effect": "30-ft whirlpool. DC 19 STR save or be pulled 20 ft underwater and [Restrained] (heavily encumbered targets roll with Disadvantage)."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Undine Abyssal Tear", "chance": 0.75, "grade": 4},
            {"item": "Pneuma-Filter Gill-Lung", "chance": 0.55, "grade": 4},
            {"item": "Cresheim Pearl", "chance": 0.65, "grade": 4}
        ],
        "xp_reward": 5300,
        "col_reward": 5750
    },

    "mercer_animated_siege_mimic": {
        "id": "mercer_animated_siege_mimic",
        "name": "Mercer Museum Tool-Swarm Mimic",
        "level": 38,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Shapechanger / Construct Amalgam (D&D 5E)",
        "size_category": "Large",
        "height_ft": 10.0,
        "height_formatted": "10\'0\"",
        "weight_lbs": 3400.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Mercer Museum 6-Story Concrete Atrium (Doylestown, PA)",
            "Fonthill Castle Vaults",
            "Picatinny Ordnance Bunkers"
        ],
        "hp": 365,
        "max_hp": 365,
        "ac": 20,
        "dr_physical": 6,
        "break_gauge_max": 120,
        "stats": {"STR": 24, "DEX": 14, "CON": 22, "INT": 11, "WIS": 15, "CHA": 8},
        "speed_ft": 35,
        "immunities": ["Acid", "Prone", "Disarmed"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Fire", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Colossal shapeshifting amalgam suspended in the central atrium of the Mercer Museum, wearing "
            "hundreds of pre-industrial whaleboats, Conestoga wagons, ironvisetools, cobblers' awls, and "
            "broadaxes like a hurricane of iron teeth. Any melee weapon striking its Adhesive Pseudopods "
            "risks sticking fast to its mass!"
        ),
        "actions": [
            {
                "name": "40,000-Tool Cyclone Slash",
                "type": "multiattack",
                "atk_bonus": 15,
                "save_dc": 19,
                "damage": "3x (2d10+7 Slashing/Piercing/Bludgeoning)",
                "effect": "Simultaneously strikes with broadaxes, harpoons, and blacksmith hammers."
            },
            {
                "name": "Adhesive Conestoga Jaw-Clamp",
                "type": "melee_attack",
                "atk_bonus": 15,
                "save_dc": 19,
                "damage": "4d8+7 Piercing + 3d6 Acid",
                "effect": "Target is automatically [Grappled] by Mimic Adhesive (Escape DC 19 STR; Acid or Alcohol solvent dissolves the adhesive instantly)."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Masterwork Pre-Industrial Tool Cache", "chance": 0.90, "grade": 4},
            {"item": "Mimic Adhesive Gland", "chance": 0.70, "grade": 4},
            {"item": "Moravian Ward-Tile", "chance": 0.60, "grade": 4}
        ],
        "xp_reward": 5800,
        "col_reward": 6400
    },

    "warren_grove_ember_boar": {
        "id": "warren_grove_ember_boar",
        "name": "Ember-Forged Pine Boar",
        "level": 40,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Pyro-Mutated Beast",
        "size_category": "Large",
        "height_ft": 5.5,
        "height_formatted": "5\'6\"",
        "weight_lbs": 950.0,
        "space_ft": 10.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Warren Grove Gunnery Range (Pine Barrens)",
            "Pygmy Pine Plains",
            "Batsto Fire Roads"
        ],
        "hp": 380,
        "max_hp": 380,
        "ac": 20,
        "dr_physical": 5,
        "break_gauge_max": 125,
        "stats": {"STR": 25, "DEX": 14, "CON": 23, "INT": 5, "WIS": 13, "CHA": 8},
        "speed_ft": 50,
        "immunities": ["Fire"],
        "resistances": ["Bludgeoning", "Piercing"],
        "vulnerabilities": ["Cold", "Water"],
        "active_debuffs": [],
        "tactical_ai": (
            "The high-tier evolutionary terror of the Level 1 Frenzy Boar! Mutated by decades of strafing "
            "runs and serotinous pitch-pine wildfires in the Warren Grove Bombing Range. Its tusks are "
            "fused with white-hot depleted-uranium penetrators, leaving trails of burning pitch-resin "
            "behind its 50-ft Juggernaut Charge."
        ),
        "actions": [
            {
                "name": "White-Hot Uranium Tusk Gore",
                "type": "melee_attack",
                "atk_bonus": 15,
                "save_dc": 20,
                "damage": "4d10+7 Piercing + 3d8 Fire",
                "effect": "Ignores 4 points of target DR and launches target 15 ft upward on a failed DC 20 STR save."
            },
            {
                "name": "Napalm Pitch-Pine Stampede",
                "type": "telegraphed_charge",
                "atk_bonus": 15,
                "save_dc": 20,
                "damage": "6d8 Bludgeoning + 4d6 Fire",
                "effect": "50-ft line charge leaving a burning pitch-resin wall for 2 rounds."
            }
        ],
        "phases": [],
        "harvestable_graft": "silt_marrow_geothermal_core",
        "drops": [
            {"item": "Ember-Cured Prime Boar Ribs", "chance": 0.90, "grade": 4},
            {"item": "Tungsten-Cored Boar Tusk", "chance": 0.75, "grade": 4},
            {"item": "Volatile Pitch-Pine Resin", "chance": 0.85, "grade": 4}
        ],
        "xp_reward": 6400,
        "col_reward": 7000
    },

    "cinder_scale_basilisk": {
        "id": "cinder_scale_basilisk",
        "name": "Cinder-Scale Basilisk",
        "level": 41,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Monstrosity / Pyro-Reptile (D&D 5E)",
        "size_category": "Medium",
        "height_ft": 4.0,
        "height_formatted": "4\'0\"",
        "weight_lbs": 380.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Warren Grove Bombing Crater",
            "Batsto Bog-Iron Slag Pits",
            "Cornwall Open-Pit Furnace",
            "Centralia Outer vents"
        ],
        "hp": 395,
        "max_hp": 395,
        "ac": 21,
        "dr_physical": 6,
        "break_gauge_max": 130,
        "stats": {"STR": 24, "DEX": 12, "CON": 23, "INT": 4, "WIS": 14, "CHA": 9},
        "speed_ft": 35,
        "immunities": ["Fire", "Poison", "Petrified"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Cold"],
        "active_debuffs": [],
        "tactical_ai": (
            "Eight-legged reptilian horror whose gaze vitrifies sand and organic flesh into brittle black "
            "fulgurite pine-glass! Forces combatants to either avert their eyes (attacking with Disadvantage) "
            "or risk Petrification while its venomous jaws drip molten slag."
        ),
        "actions": [
            {
                "name": "Slag-Venom Fangs",
                "type": "melee_attack",
                "atk_bonus": 15,
                "save_dc": 20,
                "damage": "3d10+7 Piercing + 4d8 Poison/Fire",
                "effect": "Inflicts [Necrotic-Slag Venom] (DC 20 CON save or Poisoned and taking 2d8 Fire/Poison per turn)."
            },
            {
                "name": "Vitrifying Pine-Glass Gaze",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "0",
                "effect": "30-ft gaze. Target must pass DC 19 CON save; on 1st failure, [Restrained] as limbs vitrify into black glass; on 2nd failure, [Petrified]."
            }
        ],
        "phases": [],
        "harvestable_graft": "basilisk_venom_gland",
        "drops": [
            {"item": "Basilisk Venom Gland", "chance": 0.85, "grade": 5},
            {"item": "Vitrified Pine-Glass Lens", "chance": 0.70, "grade": 4},
            {"item": "Cinder-Scale Hide", "chance": 0.75, "grade": 4}
        ],
        "xp_reward": 6800,
        "col_reward": 7400
    },

    "vulcan_turret_crab": {
        "id": "vulcan_turret_crab",
        "name": "20mm Vulcan Turret-Crab",
        "level": 42,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Bio-Ordnance Hybrid Construct",
        "size_category": "Large",
        "height_ft": 9.0,
        "height_formatted": "9\'0\"",
        "weight_lbs": 2800.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Warren Grove Gunnery Range",
            "Sandy Hook Fort Hancock Battery",
            "Lakehurst Hangar Perimeter",
            "Picatinny Testing Range"
        ],
        "hp": 410,
        "max_hp": 410,
        "ac": 22,
        "dr_physical": 7,
        "break_gauge_max": 135,
        "stats": {"STR": 24, "DEX": 14, "CON": 24, "INT": 8, "WIS": 15, "CHA": 5},
        "speed_ft": 35,
        "immunities": ["Poison", "Psychic", "Piercing (from non-magical projectiles)"],
        "resistances": ["Fire", "Slashing"],
        "vulnerabilities": ["Lightning", "Acid (Corrosive Slag-Shatter)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Giant Atlantic horseshoe/hermit crab that has claimed a downed A-10 / F-16 20mm M61 Vulcan "
            "rotary cannon pod as its shell, powering the barrels via biological aether-capacitors! "
            "Spins up the rotary barrels with a deafening *BRRRRRRT* telegraph to lay down a 60-ft "
            "Suppression Cone, forcing the party to advance from cover to cover."
        ),
        "actions": [
            {
                "name": "Rotary 20mm Aether-Vulcan Barrage (*BRRRRRRT*)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 20,
                "damage": "8d8 Piercing/Force",
                "effect": "60-ft cone of high-velocity aether-flechettes. DC 20 DEX save for half damage; shreds -25 shield/armor durability on a failed save."
            },
            {
                "name": "Depleted-Uranium Pincer Clamp",
                "type": "melee_attack",
                "atk_bonus": 15,
                "save_dc": 20,
                "damage": "4d10+7 Bludgeoning",
                "effect": "Crushes adjacent melee attackers and Grapples them in front of the rotary barrel."
            }
        ],
        "phases": [],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Tungsten Penetrator Core", "chance": 0.85, "grade": 4},
            {"item": "Rotary Barrel Assembly", "chance": 0.65, "grade": 5},
            {"item": "Subdermal Carapace Weave", "chance": 0.55, "grade": 4}
        ],
        "xp_reward": 7200,
        "col_reward": 7900
    },

    "panzer_target_mimic": {
        "id": "panzer_target_mimic",
        "name": "Target-Hulk Panzer Mimic",
        "level": 45,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Armored Shapechanger / Heavy Construct",
        "size_category": "Large",
        "height_ft": 11.0,
        "height_formatted": "11\'0\"",
        "weight_lbs": 3900.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Warren Grove Bombing Range Target Grid",
            "Picatinny Arsenal Tank Range",
            "Fort Mifflin Outer Redoubt"
        ],
        "hp": 460,
        "max_hp": 460,
        "ac": 22,
        "dr_physical": 8,
        "break_gauge_max": 150,
        "stats": {"STR": 26, "DEX": 12, "CON": 25, "INT": 10, "WIS": 14, "CHA": 7},
        "speed_ft": 40,
        "immunities": ["Acid", "Poison", "Prone"],
        "resistances": ["Slashing", "Piercing", "Fire"],
        "vulnerabilities": ["Acid (Corrosive Slag-Shatter)", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Appears to be a rusted M60 Patton tank hulk half-buried in the Pine Barrens sand until a "
            "scavenger approaches within 20 ft—whereupon the turret splits open like a jaw lined with "
            "artillery-shell teeth and flesh-woven tank treads lurch forward! Requires armor-shredding "
            "Dual-Techs or Trench Hammer Colossus Breaker to crack its rolled homogeneous steel hull."
        ),
        "actions": [
            {
                "name": "105mm Rifled Tongue-Cannon",
                "type": "ranged_attack",
                "atk_bonus": 16,
                "save_dc": 20,
                "damage": "6d10 Force/Acid + 4d6 Fire",
                "effect": "Range 90 ft. Launches a tethered flesh-ordnance shell that explodes in a 10-ft radius and reels the primary target 25 ft toward its turret maw."
            },
            {
                "name": "Tracked Hull Overrun & Turret Crunch",
                "type": "multiattack",
                "atk_bonus": 16,
                "save_dc": 21,
                "damage": "4d10+8 Bludgeoning + 4d8+8 Piercing",
                "effect": "Tramples target beneath steel treads (DC 21 STR save vs Prone) and bites down with turret jaws."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Rolled Homogeneous Armor Plate", "chance": 0.90, "grade": 5},
            {"item": "Golem Hydraulic Arm", "chance": 0.65, "grade": 5},
            {"item": "Unexploded Aether-Ordnance Core", "chance": 0.70, "grade": 5}
        ],
        "xp_reward": 8500,
        "col_reward": 9200
    },

    "ongs_hat_phase_stalker": {
        "id": "ongs_hat_phase_stalker",
        "name": "Incunabula Phase-Stalker",
        "level": 48,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Dimensional Chaos Anomaly",
        "size_category": "Medium",
        "height_ft": 6.6,
        "height_formatted": "6\'7\"",
        "weight_lbs": 165.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Ong's Hat Portal Anomaly (Pemberton Twp, Pine Barrens)",
            "Bell Labs Horn Antenna",
            "Brookhaven Collider Perimeter"
        ],
        "hp": 430,
        "max_hp": 430,
        "ac": 21,
        "dr_physical": 5,
        "break_gauge_max": 130,
        "stats": {"STR": 20, "DEX": 24, "CON": 20, "INT": 19, "WIS": 18, "CHA": 16},
        "speed_ft": 65,
        "immunities": ["Force", "Paralyzed", "Grappled", "Restrained"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning", "Psychic"],
        "vulnerabilities": ["Radiant", "Dimensional Anchor / Polaroid Flash"],
        "active_debuffs": [],
        "tactical_ai": (
            "Former human researcher from the Ong's Hat Institute for Chaos Studies whose body was "
            "stretched across parallel timelines by a runaway Quantum-Egg jump. Exists in 3 simultaneous "
            "probability states (imposing a 50% miss chance unless revealed by a Vintage Polaroid Camera "
            "or Ren's Collision Leak Scan) and attacks with spatial-shear claws."
        ),
        "actions": [
            {
                "name": "Schrödinger Probability Slash (3-Timeline Strike)",
                "type": "multiattack",
                "atk_bonus": 16,
                "save_dc": None,
                "damage": "3x (3d8+7 Force/Slashing)",
                "effect": "Three timeline echoes strike simultaneously from front, left, and rear, bypassing shield directional blocks."
            },
            {
                "name": "Quantum-Egg Phase-Invert",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 20,
                "damage": "6d8 Psychic/Force",
                "effect": "Swaps the spatial coordinates of all party members within 30 ft (DC 20 WIS/INT save or be [Stunned] by dimensional vertigo for 1 round)."
            }
        ],
        "phases": [],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Quantum-Egg Phase-Shifter Shard", "chance": 0.70, "grade": 5},
            {"item": "Neural Overclock Cortex", "chance": 0.60, "grade": 5},
            {"item": "Incunabula Research Tape", "chance": 0.80, "grade": 4}
        ],
        "xp_reward": 9600,
        "col_reward": 10500
    },

    "jabberwock_of_ongs_hat": {
        "id": "jabberwock_of_ongs_hat",
        "name": "The Jabberwock of the Chaos-Rift",
        "level": 50,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Fey Apocalypse Dragon / Tane (Pathfinder 1E & 2E)",
        "size_category": "Huge",
        "height_ft": 28.0,
        "height_formatted": "28\'0\"",
        "weight_lbs": 16000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Ong's Hat Dimensional Rift (Pine Barrens)",
            "Blue Hole of Winslow Portal",
            "Forbidden Drive Deep Woods"
        ],
        "hp": 540,
        "max_hp": 540,
        "ac": 22,
        "dr_physical": 7,
        "break_gauge_max": 160,
        "stats": {"STR": 27, "DEX": 18, "CON": 25, "INT": 14, "WIS": 18, "CHA": 22},
        "speed_ft": 70,
        "immunities": ["Fire", "Charmed", "Frightened", "Confused"],
        "resistances": ["Slashing", "Bludgeoning", "Piercing"],
        "vulnerabilities": ["Vorpal / Slashing Crits (One-Handed Axes Mastery 500+)"],
        "active_debuffs": [],
        "tactical_ai": (
            "One of the legendary First World Tane spilled through the Ong's Hat portal! Burbles with "
            "maddening nonsense syllables ('Burbling', DC 21 WIS vs Confusion) while its Eyes of Flame "
            "project twin laser beams of plasma across the pitch-pines. Slashing weapons with decapitation "
            "properties (like Banki's Executioner's Descent or Fenrir's Howl) deal double Break damage "
            "and bypass its regeneration!"
        ),
        "actions": [
            {
                "name": "Jaws That Bite, Claws That Catch",
                "type": "multiattack",
                "atk_bonus": 17,
                "save_dc": 21,
                "damage": "4d10+8 Piercing + 2x (3d8+8 Slashing)",
                "effect": "If both claws hit, Rends the target for an automatic +4d10 Slashing damage."
            },
            {
                "name": "Eyes of Flame & Tulgey Wood Burble",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 21,
                "damage": "8d8 Fire/Radiant + 4d6 Psychic",
                "effect": "90-ft twin ocular plasma beams + 30-ft sonic burble. DC 21 DEX/WIS save or take full damage and be [Confused] for 1 round."
            }
        ],
        "phases": [],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Jabberwock Eye of Flame", "chance": 0.85, "grade": 5},
            {"item": "Vorpal Tulgey-Scale", "chance": 0.75, "grade": 5},
            {"item": "Aether-Resonant Ocular", "chance": 0.65, "grade": 5}
        ],
        "xp_reward": 11500,
        "col_reward": 12800
    },

    "pine_barrens_jersey_devil": {
        "id": "pine_barrens_jersey_devil",
        "name": "BOSS: The Pine Barrens Glitch-Devil",
        "level": 52,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Folklore Cryptid / Procedural Glitch Boss",
        "size_category": "Large",
        "height_ft": 9.5,
        "height_formatted": "9\'6\"",
        "weight_lbs": 680.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "NJ Pine Barrens Unmapped Procedural Expanse (Leeds Point / Wharton / Byrne)",
            "Batsto Bog-Iron Pits (Midnight / Crimson Ash)"
        ],
        "hp": 620,
        "max_hp": 620,
        "ac": 23,
        "dr_physical": 6,
        "break_gauge_max": 160,
        "stats": {"STR": 25, "DEX": 24, "CON": 23, "INT": 16, "WIS": 20, "CHA": 21},
        "speed_ft": 80,
        "immunities": ["Fire", "Acid", "Poison", "Frightened", "Paralyzed"],
        "resistances": ["Cold", "Lightning", "Slashing"],
        "vulnerabilities": ["Radiant", "Cold-Iron / Silvered Weapons"],
        "active_debuffs": [],
        "tactical_ai": (
            "The 13th Child of Mother Leeds rewritten by the Cardinal System's procedural wilderness "
            "generator into a winged, horse-skulled, cloven-hoofed nightmare of flickering red wireframe "
            "and screaming bog-fire! Stalks anyone who steps off the marked sand fire-roads. Uses "
            "Procedural Terrain Rewrite to scramble compass bearings and teleport between cedar trees."
        ),
        "actions": [
            {
                "name": "Cloven Bog-Iron Hoof & Bat-Wing Talons",
                "type": "multiattack",
                "atk_bonus": 17,
                "save_dc": 21,
                "damage": "2x (3d10+7 Bludgeoning/Fire) + 4d8+7 Slashing",
                "effect": "Leaves burning cloven hoofprints in the sand that explode for 3d6 Fire at the end of the round."
            },
            {
                "name": "Leeds Point Blood-Curdling Glitch-Scream (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 21,
                "damage": "8d8 Thunder/Psychic + 4d8 Chaos",
                "effect": "60-ft radius shriek that distorts the HUD and collision geometry; DC 21 WIS/CON save or be [Paralyzed] with terror for 1 round and lose 1 active buff."
            },
            {
                "name": "Procedural Forest Desync",
                "type": "mobility_strike",
                "atk_bonus": 17,
                "save_dc": None,
                "damage": "4d10+7 Force",
                "effect": "Blinks 60 ft through unmapped pine trees, striking with Advantage and resetting its threat table."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Stalker of the Sand Roads (100%–50% HP)",
                "ac": 23,
                "dr_physical": 6,
                "effect": "Hit-and-run aerial dives through dense pitch-pine canopy (+2 AC against ranged attacks)."
            },
            {
                "phase": 2,
                "name": "Phase 2: 1735 Leeds Curse Unbound (50%–0% HP)",
                "ac": 21,
                "dr_physical": 4,
                "effect": "Ignites the surrounding cedar swamp in crimson glitch-fire; attacks deal +2d8 bonus Chaos/Fire damage."
            }
        ],
        "harvestable_graft": "wyrm_scale_sheath",
        "drops": [
            {"item": "Skull of the Leeds Glitch-Devil", "chance": 1.00, "grade": 5},
            {"item": "Jersey Devil Leathery Wing-Membrane", "chance": 0.90, "grade": 5},
            {"item": "Regenerating Limonite Bog-Iron Core", "chance": 0.85, "grade": 5}
        ],
        "xp_reward": 13500,
        "col_reward": 15000
    },

    "philly_navy_yard_dreadnought_golem": {
        "id": "philly_navy_yard_dreadnought_golem",
        "name": "Ghost-Fleet Dreadnought Anchor-Colossus",
        "level": 55,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Naval Armada Construct Colossus",
        "size_category": "Gargantuan",
        "height_ft": 42.0,
        "height_formatted": "42\'0\"",
        "weight_lbs": 180000.0,
        "space_ft": 20.0,
        "reach_ft": 20.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Philadelphia Navy Yard Reserve Basin (League Island)",
            "Fort Mifflin River Channel",
            "Camden Shipyard Ruins"
        ],
        "hp": 650,
        "max_hp": 650,
        "ac": 23,
        "dr_physical": 9,
        "break_gauge_max": 180,
        "stats": {"STR": 28, "DEX": 8, "CON": 26, "INT": 9, "WIS": 14, "CHA": 10},
        "speed_ft": 35,
        "immunities": ["Poison", "Psychic", "Necrotic", "Radiant", "Radiation"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning", "Fire", "Cold"],
        "vulnerabilities": ["Acid (Corrosive Slag-Shatter)", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "35-foot humanoid titan assembled from mothballed WWII *Iowa*-class battleship prows, 16-inch "
            "naval gun barrels, and 30-ton forged anchor chains rising out of the Delaware Reserve Basin! "
            "Its pre-atomic Low-Background Steel hull is immune to radiation and shrugs off standard blades "
            "(DR 9) until dissolved by Dr. Thorne's Corrosive Slag-Shatter or shattered by Titus's Hydraulic Overdrive."
        ),
        "actions": [
            {
                "name": "30-Ton Dreadnought Anchor Sweep",
                "type": "melee_attack",
                "atk_bonus": 18,
                "save_dc": 22,
                "damage": "5d12+9 Bludgeoning",
                "effect": "30-ft sweeping arc. Knocks all hit targets back 20 ft and Prone (DC 22 STR save)."
            },
            {
                "name": "16-Inch Mark 7 Broadside Salvo (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 22,
                "damage": "10d10 Force/Fire",
                "effect": "100-ft line or 30-ft blast zone. Deafening naval artillery thunder; DC 22 DEX save for half damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Low-Background Battleship Steel Ingot", "chance": 1.00, "grade": 5},
            {"item": "Dreadnought Anchor Chain Link", "chance": 0.85, "grade": 5},
            {"item": "Golem Hydraulic Arm", "chance": 0.70, "grade": 5}
        ],
        "xp_reward": 15000,
        "col_reward": 16500
    },

    "blue_hole_undertow_kraken": {
        "id": "blue_hole_undertow_kraken",
        "name": "BOSS: The Blue Hole Undertow Kraken",
        "level": 58,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Abyssal Titan / Portal Cephalopod",
        "size_category": "Gargantuan",
        "height_ft": 60.0,
        "height_formatted": "60\'0\"",
        "weight_lbs": 140000.0,
        "space_ft": 20.0,
        "reach_ft": 25.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "The Blue Hole of Winslow (Camden Co., Pine Barrens)",
            "Kirkwood-Cohansey Subterranean Aquifer",
            "Sandy Hook Abyssal Trench"
        ],
        "hp": 720,
        "max_hp": 720,
        "ac": 22,
        "dr_physical": 7,
        "break_gauge_max": 180,
        "stats": {"STR": 29, "DEX": 16, "CON": 26, "INT": 20, "WIS": 18, "CHA": 18},
        "speed_ft": 60,
        "immunities": ["Cold", "Acid", "Lightning", "Grappled", "Prone"],
        "resistances": ["Bludgeoning", "Slashing"],
        "vulnerabilities": ["Radiant", "Severing Slashes (to Tentacles)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Lurks inside the crystal-clear, bottomless 52°F artesian spring of the Blue Hole in the "
            "Great Egg Harbor River woods—a vertical portal connecting the Kirkwood-Cohansey Aquifer "
            "to an oceanic abyss! Extends 8 barbed aquifer-tentacles onto the sandy banks to drag players "
            "into the freezing sinkhole while calling down Ink-Cloud Lightning Storms."
        ),
        "actions": [
            {
                "name": "Aquifer Tentacle Crush & Fling (3 Attacks)",
                "type": "multiattack",
                "atk_bonus": 18,
                "save_dc": 22,
                "damage": "3x (4d8+9 Bludgeoning)",
                "effect": "Reach 30 ft. Grapples up to 3 targets (Escape DC 22) and drags them 15 ft toward the Blue Hole vortex each round."
            },
            {
                "name": "Abyssal Ink-Cloud & Bio-Electric Storm (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 22,
                "damage": "8d10 Lightning/Cold",
                "effect": "40-ft radius. Blinds creatures with void-ink and strikes 4 targets with abyssal lightning bolts (DC 22 DEX save for half)."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Tentacles of the Artesian Rim (100%–50% HP)",
                "ac": 22,
                "dr_physical": 7,
                "effect": "Main mantle remains submerged in the 52°F sinkhole; severing 4 tentacles forces the Kraken to surface and inflicts -80 Break Gauge."
            },
            {
                "phase": 2,
                "name": "Phase 2:Cohansey Aquifer Maelstrom (50%–0% HP)",
                "ac": 20,
                "dr_physical": 5,
                "effect": "Surfaces its colossal chitinous beak and glowing abyssal eyes, flooding the surrounding pine clearing in waist-deep freezing water."
            }
        ],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Kraken Abyssal Mantle Core", "chance": 1.00, "grade": 5},
            {"item": "Cohansey Aquifer Pearl of Fast-Travel", "chance": 0.85, "grade": 5},
            {"item": "Subdermal Carapace Weave", "chance": 0.75, "grade": 5}
        ],
        "xp_reward": 17500,
        "col_reward": 19000
    },

    "oyster_creek_cherenkov_kaiju": {
        "id": "oyster_creek_cherenkov_kaiju",
        "name": "BOSS: Oyster Creek Cherenkov Leviathan",
        "level": 60,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Glitch-Reactor Kaiju Behemoth",
        "size_category": "Colossal",
        "height_ft": 90.0,
        "height_formatted": "90\'0\"",
        "weight_lbs": 450000.0,
        "space_ft": 30.0,
        "reach_ft": 30.0,
        "carrying_capacity_mult": 16.0,
        "zone_habitats": [
            "Oyster Creek Generating Station & Discharge Canal (Forked River, NJ)",
            "Barnegat Bay Thermal Plume"
        ],
        "hp": 800,
        "max_hp": 800,
        "ac": 23,
        "dr_physical": 8,
        "break_gauge_max": 200,
        "stats": {"STR": 29, "DEX": 12, "CON": 28, "INT": 10, "WIS": 16, "CHA": 18},
        "speed_ft": 50,
        "immunities": ["Radiant", "Fire", "Poison", "Acid", "Radiation"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Cold (Borated Control-Rod Cryo)", "Low-Background Steel Weapons"],
        "active_debuffs": [],
        "tactical_ai": (
            "45-foot bipedal marine-reptile kaiju incubated in the warm thermal discharge canal of the "
            "1969 Oyster Creek Mark-I Boiling Water Reactor! Its jagged Zircaloy dorsal fins pulse with "
            "blinding blue Cherenkov radiation from tail to snout for 1 round before firing a sweeping "
            "Cherenkov Atomic Ray that melts sand into glass."
        ),
        "actions": [
            {
                "name": "Zircaloy Dorsal Tail-Smash & Bite",
                "type": "multiattack",
                "atk_bonus": 19,
                "save_dc": 22,
                "damage": "4d12+9 Piercing + 4d10+9 Bludgeoning",
                "effect": "Sweeps a 20-ft arc; inflicts [Cherenkov Irradiation] (-2 CON saves and 2d6 Radiant/turn)."
            },
            {
                "name": "Blue Cherenkov Atomic Breath (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "12d10 Radiant/Fire",
                "effect": "120-ft beam (15 ft wide). Dorsal fins glow neon-blue from tail to neck for 1 turn prior. DC 23 DEX save for half damage; melts cover."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Thermal Canal Titan (100%–40% HP)",
                "ac": 23,
                "dr_physical": 8,
                "effect": "Armored in barnacle-encrusted Zircaloy fuel-channel scales."
            },
            {
                "phase": 2,
                "name": "Phase 2: Mark-I Containment Meltdown (40%–0% HP)",
                "ac": 21,
                "dr_physical": 5,
                "effect": "Vents Heavy Water (D2O) steam in a 30-ft aura (3d8 Radiant/Fire per turn to adjacent foes) and recharges Atomic Breath on 4–6."
            }
        ],
        "harvestable_graft": "silt_marrow_geothermal_core",
        "drops": [
            {"item": "Irradiated Kaiju Carapace Plate", "chance": 1.00, "grade": 6},
            {"item": "Heavy Water (D2O) Moderator Core", "chance": 0.90, "grade": 5},
            {"item": "Mark-I Cherenkov Heart-Shard", "chance": 0.85, "grade": 6}
        ],
        "xp_reward": 20000,
        "col_reward": 22000
    },

    # ==========================================================================
    # BRACKET 4: LV 55–85 — MEGASTRUCTURES, COLLIDERS & ENDGAME GLITCH-REACTORS
    # ==========================================================================
    "brookhaven_illithid_arcanist": {
        "id": "brookhaven_illithid_arcanist",
        "name": "Brookhaven RHIC Mind Flayer Arcanist",
        "level": 62,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Aberration / Psionic Technomancer (D&D 3.5e / 5E)",
        "size_category": "Medium",
        "height_ft": 6.2,
        "height_formatted": "6\'2\"",
        "weight_lbs": 170.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Brookhaven Relativistic Heavy Ion Collider (RHIC 2.4-Mile Ring, NY)",
            "Princeton Tokamak (PPPL)",
            "Sterling Hill Deep Underdark"
        ],
        "hp": 520,
        "max_hp": 520,
        "ac": 22,
        "dr_physical": 6,
        "break_gauge_max": 140,
        "stats": {"STR": 14, "DEX": 18, "CON": 20, "INT": 26, "WIS": 22, "CHA": 21},
        "speed_ft": 40,
        "immunities": ["Psychic", "Charmed", "Frightened"],
        "resistances": ["Force", "Cold", "Lightning"],
        "vulnerabilities": ["Physical Slashing (Once Levitation Shield is broken)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Octopus-headed Illithid physicist floating along the superconducting magnet ring of the "
            "Brookhaven Collider. Combines D&D Psionics with relativistic particle physics: blasts the "
            "party with a 60-ft Mind Blast cone to Stun vanguards, then floats in to Extract Brain "
            "with its four facial tentacles. Earth Smartphone relic grants Advantage against its Mind Blast!"
        ),
        "actions": [
            {
                "name": "Relativistic Mind Blast (Recharge 5–6)",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 22,
                "damage": "10d8 Psychic + 4d8 Force",
                "effect": "60-ft cone. DC 22 INT/WIS save or take full damage and be [Stunned] for 1 round."
            },
            {
                "name": "Tentacle Grapple & Extract Brain",
                "type": "melee_attack",
                "atk_bonus": 18,
                "save_dc": 22,
                "damage": "4d10+8 Psychic + 6d10 Piercing",
                "effect": "Grapples target on hit (Escape DC 22). Against a Stunned or Incapacitated target, deals an extra +6d10 Piercing damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Illithid Psionic Tentacle Cortex", "chance": 0.85, "grade": 5},
            {"item": "Neural Overclock Cortex", "chance": 0.70, "grade": 5},
            {"item": "Superconducting Niobium-Titanium Ring", "chance": 0.75, "grade": 5}
        ],
        "xp_reward": 21500,
        "col_reward": 23000
    },

    "brookhaven_elder_brain": {
        "id": "brookhaven_elder_brain",
        "name": "BOSS: The Relativistic Collider Elder Brain",
        "level": 66,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Aberration Raid Boss (D&D 5E)",
        "size_category": "Huge",
        "height_ft": 18.0,
        "height_formatted": "18\'0\"",
        "weight_lbs": 12000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Brookhaven National Lab RHIC STAR Detector Chamber (Upton, Long Island, NY)"
        ],
        "hp": 920,
        "max_hp": 920,
        "ac": 22,
        "dr_physical": 8,
        "break_gauge_max": 220,
        "stats": {"STR": 22, "DEX": 10, "CON": 26, "INT": 30, "WIS": 26, "CHA": 26},
        "speed_ft": 15,
        "immunities": ["Psychic", "Prone", "Charmed", "Frightened", "Paralyzed"],
        "resistances": ["Cold", "Lightning", "Force", "Necrotic"],
        "vulnerabilities": ["Adamantine / Vorpal Slashing (Once Brine-Tank is breached)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Colossal 15-ft-wide pulsing brain suspended in liquid-helium brine at the center of the "
            "1,200-ton STAR particle detector! Uses 5-mile Creature Sense to read the party's cooldowns, "
            "erects Psychic Force-Walls across the collider beamline, and establishes Psychic Links that "
            "damage players whenever they cast spells or execute Sword Skills."
        ),
        "actions": [
            {
                "name": "30-Foot Brine Tentacle Slam (4 Attacks)",
                "type": "multiattack",
                "atk_bonus": 19,
                "save_dc": 23,
                "damage": "4x (3d10+8 Bludgeoning + 2d8 Cold)",
                "effect": "Reach 30 ft. Grapples targets and pulls them into the liquid-helium brine pool."
            },
            {
                "name": "Quark-Gluon Psionic Singularity (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "12d10 Psychic/Force",
                "effect": "Accelerates heavy gold ions around the 2.4-mile ring and detonates them in the detector hall; DC 23 INT/WIS save or be Stunned and lose 50% combat resource."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Armored Cryo-Detector Shield (100%–50% HP)",
                "ac": 24,
                "dr_physical": 10,
                "effect": "Protected by the 1,200-ton STAR solenoid magnet; destroying the 2 Cryo-Conduits drops AC to 20 and DR to 4."
            },
            {
                "phase": 2,
                "name": "Phase 2: Unshackled Hive-Mind Sovereign (50%–0% HP)",
                "ac": 20,
                "dr_physical": 4,
                "effect": "Levitate-pulses above the shattered brine tank, firing twin Mind Blasts per round."
            }
        ],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Elder Brain Synaptic Crown", "chance": 1.00, "grade": 6},
            {"item": "Illithid Psionic Tentacle Cortex", "chance": 1.00, "grade": 6},
            {"item": "Relativistic Gold-Ion Catalyst", "chance": 0.90, "grade": 6}
        ],
        "xp_reward": 26000,
        "col_reward": 28000
    },

    "manhattan_gleam_eyes": {
        "id": "manhattan_gleam_eyes",
        "name": "BOSS: The Gleam Eyes of the Manhattan Monolith",
        "level": 68,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "SAO Floor 74 Apex Demon-Lord",
        "size_category": "Large",
        "height_ft": 14.0,
        "height_formatted": "14\'0\"",
        "weight_lbs": 3600.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Manhattan Crystalline Monolith (Eastern Central Spire-Ruins, Floor 74 Vault)",
            "Picatinny Citadel Deep Vault"
        ],
        "hp": 980,
        "max_hp": 980,
        "ac": 24,
        "dr_physical": 8,
        "break_gauge_max": 220,
        "stats": {"STR": 29, "DEX": 20, "CON": 27, "INT": 16, "WIS": 18, "CHA": 22},
        "speed_ft": 55,
        "immunities": ["Frightened", "Charmed", "Poison", "Necrotic"],
        "resistances": ["Fire", "Cold", "Lightning"],
        "vulnerabilities": ["Dual-Wield / 16-Hit Starburst Combos & Dual-Techs"],
        "active_debuffs": [],
        "tactical_ai": (
            "The iconic blue-skinned, goat-horned, serpent-tailed demon boss of Sword Art Online! Wields "
            "a massive stone-slab Zanbato greatsword in one hand while delivering crushing bare-knuckle "
            "combos with the other, and fires purple Cerulean Judgment breath down the length of the "
            "fused black-glass Manhattan Spire!"
        ),
        "actions": [
            {
                "name": "Zanbato Slab-Sword & Demon Fist Combo (4 Hits)",
                "type": "multiattack",
                "atk_bonus": 20,
                "save_dc": 23,
                "damage": "2x (4d10+9 Slashing) + 2x (3d8+9 Bludgeoning)",
                "effect": "Relentless 4-hit melee chain; chips -25 shield durability per blocked hit."
            },
            {
                "name": "Cerulean Judgment Breath (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "14d8 Force/Lightning",
                "effect": "100-ft purple-blue energy beam from its jaws after its eyes flare cyan. DC 23 DEX save for half damage."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Zanbato Sentinel (100%–40% HP)",
                "ac": 24,
                "dr_physical": 8,
                "effect": "Methodical heavy greatsword cleaves and tail-serpent poison counters."
            },
            {
                "phase": 2,
                "name": "Phase 2: Crimson-Eye Berserk Overdrive (40%–0% HP)",
                "ac": 22,
                "dr_physical": 5,
                "effect": "Eyes shift from cyan to blood-red; gains +1 extra Zanbato strike per turn and unleashes 360-degree Sword Skill shockwaves."
            }
        ],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Gleam Eyes Demonic Horn", "chance": 1.00, "grade": 6},
            {"item": "Zanbato Monolith Great-Blade", "chance": 0.85, "grade": 6},
            {"item": "Manhattan Black-Glass Data Core", "chance": 0.90, "grade": 6}
        ],
        "xp_reward": 29000,
        "col_reward": 32000
    },

    "picatinny_skull_reaper": {
        "id": "picatinny_skull_reaper",
        "name": "BOSS: The Skull Reaper of Picatinny Vault 0",
        "level": 70,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "SAO Floor 75 Apex Centipede-Colossus",
        "size_category": "Gargantuan",
        "height_ft": 55.0,
        "height_formatted": "55\'0\"",
        "weight_lbs": 65000.0,
        "space_ft": 20.0,
        "reach_ft": 20.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Picatinny Arsenal Vault 0 (Rockaway Gorge Megastructure Rift)",
            "Pohatcong Abyssal Core"
        ],
        "hp": 1100,
        "max_hp": 1100,
        "ac": 25,
        "dr_physical": 9,
        "break_gauge_max": 250,
        "stats": {"STR": 30, "DEX": 22, "CON": 28, "INT": 14, "WIS": 20, "CHA": 20},
        "speed_ft": 60,
        "immunities": ["Necrotic", "Poison", "Fear", "Instant Death", "Prone"],
        "resistances": ["Slashing", "Piercing", "Fire", "Cold"],
        "vulnerabilities": ["Radiant", "Coordinated Vanguard Shield-Blocks + Flank Strikes"],
        "active_debuffs": [],
        "tactical_ai": (
            "Colossal 60-foot skeletal centipede-reaper with twin overarching bone-scythe arms and a "
            "whip-like segmented tail that drops from the ceiling of Picatinny Vault 0! A single unblocked "
            "overhead scythe strike can one-shot unarmored combatants—requiring two heavy vanguards (like "
            "Banki + Torvald or Titus) to lock down its twin scythes while the party attacks its ribcage!"
        ),
        "actions": [
            {
                "name": "Twin Executioner Bone-Scythes",
                "type": "multiattack",
                "atk_bonus": 21,
                "save_dc": 24,
                "damage": "2x (6d10+10 Slashing)",
                "effect": "Reach 20 ft. Critical hit on 18–20; requires Shield Block or Dual-Vanguard Parry to prevent catastrophic HP loss."
            },
            {
                "name": "360-Degree Centipede Tail Whip",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "8d8 Bludgeoning",
                "effect": "Sweeps all creatures flanking behind the Skull Reaper (25-ft rear arc); DC 23 DEX/STR save or hurled 30 ft into vault walls."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Ceiling Drop & Scythe Guillotine (100%–50% HP)",
                "ac": 25,
                "dr_physical": 9,
                "effect": "Locks targets with twin front scythes while its 28 skeletal legs skitter across the ordnance vault."
            },
            {
                "phase": 2,
                "name": "Phase 2: Death-Game Reaper Awakening (50%–0% HP)",
                "ac": 23,
                "dr_physical": 6,
                "effect": "Jaw unhinges with violet death-fire; scythes gain +3d8 Necrotic damage that reduces Max HP until rest."
            }
        ],
        "harvestable_graft": "subdermal_carapace_weave",
        "drops": [
            {"item": "Skull Reaper Adamant Scythe-Bone", "chance": 1.00, "grade": 6},
            {"item": "Picatinny Vault 0 Sovereign Core", "chance": 1.00, "grade": 6},
            {"item": "Subdermal Carapace Weave", "chance": 0.85, "grade": 6}
        ],
        "xp_reward": 33000,
        "col_reward": 36000
    },

    "princeton_tokamak_behemoth": {
        "id": "princeton_tokamak_behemoth",
        "name": "BOSS: King Behemoth of the Stellarator Core",
        "level": 72,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Mythic Beast / Astral Titan (Final Fantasy Series)",
        "size_category": "Huge",
        "height_ft": 24.0,
        "height_formatted": "24\'0\"",
        "weight_lbs": 26000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Princeton Plasma Physics Lab (PPPL NSTX-U Tokamak Core, NJ)",
            "Warren Grove Central Crater",
            "Manhattan Monolith Apex"
        ],
        "hp": 1180,
        "max_hp": 1180,
        "ac": 24,
        "dr_physical": 8,
        "break_gauge_max": 250,
        "stats": {"STR": 30, "DEX": 16, "CON": 29, "INT": 18, "WIS": 20, "CHA": 24},
        "speed_ft": 55,
        "immunities": ["Fire", "Lightning", "Radiant", "Paralyzed"],
        "resistances": ["Cold", "Force", "Slashing", "Piercing"],
        "vulnerabilities": ["Gravity / Stagger Interrupts during Meteor Cast"],
        "active_debuffs": [],
        "tactical_ai": (
            "Purple-maned, quadrupedal muscular colossus with swept-back golden horns feeding directly on "
            "the 100-million-degree magnetic fusion plasma of the Princeton Tokamak! Counters physical "
            "strikes with Heave and magical spells with Thunderbolt. At 30% HP (and again as a final "
            "desperation cast at 1 HP), stands on its hind legs to call down Eclipse Meteor!"
        ),
        "actions": [
            {
                "name": "Tokamak Horn Heave & Thunderclap",
                "type": "multiattack",
                "atk_bonus": 21,
                "save_dc": 24,
                "damage": "5d10+10 Piercing + 6d8 Lightning",
                "effect": "Gores frontline vanguard and calls down a 20-ft magnetic plasma bolt."
            },
            {
                "name": "Charybdis Magnetic Tornado",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "8d10 Force",
                "effect": "Creates persistent magnetic plasma vortexes that pull combatants away from tungsten cover pillars."
            },
            {
                "name": "Eclipse Meteor (Cataclysmic Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 25,
                "damage": "20d10 Fire/Force",
                "effect": "Arena-wide extinction meteor! Party must take cover behind intact Tungsten-Carbide Divertor Pillars or use Ren's Phase-Veil / Stagger Interrupt to survive!"
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Magnetic Confinement Beast (100%–35% HP)",
                "ac": 24,
                "dr_physical": 8,
                "effect": "Physical/Magical counter-stance active; drops Tungsten Comets onto the arena floor."
            },
            {
                "phase": 2,
                "name": "Phase 2: Stellarator Ignition & Eclipse Meteor (35%–0% HP)",
                "ac": 22,
                "dr_physical": 5,
                "effect": "Corona of solar fusion ignites its mane; primes Eclipse Meteor every 3 rounds."
            }
        ],
        "harvestable_graft": "silt_marrow_geothermal_core",
        "drops": [
            {"item": "Behemoth King's Great-Horn", "chance": 1.00, "grade": 6},
            {"item": "Star-Core Fusion Cell", "chance": 1.00, "grade": 6},
            {"item": "Silt-Marrow Geothermal Core", "chance": 0.90, "grade": 6}
        ],
        "xp_reward": 36000,
        "col_reward": 40000
    },

    "limerick_nergigante": {
        "id": "limerick_nergigante",
        "name": "Limerick Reactor Ruiner Nergigante",
        "level": 75,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Elder Dragon (Monster Hunter Series)",
        "size_category": "Huge",
        "height_ft": 22.0,
        "height_formatted": "22\'0\"",
        "weight_lbs": 12500.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Limerick Generating Station Twin Hyperbolic Cooling Towers (Pottstown, PA)",
            "Three Mile Island Perimeter",
            "Centralia Abyss"
        ],
        "hp": 1250,
        "max_hp": 1250,
        "ac": 24,
        "dr_physical": 9,
        "break_gauge_max": 260,
        "stats": {"STR": 30, "DEX": 20, "CON": 29, "INT": 14, "WIS": 20, "CHA": 22},
        "speed_ft": 70,
        "immunities": ["Dragon/Arcane", "Frightened", "Poison"],
        "resistances": ["Fire", "Cold", "Slashing", "Piercing"],
        "vulnerabilities": ["Lightning", "Bludgeoning (Shatters Regrowing White Spikes)"],
        "active_debuffs": [],
        "tactical_ai": (
            "The Extinction Dragon nesting inside the 507-ft hyperbolic cooling towers of Limerick! "
            "Continuously regrows metallic-crystalline spikes across its wings, forearms, and head: while "
            "the spikes are WHITE, they take +25% bonus damage and shatter for massive Break Gauge loss; "
            "if allowed to harden into BLACK Zircaloy spikes, its DR increases by +5 and it launches into "
            "its catastrophic Heaven's Ruin Dive-Bomb!"
        ),
        "actions": [
            {
                "name": "Metallic-Spike Forelimb Slam & Horn Gore",
                "type": "multiattack",
                "atk_bonus": 22,
                "save_dc": 24,
                "damage": "2x (5d10+10 Bludgeoning) + 4d8 Piercing",
                "effect": "Fires a fan of jagged bleed-spikes in a 20-ft frontal cone on impact (6 bleed/turn)."
            },
            {
                "name": "Heaven's Ruin Roar & Supersonic Dive-Bomb (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 25,
                "damage": "16d10 Bludgeoning/Piercing",
                "effect": "Rears up with a deafening roar, leaps to the rim of the cooling tower, and slams down at Mach 1, detonating all black spikes in a 40-ft radius (resets spikes to white)."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Immortal Regrowing Elder-Dragon Gem", "chance": 0.90, "grade": 6},
            {"item": "Ruiner Zircaloy Horn-Spike", "chance": 1.00, "grade": 6},
            {"item": "Basalt Carapace Plating", "chance": 0.85, "grade": 6}
        ],
        "xp_reward": 40000,
        "col_reward": 45000
    },

    "tmi_furious_rajang": {
        "id": "tmi_furious_rajang",
        "name": "Three Mile Island Corium Rajang",
        "level": 78,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Fanged Beast / Ultra-Aggressive Apex (Monster Hunter Series)",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 2800.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Three Mile Island Unit-2 Containment Dome (Susquehanna River, PA)",
            "Limerick Reactor Yard",
            "Edison Mine Deep Fault"
        ],
        "hp": 1300,
        "max_hp": 1300,
        "ac": 25,
        "dr_physical": 8,
        "break_gauge_max": 260,
        "stats": {"STR": 30, "DEX": 24, "CON": 28, "INT": 14, "WIS": 20, "CHA": 22},
        "speed_ft": 75,
        "immunities": ["Lightning", "Radiant", "Radiation", "Paralyzed", "Traps (when Enraged)"],
        "resistances": ["Fire", "Bludgeoning", "Slashing"],
        "vulnerabilities": ["Cold (Ice Weapons & Crystalline Frost Wave)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Horned, minotaur-ape monster that consumed Kirin horns and mutated inside the Unit-2 "
            "containment vessel at Three Mile Island! Permanently locked in Golden-Mane Super-Saiyan "
            "Overdrive: when it activates Rampage Arm-Hardening, physical attacks bounce off its forearms "
            "unless aimed at its head or softened with Dual-Techs. Rips 5-ton corium-concrete slabs out "
            "of the reactor floor to hurl at the party!"
        ),
        "actions": [
            {
                "name": "Dempsey-Roll Thunder-Fist Flurry (4 Strikes)",
                "type": "multiattack",
                "atk_bonus": 23,
                "save_dc": 25,
                "damage": "4x (4d10+10 Bludgeoning + 2d8 Lightning)",
                "effect": "Relentless advancing punch combo; final hit pins target to the ground for a point-blank lightning blast."
            },
            {
                "name": "Golden Corium Hyper-Beam (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 25,
                "damage": "16d10 Lightning/Radiant",
                "effect": "120-ft line of concentrated golden plasma-lightning from its jaws. DC 25 DEX save for half damage."
            }
        ],
        "phases": [],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Rajang Heart of Golden Rage", "chance": 0.90, "grade": 6},
            {"item": "Corium-Tempered Ghoulish Gold Horn", "chance": 1.00, "grade": 6},
            {"item": "Golem Hydraulic Arm", "chance": 0.85, "grade": 6}
        ],
        "xp_reward": 45000,
        "col_reward": 50000
    },

    "centralia_seam_wyrm_ignis62": {
        "id": "centralia_seam_wyrm_ignis62",
        "name": "BOSS: IGNIS-62 The Undying Seam-Wyrm",
        "level": 80,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Subterranean Magma-Dragon Colossus",
        "size_category": "Gargantuan",
        "height_ft": 50.0,
        "height_formatted": "50\'0\"",
        "weight_lbs": 85000.0,
        "space_ft": 20.0,
        "reach_ft": 20.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Centralia Mine Fire & Route 61 Hellfire Breach (Columbia Co., PA)",
            "Lansford No. 9 Deepest Anthracite Vein"
        ],
        "hp": 1450,
        "max_hp": 1450,
        "ac": 25,
        "dr_physical": 10,
        "break_gauge_max": 280,
        "stats": {"STR": 30, "DEX": 16, "CON": 30, "INT": 18, "WIS": 22, "CHA": 24},
        "speed_ft": 65,
        "immunities": ["Fire", "Poison", "Acid", "Asphyxiation", "Prone"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning", "Lightning"],
        "vulnerabilities": ["Cold (Cryogenic / Glacial Weapons)"],
        "active_debuffs": [],
        "tactical_ai": (
            "120-foot serpentine anthracite-and-magma wyrm born from the May 1962 Centralia Buck Mountain "
            "coal-seam fire that has burned beneath Route 61 for over six decades! Swims through molten "
            "shale and burning coal veins, venting lethal Carbon Monoxide (CO) clouds and buckling the "
            "graffiti-covered asphalt into 1,000°F lava fissures."
        ),
        "actions": [
            {
                "name": "Buck Mountain Seam-Breach & Coil Crush",
                "type": "multiattack",
                "atk_bonus": 23,
                "save_dc": 25,
                "damage": "6d10+10 Piercing + 6d8 Fire + 4d10 Bludgeoning",
                "effect": "Erupts through the buckled asphalt of Route 61, swallowing or constricting targets."
            },
            {
                "name": "1962 Eternal Anthracite Hellfire Breath (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 25,
                "damage": "18d8 Fire/Poison",
                "effect": "90-ft cone of white-hot coal-fire and carbon monoxide damp. DC 25 DEX/CON save for half damage; creates suffocating CO smoke zones."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Armored Anthracite Carapace (100%–50% HP)",
                "ac": 25,
                "dr_physical": 10,
                "effect": "Vitrified coal-slag armor reflects 2d8 Fire damage to melee attackers."
            },
            {
                "phase": 2,
                "name": "Phase 2: Molten Core Subduction (50%–0% HP)",
                "ac": 23,
                "dr_physical": 6,
                "effect": "Collapses the Route 61 highway into a glowing caldera; summons magma geysers every round."
            }
        ],
        "harvestable_graft": "wyrm_scale_sheath",
        "drops": [
            {"item": "IGNIS-62 Eternal Anthracite Heart", "chance": 1.00, "grade": 6},
            {"item": "Wyrm-Scale Sheath", "chance": 1.00, "grade": 6},
            {"item": "Silt-Marrow Geothermal Core", "chance": 0.90, "grade": 6}
        ],
        "xp_reward": 50000,
        "col_reward": 55000
    },

    "centralia_valaraukar_balrog": {
        "id": "centralia_valaraukar_balrog",
        "name": "BOSS: Valaraukar Flame-Demon of the 1,000°F Pit",
        "level": 85,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Ancient Maiar / Demon of Shadow & Flame (Tolkien / LotR)",
        "size_category": "Huge",
        "height_ft": 20.0,
        "height_formatted": "20\'0\"",
        "weight_lbs": 15000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Centralia 1,000°F Deep Abyssal Pit (Below the Buck Mountain Seam)",
            "Cornwall Open-Pit Bottomless Sump"
        ],
        "hp": 1650,
        "max_hp": 1650,
        "ac": 26,
        "dr_physical": 10,
        "break_gauge_max": 300,
        "stats": {"STR": 30, "DEX": 18, "CON": 30, "INT": 22, "WIS": 24, "CHA": 28},
        "speed_ft": 60,
        "immunities": ["Fire", "Necrotic", "Poison", "Frightened", "Charmed"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning", "Lightning"],
        "vulnerabilities": ["Radiant", "Mythic Grade 6–7 Frost/Starlight Weapons"],
        "active_debuffs": [],
        "tactical_ai": (
            "Delved too greedily and too deep beneath the burning coal seams of Pennsylvania! A 30-foot "
            "demon of ancient shadow and roaring furnace-flame wreathed in black smoke, wielding a "
            "molten-iron Great-Blade in its right hand and a Many-Thonged Whip of Fire in its left. "
            "Snags distant casters with the 50-ft Flame Whip to drag them into its 20-ft Shadow-and-Flame Aura."
        ),
        "actions": [
            {
                "name": "Blade of Udûn & Many-Thonged Flame Whip",
                "type": "multiattack",
                "atk_bonus": 24,
                "save_dc": 26,
                "damage": "6d12+10 Slashing/Fire + 5d10+10 Slashing/Fire",
                "effect": "Whip has 50-ft reach; on hit, drags the target 40 ft directly to the Balrog's feet and Grapples them in burning thongs (4d8 Fire/turn)."
            },
            {
                "name": "Cataclysm of Shadow and Flame (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 26,
                "damage": "16d10 Fire + 8d10 Necrotic",
                "effect": "Unfurls wings of shadow from wall to wall and slams its greatsword into the pit stone, shattering bridges and engulfing a 60-ft radius."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Demon of Shadow & Flame (100%–45% HP)",
                "ac": 26,
                "dr_physical": 10,
                "effect": "Cloaked in a 20-ft Aura of Shadow and Flame (imposes Dim Light/Darkness and deals 3d8 Fire to anyone starting their turn within 20 ft)."
            },
            {
                "phase": 2,
                "name": "Phase 2: Quenched Strider of the Abyss (45%–0% HP)",
                "ac": 24,
                "dr_physical": 7,
                "effect": "If doused with water/cold, hardens into a thing of slime and strangling obsidian stone before re-igniting atop the peak with double attack speed!"
            }
        ],
        "harvestable_graft": "silt_marrow_geothermal_core",
        "drops": [
            {"item": "Heart of Ancient Udûn Flame", "chance": 1.00, "grade": 7},
            {"item": "Thong of the Balrog's Whip", "chance": 0.90, "grade": 6},
            {"item": "Silt-Marrow Geothermal Core", "chance": 1.00, "grade": 6}
        ],
        "xp_reward": 65000,
        "col_reward": 75000
    },

    # ==========================================================================
    # BRACKET 5: SECTOR OVERLORDS & COSMIC ARBITERS — RAID BOSSES (LV 20–99)
    # ==========================================================================
    "gilded_spire_overlord": {
        "id": "gilded_spire_overlord",
        "name": "BOSS: The Gilded Spire Overlord — Sector 1 Raid Apex",
        "level": 20,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 1 Raid Boss (Aether-Titan Construct)",
        "size_category": "Huge",
        "height_ft": 25.0,
        "height_formatted": "25\'0\"",
        "weight_lbs": 24000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Pohatcong Labyrinth Depths — The Gilded Spire Throne Room (Sector 1 Apex)"
        ],
        "hp": 300,
        "max_hp": 300,
        "ac": 18,
        "dr_physical": 3,
        "break_gauge_max": 100,
        "stats": {"STR": 24, "DEX": 12, "CON": 22, "INT": 14, "WIS": 16, "CHA": 18},
        "speed_ft": 35,
        "immunities": ["Poison", "Psychic", "Charmed", "Frightened", "Exhaustion"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Bludgeoning (Trench Hammers)", "Dual-Tech Armor Shreds"],
        "active_debuffs": [],
        "tactical_ai": (
            "The three-phase Sector 1 Raid Sovereign guarding the Teleport Gate out of Warren County! "
            "Phase 1 (100%–60% HP): Heavy gilded aegis active (AC 18, DR 3), using sweeping 180-degree "
            "Gilded Maul Cleaves. Phase 2 (60%–20% HP): Outer armor shatters (AC 15, DR 1), exposing its "
            "blue aetheric core and discharging Aetheric Overload Cascades. Phase 3 (20%–0% HP): Enraged "
            "Desperation Spatial Tear (AC 13, DR 0), fracturing into red glitch-polygons and pulling the "
            "party into a gravitational singularity!"
        ),
        "actions": [
            {
                "name": "Gilded Maul Cleave",
                "type": "melee_attack",
                "atk_bonus": 8,
                "save_dc": 15,
                "damage": "2d10+4 Physical",
                "effect": "Sweeping 180-degree frontal maul strike."
            },
            {
                "name": "Colossal Seismic Cleave (Phase 1 Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 15,
                "damage": "3d10+6 Force",
                "effect": "Raises titanic gilded maul high overhead, channeling kinetic leyline pressure in a 180° arc (Counterable via Dodge, Shield Block, Ren Phase-Veil, or Stagger Interrupt)."
            },
            {
                "name": "Aetheric Overload Cascade (Phase 2 Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 16,
                "damage": "4d8+8 Lightning",
                "effect": "Core pulses with blinding cyan voltage across floor grids."
            },
            {
                "name": "Cataclysmic Spatial Collapse (Phase 3 Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "5d10+10 Chaos",
                "effect": "Gravitational singularity tears the throne room ceiling downward!"
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Runic Bulwark (100%–60% HP)",
                "ac": 18,
                "dr_physical": 3,
                "effect": "Gilded armor plating deflects glancing attacks; wields twin-headed maul."
            },
            {
                "phase": 2,
                "name": "Phase 2: Aetheric Core Overload (60%–20% HP)",
                "ac": 15,
                "dr_physical": 1,
                "effect": "Outer armor shatters; glowing blue core radiates lightning arcs."
            },
            {
                "phase": 3,
                "name": "Phase 3: Desperation Spatial Tear (20%–0% HP)",
                "ac": 13,
                "dr_physical": 0,
                "effect": "Collision mesh fractures into glitching red polygons; attack speed doubles."
            }
        ],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Overlord's Gilded Core", "chance": 1.00, "grade": 5},
            {"item": "Gilded Spire Great-Axe", "chance": 1.00, "grade": 5},
            {"item": "Refined Aether-Alloy", "chance": 1.00, "grade": 4}
        ],
        "xp_reward": 2500,
        "col_reward": 5000
    },

    "delaware_abyss_leviathan": {
        "id": "delaware_abyss_leviathan",
        "name": "BOSS: Thalassor, Sovereign of the Delaware Abyss — Raid 2 Apex",
        "level": 30,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 2 Raid Boss (Pelagic Hydro-Titan)",
        "size_category": "Gargantuan",
        "height_ft": 65.0,
        "height_formatted": "65\'0\"",
        "weight_lbs": 160000.0,
        "space_ft": 20.0,
        "reach_ft": 25.0,
        "carrying_capacity_mult": 8.0,
        "zone_habitats": [
            "Delaware Water Gap Tammany-Minsi World-Gate Trench (300-ft Sunken Siphon)"
        ],
        "hp": 520,
        "max_hp": 520,
        "ac": 20,
        "dr_physical": 5,
        "break_gauge_max": 140,
        "stats": {"STR": 26, "DEX": 16, "CON": 24, "INT": 16, "WIS": 18, "CHA": 20},
        "speed_ft": 60,
        "immunities": ["Cold", "Acid", "Water", "Prone"],
        "resistances": ["Fire", "Slashing", "Bludgeoning"],
        "vulnerabilities": ["Lightning", "Cold-Iron Harpoons"],
        "active_debuffs": [],
        "tactical_ai": (
            "Colossal armored plesiosaur-serpent sovereign coiled around the sunken I-80 viaduct piers in "
            "the Delaware Water Gap! Controls the river level across 3 phases: flooding stone platforms, "
            "firing high-pressure Hydro-Laser cutters that slice granite boulders in half, and summoning "
            "Kittatinny Maelstrom whirlpools."
        ),
        "actions": [
            {
                "name": "Pelagic Jaws & Viaduct Tail Crush",
                "type": "multiattack",
                "atk_bonus": 13,
                "save_dc": 18,
                "damage": "3d10+7 Piercing + 3d8+7 Bludgeoning",
                "effect": "Sweeps the stone bridge piers; knocks targets into the raging river current on a failed DC 18 STR save."
            },
            {
                "name": "50,000-PSI Hydro-Laser Sweep (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "8d8 Cold/Slashing",
                "effect": "90-ft sweeping water-jet beam that slices through rock cover; DC 19 DEX save for half damage."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Guardian of the Tammany Weir (100%–60% HP)",
                "ac": 20,
                "dr_physical": 5,
                "effect": "Strikes from river trenches while protected by refractive water-armor."
            },
            {
                "phase": 2,
                "name": "Phase 2: Rising Flood-Gate Surge (60%–20% HP)",
                "ac": 18,
                "dr_physical": 3,
                "effect": "Submerges lower arena platforms; electrifies or freezes the river surface."
            },
            {
                "phase": 3,
                "name": "Phase 3: Abyssal Tsunami Overdrive (20%–0% HP)",
                "ac": 17,
                "dr_physical": 2,
                "effect": "Unleashes Kittatinny Maelstrom every other round until staggered."
            }
        ],
        "harvestable_graft": "wyrm_scale_sheath",
        "drops": [
            {"item": "Thalassor's Abyssal Leviathan Core", "chance": 1.00, "grade": 5},
            {"item": "Tide-Cleaver Trident Blueprint", "chance": 0.90, "grade": 5},
            {"item": "Wyrm-Scale Sheath", "chance": 0.85, "grade": 5}
        ],
        "xp_reward": 6500,
        "col_reward": 9000
    },

    "black_forest_arch_prelate": {
        "id": "black_forest_arch_prelate",
        "name": "BOSS: Vaelkor, Clockwork Arch-Prelate — Raid 3 Apex",
        "level": 45,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 3 Raid Boss (Cathedral Clockwork Construct)",
        "size_category": "Huge",
        "height_ft": 22.0,
        "height_formatted": "22\'0\"",
        "weight_lbs": 21000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Bethlehem Steel & Moravian Clock-Spire Cathedral (Raid 3 Sanctum)"
        ],
        "hp": 780,
        "max_hp": 780,
        "ac": 22,
        "dr_physical": 7,
        "break_gauge_max": 180,
        "stats": {"STR": 26, "DEX": 16, "CON": 25, "INT": 22, "WIS": 24, "CHA": 22},
        "speed_ft": 45,
        "immunities": ["Poison", "Psychic", "Necrotic", "Charmed", "Exhaustion"],
        "resistances": ["Radiant", "Slashing", "Piercing"],
        "vulnerabilities": ["Acid (Corrosive Slag-Shatter)", "Lightning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Six-armed brass-and-stained-glass cathedral automaton presiding over a colossal astronomical "
            "pendulum clock! Rewinds turn order and manipulates time-dilation zones on the arena floor "
            "(Hasting itself while Slowing players standing on Roman numeral tiles I–XII) and tolls the "
            "Bell of Twelfth Judgment."
        ),
        "actions": [
            {
                "name": "Six-Fold Pendulum Halberd & Censer Flurry",
                "type": "multiattack",
                "atk_bonus": 16,
                "save_dc": 21,
                "damage": "3x (3d10+7 Slashing + 2d6 Radiant/Fire)",
                "effect": "Sweeping clockwork halberd strikes timed to the cathedral metronome."
            },
            {
                "name": "Toll of the Twelfth Judgment (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 21,
                "damage": "10d8 Thunder/Radiant",
                "effect": "Strikes the 20-ton bronze cathedral bell; players must stand inside the safe Roman Numeral sector indicated by the clock hands or take full damage and be Stunned."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Metronome Liturgy (100%–60% HP)",
                "ac": 22,
                "dr_physical": 7,
                "effect": "Interlocking brass escapement gears deflect non-synchronized strikes."
            },
            {
                "phase": 2,
                "name": "Phase 2: Chrono-Mainspring Uncoiled (60%–0% HP)",
                "ac": 20,
                "dr_physical": 4,
                "effect": "Clock face shatters; Vaelkor gains Haste (+1 action per turn) and rewinds 50 HP once if not Staggered."
            }
        ],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Vaelkor's Chrono-Mainspring Core", "chance": 1.00, "grade": 6},
            {"item": "ClockworkGolem Geared Heart", "chance": 1.00, "grade": 5},
            {"item": "Leyline Conduit Spine", "chance": 0.90, "grade": 5}
        ],
        "xp_reward": 14000,
        "col_reward": 18000
    },

    "tokyo_override_singularity": {
        "id": "tokyo_override_singularity",
        "name": "BOSS: Kusanagi-Zero, Shibuya Override Sovereign — Raid 4 Apex",
        "level": 60,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 4 Cross-Continental Raid Boss (Cyber-Ronin Singularity)",
        "size_category": "Large",
        "height_ft": 11.0,
        "height_formatted": "11\'0\"",
        "weight_lbs": 2100.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Manhattan-Shibuya Cross-Rift Nexus (Eastern Central Monolith Gate 4)"
        ],
        "hp": 1050,
        "max_hp": 1050,
        "ac": 24,
        "dr_physical": 7,
        "break_gauge_max": 220,
        "stats": {"STR": 26, "DEX": 28, "CON": 25, "INT": 24, "WIS": 22, "CHA": 24},
        "speed_ft": 80,
        "immunities": ["Lightning", "Psychic", "Paralyzed", "Blinded"],
        "resistances": ["Slashing", "Piercing", "Force"],
        "vulnerabilities": ["Heavy Blunt Counter-Parries during Iaido Stance"],
        "active_debuffs": [],
        "tactical_ai": (
            "Cross-continental Sector Sovereign manifested where the Tokyo Server Grid bleeds into the "
            "Manhattan Monolith! A 12-foot cybernetic four-armed samurai wielding high-frequency neon "
            "tachis that slice through frame data itself. Assumes a silent Sheathed Iaido Stance that "
            "counters any ranged attack with an instant Flash-Step Dimension Slash!"
        ),
        "actions": [
            {
                "name": "Hachi-Slashes of the Neon Horizon (4 Hits)",
                "type": "multiattack",
                "atk_bonus": 20,
                "save_dc": 23,
                "damage": "4x (3d10+8 Slashing + 2d8 Lightning)",
                "effect": "Leaves delayed spatial cut-lines in the air that detonate at the end of the turn for 3d8 Force."
            },
            {
                "name": "Zero-Frame Iaido: Judgment Cut End (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 23,
                "damage": "14d10 Slashing/Force",
                "effect": "Sheathes its primary tachi as reality turns monochrome for 1 round; must be interrupted via Break Gauge Stagger or Ren's Phase-Veil, or cleaves the entire arena!"
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Twin-Tachi Frame-Dancer (100%–50% HP)",
                "ac": 24,
                "dr_physical": 7,
                "effect": "High-speed parries and delayed spatial cut-lines."
            },
            {
                "phase": 2,
                "name": "Phase 2: Four-Armed Susanoo Overclock (50%–0% HP)",
                "ac": 22,
                "dr_physical": 5,
                "effect": "Unfurls two holographic plasma-arms; summons a neon rainstorm that boosts Lightning damage by +25%."
            }
        ],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Kusanagi-Zero Singularity Core", "chance": 1.00, "grade": 6},
            {"item": "High-Frequency Murasama Blade Shard", "chance": 0.90, "grade": 6},
            {"item": "Neural Overclock Cortex", "chance": 1.00, "grade": 6}
        ],
        "xp_reward": 25000,
        "col_reward": 30000
    },

    "vatican_inverted_seraph": {
        "id": "vatican_inverted_seraph",
        "name": "BOSS: Metatron-Null, The Inverted Seraph — Raid 5 Apex",
        "level": 75,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 5 Raid Boss (Six-Winged Celestial Engine)",
        "size_category": "Huge",
        "height_ft": 24.0,
        "height_formatted": "24\'0\"",
        "weight_lbs": 18500.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Princeton-Vatican Leyline Conclave Sanctum (Cathedral of the Inverted Halo)"
        ],
        "hp": 1400,
        "max_hp": 1400,
        "ac": 25,
        "dr_physical": 9,
        "break_gauge_max": 260,
        "stats": {"STR": 28, "DEX": 22, "CON": 28, "INT": 28, "WIS": 30, "CHA": 30},
        "speed_ft": 75,
        "immunities": ["Radiant", "Necrotic", "Charmed", "Frightened", "Exhaustion"],
        "resistances": ["Fire", "Cold", "Lightning", "Slashing", "Piercing"],
        "vulnerabilities": ["Opposite Polarity Strikes (Radiant during Shadow-Halo; Necrotic/Physical during Gold-Halo)"],
        "active_debuffs": [],
        "tactical_ai": (
            "Biblically accurate engine of interlocking golden wheels, burning eyes, and six razor-feathered "
            "wings that shifts between two mutually exclusive polarity states: [Sanctified Gold Halo] "
            "(reflects magic, vulnerable to physical/necrotic) and [Inverted Eclipse Halo] (reflects "
            "physical DR, vulnerable to arcane/radiant). Party must read the Halo color before committing "
            "to Dual-Techs!"
        ),
        "actions": [
            {
                "name": "Six-Winged Spear of Longinus Thrust",
                "type": "multiattack",
                "atk_bonus": 22,
                "save_dc": 25,
                "damage": "3x (4d12+9 Piercing + 3d8 Radiant/Necrotic)",
                "effect": "Pierces all targets in a 40-ft line and inflicts [Stigmata Brand]."
            },
            {
                "name": "Apocrypha: Seventh Trumpet Resonance (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 25,
                "damage": "16d10 Radiant + 8d10 Necrotic",
                "effect": "The Ophanim wheels align overhead; players must match their stance/buff polarity to the inverted sanctuary sigils or take full damage."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Sanctified Gold Halo (100%–50% HP)",
                "ac": 25,
                "dr_physical": 9,
                "effect": "Golden Ophanim rings orbit the Seraph; shifts Halo polarity every 2 rounds."
            },
            {
                "phase": 2,
                "name": "Phase 2: Inverted Eclipse Seraphim (50%–0% HP)",
                "ac": 23,
                "dr_physical": 6,
                "effect": "Unveils all 36 burning oculars across its wings, firing judgment beams at the start of every round."
            }
        ],
        "harvestable_graft": "aether_resonant_ocular",
        "drops": [
            {"item": "Metatron-Null Inverted Halo Core", "chance": 1.00, "grade": 6},
            {"item": "Ophanim Golden Wheel Fragment", "chance": 0.95, "grade": 6},
            {"item": "Aether-Resonant Ocular", "chance": 1.00, "grade": 6}
        ],
        "xp_reward": 45000,
        "col_reward": 55000
    },

    "grand_canyon_chronos_omega": {
        "id": "grand_canyon_chronos_omega",
        "name": "BOSS: Chronos-Omega, The Tectonic Architect — Raid 6 Apex",
        "level": 90,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Sector 6 Continental Raid Boss (Planetary Terraforming Titan)",
        "size_category": "Colossal",
        "height_ft": 120.0,
        "height_formatted": "120\'0\"",
        "weight_lbs": 850000.0,
        "space_ft": 30.0,
        "reach_ft": 30.0,
        "carrying_capacity_mult": 16.0,
        "zone_habitats": [
            "Continental Fault-Rift Anchor (Grand Canyon / Kittatinny Subduction Nexus)"
        ],
        "hp": 1950,
        "max_hp": 1950,
        "ac": 27,
        "dr_physical": 12,
        "break_gauge_max": 350,
        "stats": {"STR": 30, "DEX": 16, "CON": 30, "INT": 26, "WIS": 28, "CHA": 28},
        "speed_ft": 60,
        "immunities": ["Poison", "Psychic", "Petrified", "Paralyzed", "Prone", "Instant Death"],
        "resistances": ["Fire", "Cold", "Lightning", "Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Grade 6–7 Mythic Weapons & Permanent Dual-Tech Armor/DR Shreds"],
        "active_debuffs": [],
        "tactical_ai": (
            "The colossal planetary terraforming machine that rewrote North America's highways into "
            "non-Euclidean Data-Trenches during the Rift Collapse! Towers 100 feet above the fault line, "
            "compressing two billion years of geological strata (Vishnu Schist to Kaibab Limestone) into "
            "continental gravity hammers. Requires permanent DR/AC shredding via Dr. Thorne and Titus's "
            "Dual-Techs to breach its 12-point tectonic plating!"
        ),
        "actions": [
            {
                "name": "Continental Subduction Hammer (Multiattack)",
                "type": "multiattack",
                "atk_bonus": 25,
                "save_dc": 27,
                "damage": "2x (8d12+10 Bludgeoning + 4d10 Force)",
                "effect": "Creates a 30-ft Data-Trench chasm on impact; DC 27 STR/DEX save or fall into the gravity well."
            },
            {
                "name": "Pangea Unmaking: 10G Gravity Singularity (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 27,
                "damage": "22d10 Force/Bludgeoning",
                "effect": "Multiplies local gravity tenfold across the entire raid arena, crushing all airborne or unbraced combatants unless the Tectonic Gyro-Core is Staggered!"
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Precambrian Vishnu Bulwark (100%–60% HP)",
                "ac": 27,
                "dr_physical": 12,
                "effect": "Protected by 2-billion-year-old basement granite armor; immune to non-Mythic crits."
            },
            {
                "phase": 2,
                "name": "Phase 2: Non-Euclidean Spatial Partitioner (60%–20% HP)",
                "ac": 25,
                "dr_physical": 8,
                "effect": "Folds the arena geometry so opposite edges wrap around; launches tectonic shockwaves from both directions."
            },
            {
                "phase": 3,
                "name": "Phase 3: Planetary Core Overload (20%–0% HP)",
                "ac": 23,
                "dr_physical": 4,
                "effect": "Exposes its golden Terraforming Engine; vents planetary mantle plasma every turn."
            }
        ],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Chronos-Omega Continental Architect Core", "chance": 1.00, "grade": 7},
            {"item": "Tectonic World-Breaker Anvil Fragment", "chance": 1.00, "grade": 7},
            {"item": "Golem Hydraulic Arm", "chance": 1.00, "grade": 6}
        ],
        "xp_reward": 85000,
        "col_reward": 100000
    },

    "level_99_system_enforcer": {
        "id": "level_99_system_enforcer",
        "name": "BOSS: Level 99 System Enforcer — Cardinal Arbiter",
        "level": 99,
        "bracket": "Bracket 5 (Raid Bosses & Cosmic Arbiters)",
        "category": "Supreme Cardinal System Administrator / Final Raid Boss",
        "size_category": "Medium",
        "height_ft": 7.0,
        "height_formatted": "7\'0\"",
        "weight_lbs": 290.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "The Root Dev Room / Cardinal Spire Apex (Floor 100 Threshold)",
            "Spawned upon Root Override Breach or Ren Sasaki Diagnostic Unmaking"
        ],
        "hp": 2500,
        "max_hp": 2500,
        "ac": 28,
        "dr_physical": 15,
        "break_gauge_max": 400,
        "stats": {"STR": 30, "DEX": 30, "CON": 30, "INT": 30, "WIS": 30, "CHA": 30},
        "speed_ft": 90,
        "immunities": ["Poison", "Disease", "Charmed", "Frightened", "Paralyzed", "Instant Death", "Exhaustion"],
        "resistances": ["Fire", "Cold", "Lightning", "Acid", "Necrotic", "Radiant", "Force", "Psychic"],
        "vulnerabilities": ["Transcendence (Mastery 1000) Ultimates & Ren Sasaki Diagnostic Subroutine Override"],
        "active_debuffs": [],
        "tactical_ai": (
            "The cold, clinical embodiment of the Cardinal System itself—whose prime directive is "
            "'Shed your frailties. Harvest the strong.' Manifests as a 15-foot faceless obsidian-and-platinum "
            "arbiter surrounded by floating geometric JSON matrices and a halo of 12 Immortal Object blades. "
            "Speaks in raw physics telemetry. In Phase 3, attempts to quarantine and delete Ren Sasaki as "
            "a rogue diagnostic subroutine—giving Banki and Ren the opening to execute a System-Breaking "
            "Dual-Tech!"
        ),
        "actions": [
            {
                "name": "Twelve-Blade Immortal Object Barrage",
                "type": "multiattack",
                "atk_bonus": 26,
                "save_dc": 28,
                "damage": "4x (6d10+10 Force/Slashing)",
                "effect": "Telekinetically drives 4 platinum admin-blades through target hitboxes from 60 ft away; ignores standard cover."
            },
            {
                "name": "Cardinal Directive: Admin Quarantine & Stat Purge",
                "type": "ranged_save",
                "atk_bonus": None,
                "save_dc": 27,
                "damage": "12d8 Psychic/Force",
                "effect": "Locks a target inside a purple wireframe Quarantine Cube for 1 round (DC 27 WIS/CHA save; Ren's Debug Slate or a 1000-Mastery Ultimate shatters the cube immediately)."
            },
            {
                "name": "Protocol 00: Planetary Overlay Format (Ultimate Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 28,
                "damage": "25d12 True Force/Chaos",
                "effect": "Compiles a miniature white star of raw deletion code overhead! Must be countered via Dual-Tech Combo, Ren's Phase-Veil, or Staggering the 400-pt Break Gauge."
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Immortal Object Flag Active (100%–70% HP)",
                "ac": 28,
                "dr_physical": 15,
                "effect": "System shield absorbs glancing blows; requires Dual-Tech Corrosive Slag-Shatter / Hydraulic Overdrive or Grade 6–7 Mythic weapons to strip DR."
            },
            {
                "phase": 2,
                "name": "Phase 2: Physics Engine Unbound (70%–30% HP)",
                "ac": 26,
                "dr_physical": 10,
                "effect": "Rewrites arena gravity and weather every round (cycling Leyline Storm, Crimson Ash, and Glitch-Freeze)."
            },
            {
                "phase": 3,
                "name": "Phase 3: Root Directory Kernel Panic (30%–0% HP)",
                "ac": 23,
                "dr_physical": 5,
                "effect": "Platinum armor fractures into raw binary light; Ren Sasaki's ocular scan exposes the Enforcer's core `kernel_heart` integer (+50% crit damage from all party members)!"
            }
        ],
        "harvestable_graft": "neural_overclock_cortex",
        "drops": [
            {"item": "Cardinal System Root Administrator Key", "chance": 1.00, "grade": 7},
            {"item": "Blade of the Immortal Object (Grade 7 Artifact)", "chance": 1.00, "grade": 7},
            {"item": "Transcendent Kernel Heart", "chance": 1.00, "grade": 7}
        ],
        "xp_reward": 250000,
        "col_reward": 500000
    },

    # ==========================================================================
    # BONUS ICONIC ATLAS ENTITIES (FOR 75 COMPLETE STAT BLOCKS & LEGACY ALIASES)
    # ==========================================================================
    "mire_titan_carapace_lurker": {
        "id": "mire_titan_carapace_lurker",
        "name": "Mire-Titan Carapace Lurker",
        "level": 8,
        "bracket": "Bracket 1 (Lv 1–15)",
        "category": "Subterranean Reservoir Crustacean-Beast",
        "size_category": "Large",
        "height_ft": 10.0,
        "height_formatted": "10\'0\"",
        "weight_lbs": 2900.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Pohatcong Labyrinth — Echoing Subterranean Reservoir",
            "Oxford Mine Flooded Sump"
        ],
        "hp": 75,
        "max_hp": 75,
        "ac": 15,
        "dr_physical": 3,
        "break_gauge_max": 60,
        "stats": {"STR": 18, "DEX": 11, "CON": 17, "INT": 3, "WIS": 12, "CHA": 4},
        "speed_ft": 30,
        "immunities": ["Poison"],
        "resistances": ["Cold", "Slashing"],
        "vulnerabilities": ["Lightning", "Bludgeoning"],
        "active_debuffs": [],
        "tactical_ai": (
            "Lurks beneath the black reflective waters of the Echoing Subterranean Reservoir in the "
            "Pohatcong Labyrinth, guarding the runic chest containing the Resonator Tuning Prism."
        ),
        "actions": [
            {
                "name": "Reservoir Carapace Crush",
                "type": "melee_attack",
                "atk_bonus": 7,
                "save_dc": 14,
                "damage": "2d8+4 Bludgeoning",
                "effect": "Grapples target and drags them into waist-deep reservoir water."
            },
            {
                "name": "Mineral Geyser Spit",
                "type": "ranged_attack",
                "atk_bonus": 6,
                "save_dc": 14,
                "damage": "3d6 Cold/Acid",
                "effect": "Range 40 ft; knocks target off sunken stone pillars on a failed DC 14 STR save."
            }
        ],
        "phases": [],
        "harvestable_graft": "basalt_carapace_plating",
        "drops": [
            {"item": "Resonator Tuning Prism", "chance": 1.00, "grade": 3},
            {"item": "Hardened Chitin Plates", "chance": 0.80, "grade": 2}
        ],
        "xp_reward": 450,
        "col_reward": 600
    },

    "ringing_rocks_aeon_construct": {
        "id": "ringing_rocks_aeon_construct",
        "name": "Ringing Rocks Sonorous Aeon-Construct",
        "level": 23,
        "bracket": "Bracket 2 (Lv 15–35)",
        "category": "Cosmic Aeon-Shard / Modron Construct (PF2E & Planescape)",
        "size_category": "Large",
        "height_ft": 12.0,
        "height_formatted": "12\'0\"",
        "weight_lbs": 3400.0,
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "carrying_capacity_mult": 2.0,
        "zone_habitats": [
            "Ringing Rocks County Park (Upper Black Eddy, Bucks Co., PA)",
            "Sourland Mountain Roaring Rocks"
        ],
        "hp": 260,
        "max_hp": 260,
        "ac": 20,
        "dr_physical": 5,
        "break_gauge_max": 110,
        "stats": {"STR": 22, "DEX": 14, "CON": 21, "INT": 18, "WIS": 19, "CHA": 14},
        "speed_ft": 35,
        "immunities": ["Thunder", "Poison", "Psychic", "Petrified"],
        "resistances": ["Slashing", "Piercing"],
        "vulnerabilities": ["Chaos / Discordant Sonic Effects"],
        "active_debuffs": [],
        "tactical_ai": (
            "Geometric construct of floating olivine-diabase boulders that chime at harmonic frequencies "
            "when struck with a hammer. Amplifies acoustic energy across the 7-acre boulder field."
        ),
        "actions": [
            {
                "name": "Harmonic Boulder Orbit Slam",
                "type": "multiattack",
                "atk_bonus": 12,
                "save_dc": None,
                "damage": "2x (2d10+6 Bludgeoning + 2d6 Thunder)",
                "effect": "Two orbiting diabase stones smash into the target at 440 Hz resonance."
            },
            {
                "name": "Axiomatic Chime of Order",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 17,
                "damage": "6d8 Thunder/Force",
                "effect": "30-ft radius. Deals fixed average damage (42) on a failed DC 17 CON save or half on success."
            }
        ],
        "phases": [],
        "harvestable_graft": "leyline_conduit_spine",
        "drops": [
            {"item": "Sonorous Olivine Diabase Core", "chance": 0.85, "grade": 4},
            {"item": "440 Hz Harmonic Tuning Crystal", "chance": 0.70, "grade": 4}
        ],
        "xp_reward": 3000,
        "col_reward": 3450
    },

    "vulcan_prime_bessemer_titan": {
        "id": "vulcan_prime_bessemer_titan",
        "name": "BOSS: Vulcan-Prime, The Bessemer Converter Titan",
        "level": 34,
        "bracket": "Bracket 3 (Lv 30–60)",
        "category": "Foundry Megastructure Boss",
        "size_category": "Huge",
        "height_ft": 28.0,
        "height_formatted": "28\'0\"",
        "weight_lbs": 31000.0,
        "space_ft": 15.0,
        "reach_ft": 15.0,
        "carrying_capacity_mult": 4.0,
        "zone_habitats": [
            "Bethlehem Steel Five-Stack Blast Furnaces (Lehigh River, PA)",
            "Cornwall Iron Furnace Abyss"
        ],
        "hp": 480,
        "max_hp": 480,
        "ac": 21,
        "dr_physical": 7,
        "break_gauge_max": 150,
        "stats": {"STR": 27, "DEX": 10, "CON": 25, "INT": 12, "WIS": 14, "CHA": 15},
        "speed_ft": 35,
        "immunities": ["Fire", "Poison", "Psychic"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Cold", "Acid (Corrosive Slag-Shatter)"],
        "active_debuffs": [],
        "tactical_ai": (
            "The forge-lord of the Bethlehem Steel Stacks! Carries a 40-ton tipping Bessemer converter "
            "ladle on its back that pours rivers of 2,900°F molten steel down the furnace catwalks."
        ),
        "actions": [
            {
                "name": "Drop-Forge Ingot Tongs Crush",
                "type": "melee_attack",
                "atk_bonus": 15,
                "save_dc": 19,
                "damage": "4d10+8 Bludgeoning + 3d6 Fire",
                "effect": "Clamps target in red-hot crucible tongs (Grappled, 3d6 Fire/turn)."
            },
            {
                "name": "Bessemer Ladle Pour (Telegraph)",
                "type": "telegraphed_aoe",
                "atk_bonus": None,
                "save_dc": 19,
                "damage": "10d8 Fire",
                "effect": "Floods the lower foundry floor with molten steel; players must climb or grapple to upper catwalks!"
            }
        ],
        "phases": [
            {
                "phase": 1,
                "name": "Phase 1: Blast-Furnace Crucible (100%–50% HP)",
                "ac": 21,
                "dr_physical": 7,
                "effect": "Slag-crusted iron shell deflects non-armor-piercing blows."
            },
            {
                "phase": 2,
                "name": "Phase 2: White-Hot Bessemer Blow (50%–0% HP)",
                "ac": 19,
                "dr_physical": 4,
                "effect": "Injects compressed oxygen into its core, doubling fire damage and venting blinding sparks."
            }
        ],
        "harvestable_graft": "golem_hydraulic_arm",
        "drops": [
            {"item": "Vulcan-Prime Bessemer Heart-Ingot", "chance": 1.00, "grade": 5},
            {"item": "Golem Hydraulic Arm", "chance": 0.85, "grade": 5},
            {"item": "Refined Aether-Alloy", "chance": 1.00, "grade": 4}
        ],
        "xp_reward": 5500,
        "col_reward": 6500
    },

    "bannerman_ringwraith_nazgul": {
        "id": "bannerman_ringwraith_nazgul",
        "name": "Bannerman's Island Fell-Rider / Ulairi Wraith",
        "level": 56,
        "bracket": "Bracket 4 (Lv 55–85)",
        "category": "Undead / Ringwraith Specter (Tolkien / LotR)",
        "size_category": "Medium",
        "height_ft": 6.5,
        "height_formatted": "6\'6\"",
        "weight_lbs": 175.0,
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "carrying_capacity_mult": 1.0,
        "zone_habitats": [
            "Bannerman's Castle Arsenal (Pollepel Island, Hudson Highlands, NY)",
            "Concrete City Ruins (Nanticoke, PA)",
            "West Point Hudson Chain"
        ],
        "hp": 580,
        "max_hp": 580,
        "ac": 23,
        "dr_physical": 6,
        "break_gauge_max": 160,
        "stats": {"STR": 22, "DEX": 22, "CON": 22, "INT": 18, "WIS": 20, "CHA": 24},
        "speed_ft": 80,
        "immunities": ["Necrotic", "Poison", "Cold", "Frightened", "Charmed", "Exhaustion"],
        "resistances": ["Slashing", "Piercing", "Bludgeoning"],
        "vulnerabilities": ["Fire", "Radiant"],
        "active_debuffs": [],
        "tactical_ai": (
            "Hooded, crownless undead king mounted on a leathery-winged Fell-Beast circling the ruined "
            "Scottish-style ordnance castle on Pollepel Island! Projects the Black Breath of despair and "
            "strikes with a Morgul-knife whose shard works its way toward the victim's heart."
        ),
        "actions": [
            {
                "name": "Morgul-Blade & Pale Longsword Twin-Strike",
                "type": "multiattack",
                "atk_bonus": 18,
                "save_dc": 22,
                "damage": "3d10+6 Slashing + 4d8 Necrotic",
                "effect": "Target must pass DC 22 CON save or have a [Morgul-Shard] lodged in their wound (-10 Max HP per round until extracted by Doc Mercer or a DC 18 Medicine check)."
            },
            {
                "name": "Shriek of the Nine & Black Breath",
                "type": "aoe_save",
                "atk_bonus": None,
                "save_dc": 22,
                "damage": "6d8 Psychic + 4d8 Cold",
                "effect": "60-ft radius. Inflicts [The Black Breath] (Frightened and Slowed for 2 rounds; Earth Smartphone or campfire warmth grants Advantage)."
            }
        ],
        "phases": [],
        "harvestable_graft": "stalker_shadow_tendon",
        "drops": [
            {"item": "Morgul-Iron Hilt Shard", "chance": 0.85, "grade": 5},
            {"item": "Crown of the Unseen Wraith", "chance": 0.65, "grade": 5},
            {"item": "Stalker Shadow-Tendon", "chance": 0.75, "grade": 5}
        ],
        "xp_reward": 16000,
        "col_reward": 17500
    }
}

# Alias map so legacy or shorthand IDs resolve cleanly
MONSTER_ID_ALIASES = {
    "gilded_overlord": "gilded_spire_overlord",
    "silt_marrow": "silt_marrow_the_unhewn",
    "dire_wolf": "debug_corrupted_dire_wolf",
    "crystal_dire_wolf": "crystalline_dire_wolf",
    "rust_monster": "route_31_rust_monster",
    "gelatinous_cube": "pohatcong_gelatinous_cube",
    "phase_spider": "hacklebarney_phase_spider",
    "displacer_beast": "jenny_jump_displacer_beast",
    "beholder": "sterling_hill_beholder",
    "aboleth": "round_valley_aboleth",
    "leshen": "ricketts_glen_leshen",
    "malboro": "great_swamp_malboro",
    "tonberry": "lansford_master_tonberry",
    "rathalos": "hawk_mountain_rathalos",
    "zinogre": "edison_mine_zinogre",
    "wendigo": "high_point_wendigo",
    "bulette": "hickory_run_bulette",
    "linnorm": "sunfish_pond_crag_linnorm",
    "iron_giant": "bethlehem_iron_giant",
    "jabberwock": "jabberwock_of_ongs_hat",
    "jersey_devil": "pine_barrens_jersey_devil",
    "kraken": "blue_hole_undertow_kraken",
    "elder_brain": "brookhaven_elder_brain",
    "gleam_eyes": "manhattan_gleam_eyes",
    "skull_reaper": "picatinny_skull_reaper",
    "king_behemoth": "princeton_tokamak_behemoth",
    "nergigante": "limerick_nergigante",
    "rajang": "tmi_furious_rajang",
    "ignis_62": "centralia_seam_wyrm_ignis62",
    "balrog": "centralia_valaraukar_balrog",
    "system_enforcer": "level_99_system_enforcer"
}


# ==============================================================================
# SECTION 2: MUTABLE `active_debuffs` & COMBAT HELPER FUNCTIONS
# (`step_166.md` Part II/III — Permanent Dual-Tech AC & DR Shred Persistence)
# ==============================================================================

def resolve_monster_id(monster_id: str) -> str:
    """
    Resolves a monster_id, alias, or display name to its canonical key in ATLAS_BESTIARY.
    """
    if not monster_id:
        return "frenzy_boar"
    norm = str(monster_id).strip().lower().replace(" ", "_").replace("-", "_")
    if norm in ATLAS_BESTIARY:
        return norm
    if norm in MONSTER_ID_ALIASES:
        return MONSTER_ID_ALIASES[norm]
    # Substring match on keys or names
    for k, v in ATLAS_BESTIARY.items():
        if norm in k or k in norm or norm.replace("_", " ") in v.get("name", "").lower():
            return k
    return norm


def spawn_monster_instance(monster_id: str) -> dict:
    """
    Returns a fresh `copy.deepcopy` of the requested monster from `ATLAS_BESTIARY`
    initialized with a mutable `active_debuffs = []` list and live combat tracking fields
    so permanent Dual-Tech armor/DR shreds persist across combat rounds without mutating
    the master `ATLAS_BESTIARY` template.
    """
    canonical_id = resolve_monster_id(monster_id)
    if canonical_id not in ATLAS_BESTIARY:
        raise KeyError(f"Monster '{monster_id}' not found in ATLAS_BESTIARY.")

    instance = copy.deepcopy(ATLAS_BESTIARY[canonical_id])
    instance["active_debuffs"] = []
    instance["hp"] = instance.get("max_hp", instance.get("hp", 50))
    instance["current_hp"] = instance["hp"]
    instance["current_break"] = instance.get("break_gauge_max", 100)
    instance["is_staggered"] = False
    instance["base_ac"] = instance.get("ac", 12)
    instance["base_dr"] = instance.get("dr_physical", 0)
    instance["effective_ac"] = instance["base_ac"]
    instance["effective_dr"] = instance["base_dr"]
    return instance


def get_effective_enemy_defenses(enemy_instance: dict) -> dict:
    """
    Calculates and returns the enemy's live effective Armor Class (AC) and Physical
    Damage Reduction (DR) after applying all active debuffs in `enemy_instance["active_debuffs"]`.

    Specifically honors permanent Dual-Tech shreds (`step_166.md` Part II):
    - Banki + Dr. Alistair Thorne's *Corrosive Slag-Shatter*: permanently dissolves DR to 0
      (and applies any AC penalty).
    - Banki + Titus Sterling's *Foundry Hydraulic Overdrive*: permanently shreds AC by -4.
    - Ren Sasaki's *Collision Leak Scan*: applies -2 AC debuff.

    Also updates `enemy_instance["effective_ac"]` and `enemy_instance["effective_dr"]` in place.
    """
    if not isinstance(enemy_instance, dict):
        return {"effective_ac": 10, "effective_dr": 0, "active_debuffs": []}

    base_ac = int(enemy_instance.get("base_ac", enemy_instance.get("ac", 12)))
    base_dr = int(enemy_instance.get("base_dr", enemy_instance.get("dr_physical", 0)))
    debuffs = enemy_instance.setdefault("active_debuffs", [])

    total_ac_penalty = 0
    total_dr_penalty = 0
    dissolve_dr_to_zero = False

    for d in debuffs:
        if isinstance(d, dict):
            # Ignore expired temporary debuffs (duration_turns == 0); -1 means permanent!
            dur = d.get("duration_turns", -1)
            if dur == 0:
                continue
            total_ac_penalty += abs(int(d.get("ac_penalty", 0)))
            dr_pen = int(d.get("dr_penalty", 0))
            if d.get("dissolve_dr_to_zero", False) or abs(dr_pen) >= 99 or "corrosive slag" in d.get("name", "").lower():
                dissolve_dr_to_zero = True
            else:
                total_dr_penalty += abs(dr_pen)
        elif isinstance(d, str):
            d_low = d.lower()
            if "corrosive slag" in d_low or "dr to zero" in d_low or "0 dr" in d_low:
                dissolve_dr_to_zero = True
            if "hydraulic overdrive" in d_low or "-4 ac" in d_low:
                total_ac_penalty += 4

    effective_ac = max(5, base_ac - total_ac_penalty)
    if dissolve_dr_to_zero:
        effective_dr = 0
    else:
        effective_dr = max(0, base_dr - total_dr_penalty)

    enemy_instance["effective_ac"] = effective_ac
    enemy_instance["effective_dr"] = effective_dr

    return {
        "effective_ac": effective_ac,
        "effective_dr": effective_dr,
        "base_ac": base_ac,
        "base_dr": base_dr,
        "total_ac_penalty": total_ac_penalty,
        "total_dr_penalty": base_dr if dissolve_dr_to_zero else total_dr_penalty,
        "dr_dissolved_to_zero": dissolve_dr_to_zero,
        "active_debuffs": list(debuffs)
    }


def apply_enemy_debuff(
    enemy_instance: dict,
    debuff_name: str,
    ac_penalty: int = 0,
    dr_penalty: int = 0,
    duration_turns: int = -1,
    source: str = "Dual-Tech"
) -> dict:
    """
    Appends a debuff condition to `enemy_instance["active_debuffs"]` and recalculates
    effective AC and DR (`step_166.md` Part II/III).

    Parameters:
    - `enemy_instance`: Mutable monster dictionary (from `spawn_monster_instance`).
    - `debuff_name`: Name of the condition (e.g., `"Corrosive Slag-Shatter"`, `"Foundry Hydraulic Overdrive"`).
    - `ac_penalty`: Integer AC reduction (e.g., `4` or `-4` for -4 AC).
    - `dr_penalty`: Integer DR reduction (if `dr_penalty >= base_dr`, `dr_penalty >= 99`, or
      `"corrosive"` / `"slag-shatter"` is in `debuff_name` with `dr_penalty == 0`, dissolves DR to 0).
    - `duration_turns`: `-1` for permanent (persists for the entire encounter), or positive int for turn-limited.
    - `source`: Origin tag (default `"Dual-Tech"`).
    """
    if not isinstance(enemy_instance, dict):
        return {"success": False, "message": "Invalid enemy instance."}

    if "base_ac" not in enemy_instance:
        enemy_instance["base_ac"] = int(enemy_instance.get("ac", 12))
    if "base_dr" not in enemy_instance:
        enemy_instance["base_dr"] = int(enemy_instance.get("dr_physical", 0))

    debuffs = enemy_instance.setdefault("active_debuffs", [])
    clean_name = str(debuff_name).strip()
    name_low = clean_name.lower()

    # Automatic canonical Dual-Tech detection if caller passes shorthand
    dissolve_dr = False
    if "corrosive" in name_low or "slag-shatter" in name_low or "slag_shatter" in name_low:
        dissolve_dr = True
        if dr_penalty == 0:
            dr_penalty = enemy_instance["base_dr"]
    if ("hydraulic overdrive" in name_low or "foundry hydraulic" in name_low) and ac_penalty == 0:
        ac_penalty = 4

    debuff_entry = {
        "name": clean_name,
        "ac_penalty": abs(int(ac_penalty)),
        "dr_penalty": abs(int(dr_penalty)),
        "dissolve_dr_to_zero": dissolve_dr or (abs(int(dr_penalty)) >= enemy_instance["base_dr"] and enemy_instance["base_dr"] > 0),
        "duration_turns": int(duration_turns),
        "permanent": (int(duration_turns) < 0),
        "source": str(source)
    }

    # Update existing debuff from same name+source or append
    updated_existing = False
    for existing in debuffs:
        if isinstance(existing, dict) and existing.get("name", "").lower() == name_low and existing.get("source") == source:
            existing["ac_penalty"] = max(existing.get("ac_penalty", 0), debuff_entry["ac_penalty"])
            existing["dr_penalty"] = max(existing.get("dr_penalty", 0), debuff_entry["dr_penalty"])
            existing["dissolve_dr_to_zero"] = existing.get("dissolve_dr_to_zero", False) or debuff_entry["dissolve_dr_to_zero"]
            existing["duration_turns"] = duration_turns
            existing["permanent"] = (int(duration_turns) < 0)
            updated_existing = True
            break

    if not updated_existing:
        debuffs.append(debuff_entry)

    defenses = get_effective_enemy_defenses(enemy_instance)
    dur_label = "PERMANENT" if int(duration_turns) < 0 else f"{duration_turns} turns"
    log = (
        f"[ENEMY DEBUFF APPLIED ({source}): '{clean_name}' ({dur_label}) on {enemy_instance.get('name', 'Enemy')}! "
        f"Effective AC: {defenses['base_ac']} -> {defenses['effective_ac']} | "
        f"Effective DR: {defenses['base_dr']} -> {defenses['effective_dr']}]"
    )

    return {
        "success": True,
        "enemy_name": enemy_instance.get("name", "Enemy"),
        "debuff": debuff_entry,
        "effective_ac": defenses["effective_ac"],
        "effective_dr": defenses["effective_dr"],
        "active_debuffs": defenses["active_debuffs"],
        "log": log
    }


def tick_enemy_debuffs(enemy_instance: dict) -> dict:
    """
    Advances turn timers on temporary debuffs attached to `enemy_instance`.
    Permanent debuffs (`duration_turns == -1`) never expire and remain active!
    """
    if not isinstance(enemy_instance, dict):
        return {"effective_ac": 10, "effective_dr": 0, "active_debuffs": [], "expired": []}

    debuffs = enemy_instance.get("active_debuffs", [])
    kept = []
    expired = []

    for d in debuffs:
        if isinstance(d, dict):
            dur = int(d.get("duration_turns", -1))
            if dur < 0:
                # Permanent debuff (e.g., Dual-Tech shred) persists indefinitely
                kept.append(d)
            elif dur > 1:
                d["duration_turns"] = dur - 1
                kept.append(d)
            else:
                expired.append(d.get("name", "Debuff"))
        else:
            kept.append(d)

    enemy_instance["active_debuffs"] = kept
    defenses = get_effective_enemy_defenses(enemy_instance)
    defenses["expired"] = expired
    return defenses


def get_monsters_by_bracket(bracket_query: str) -> list:
    """
    Returns all monster stat blocks matching a bracket number or string (e.g., 1, "Bracket 1", "Lv 1–15").
    """
    q = str(bracket_query).strip().lower()
    if q in ("1", "2", "3", "4", "5"):
        q = f"bracket {q}"
    return [
        copy.deepcopy(m)
        for m in ATLAS_BESTIARY.values()
        if q in m.get("bracket", "").lower()
    ]


def get_monsters_by_zone(zone_query: str) -> list:
    """
    Returns all monster stat blocks whose `zone_habitats` match `zone_query`.
    """
    q = str(zone_query).strip().lower()
    results = []
    for m in ATLAS_BESTIARY.values():
        if any(q in hab.lower() for hab in m.get("zone_habitats", [])):
            results.append(copy.deepcopy(m))
    return results


def get_monsters_by_level_range(min_level: int = 1, max_level: int = 99) -> list:
    """
    Returns all monster stat blocks within `[min_level, max_level]`, sorted by level ascending.
    """
    matches = [
        copy.deepcopy(m)
        for m in ATLAS_BESTIARY.values()
        if min_level <= int(m.get("level", 1)) <= max_level
    ]
    matches.sort(key=lambda x: (x.get("level", 1), x.get("name", "")))
    return matches
