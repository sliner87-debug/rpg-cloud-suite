"""
Equipment, Crafting, Smithing (+1 to +50), Alchemy & Bio-Mechanical Grafting Expansion
For The Fractured Overlay (SAO TTRPG V2 Master Expansion - Section 5).

Fills the Equipment Tier Void across Grades 1 to 4 (85+ standardized items + 15 Runic Socket Gems),
provides 30 Field Smithing Recipes, the +1 to +50 Lisbeth Enhancement Matrix,
35 Alchemy & Campfire Culinary Recipes, and 25 Canonical Bio-Mechanical & Monster Grafts.

CRITICAL WORLD RULE: Zero gunpowder or lead! All ranged firearms strictly utilize mana-crystal
cartridges, arcane lock mechanisms, magnetic ley-rails, and condensed elemental charges.
"""

import copy
import math
import random


# ==============================================================================
# 1. EQUIPMENT COMPENDIUM (91 STANDARDIZED ITEMS ACROSS GRADES 1-4 + GEMS)
# ==============================================================================
# Socket Rules: Grade 1 = 0 sockets, Grade 2 = 1 socket, Grade 3 = 2 sockets, Grade 4 = 3 sockets.

EQUIPMENT_COMPENDIUM = {
    # --------------------------------------------------------------------------
    # A. MELEE WEAPONS (24 Items across Grades 1-4: 6 Archetypes x 4 Grades)
    # Archetypes: One-Handed Axes, Trench Hammers, Heavy Greatswords,
    #             Twin Daggers, Spears/Halberds, Sanctified Flails
    # --------------------------------------------------------------------------
    "melee_weapons": [
        # --- ONE-HANDED AXES (Grades 1-4) ---
        {
            "id": "axe_gr1_iron_spade_hatchet",
            "name": "Oxford Iron-Spade Cleaver",
            "category": "One-Handed Axes",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 60,
            "max_durability": 60,
            "weight_lbs": 4.2,
            "runic_sockets": 0,
            "col_value": 120,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Hewing Balance: +1 flat slashing damage against unarmored targets and timber barricades.",
            "repair_material": "Scrap Iron Plate",
            "desc": "A heavy pig-iron forestry hatchet forged in the surface kilns of Oxford Furnace, balanced for hacking brush and crawler limbs."
        },
        {
            "id": "axe_gr2_pohatcong_bearded_axe",
            "name": "Pohatcong Runic Bearded Axe",
            "category": "One-Handed Axes",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 95,
            "max_durability": 95,
            "weight_lbs": 4.5,
            "runic_sockets": 1,
            "col_value": 450,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Shield-Hook Beard: Grants +2 to Disarm or Trip attempts; inflicts [Bleed 2] on critical hits.",
            "repair_material": "Refined Warren Pig-Iron",
            "desc": "Etched with low-current sapphire conduction grooves along the bearded lower fluke to shear through chitin joints."
        },
        {
            "id": "axe_gr3_musconetcong_hydroshear",
            "name": "Musconetcong Hydro-Shear Broadaxe",
            "category": "One-Handed Axes",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 140,
            "max_durability": 140,
            "weight_lbs": 4.8,
            "runic_sockets": 2,
            "col_value": 1350,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Pressurized Aether Edge: Deals +1d4 cold/slashing damage and ignores 2 points of physical Damage Reduction.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Tempered in the frigid mana-siphon races of the Musconetcong gorge; its crescent edge hums with hydraulic tension."
        },
        {
            "id": "axe_gr4_bethlehem_bessemer_reaver",
            "name": "Bethlehem Bessemer Thermite-Reaver",
            "category": "One-Handed Axes",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 200,
            "max_durability": 200,
            "weight_lbs": 5.2,
            "runic_sockets": 3,
            "col_value": 3800,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Bessemer Slag-Bite: Deals +1d6 fire damage and shreds target AC by -1 per consecutive hit (stacks up to -3).",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "An industrial masterwork salvaged from the Lehigh blast furnaces, housing a glowing geothermal core inside itspoll."
        },

        # --- TRENCH HAMMERS (Grades 1-4) ---
        {
            "id": "hammer_gr1_dlw_rail_maul",
            "name": "DL&W Rail-Spike Trench Maul",
            "category": "Trench Hammers",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 70,
            "max_durability": 70,
            "weight_lbs": 6.0,
            "runic_sockets": 0,
            "col_value": 130,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": " Armor-Cracker: Ignores 1 point of target AC on heavy carapace or construct targets.",
            "repair_material": "Scrap Iron Plate",
            "desc": "A railroad spike-driver welded to a reinforced ash haft with a rear pry-beak for cracking shale golems."
        },
        {
            "id": "hammer_gr2_cornish_acoustic_mallet",
            "name": "Cornish Brass-Pipe Resonance Hammer",
            "category": "Trench Hammers",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 105,
            "max_durability": 105,
            "weight_lbs": 6.4,
            "runic_sockets": 1,
            "col_value": 480,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "440 Hz Bell-Shock: Critical hits emit a subsonic organ chime that inflicts [Deafened] and [Staggered] for 1 turn.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "Built from thick-walled harmonic brass organ chambers salvaged from the Washington Borough Cornish factory ruins."
        },
        {
            "id": "hammer_gr3_andover_pneumatic_pick",
            "name": "Andover Pneumatic Pile-Hammer",
            "category": "Trench Hammers",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 155,
            "max_durability": 155,
            "weight_lbs": 6.8,
            "runic_sockets": 2,
            "col_value": 1450,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Piston Back-Pick: On hit, vent steam to drive the rear raven-bill for +1d6 piercing and DC 14 STR save vs Prone.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "A Waterloo artificer trench hammer fitted with a spring-compressed aether cylinder that fires on impact."
        },
        {
            "id": "hammer_gr4_edison_magnetite_crusher",
            "name": "Edison Ogden-Core Grav-Hammer",
            "category": "Trench Hammers",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 220,
            "max_durability": 220,
            "weight_lbs": 7.5,
            "runic_sockets": 3,
            "col_value": 4100,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Electromagnetic Crush: Deals +1d8 lightning/bludgeoning damage; double damage against Golems and Construct shields.",
            "repair_material": "Ogden Magnetite Lodestone",
            "desc": "Forged from dense Sparta Mountain electromagnetic ore separators; swings with the localized pull of a collapsing dynamo."
        },

        # --- HEAVY GREATSWORDS (Grades 1-4) ---
        {
            "id": "gsword_gr1_highway_leaf_claymore",
            "name": "Route 31 Leaf-Spring Claymore",
            "category": "Heavy Greatswords",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 65,
            "max_durability": 65,
            "weight_lbs": 8.0,
            "runic_sockets": 0,
            "col_value": 150,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Momentum Sweep: Cleaves into an adjacent secondary enemy for 1d4 slashing damage on a roll of 18+.",
            "repair_material": "Scrap Iron Plate",
            "desc": "Ground from a heavy freight-truck suspension spring temper-quenched in oil and wrapped in braided leather wire."
        },
        {
            "id": "gsword_gr2_kittatinny_ridge_zweihander",
            "name": "Kittatinny Quartz-Edge Zweihander",
            "category": "Heavy Greatswords",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 8.5,
            "runic_sockets": 1,
            "col_value": 520,
            "damage_dice": "2d6+2",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Shawangunk Serration: Parrying melee attacks chips attacker weapon durability and grants +1 AC in defensive stance.",
            "repair_material": "Shawangunk Quartz-Steel",
            "desc": "A five-foot vanguard blade inlaid with piezoelectric quartz ridges from the Delaware Water Gap."
        },
        {
            "id": "gsword_gr3_highlands_gneiss_executioner",
            "name": "Reading Prong Runic Executioner",
            "category": "Heavy Greatswords",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 150,
            "max_durability": 150,
            "weight_lbs": 9.0,
            "runic_sockets": 2,
            "col_value": 1600,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Overweight Guillotine: Deals +1d8 bonus damage against targets with active [Staggered] or [Prone] debuffs.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "A square-tipped executioner greatsword engraved with Vanguard Coalition siege runes that glow amber during a swing."
        },
        {
            "id": "gsword_gr4_vulcan_crucible_greatsword",
            "name": "Lehigh Crucible Plasma-Vein Greatsword",
            "category": "Heavy Greatswords",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 210,
            "max_durability": 210,
            "weight_lbs": 9.5,
            "runic_sockets": 3,
            "col_value": 4400,
            "damage_dice": "3d6",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Molten Fuller: Attacks deal +1d8 radiant-fire damage and cauterize enemy regeneration for 2 turns.",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "A colossal two-handed blade with a hollow quartz fuller channeling white-hot liquid aether from hilt to point."
        },

        # --- TWIN DAGGERS (Grades 1-4) ---
        {
            "id": "dagger_gr1_shale_shard_shivs",
            "name": "Martinsburg Shale-Tooth Twin Shivs",
            "category": "Twin Daggers",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 50,
            "max_durability": 50,
            "weight_lbs": 1.8,
            "runic_sockets": 0,
            "col_value": 110,
            "damage_dice": "2d4",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Paired Flurry: Grants +1 to hit when attacking from flank or stealth.",
            "repair_material": "Hardened Chitin Plates",
            "desc": "Matched reverse-grip daggers knapped from resin-hardened slate and reinforced with scavenger steel tangs."
        },
        {
            "id": "dagger_gr2_stalker_fang_dirks",
            "name": "Pohatcong Stalker-Fang Kris Pair",
            "category": "Twin Daggers",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 85,
            "max_durability": 85,
            "weight_lbs": 2.0,
            "runic_sockets": 1,
            "col_value": 440,
            "damage_dice": "2d4+2",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Venom Capillary: Inflicts 1d4 poison damage per turn for 2 turns on targets failing a DC 13 CON save.",
            "repair_material": "Mutated Sinew Cord",
            "desc": "Hollow-fluted twin daggers carved from alpha stalker fangs that feed harvested toxin directly into punctures."
        },
        {
            "id": "dagger_gr3_shades_phantom_stilletos",
            "name": "Shades-of-Death Mist-Weaver Stilettos",
            "category": "Twin Daggers",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 125,
            "max_durability": 125,
            "weight_lbs": 2.0,
            "runic_sockets": 2,
            "col_value": 1380,
            "damage_dice": "2d6",
            "ac_bonus": 1,
            "atk_bonus": 2,
            "special_effect": "Phase-Step Parry: +1 AC while dual-wielding; critical hits allow a free 10ft teleport behind the target.",
            "repair_material": "Ghost-Lake Ectoplasmic Alloy",
            "desc": "Forged by Jenny Jump outlaws in the Runic Mist; the triangular blades flicker in and out of optical visibility."
        },
        {
            "id": "dagger_gr4_blood_shroud_nightfangs",
            "name": "Scotts Fault Obsidian Night-Fangs",
            "category": "Twin Daggers",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 175,
            "max_durability": 175,
            "weight_lbs": 2.2,
            "runic_sockets": 3,
            "col_value": 3950,
            "damage_dice": "2d8",
            "ac_bonus": 1,
            "atk_bonus": 3,
            "special_effect": "Arterial Glitch: Expands Critical Threat range to 18-20; backstabs bypass 50% of target AC bonus from armor.",
            "repair_material": "Glitch-Fault Obsidian",
            "desc": "Signature twin assassin blades of the Blood Shroud inner circle, honed to a monomolecular dimensional edge."
        },

        # --- SPEARS / HALBERDS (Grades 1-4) ---
        {
            "id": "polearm_gr1_canal_boathook_pike",
            "name": "Morris Canal Lock-Keeper Halberd",
            "category": "Spears/Halberds",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 65,
            "max_durability": 65,
            "weight_lbs": 5.5,
            "runic_sockets": 0,
            "col_value": 125,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "10ft Reach & Pull: Can strike from 10ft; hook fluke grants Advantage on checks to pull mounted or flying foes.",
            "repair_material": "Scrap Iron Plate",
            "desc": "A heavy iron canal-barge pike reinforced with a cleaving axe-blade for keeping submerged predators at bay."
        },
        {
            "id": "polearm_gr2_belvidere_warden_glaive",
            "name": "Belvidere Confluence Warden Glaive",
            "category": "Spears/Halberds",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 5.8,
            "runic_sockets": 1,
            "col_value": 470,
            "damage_dice": "1d10+2",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Sentinel Brace: Enemies entering your 10ft reach provoke an immediate Reaction strike at +2 damage.",
            "repair_material": "Refined Warren Pig-Iron",
            "desc": "Standard-issue polearm of the Western Wardens guarding the Pequest-Delaware bridgeheads."
        },
        {
            "id": "polearm_gr3_water_gap_storm_lance",
            "name": "Tammany Crest Lightning-Halberd",
            "category": "Spears/Halberds",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 145,
            "max_durability": 145,
            "weight_lbs": 6.2,
            "runic_sockets": 2,
            "col_value": 1500,
            "damage_dice": "2d6+2",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Gorge Updraft Arc: Deals +1d6 lightning damage and grounds flying creatures on a failed DC 15 STR save.",
            "repair_material": "Storm-Roc Conductive Feather",
            "desc": "Crowned with a copper-iridium lightning rod tip that harvests ambient static from the Delaware Water Gap winds."
        },
        {
            "id": "polearm_gr4_picatinny_kinetic_partisan",
            "name": "Picatinny Gyro-Kinetic Partisan",
            "category": "Spears/Halberds",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 205,
            "max_durability": 205,
            "weight_lbs": 6.6,
            "runic_sockets": 3,
            "col_value": 4200,
            "damage_dice": "2d8+2",
            "ac_bonus": 1,
            "atk_bonus": 3,
            "special_effect": "Spiral Impale: Pierces all enemies in a 15ft line; reduces struck targets' movement speed by 50% for 2 turns.",
            "repair_material": "Picatinny Ordnance Titanium",
            "desc": "An experimental MageTech polearm whose tungsten-aether spearhead spins at 6,000 RPM on magnetic bearings."
        },

        # --- SANCTIFIED FLAILS (Grades 1-4) ---
        {
            "id": "flail_gr1_chapel_thurible_flail",
            "name": "St. Luke's Iron-Thurible Censer Flail",
            "category": "Sanctified Flails",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 60,
            "max_durability": 60,
            "weight_lbs": 4.8,
            "runic_sockets": 0,
            "col_value": 135,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Wrap-Around Strike: Ignores enemy Shield AC bonuses; deals +2 radiant damage to Undead.",
            "repair_material": "Scrap Iron Plate",
            "desc": "A heavy cast-iron church censer swung on a consecrated link chain, burning dried sage and aether-salts."
        },
        {
            "id": "flail_gr2_centenary_silver_scourge",
            "name": "Centenary Collegium Silvered Flail",
            "category": "Sanctified Flails",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 95,
            "max_durability": 95,
            "weight_lbs": 5.0,
            "runic_sockets": 1,
            "col_value": 490,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Hallowed Chime: Deals +1d4 radiant damage and grants nearby allies within 10ft +1 to saving throws vs Fear.",
            "repair_material": "Silvered Ley-Wire",
            "desc": "Forged by Hackettstown Spire Templars with three flanged silver bells that ring out purifying intervals on impact."
        },
        {
            "id": "flail_gr3_moravian_sunburst_morningstar",
            "name": "Bethlehem Moravian Sunburst Flail",
            "category": "Sanctified Flails",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 140,
            "max_durability": 140,
            "weight_lbs": 5.4,
            "runic_sockets": 2,
            "col_value": 1520,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "26-Point Star-Flare: Deals +1d6 radiant damage; critical hits Blind the target for 1 turn and restore 5 Devotion.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Modeled after the 26-point Moravian Star of Bethlehem, its crystalline core blazes with concentrated solar grace."
        },
        {
            "id": "flail_gr4_archon_judgment_meteor",
            "name": "Spire-Archon's Judgment Meteor-Flail",
            "category": "Sanctified Flails",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 195,
            "max_durability": 195,
            "weight_lbs": 5.8,
            "runic_sockets": 3,
            "col_value": 4050,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Sanctified Judgement: Deals +1d8 radiant damage and heals the lowest-HP party member within 15ft for 50% of radiant damage dealt.",
            "repair_material": "Sanctified Orichalcum Link",
            "desc": "A relic-grade templar flail tethered by pure hard-light chains, housing a miniature white-dwarf mana star."
        }
    ],

    # --------------------------------------------------------------------------
    # B. RANGED & MAGETECH FIREARMS (20 Items across Grades 1-4)
    # STRICT ZERO-GUNPOWDER / ZERO-LEAD RULE: All firearms use mana-crystal
    # cartridges, arcane lock mechanisms, magnetic ley-rails, and elemental charges.
    # Archetypes: Compound/Recurve Bows (4), Heavy Arbalests (4),
    #             Runic Stun-Pistols (4), Aether-Caster Carbines (4),
    #             Ley-Rail Sniper Rifles & Focusing Wands/Kinetic Staves (4)
    # --------------------------------------------------------------------------
    "ranged_and_magetech_firearms": [
        # --- COMPOUND / RECURVE BOWS (Grades 1-4) ---
        {
            "id": "bow_gr1_paulinskill_recurve",
            "name": "Paulinskill Ash-Limb Recurve Bow",
            "category": "Compound/Recurve Bows",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 55,
            "max_durability": 55,
            "weight_lbs": 2.8,
            "runic_sockets": 0,
            "col_value": 115,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Silent Draw: Firing from Stealth imposes no acoustic penalty (-0 to remain concealed).",
            "repair_material": "Mutated Sinew Cord",
            "desc": "A laminated ash and fiberglass recurve bow strung with waxed beast-sinew for silent woodland hunting."
        },
        {
            "id": "bow_gr2_black_river_compound",
            "name": "Hacklebarney Iron-Bark Cam Bow",
            "category": "Compound/Recurve Bows",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 90,
            "max_durability": 90,
            "weight_lbs": 3.2,
            "runic_sockets": 1,
            "col_value": 460,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Eccentric Pulley Let-Off: Allows adding both DEX and half STR modifier to ranged arrow damage.",
            "repair_material": "Iron-Bark Heartwood",
            "desc": "Carved from petrified Black River Gorge iron-bark with twin brass pulley cams that store immense kinetic draw."
        },
        {
            "id": "bow_gr3_sunfish_storm_greatbow",
            "name": "Sunfish Pond Galesong Greatbow",
            "category": "Compound/Recurve Bows",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 135,
            "max_durability": 135,
            "weight_lbs": 3.5,
            "runic_sockets": 2,
            "col_value": 1420,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Wind-Guided Shaft: Ignores Runic Mist and high-wind ranged attack penalties; arrows deal +1d4 lightning damage.",
            "repair_material": "Storm-Roc Conductive Feather",
            "desc": "Strung with silvered ley-wire that hums in harmony with Kittatinny ridge updrafts, accelerating arrows into bolts of static."
        },
        {
            "id": "bow_gr4_pine_barrens_glitch_longbow",
            "name": "Sylvan Glitch-Weave Astral Longbow",
            "category": "Compound/Recurve Bows",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 190,
            "max_durability": 190,
            "weight_lbs": 3.0,
            "runic_sockets": 3,
            "col_value": 3900,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Phantom Arrow Split: Conjures pure hard-light mana arrows (zero ammo weight) that split mid-flight to hit 2 targets.",
            "repair_material": "Glitch-Fey Amber Resin",
            "desc": "A living fey-tech bow from the southern Pine Barrens that materializes glowing emerald mana-shafts when drawn."
        },

        # --- HEAVY ARBALESTS (Grades 1-4) ---
        {
            "id": "arbalest_gr1_winch_crossbow",
            "name": "Port Colden Winch-Cranked Arbalest",
            "category": "Heavy Arbalests",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 65,
            "max_durability": 65,
            "weight_lbs": 6.5,
            "runic_sockets": 0,
            "col_value": 140,
            "damage_dice": "1d10",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Armor-Piercing Quarrel: Ignores 2 points of physical Damage Reduction at ranges under 40ft.",
            "repair_material": "Carbon Line Spools",
            "desc": "A heavy canal-guard crossbow with a ratcheting steel prod that launches quartz-tipped iron quarrels."
        },
        {
            "id": "arbalest_gr2_spruce_run_harpooner",
            "name": "Spruce Run Tether-Harpoon Arbalest",
            "category": "Heavy Arbalests",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 7.0,
            "runic_sockets": 1,
            "col_value": 510,
            "damage_dice": "1d12",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Reel-Winch Pin: Target must pass DC 14 STR save or be [Tethered] within 30ft and pulled 10ft closer.",
            "repair_material": "Carbon Line Spools",
            "desc": "Outfitted with a pressurized braided-cable drum below the stock for reeling in aquatic aberrations."
        },
        {
            "id": "arbalest_gr3_round_valley_siege_bow",
            "name": "Round Valley Hydro-Tension Arbalest",
            "category": "Heavy Arbalests",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 145,
            "max_durability": 145,
            "weight_lbs": 7.6,
            "runic_sockets": 2,
            "col_value": 1550,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Crystalline Stake-Driver: Critical hits pin target to walls/floors (0 Movement for 1 turn) and deal +1d6 force damage.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Uses twin compressed-mana torsion cylinders instead of bow limbs to hurl solid quartz-core stakes."
        },
        {
            "id": "arbalest_gr4_deepforged_repeater_ballista",
            "name": "Hibernia Deepforged Rotary-Arbalest",
            "category": "Heavy Arbalests",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 210,
            "max_durability": 210,
            "weight_lbs": 8.4,
            "runic_sockets": 3,
            "col_value": 4150,
            "damage_dice": "3d6",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Clockwork Drum Salvo: Fires a 3-bolt burst per action; ignores 4 points of target AC from heavy plating.",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "A dwarven-engineered clockwork arbalest fed by a top-mounted rotary drum of rune-etched tungsten quarrels."
        },

        # --- RUNIC STUN-PISTOLS (Grades 1-4 — Zero Gunpowder/Lead) ---
        {
            "id": "pistol_gr1_jury_rigged_arc_stunner",
            "name": "Scavenged Arc-Lock Stun-Pistol",
            "category": "Runic Stun-Pistols",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 50,
            "max_durability": 50,
            "weight_lbs": 2.2,
            "runic_sockets": 0,
            "col_value": 130,
            "damage_dice": "1d6",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Voltaic Jolt: Fires a condensed static-mana charge; on a natural 19-20, target is [Staggered] for 1 turn.",
            "repair_material": "Corroded Micro-Capacitor",
            "desc": "A sidearm powered by a slot-loaded quartz mana-capacitor and brass induction coils. Fires crackling blue arc bolts—zero chemical propellant."
        },
        {
            "id": "pistol_gr2_washington_warden_caster",
            "name": "Washington Militia Rune-Lock Sidearm",
            "category": "Runic Stun-Pistols",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 85,
            "max_durability": 85,
            "weight_lbs": 2.4,
            "runic_sockets": 1,
            "col_value": 480,
            "damage_dice": "1d8+1",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Arcane Wheel-Lock: Can toggle between Non-Lethal Paralysis Bolt (DC 13 CON vs Stun) and Piercing Force Bolt.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "Standard sidearm of Quartermaster Vane's barony watch; uses a revolving cylinder of six rechargeable mana-crystal vials."
        },
        {
            "id": "pistol_gr3_clinton_flux_duelist",
            "name": "Clinton Red-Mill Flux-Caster Pistol",
            "category": "Runic Stun-Pistols",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 130,
            "max_durability": 130,
            "weight_lbs": 2.5,
            "runic_sockets": 2,
            "col_value": 1480,
            "damage_dice": "2d6",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Overcharge Prism: Spend 10 combat resource to fire a twin-linked elemental plasma beam dealing +1d6 lightning damage.",
            "repair_material": "Refined Aether-Flux Vial",
            "desc": "An ornate brass-and-mahogany dueling caster whose focusing barrel houses a spinning almandine garnet lens."
        },
        {
            "id": "pistol_gr4_Franklin_uv_disruptor",
            "name": "Franklin Fluorescent UV-Pulse Sidearm",
            "category": "Runic Stun-Pistols",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 185,
            "max_durability": 185,
            "weight_lbs": 2.6,
            "runic_sockets": 3,
            "col_value": 3950,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Shortwave Ionization: Reveals invisible/phased targets on hit and inflicts [Ionized] (-2 AC and -2 saving throws for 2 turns).",
            "repair_material": "Sterling Hill Willemite Core",
            "desc": "Chambered with a high-purity UV-fluorescent willemite crystal that discharges blinding violet shortwave radiation bolts."
        },

        # --- AETHER-CASTER CARBINES (Grades 1-4 — Zero Gunpowder/Lead) ---
        {
            "id": "carbine_gr1_scavenger_coil_carbine",
            "name": "Scrap-Copper Induction Coil-Carbine",
            "category": "Aether-Caster Carbines",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 60,
            "max_durability": 60,
            "weight_lbs": 5.5,
            "runic_sockets": 0,
            "col_value": 145,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Mana-Cell Magazine: Fires condensed kinetic-aether darts up to 80ft with zero ballistic drop.",
            "repair_material": "Frayed Copper Wiring",
            "desc": "A breach-loading MageTech carbine wrapped in copper solenoid windings that project compressed mana bolts."
        },
        {
            "id": "carbine_gr2_vanguard_aether_lock",
            "name": "Vanguard Mk.II Aether-Lock Carbine",
            "category": "Aether-Caster Carbines",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 95,
            "max_durability": 95,
            "weight_lbs": 5.8,
            "runic_sockets": 1,
            "col_value": 530,
            "damage_dice": "1d10+1",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Rotary Crystal Dial: Switch damage type between Force, Lightning, or Fire as a free action before firing.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "Featuring a thumb-operated brass crystal selector dial and glowing sapphire sight rails—identical to the wireframe model Ren designed."
        },
        {
            "id": "carbine_gr3_merrill_siphon_repeater",
            "name": "Merrill Creek Hydro-Siphon Repeater",
            "category": "Aether-Caster Carbines",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 140,
            "max_durability": 140,
            "weight_lbs": 6.0,
            "runic_sockets": 2,
            "col_value": 1580,
            "damage_dice": "2d6+2",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Cooling Jacket Cycling: Firing two consecutive rounds at the same target grants +1d6 bonus cold-aether damage.",
            "repair_material": "Refined Aether-Flux Vial",
            "desc": "Cooled by a pressurized heavy-water sleeve around its quartz acceleration barrel, allowing sustained rapid-pulse fire."
        },
        {
            "id": "carbine_gr4_yards_creek_chrono_carbine",
            "name": "Yards Creek Chrono-Pulse Carbine",
            "category": "Aether-Caster Carbines",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 200,
            "max_durability": 200,
            "weight_lbs": 6.2,
            "runic_sockets": 3,
            "col_value": 4300,
            "damage_dice": "2d8+2",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Phase-Delayed Salvo: Bolts warp across spatial seams, ignoring half and three-quarters cover and slowing targets by -10ft.",
            "repair_material": "Chrono-Turbine Shard",
            "desc": "Powered by an anomalous temporal-aether core from the Kittatinny pumped-storage rift; its bolts arrive half a second before the trigger click."
        },

        # --- LEY-RAIL SNIPER RIFLES, FOCUSING WANDS & KINETIC STAVES (Grades 1-4) ---
        {
            "id": "focus_gr1_canal_conduit_wand",
            "name": "Copper-Wound Quartz Focusing Wand",
            "category": "Focusing Wands & Kinetic Staves",
            "slot": "main_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 55,
            "max_durability": 55,
            "weight_lbs": 1.5,
            "runic_sockets": 0,
            "col_value": 120,
            "damage_dice": "1d8",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Spell Channeler: +1 to Spell Attack rolls; ranged arcane bolts cost 1 less Flux/Mana.",
            "repair_material": "Frayed Copper Wiring",
            "desc": "A 14-inch insulator rod from a DL&W telegraph pole tipped with a raw Herkimer-style quartz prism."
        },
        {
            "id": "focus_gr2_ringing_rocks_kinetic_staff",
            "name": "Ringing Rocks Diabase Kinetic Staff",
            "category": "Focusing Wands & Kinetic Staves",
            "slot": "main_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 95,
            "max_durability": 95,
            "weight_lbs": 4.5,
            "runic_sockets": 1,
            "col_value": 500,
            "damage_dice": "1d10",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "special_effect": "Sonorous Repulsion: +1 AC in melee; spell hits emit a 440 Hz shockwave dealing +1d4 thunder damage.",
            "repair_material": "Sonorous Diabase Core",
            "desc": "Shod with resonant olivine-diabase rings from Bucks County that chime like forged bronze when channeling aether."
        },
        {
            "id": "rifle_gr3_waterloo_ley_rail_longgun",
            "name": "Waterloo Magnetic Ley-Rail Long-Rifle",
            "category": "Ley-Rail Sniper Rifles",
            "slot": "main_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 145,
            "max_durability": 145,
            "weight_lbs": 8.2,
            "runic_sockets": 2,
            "col_value": 1650,
            "damage_dice": "2d8",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "special_effect": "Hyper-Velocity Sliver: 250ft range; accelerates a crystallized mana needle along twin magnetic rails, ignoring 3 DR.",
            "repair_material": "Ogden Magnetite Lodestone",
            "desc": "A long-barreled arcane rail-rifle using sequential electromagnetic rune-rings instead of chemical propellant."
        },
        {
            "id": "rifle_gr4_picatinny_helios_rail_lance",
            "name": "Picatinny 'Helios-IX' Sovereign Ley-Rail Rifle",
            "category": "Ley-Rail Sniper Rifles",
            "slot": "main_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 205,
            "max_durability": 205,
            "weight_lbs": 8.8,
            "runic_sockets": 3,
            "col_value": 4500,
            "damage_dice": "3d8",
            "ac_bonus": 0,
            "atk_bonus": 3,
            "special_effect": "Line-of-Sight Singularity: Pierces through up to 2 targets and light masonry; critical hits deal +2d8 force/lightning damage.",
            "repair_material": "Picatinny Ordnance Titanium",
            "desc": "An apex MageTech anti-materiel ley-rail rifle developed in the Rockaway Gorge arsenal vaults, powered by a twin-core mana reactor."
        }
    ],

    # --------------------------------------------------------------------------
    # C. ARMOR & APPAREL (20 Items across Grades 1-4: 4 Weight Tiers x 5 Items)
    # Categories: Cloth Aether-Weaves (5), Light Chitin/Leather (5),
    #             Medium Brigandine/Hauberks (5), Heavy Pneumatic/Runic Plate (5)
    # --------------------------------------------------------------------------
    "armor_and_apparel": [
        # --- CLOTH AETHER-WEAVES (5 Items across Grades 1-4) ---
        {
            "id": "armor_cloth_gr1_lineman_duster",
            "name": "Copper-Threaded Lineman's Duster",
            "category": "Cloth Aether-Weaves",
            "slot": "chest",
            "grade": 1,
            "rarity": "Common",
            "durability": 55,
            "max_durability": 55,
            "weight_lbs": 4.0,
            "runic_sockets": 0,
            "col_value": 110,
            "damage_dice": "None",
            "ac_bonus": 2,
            "atk_bonus": 0,
            "special_effect": "Faraday Weave: +5 Max Flux/Mana and reduces incoming lightning damage by 2.",
            "repair_material": "Frayed Copper Wiring",
            "desc": "A heavy waxed canvas coat quilted with fine copper grounding filaments to deflect stray leyline arcs."
        },
        {
            "id": "armor_cloth_gr2_centenary_scholar_vestments",
            "name": "Centenary Collegium Ley-Weave Robe",
            "category": "Cloth Aether-Weaves",
            "slot": "chest",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 85,
            "max_durability": 85,
            "weight_lbs": 4.5,
            "runic_sockets": 1,
            "col_value": 440,
            "damage_dice": "None",
            "ac_bonus": 3,
            "atk_bonus": 0,
            "special_effect": "Arcane Attunement: +10 Max Flux/Devotion/Psi-Strain and +1 to Spell Save DC.",
            "repair_material": "Silvered Ley-Wire",
            "desc": "Tailored in the Hackettstown Collegium with luminous silver-dyed silk that channels ambient mana into the wearer's aura."
        },
        {
            "id": "armor_cloth_gr3_jenny_jump_mist_mantle",
            "name": "Jenny Jump Astral Mist-Weave Coat",
            "category": "Cloth Aether-Weaves",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 125,
            "max_durability": 125,
            "weight_lbs": 4.8,
            "runic_sockets": 2,
            "col_value": 1350,
            "damage_dice": "None",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Refractive Shimmer: Ranged attacks against the wearer suffer -2 to hit; +15% spell critical damage.",
            "repair_material": "Ghost-Lake Ectoplasmic Alloy",
            "desc": "Spun from condensed Runic Mist fibers and luminescent bog-silk; blurs the wearer's silhouette in low light."
        },
        {
            "id": "armor_cloth_gr3_princeton_plasma_trench",
            "name": "Plainsboro Tokamak Containment Mantle",
            "category": "Cloth Aether-Weaves",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 135,
            "max_durability": 135,
            "weight_lbs": 5.2,
            "runic_sockets": 2,
            "col_value": 1480,
            "damage_dice": "None",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Magnetic Bottle: Absorbs the first 10 points of Fire, Radiant, or Force damage each encounter and converts it into Flux.",
            "repair_material": "Silvered Ley-Wire",
            "desc": "High-specification aramid weave lined with superconducting magnetic ribbons from the Princeton Plasma Physics ruins."
        },
        {
            "id": "armor_cloth_gr4_sovereign_archmage_regalia",
            "name": "Sovereign Ouroboros Kernel-Weave Regalia",
            "category": "Cloth Aether-Weaves",
            "slot": "chest",
            "grade": 4,
            "rarity": "Epic",
            "durability": 180,
            "max_durability": 180,
            "weight_lbs": 5.0,
            "runic_sockets": 3,
            "col_value": 3900,
            "damage_dice": "None",
            "ac_bonus": 5,
            "atk_bonus": 1,
            "special_effect": "Serpent-Script Barrier: Grants a regenerating 15 Temp HP ward at the start of combat and +2 to all Spell Attack rolls.",
            "repair_material": "Glitch-Fey Amber Resin",
            "desc": "A high-collared battle-coat woven with living cyan Serpent-Script glyphs that dynamically recompile to deflect incoming strikes."
        },

        # --- LIGHT CHITIN / LEATHER (5 Items across Grades 1-4) ---
        {
            "id": "armor_light_gr1_crawler_chitin_jerkin",
            "name": "Oxford Adit Crawler-Chitin Jerkin",
            "category": "Light Chitin/Leather",
            "slot": "chest",
            "grade": 1,
            "rarity": "Common",
            "durability": 65,
            "max_durability": 65,
            "weight_lbs": 10.0,
            "runic_sockets": 0,
            "col_value": 130,
            "damage_dice": "None",
            "ac_bonus": 3,
            "atk_bonus": 0,
            "special_effect": "Acid-Slick Shell: Reduces acid and poison damage taken by 2; zero penalty to Stealth.",
            "repair_material": "Hardened Chitin Plates",
            "desc": "Cured leather vest riveted with overlapping thoracic plates from subterranean mine-crawlers."
        },
        {
            "id": "armor_light_gr2_dire_wolf_fur_cuirass",
            "name": "Pohatcong Dire-Wolf Pelt Cuirass",
            "category": "Light Chitin/Leather",
            "slot": "chest",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 11.5,
            "runic_sockets": 1,
            "col_value": 470,
            "damage_dice": "None",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Winter Insulated: Complete immunity to Glitch-Freeze cold exposure; +2 to Wilderness Survival and Stealth.",
            "repair_material": "Mutated Sinew Cord",
            "desc": "Thick silver-tipped dire-wolf hide stitched over boiled saddle leather with bone-toggle clasps."
        },
        {
            "id": "armor_light_gr2_phillipsburg_hazmat_leathers",
            "name": "Phillipsburg Lead-Lined Alchemist Leathers",
            "category": "Light Chitin/Leather",
            "slot": "chest",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 95,
            "max_durability": 95,
            "weight_lbs": 12.0,
            "runic_sockets": 1,
            "col_value": 490,
            "damage_dice": "None",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Catalyst Proof: Grants Advantage on saving throws vs Poison, Acid, and Alchemical fumes; +1 potion potency die.",
            "repair_material": "Hardened Chitin Plates",
            "desc": "Modeled after Dr. Alistair Thorne's chemical plant survival rig, featuring vulcanized rubber seams and vial bandoliers."
        },
        {
            "id": "armor_light_gr3_stalker_shadow_harness",
            "name": "Black-River Phase-Stalker Hide Harness",
            "category": "Light Chitin/Leather",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 140,
            "max_durability": 140,
            "weight_lbs": 11.0,
            "runic_sockets": 2,
            "col_value": 1450,
            "damage_dice": "None",
            "ac_bonus": 5,
            "atk_bonus": 1,
            "special_effect": "Predator's Camouflage: +3 to Stealth checks and +5ft Movement Speed; first attack from stealth deals +1d6 damage.",
            "repair_material": "Mutated Sinew Cord",
            "desc": "Supple obsidian leather cured in shadow-gland oil that drinks in torchlight and muffles footsteps completely."
        },
        {
            "id": "armor_light_gr4_jersey_devil_wing_cuirass",
            "name": "Wharton Fey-Stalker Wyvern-Hide Armor",
            "category": "Light Chitin/Leather",
            "slot": "chest",
            "grade": 4,
            "rarity": "Epic",
            "durability": 195,
            "max_durability": 195,
            "weight_lbs": 12.5,
            "runic_sockets": 3,
            "col_value": 4050,
            "damage_dice": "None",
            "ac_bonus": 6,
            "atk_bonus": 1,
            "special_effect": "Glitch-Step Evasion: Once per encounter, automatically turn a critical hit against you into a normal hit and blink 15ft.",
            "repair_material": "Glitch-Fey Amber Resin",
            "desc": "Crafted from the iridescent scale-hide of an apex Pine Barrens chimeric drake, humming with spatial displacement."
        },

        # --- MEDIUM BRIGANDINE / HAUBERKS (5 Items across Grades 1-4) ---
        {
            "id": "armor_med_gr1_highway_sign_brigandine",
            "name": "I-80 Riveted Road-Plate Brigandine",
            "category": "Medium Brigandine/Hauberks",
            "slot": "chest",
            "grade": 1,
            "rarity": "Common",
            "durability": 75,
            "max_durability": 75,
            "weight_lbs": 22.0,
            "runic_sockets": 0,
            "col_value": 145,
            "damage_dice": "None",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Reflective Glaze: Reduces physical slashing damage by 1 (DR 1 Slashing).",
            "repair_material": "Scrap Iron Plate",
            "desc": "Overlapping rectangles of reflective aluminum and steel highway signage riveted inside a heavy canvas doublet."
        },
        {
            "id": "armor_med_gr2_oxford_chain_hauberk",
            "name": "Oxford Smelter's Ring-Mail Hauberk",
            "category": "Medium Brigandine/Hauberks",
            "slot": "chest",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 115,
            "max_durability": 115,
            "weight_lbs": 25.0,
            "runic_sockets": 1,
            "col_value": 520,
            "damage_dice": "None",
            "ac_bonus": 5,
            "atk_bonus": 0,
            "special_effect": "Slag-Quenched Rings: Grants DR 2 Physical and +5 Fire Resistance.",
            "repair_material": "Refined Warren Pig-Iron",
            "desc": "Butted and welded high-carbon iron rings forged in the Oxford Furnace vaults over a padded wool gambeson."
        },
        {
            "id": "armor_med_gr3_vanguard_runic_brigandine",
            "name": "Washington Vanguard Runic Brigandine",
            "category": "Medium Brigandine/Hauberks",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 160,
            "max_durability": 160,
            "weight_lbs": 24.0,
            "runic_sockets": 2,
            "col_value": 1580,
            "damage_dice": "None",
            "ac_bonus": 6,
            "atk_bonus": 0,
            "special_effect": "Hex-Ward Plates: Grants DR 3 Physical and reduces incoming spell/elemental damage by 15%.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Interlocking spring-steel lames inscribed with emerald Safe-Zone hex wards and buckled over aether-mesh padding."
        },
        {
            "id": "armor_med_gr3_waterloo_copper_scale",
            "name": "Waterloo Canal-Forge Scale Hauberk",
            "category": "Medium Brigandine/Hauberks",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 155,
            "max_durability": 155,
            "weight_lbs": 26.0,
            "runic_sockets": 2,
            "col_value": 1520,
            "damage_dice": "None",
            "ac_bonus": 6,
            "atk_bonus": 0,
            "special_effect": "Kinetic Grounding: Immune to [Staggered] from lightning/sonic effects; melee attackers take 1d4 lightning feedback.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "Brazed bronze-and-steel dragon-scales wired to an earthing chain that discharges hostile kinetic energy into the ground."
        },
        {
            "id": "armor_med_gr4_delaware_warden_valkyrie_mail",
            "name": "Water-Gap Storm-Warden Laminar Hauberk",
            "category": "Medium Brigandine/Hauberks",
            "slot": "chest",
            "grade": 4,
            "rarity": "Epic",
            "durability": 215,
            "max_durability": 215,
            "weight_lbs": 25.0,
            "runic_sockets": 3,
            "col_value": 4250,
            "damage_dice": "None",
            "ac_bonus": 7,
            "atk_bonus": 1,
            "special_effect": "Tempest Aegis: Grants DR 4 Physical, +15 Max HP, and +2 to Initiative rolls.",
            "repair_material": "Picatinny Ordnance Titanium",
            "desc": "Feather-light titanium-aether laminar bands forged for the elite Vanguard commanders holding the Delaware Water Gap."
        },

        # --- HEAVY PNEUMATIC / RUNIC PLATE (5 Items across Grades 1-4) ---
        {
            "id": "armor_heavy_gr1_boiler_plate_rig",
            "name": "Cornish Boiler-Iron Salvage Plate",
            "category": "Heavy Pneumatic/Runic Plate",
            "slot": "chest",
            "grade": 1,
            "rarity": "Common",
            "durability": 85,
            "max_durability": 85,
            "weight_lbs": 38.0,
            "runic_sockets": 0,
            "col_value": 165,
            "damage_dice": "None",
            "ac_bonus": 5,
            "atk_bonus": 0,
            "special_effect": "Thick Gauge Iron: Grants DR 2 against all physical attacks; imposes Disadvantage on Stealth.",
            "repair_material": "Scrap Iron Plate",
            "desc": "Hammered steam-boiler iron plates strapped over leather harnesses with heavy brass turnbuckles."
        },
        {
            "id": "armor_heavy_gr2_basalt_quarry_cuirass",
            "name": "Oxford Quarry-Golem Basalt Plate",
            "category": "Heavy Pneumatic/Runic Plate",
            "slot": "chest",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 130,
            "max_durability": 130,
            "weight_lbs": 42.0,
            "runic_sockets": 1,
            "col_value": 560,
            "damage_dice": "None",
            "ac_bonus": 6,
            "atk_bonus": 0,
            "special_effect": "Lithic Mass: Grants DR 3 Physical and Advantage on STR/CON saves against Knockdown or push effects.",
            "repair_material": "Refined Warren Pig-Iron",
            "desc": "Hewn from rune-bound basalt golem carapace plates reinforced with pig-iron structural ribs."
        },
        {
            "id": "armor_heavy_gr3_friedensville_pneumatic_rig",
            "name": "Friedensville 'President' Pneumatic Exo-Plate",
            "category": "Heavy Pneumatic/Runic Plate",
            "slot": "chest",
            "grade": 3,
            "rarity": "Rare",
            "durability": 180,
            "max_durability": 180,
            "weight_lbs": 44.0,
            "runic_sockets": 2,
            "col_value": 1700,
            "damage_dice": "None",
            "ac_bonus": 7,
            "atk_bonus": 0,
            "special_effect": "Steam-Servo Assist: Increases Max Carry Weight by +30 lbs (negating its own weight) and grants DR 4 Physical.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Powered by miniature walking-beam steam cylinders inspired by the colossal Friedensville Cornish pump engine."
        },
        {
            "id": "armor_heavy_gr4_bethlehem_titan_fullplate",
            "name": "Bethlehem Bessemer Titan-Forge Full Plate",
            "category": "Heavy Pneumatic/Runic Plate",
            "slot": "chest",
            "grade": 4,
            "rarity": "Epic",
            "durability": 250,
            "max_durability": 250,
            "weight_lbs": 46.0,
            "runic_sockets": 3,
            "col_value": 4600,
            "damage_dice": "None",
            "ac_bonus": 8,
            "atk_bonus": 0,
            "special_effect": "Unbreakable Foundry Chassis: Grants DR 5 Physical, +25 Max HP, and reduces critical hit bonus damage taken by 50%.",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "Two-inch drop-forged high-carbon alloy armor modeled after Titus Sterling's 1898 Bethlehem Steel chassis."
        },
        {
            "id": "armor_heavy_gr4_deepforged_dwarven_aegis_plate",
            "name": "Mount Hope Deepforged Orichalcum Plate",
            "category": "Heavy Pneumatic/Runic Plate",
            "slot": "chest",
            "grade": 4,
            "rarity": "Epic",
            "durability": 260,
            "max_durability": 260,
            "weight_lbs": 45.0,
            "runic_sockets": 3,
            "col_value": 4800,
            "damage_dice": "None",
            "ac_bonus": 8,
            "atk_bonus": 1,
            "special_effect": "Runic Furnace Heart: Grants DR 5 Physical, +20 Fire/Lightning Resistance, and radiates 1d6 thermal damage to grapplers.",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "Masterwork subterranean full plate inlaid with glowing magnetite and brass rune-conduits from the Mount Hope deep shafts."
        }
    ],

    # --------------------------------------------------------------------------
    # D. SHIELDS & OFF-HANDS (12 Items across Grades 1-4)
    # Categories: Scrap Bucklers / Riot Pavises / Runic Aegis Shields (6),
    #             Astral Grimoires (3), Conduit Lanterns (3)
    # --------------------------------------------------------------------------
    "shields_and_offhands": [
        # --- SHIELDS (6 Items across Grades 1-4) ---
        {
            "id": "shield_gr1_manhole_scrap_buckler",
            "name": "Warren Municipal Cast-Iron Buckler",
            "category": "Scrap Bucklers",
            "slot": "off_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 70,
            "max_durability": 70,
            "weight_lbs": 6.5,
            "runic_sockets": 0,
            "col_value": 110,
            "damage_dice": "1d4",
            "ac_bonus": 2,
            "atk_bonus": 0,
            "special_effect": "Deflecting Rim: +2 AC; can execute a Reaction Shield Bash to reduce attacker's roll by -1.",
            "repair_material": "Scrap Iron Plate",
            "desc": "Recast from a municipal storm-drain cover with a riveted leather forearm strap and shock-absorbing rubber pad."
        },
        {
            "id": "shield_gr2_canal_lock_riot_pavise",
            "name": "Morris Canal Ironclad Tower Pavise",
            "category": "Riot Pavises",
            "slot": "off_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 115,
            "max_durability": 115,
            "weight_lbs": 12.0,
            "runic_sockets": 1,
            "col_value": 460,
            "damage_dice": "1d6",
            "ac_bonus": 3,
            "atk_bonus": 0,
            "special_effect": "Plantable Bulwark: Action to plant into ground as three-quarters cover (+5 AC vs ranged) for yourself and 1 ally behind you.",
            "repair_material": "Refined Warren Pig-Iron",
            "desc": "A rectangular oak-and-iron sluice-gate shield with a quartz viewing slit and ground spikes along the bottom edge."
        },
        {
            "id": "shield_gr2_chitin_reflex_targe",
            "name": "Spiked Crawler-Carapace Targe",
            "category": "Scrap Bucklers",
            "slot": "off_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 5.5,
            "runic_sockets": 1,
            "col_value": 440,
            "damage_dice": "1d6",
            "ac_bonus": 2,
            "atk_bonus": 0,
            "special_effect": "Barbed Counter: When an enemy misses you in melee, deal 1d4 piercing damage back automatically.",
            "repair_material": "Hardened Chitin Plates",
            "desc": "A lightweight domed shield formed from the central dorsal shell of an alpha rock-crawler."
        },
        {
            "id": "shield_gr3_washington_hex_aegis",
            "name": "Washington Barrier-Pipe Runic Aegis",
            "category": "Runic Aegis Shields",
            "slot": "off_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 165,
            "max_durability": 165,
            "weight_lbs": 8.5,
            "runic_sockets": 2,
            "col_value": 1500,
            "damage_dice": "1d8",
            "ac_bonus": 3,
            "atk_bonus": 0,
            "special_effect": "Harmonic Hex-Reflect: +3 AC; reduces spell damage taken by 20% and reflects 1d6 force damage on successful blocks.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "Projects a miniature emerald hex-grid barrier synchronized with the acoustic resonator pipes of Washington Borough."
        },
        {
            "id": "shield_gr3_pneumatic_slag_heater",
            "name": "Oxford Blast-Door Heater Shield",
            "category": "Riot Pavises",
            "slot": "off_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 175,
            "max_durability": 175,
            "weight_lbs": 10.5,
            "runic_sockets": 2,
            "col_value": 1550,
            "damage_dice": "1d8",
            "ac_bonus": 3,
            "atk_bonus": 0,
            "special_effect": "Thermal Vent-Bash: Bonus action shield slam vents furnace steam for 2d6 fire/bludgeoning damage and pushes target 10ft.",
            "repair_material": "Aether-Tempered Steel Ingot",
            "desc": "Cut from an insulated blast-furnace inspection door, featuring a front-facing steam exhaust port."
        },
        {
            "id": "shield_gr4_bethlehem_citadel_greatshield",
            "name": "Bethlehem 'Vulcan-Wall' Sovereign Greatshield",
            "category": "Runic Aegis Shields",
            "slot": "off_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 240,
            "max_durability": 240,
            "weight_lbs": 14.0,
            "runic_sockets": 3,
            "col_value": 4200,
            "damage_dice": "2d6",
            "ac_bonus": 4,
            "atk_bonus": 0,
            "special_effect": "Einherjar Bulwark: +4 AC, DR 3 Physical, and allows intercepting attacks targeting any ally within 10ft.",
            "repair_material": "Bessemer High-Carbon Alloy",
            "desc": "An indestructible fortress of Bessemer steel and glowing orichalcum runes capable of halting a 50-ton golem charge."
        },

        # --- ASTRAL GRIMOIRES (3 Items across Grades 1, 2, 4) ---
        {
            "id": "offhand_gr1_surveyor_field_codex",
            "name": "Warren County Topological Ledger-Tome",
            "category": "Astral Grimoires",
            "slot": "off_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 50,
            "max_durability": 50,
            "weight_lbs": 2.5,
            "runic_sockets": 0,
            "col_value": 125,
            "damage_dice": "None",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "special_effect": "Leyline Notation: +1 to Spell Attack rolls and +2 to Cartography and Ancient Glyph Deciphering checks.",
            "repair_material": "Mutated Sinew Cord",
            "desc": "A brass-bound county surveyor's ledger filled with hand-drawn leyline equations and vellum spell-overlays."
        },
        {
            "id": "offhand_gr2_centenary_astral_grimoire",
            "name": "Centenary Star-Chart Astral Grimoire",
            "category": "Astral Grimoires",
            "slot": "off_hand",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 90,
            "max_durability": 90,
            "weight_lbs": 3.0,
            "runic_sockets": 1,
            "col_value": 490,
            "damage_dice": "None",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "special_effect": "Expanded Matrix Cache: Grants +1 extra Active Ability Slot while equipped and +10 Max Flux/Psi-Strain.",
            "repair_material": "Silvered Ley-Wire",
            "desc": "Its copper-foil pages levitate and turn autonomously when casting, projecting holographic star-charts around the caster."
        },
        {
            "id": "offhand_gr4_ouroboros_root_lexicon",
            "name": "Ouroboros v3.14 Serpent-Script Lexicon",
            "category": "Astral Grimoires",
            "slot": "off_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 180,
            "max_durability": 180,
            "weight_lbs": 3.2,
            "runic_sockets": 3,
            "col_value": 4100,
            "damage_dice": "None",
            "ac_bonus": 2,
            "atk_bonus": 2,
            "special_effect": "Kernel Compile: +2 to Spell Attack & Save DC; reduces resource cost of Fused Abilities by 25%.",
            "repair_material": "Glitch-Fault Obsidian",
            "desc": "A crystalline data-tome bound in black glass from the Manhattan Monolith, inscribed with raw Cardinal System syntax."
        },

        # --- CONDUIT LANTERNS (3 Items across Grades 1, 3, 4) ---
        {
            "id": "offhand_gr1_miners_carbide_aether_lamp",
            "name": "Oxford Miner's Aether-Carbide Lantern",
            "category": "Conduit Lanterns",
            "slot": "off_hand",
            "grade": 1,
            "rarity": "Common",
            "durability": 60,
            "max_durability": 60,
            "weight_lbs": 2.8,
            "runic_sockets": 0,
            "col_value": 120,
            "damage_dice": "None",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "special_effect": "Subterranean Beacon: Negates Night/Darkness perception penalties within 30ft; flame turns blue near poison gas.",
            "repair_material": "Acoustic Brass Ingot",
            "desc": "A brass reflector mining lamp converted to burn crushed mana-silt, casting a steady cyan beam through tunnel gloom."
        },
        {
            "id": "offhand_gr3_ghost_lake_soul_lantern",
            "name": "Ghost Lake Wraith-Ward Conduit Lantern",
            "category": "Conduit Lanterns",
            "slot": "off_hand",
            "grade": 3,
            "rarity": "Rare",
            "durability": 135,
            "max_durability": 135,
            "weight_lbs": 3.2,
            "runic_sockets": 2,
            "col_value": 1450,
            "damage_dice": "1d6",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "special_effect": "Sanctified Aura: Allies within 15ft regenerate +3 HP/turn and gain Advantage against Fear/Madness; reveals invisible spirits.",
            "repair_material": "Ghost-Lake Ectoplasmic Alloy",
            "desc": "Suspends a captured ectoplasmic spark inside a cage of silvered organ reeds, humming a soothing harmonic chord."
        },
        {
            "id": "offhand_gr4_oyster_creek_cherenkov_censer",
            "name": "Oyster Creek Cherenkov Singularity Lantern",
            "category": "Conduit Lanterns",
            "slot": "off_hand",
            "grade": 4,
            "rarity": "Epic",
            "durability": 190,
            "max_durability": 190,
            "weight_lbs": 3.8,
            "runic_sockets": 3,
            "col_value": 4000,
            "damage_dice": "2d6",
            "ac_bonus": 2,
            "atk_bonus": 2,
            "special_effect": "Blue-Glow Siphon: Enemies within 15ft suffer -2 AC and take 1d6 radiant-aether damage/turn; owner regenerates +10 Resource/turn.",
            "repair_material": "Cherenkov Heavy-Water Glass",
            "desc": "Houses a shielded heavy-water Cherenkov shard that bathes the battlefield in an eerie, hyper-conductive cobalt radiance."
        }
    ],

    # --------------------------------------------------------------------------
    # E. RUNIC SOCKET GEMS (15 Socketable Crystals from the 100-Mile Atlas)
    # --------------------------------------------------------------------------
    "runic_socket_gems": [
        {
            "id": "gem_wissahickon_almandine_garnet",
            "name": "Wissahickon Almandine Garnet",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.2,
            "runic_sockets": 0,
            "col_value": 350,
            "damage_dice": "+1d4 Piercing",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "weapon_effect": "+1 to Attack rolls and +1d4 Armor-Piercing damage (ignores 2 DR).",
            "armor_effect": "+1 AC and +2 Bleed Resistance.",
            "special_effect": "12-Sided Dodecahedral Focus: Weapon: +1 ATK & +1d4 AP dmg | Armor: +1 AC & +2 Bleed Resist.",
            "source_region": "Fairmount Wissahickon Schist Gorge (PA)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "A blood-red 12-sided dodecahedral garnet crystal harvested from the mica schist walls of Wissahickon Gorge."
        },
        {
            "id": "gem_staurolite_fairy_cross_crystal",
            "name": "Staurolite Fairy-Cross Crystal",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.2,
            "runic_sockets": 0,
            "col_value": 380,
            "damage_dice": "+1d4 Radiant",
            "ac_bonus": 0,
            "atk_bonus": 0,
            "weapon_effect": "+1d4 Radiant damage; +1d8 against Undead, Wraiths, and Glitch-Fey.",
            "armor_effect": "+2 to all Saving Throws against Curse, Hex, and Necrotic effects.",
            "special_effect": "Cruciform Twin-Crystal Ward: Weapon: +1d4 Radiant | Armor: +2 Saves vs Curses/Necrotic.",
            "source_region": "Wissahickon / Brandywine Metamorphic Belt",
            "repair_material": "Quartz Resonance Prism",
            "desc": "Naturally twinned at exact 90-degree cruciform angles, this metamorphic mineral channels pure warding resonance."
        },
        {
            "id": "gem_sterling_hill_uv_willemite",
            "name": "Sterling Hill UV-Willemite",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 850,
            "damage_dice": "+1d6 Radiant-Arcane",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "weapon_effect": "+2 to Attack rolls; strikes illuminate invisible/phased enemies in neon-green UV fire (negating stealth).",
            "armor_effect": "Immunity to Blindness and +3 to Perception checks against illusions and traps.",
            "special_effect": "Shortwave Neon Fluorescence: Weapon: +2 ATK & Anti-Invisibility | Armor: Blind Immunity & +3 Perception.",
            "source_region": "Sterling Hill & Franklin Zinc Mines (Ogdensburg, NJ)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "Blazes with intense neon-green fluorescence under ambient aether, exposing hidden collision seams and stalkers."
        },
        {
            "id": "gem_cherenkov_reactor_shard",
            "name": "Cherenkov Reactor Shard",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 4,
            "rarity": "Epic",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.5,
            "runic_sockets": 0,
            "col_value": 2200,
            "damage_dice": "+1d8 Force-Radiation",
            "ac_bonus": 0,
            "atk_bonus": 2,
            "weapon_effect": "+1d8 Cherenkov Force damage and inflicts [Irradiated] (-25% healing received for 2 turns).",
            "armor_effect": "+15 Max Combat Resource and regenerates +5 Resource per turn.",
            "special_effect": "Cobalt Cherenkov Pulse: Weapon: +1d8 Force & Healing Reduction | Armor: +15 Max Resource & +5 Regen/turn.",
            "source_region": "Oyster Creek / Salem Containment Vaults (NJ) & Three Mile Island (PA)",
            "repair_material": "Pure Mana Core",
            "desc": "Vitrified borosilicate core glass pulsing with safe-contained blue Cherenkov luminescence and immense energy density."
        },
        {
            "id": "gem_pure_mana_core",
            "name": "Pure Mana Core",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 950,
            "damage_dice": "+1d6 Force",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "weapon_effect": "+1d6 pure Force damage and +1 to Spell/Technique Save DC.",
            "armor_effect": "+10 Maximum HP and +10% resistance to all elemental/spell damage.",
            "special_effect": "Condensed Aether Heart: Weapon: +1d6 Force & +1 DC | Armor: +10 Max HP & +10% Spell Resist.",
            "source_region": "Sector Bosses & Merrill Creek Hydro-Siphon",
            "repair_material": "Quartz Resonance Prism",
            "desc": "A flawless sphere of crystallized liquid aether refined at megawatt pressure inside a rift turbine."
        },
        {
            "id": "gem_depleted_tungsten_penetrator_core",
            "name": "Depleted Tungsten Penetrator Core",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 4,
            "rarity": "Epic",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 1.2,
            "runic_sockets": 0,
            "col_value": 2400,
            "damage_dice": "+1d8 Kinetic",
            "ac_bonus": 2,
            "atk_bonus": 2,
            "weapon_effect": "Bypasses 4 points of enemy Armor Class / DR and deals +25% bonus Break Gauge damage to Bosses.",
            "armor_effect": "+2 Physical DR and immunity to armor-shredding debuffs.",
            "special_effect": "Sub-Caliber Kinetic Density: Weapon: Ignore 4 DR & +25% Boss Break | Armor: +2 DR & Shred Immunity.",
            "source_region": "Picatinny Arsenal Ordnance Vaults (Rockaway Gorge, NJ)",
            "repair_material": "Picatinny Ordnance Titanium",
            "desc": "An ultra-dense rune-engraved tungsten alloy core from Picatinny's experimental kinetic rail labs."
        },
        {
            "id": "gem_hopewell_byssolite_calcite",
            "name": "Hopewell Byssolite Calcite",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 800,
            "damage_dice": "+1d6 Slashing",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "weapon_effect": "Fibrous mineral needles increase weapon max durability by +40 and deal +1d6 bleed damage.",
            "armor_effect": "Increases armor max durability by +50 and reduces Graft Strain by -3.",
            "special_effect": "Asbestiform Fiber-Lock: Weapon: +40 Max Dur & +1d6 Bleed | Armor: +50 Max Dur & -3 Graft Strain.",
            "source_region": "French Creek / Hopewell Magnetite Skarns (Chester County, PA)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "Translucent calcite overgrown with moss-green actinolite fibers that bind metallic lattices against fracture."
        },
        {
            "id": "gem_vera_cruz_jasper",
            "name": "Vera Cruz Jasper",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 420,
            "damage_dice": "+1d4 Earth",
            "ac_bonus": 1,
            "atk_bonus": 1,
            "weapon_effect": "+1 to hit and +1d4 bludgeoning/slashing damage; +10% critical chance on quarry beasts.",
            "armor_effect": "+1 AC and +5 Temporary HP when entering combat.",
            "special_effect": "Lenape Flint-Quarry Resonance: Weapon: +1 ATK & +1d4 dmg | Armor: +1 AC & +5 Temp HP.",
            "source_region": "Vera Cruz Prehistoric Jasper Pits (Lehigh County, PA)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "caramel-and-crimson cryptocrystalline quartz prized for ten thousand years for its unyielding edge retention."
        },
        {
            "id": "gem_philosophers_silt",
            "name": "Philosopher's Silt",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.2,
            "runic_sockets": 0,
            "col_value": 1100,
            "damage_dice": "+1d6 Acid-Fire",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "weapon_effect": "Transmutes 50% of weapon damage into elemental Acid or Fire and dissolves 1 DR per hit.",
            "armor_effect": "Reduces Divine Healing Penalty from installed grafts by 15% and grants +10 Acid/Poison Resistance.",
            "special_effect": "Alchemical Transmutation Catalyst: Weapon: +1d6 Acid/Fire & -1 DR | Armor: -15% Graft Heal Penalty.",
            "source_region": "Oxford Furnace Silt-Marrow Core & Phillipsburg Catalyst Vaults",
            "repair_material": "Pure Mana Core",
            "desc": "Iridescent mercury-gold sediment condensed from the heart of a Runic Quarry Golem; bridges flesh and metal."
        },
        {
            "id": "gem_quartz_resonance_prism",
            "name": "Quartz Resonance Prism",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 1,
            "rarity": "Common",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.2,
            "runic_sockets": 0,
            "col_value": 200,
            "damage_dice": "+1d4 Sonic",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "weapon_effect": "+1 to Attack rolls and +2 Sonic/Thunder damage on every strike.",
            "armor_effect": "+5% Skill Mastery gain rate and +2 Sonic Resistance.",
            "special_effect": "Piezoelectric Tuning: Weapon: +1 ATK & +2 Sonic dmg | Armor: +5% Mastery Gain.",
            "source_region": "Delaware Water Gap & Pohatcong Quartz Veins",
            "repair_material": "Quartz Resonance Prism",
            "desc": "A doubly-terminated clear quartz crystal cut to vibrate at 440 Hz when struck."
        },
        {
            "id": "gem_franklin_zincite_flare_gem",
            "name": "Franklin Zincite Flare-Gem",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 900,
            "damage_dice": "+1d6 Fire-Lightning",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "weapon_effect": "Deals +1d6 plasma-fire damage; critical hits arc to a second target within 10ft for 1d6 lightning.",
            "armor_effect": "+10 Fire & Lightning Resistance; reduces Overclock Heat buildup by 15%.",
            "special_effect": "Semiconductor Arc-Flare: Weapon: +1d6 Fire/Arc | Armor: +10 Fire/Lightning Resist & -15% Heat.",
            "source_region": "Franklin Furnace Zinc Lode (Sussex County, NJ)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "A rare deep-crimson semiconductor crystal found nowhere else on Earth, humming with thermo-electric charge."
        },
        {
            "id": "gem_palisades_diabase_lodestone",
            "name": "Palisades Diabase Lodestone",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 2,
            "rarity": "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.4,
            "runic_sockets": 0,
            "col_value": 450,
            "damage_dice": "+1d4 Bludgeoning",
            "ac_bonus": 1,
            "atk_bonus": 0,
            "weapon_effect": "Heavy magnetic pull adds +2 kinetic damage and imposes -5ft speed on metallic/armored targets.",
            "armor_effect": "+1 AC vs Ranged projectiles and +15 lbs Max Carry Weight.",
            "special_effect": "Basaltic Gravity Sill: Weapon: +2 dmg & -5ft Speed | Armor: +1 Ranged AC & +15 lbs Carry.",
            "source_region": "Palisades Sill & Watchung Basalt Ridges (NJ)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "Magnetized columnar basalt from the Hudson Palisades that warps local ballistic trajectories."
        },
        {
            "id": "gem_ringing_rocks_sonorous_shard",
            "name": "Ringing Rocks Sonorous Shard",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.3,
            "runic_sockets": 0,
            "col_value": 880,
            "damage_dice": "+1d6 Thunder",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "weapon_effect": "+1d6 Thunder damage; hits shatter brittle crystal barriers and force DC 14 CON save vs [Disoriented].",
            "armor_effect": "Immunity to [Deafened] and Sonic Shockwaves; +2 to Initiative.",
            "special_effect": "Olivine Acoustic Bell: Weapon: +1d6 Thunder & Barrier Break | Armor: Sonic Immunity & +2 Init.",
            "source_region": "Ringing Rocks Boulder Field (Upper Black Eddy, PA)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "A shard of internal-stress diabase that rings like a cathedral bell for thirty seconds from a single tap."
        },
        {
            "id": "gem_anthracite_pyro_prism",
            "name": "Anthracite Pyro-Prism",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 3,
            "rarity": "Rare",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.2,
            "runic_sockets": 0,
            "col_value": 920,
            "damage_dice": "+1d6 Fire",
            "ac_bonus": 0,
            "atk_bonus": 1,
            "weapon_effect": "Ignites weapon in smokeless blue coal-fire for +1d6 Fire damage and [Burn 3] for 2 turns.",
            "armor_effect": "+15 Fire Resistance and immunity to subterranean smoke/methane suffocation.",
            "special_effect": "38-Year Mine-Fire Heart: Weapon: +1d6 Fire & Burn 3 | Armor: +15 Fire Resist & Smoke Immunity.",
            "source_region": "Mauch Chunk / Centralia Anthracite Seam (PA)",
            "repair_material": "Quartz Resonance Prism",
            "desc": "Mirror-black peacock anthracite vitrified under sixty years of subterranean coal-seam fire into a burning gem."
        },
        {
            "id": "gem_cape_may_phantom_diamond",
            "name": "Cape May Phantom Diamond",
            "category": "Runic Socket Gems",
            "slot": "socket",
            "grade": 4,
            "rarity": "Epic",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 0.1,
            "runic_sockets": 0,
            "col_value": 2100,
            "damage_dice": "+1d8 Cold-Force",
            "ac_bonus": 2,
            "atk_bonus": 2,
            "weapon_effect": "Expands Critical Threat range by +1 (e.g. 19-20) and deals +1d8 Cold-Force damage on crits.",
            "armor_effect": "+2 AC and grants 15% Dodge chance against single-target attacks.",
            "special_effect": "Delaware Bay Tidal Refraction: Weapon: +1 Crit Range & +1d8 Cold/Force | Armor: +2 AC & 15% Dodge.",
            "source_region": "Delaware Bay / Cape May Quartz-Pebble Shoals (NJ)",
            "repair_material": "Pure Mana Core",
            "desc": "A water-polished crystal of ancient Appalachian quartz tumbled for millennia in the ghostly currents of the Delaware Bay."
        }
    ]
}


# ==============================================================================
# 2. SMITHING RECIPE BOOK (30 RECIPES ACROSS GRADES 1-4 + TRAPS/TURRETS)
# ==============================================================================

SMITHING_RECIPE_BOOK = {
    # --- MELEE WEAPON RECIPES (10) ---
    "recipe_axe_gr1_iron_spade": {
        "id": "recipe_axe_gr1_iron_spade",
        "name": "Forge: Oxford Iron-Spade Cleaver (Gr.1)",
        "category": "Melee Weapons",
        "grade": 1,
        "materials": {"Scrap Iron Plate": 2, "Mutated Sinew Cord": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 1,
        "crafting_dc": 10,
        "build_time_minutes": 20,
        "output_item_id": "axe_gr1_iron_spade_hatchet"
    },
    "recipe_axe_gr2_pohatcong_bearded": {
        "id": "recipe_axe_gr2_pohatcong_bearded",
        "name": "Forge: Pohatcong Runic Bearded Axe (Gr.2)",
        "category": "Melee Weapons",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 2, "Quartz Resonance Prism": 1, "Mutated Sinew Cord": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 50,
        "crafting_dc": 13,
        "build_time_minutes": 40,
        "output_item_id": "axe_gr2_pohatcong_bearded_axe"
    },
    "recipe_axe_gr3_musconetcong_hydroshear": {
        "id": "recipe_axe_gr3_musconetcong_hydroshear",
        "name": "Forge: Musconetcong Hydro-Shear Broadaxe (Gr.3)",
        "category": "Melee Weapons",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Refined Aether-Flux Vial": 2, "Hardened Chitin Plates": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 150,
        "crafting_dc": 16,
        "build_time_minutes": 60,
        "output_item_id": "axe_gr3_musconetcong_hydroshear"
    },
    "recipe_axe_gr4_bethlehem_reaver": {
        "id": "recipe_axe_gr4_bethlehem_reaver",
        "name": "Forge: Bethlehem Bessemer Thermite-Reaver (Gr.4)",
        "category": "Melee Weapons",
        "grade": 4,
        "materials": {"Bessemer High-Carbon Alloy": 3, "Rendered Chimera Marrow": 2, "Pure Mana Core": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 300,
        "crafting_dc": 19,
        "build_time_minutes": 90,
        "output_item_id": "axe_gr4_bethlehem_bessemer_reaver"
    },
    "recipe_hammer_gr2_cornish_mallet": {
        "id": "recipe_hammer_gr2_cornish_mallet",
        "name": "Forge: Cornish Brass-Pipe Resonance Hammer (Gr.2)",
        "category": "Melee Weapons",
        "grade": 2,
        "materials": {"Acoustic Brass Ingot": 2, "Scrap Iron Plate": 2, "Quartz Resonance Prism": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 60,
        "crafting_dc": 13,
        "build_time_minutes": 45,
        "output_item_id": "hammer_gr2_cornish_acoustic_mallet"
    },
    "recipe_hammer_gr3_andover_pneumatic": {
        "id": "recipe_hammer_gr3_andover_pneumatic",
        "name": "Forge: Andover Pneumatic Pile-Hammer (Gr.3)",
        "category": "Melee Weapons",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Corroded Micro-Capacitor": 2, "Titanium Wire Scrap": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 175,
        "crafting_dc": 16,
        "build_time_minutes": 65,
        "output_item_id": "hammer_gr3_andover_pneumatic_pick"
    },
    "recipe_gsword_gr2_kittatinny_zweihander": {
        "id": "recipe_gsword_gr2_kittatinny_zweihander",
        "name": "Forge: Kittatinny Quartz-Edge Zweihander (Gr.2)",
        "category": "Melee Weapons",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 3, "Quartz Resonance Prism": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 75,
        "crafting_dc": 14,
        "build_time_minutes": 50,
        "output_item_id": "gsword_gr2_kittatinny_ridge_zweihander"
    },
    "recipe_dagger_gr2_stalker_fang": {
        "id": "recipe_dagger_gr2_stalker_fang",
        "name": "Forge: Pohatcong Stalker-Fang Kris Pair (Gr.2)",
        "category": "Melee Weapons",
        "grade": 2,
        "materials": {"Hardened Chitin Plates": 2, "Mutated Sinew Cord": 2, "Rendered Chimera Marrow": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 50,
        "crafting_dc": 13,
        "build_time_minutes": 35,
        "output_item_id": "dagger_gr2_stalker_fang_dirks"
    },
    "recipe_polearm_gr3_water_gap_lance": {
        "id": "recipe_polearm_gr3_water_gap_lance",
        "name": "Forge: Tammany Crest Lightning-Halberd (Gr.3)",
        "category": "Melee Weapons",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Frayed Copper Wiring": 3, "Storm-Roc Conductive Feather": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 160,
        "crafting_dc": 16,
        "build_time_minutes": 60,
        "output_item_id": "polearm_gr3_water_gap_storm_lance"
    },
    "recipe_flail_gr3_moravian_morningstar": {
        "id": "recipe_flail_gr3_moravian_morningstar",
        "name": "Forge: Bethlehem Moravian Sunburst Flail (Gr.3)",
        "category": "Melee Weapons",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Silvered Ley-Wire": 2, "Quartz Resonance Prism": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 180,
        "crafting_dc": 17,
        "build_time_minutes": 65,
        "output_item_id": "flail_gr3_moravian_sunburst_morningstar"
    },

    # --- RANGED & MAGETECH FIREARM RECIPES (7) ---
    "recipe_bow_gr2_black_river_compound": {
        "id": "recipe_bow_gr2_black_river_compound",
        "name": "Craft: Hacklebarney Iron-Bark Cam Bow (Gr.2)",
        "category": "Ranged & MageTech",
        "grade": 2,
        "materials": {"Iron-Bark Heartwood": 2, "Acoustic Brass Ingot": 1, "Carbon Line Spools": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 60,
        "crafting_dc": 13,
        "build_time_minutes": 40,
        "output_item_id": "bow_gr2_black_river_compound"
    },
    "recipe_arbalest_gr2_spruce_harpooner": {
        "id": "recipe_arbalest_gr2_spruce_harpooner",
        "name": "Craft: Spruce Run Tether-Harpoon Arbalest (Gr.2)",
        "category": "Ranged & MageTech",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 2, "Carbon Line Spools": 2, "Anchors and Tension Pins": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 70,
        "crafting_dc": 14,
        "build_time_minutes": 45,
        "output_item_id": "arbalest_gr2_spruce_run_harpooner"
    },
    "recipe_pistol_gr1_arc_stunner": {
        "id": "recipe_pistol_gr1_arc_stunner",
        "name": "Assemble: Scavenged Arc-Lock Stun-Pistol (Gr.1)",
        "category": "Ranged & MageTech",
        "grade": 1,
        "materials": {"Corroded Micro-Capacitor": 2, "Frayed Copper Wiring": 2, "Scrap Iron Plate": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 15,
        "crafting_dc": 11,
        "build_time_minutes": 25,
        "output_item_id": "pistol_gr1_jury_rigged_arc_stunner"
    },
    "recipe_pistol_gr3_clinton_flux_duelist": {
        "id": "recipe_pistol_gr3_clinton_flux_duelist",
        "name": "Assemble: Clinton Red-Mill Flux-Caster Pistol (Gr.3)",
        "category": "Ranged & MageTech",
        "grade": 3,
        "materials": {"Acoustic Brass Ingot": 2, "Refined Aether-Flux Vial": 2, "Wissahickon Almandine Garnet": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 165,
        "crafting_dc": 16,
        "build_time_minutes": 55,
        "output_item_id": "pistol_gr3_clinton_flux_duelist"
    },
    "recipe_carbine_gr2_vanguard_aether_lock": {
        "id": "recipe_carbine_gr2_vanguard_aether_lock",
        "name": "Assemble: Vanguard Mk.II Aether-Lock Carbine (Gr.2)",
        "category": "Ranged & MageTech",
        "grade": 2,
        "materials": {"Acoustic Brass Ingot": 2, "Frayed Copper Wiring": 2, "Quartz Resonance Prism": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 80,
        "crafting_dc": 14,
        "build_time_minutes": 50,
        "output_item_id": "carbine_gr2_vanguard_aether_lock"
    },
    "recipe_rifle_gr3_waterloo_ley_rail": {
        "id": "recipe_rifle_gr3_waterloo_ley_rail",
        "name": "Assemble: Waterloo Magnetic Ley-Rail Long-Rifle (Gr.3)",
        "category": "Ranged & MageTech",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Ogden Magnetite Lodestone": 2, "Titanium Wire Scrap": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 200,
        "crafting_dc": 17,
        "build_time_minutes": 75,
        "output_item_id": "rifle_gr3_waterloo_ley_rail_longgun"
    },
    "recipe_rifle_gr4_picatinny_helios": {
        "id": "recipe_rifle_gr4_picatinny_helios",
        "name": "Assemble: Picatinny 'Helios-IX' Sovereign Ley-Rail Rifle (Gr.4)",
        "category": "Ranged & MageTech",
        "grade": 4,
        "materials": {"Picatinny Ordnance Titanium": 3, "Depleted Tungsten Penetrator Core": 1, "Pure Mana Core": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 350,
        "crafting_dc": 20,
        "build_time_minutes": 100,
        "output_item_id": "rifle_gr4_picatinny_helios_rail_lance"
    },

    # --- ARMOR & SHIELD RECIPES (8) ---
    "recipe_armor_light_gr1_crawler_jerkin": {
        "id": "recipe_armor_light_gr1_crawler_jerkin",
        "name": "Tailor: Oxford Adit Crawler-Chitin Jerkin (Gr.1)",
        "category": "Armor & Shields",
        "grade": 1,
        "materials": {"Hardened Chitin Plates": 3, "Mutated Sinew Cord": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 10,
        "crafting_dc": 11,
        "build_time_minutes": 30,
        "output_item_id": "armor_light_gr1_crawler_chitin_jerkin"
    },
    "recipe_armor_light_gr2_dire_wolf_cuirass": {
        "id": "recipe_armor_light_gr2_dire_wolf_cuirass",
        "name": "Tailor: Pohatcong Dire-Wolf Pelt Cuirass (Gr.2)",
        "category": "Armor & Shields",
        "grade": 2,
        "materials": {"Mutated Sinew Cord": 3, "Hardened Chitin Plates": 2, "Rendered Chimera Marrow": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 60,
        "crafting_dc": 13,
        "build_time_minutes": 40,
        "output_item_id": "armor_light_gr2_dire_wolf_fur_cuirass"
    },
    "recipe_armor_med_gr2_oxford_hauberk": {
        "id": "recipe_armor_med_gr2_oxford_hauberk",
        "name": "Forge: Oxford Smelter's Ring-Mail Hauberk (Gr.2)",
        "category": "Armor & Shields",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 3, "Scrap Iron Plate": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 75,
        "crafting_dc": 14,
        "build_time_minutes": 50,
        "output_item_id": "armor_med_gr2_oxford_chain_hauberk"
    },
    "recipe_armor_med_gr3_vanguard_brigandine": {
        "id": "recipe_armor_med_gr3_vanguard_brigandine",
        "name": "Forge: Washington Vanguard Runic Brigandine (Gr.3)",
        "category": "Armor & Shields",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 3, "Silvered Ley-Wire": 2, "Mutated Sinew Cord": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 175,
        "crafting_dc": 16,
        "build_time_minutes": 65,
        "output_item_id": "armor_med_gr3_vanguard_runic_brigandine"
    },
    "recipe_armor_heavy_gr2_basalt_plate": {
        "id": "recipe_armor_heavy_gr2_basalt_plate",
        "name": "Forge: Oxford Quarry-Golem Basalt Plate (Gr.2)",
        "category": "Armor & Shields",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 2, "Scrap Iron Plate": 3, "Rendered Chimera Marrow": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 90,
        "crafting_dc": 14,
        "build_time_minutes": 55,
        "output_item_id": "armor_heavy_gr2_basalt_quarry_cuirass"
    },
    "recipe_armor_heavy_gr4_bethlehem_fullplate": {
        "id": "recipe_armor_heavy_gr4_bethlehem_fullplate",
        "name": "Forge: Bethlehem Bessemer Titan-Forge Full Plate (Gr.4)",
        "category": "Armor & Shields",
        "grade": 4,
        "materials": {"Bessemer High-Carbon Alloy": 4, "Aether-Tempered Steel Ingot": 2, "Pure Mana Core": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 325,
        "crafting_dc": 19,
        "build_time_minutes": 95,
        "output_item_id": "armor_heavy_gr4_bethlehem_titan_fullplate"
    },
    "recipe_shield_gr2_canal_pavise": {
        "id": "recipe_shield_gr2_canal_pavise",
        "name": "Forge: Morris Canal Ironclad Tower Pavise (Gr.2)",
        "category": "Armor & Shields",
        "grade": 2,
        "materials": {"Refined Warren Pig-Iron": 2, "Scrap Iron Plate": 2, "Quartz Resonance Prism": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 55,
        "crafting_dc": 13,
        "build_time_minutes": 35,
        "output_item_id": "shield_gr2_canal_lock_riot_pavise"
    },
    "recipe_shield_gr3_washington_hex_aegis": {
        "id": "recipe_shield_gr3_washington_hex_aegis",
        "name": "Forge: Washington Barrier-Pipe Runic Aegis (Gr.3)",
        "category": "Armor & Shields",
        "grade": 3,
        "materials": {"Acoustic Brass Ingot": 3, "Silvered Ley-Wire": 2, "Quartz Resonance Prism": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 160,
        "crafting_dc": 16,
        "build_time_minutes": 60,
        "output_item_id": "shield_gr3_washington_hex_aegis"
    },

    # --- ADVANCED FIELD TRAPS & DEPLOYABLE TURRETS (5) ---
    "recipe_trap_gr2_acoustic_organ_mine": {
        "id": "recipe_trap_gr2_acoustic_organ_mine",
        "name": "Rig: Cornish 440Hz Sonic Resonator Mine (Gr.2)",
        "category": "Field Traps & Turrets",
        "grade": 2,
        "materials": {"Acoustic Brass Ingot": 1, "Corroded Micro-Capacitor": 1, "Quartz Resonance Prism": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 65,
        "crafting_dc": 14,
        "build_time_minutes": 15,
        "output_item_id": "trap_cornish_sonic_mine",
        "trap_effect": "Deals 3d8 Thunder damage in 15ft radius; DC 15 CON save or Deafened & Stunned for 1 turn."
    },
    "recipe_trap_gr3_spruce_harpoon_jaw": {
        "id": "recipe_trap_gr3_spruce_harpoon_jaw",
        "name": "Rig: Bear-Jaw Hydraulic Deadfall Clamp (Gr.3)",
        "category": "Field Traps & Turrets",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 1, "Anchors and Tension Pins": 2, "Carbon Line Spools": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 140,
        "crafting_dc": 16,
        "build_time_minutes": 20,
        "output_item_id": "trap_hydraulic_deadfall_clamp",
        "trap_effect": "Deals 4d8 Piercing/Slashing damage, shreds target AC by -2, and locks movement to 0 for 2 turns."
    },
    "recipe_turret_gr2_arc_coil_pylon": {
        "id": "recipe_turret_gr2_arc_coil_pylon",
        "name": "Deployable: Edison Induction Arc-Sentry Pylon (Gr.2)",
        "category": "Field Traps & Turrets",
        "grade": 2,
        "materials": {"Frayed Copper Wiring": 3, "Corroded Micro-Capacitor": 2, "Scrap Iron Plate": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 85,
        "crafting_dc": 14,
        "build_time_minutes": 25,
        "output_item_id": "turret_edison_arc_pylon",
        "trap_effect": "Deploys a 35 HP stationary pylon that zaps the nearest enemy within 25ft for 2d6 Lightning damage each turn for 4 turns."
    },
    "recipe_turret_gr3_waterloo_arbalest_sentry": {
        "id": "recipe_turret_gr3_waterloo_arbalest_sentry",
        "name": "Deployable: Waterloo Clockwork Repeater-Turret (Gr.3)",
        "category": "Field Traps & Turrets",
        "grade": 3,
        "materials": {"Aether-Tempered Steel Ingot": 2, "Titanium Wire Scrap": 2, "Carbon Line Spools": 2},
        "req_skill": "Field Smithing",
        "req_mastery": 190,
        "crafting_dc": 17,
        "build_time_minutes": 35,
        "output_item_id": "turret_waterloo_clockwork_repeater",
        "trap_effect": "Deploys a 55 HP tripod arbalest turret firing 2x 1d10 piercing quarrels per turn at +5 to hit for 5 turns."
    },
    "recipe_turret_gr4_picatinny_rail_autonomous": {
        "id": "recipe_turret_gr4_picatinny_rail_autonomous",
        "name": "Deployable: Picatinny Autonomous Ley-Rail Bastion (Gr.4)",
        "category": "Field Traps & Turrets",
        "grade": 4,
        "materials": {"Picatinny Ordnance Titanium": 2, "Ogden Magnetite Lodestone": 2, "Pure Mana Core": 1},
        "req_skill": "Field Smithing",
        "req_mastery": 310,
        "crafting_dc": 19,
        "build_time_minutes": 45,
        "output_item_id": "turret_picatinny_rail_bastion",
        "trap_effect": "Deploys an 85 HP armored MageTech turret firing 3d8 Force/Lightning rail-bolts per turn and projecting a +2 AC ward."
    }
}


# ==============================================================================
# 3. LISBETH ENHANCEMENT MATRIX (+1 TO +50 MASTER SMITHING CURVE)
# ==============================================================================
# Brackets:
# - +1 to +10: Safe Bracket (0% downgrade risk, standard Aether-Shards & Ingots)
# - +11 to +30: High-Grade Bracket (Risk of -1 or -2 downgrade on failure unless
#               Master Smith Safeguard is paid for +25% success & 0% downgrade risk)
# - +31 to +50: Sovereign Mythic Aura Bracket (Requires High-Purity Catalyst + Boss Shard;
#               Evolution Breakpoints at +10, +20, +30, +40, +50)

ENHANCEMENT_EVOLUTION_BREAKPOINTS = {
    10: {
        "level": 10,
        "title": " Tempered Resonance (+10)",
        "aura_visual": "Subtle Cyan Edge-Glow",
        "weapon_perk": "+1d4 bonus elemental/kinetic damage on all strikes; +25 Max Durability.",
        "armor_perk": "+1 flat Damage Reduction (DR) and +25 Max Durability."
    },
    20: {
        "level": 20,
        "title": "Deepforged Harmonic Overdrive (+20)",
        "aura_visual": "Pulsing Sapphire & Brass Runic Filigree",
        "weapon_perk": "+1d6 bonus damage, ignores 2 points of enemy AC/DR, and +50 Max Durability.",
        "armor_perk": "+2 flat Damage Reduction (DR), +10 Max HP, and +50 Max Durability."
    },
    30: {
        "level": 30,
        "title": "Vanguard Masterwork Awakening (+30)",
        "aura_visual": "Crackling Emerald & Gold Ley-Flare",
        "weapon_perk": "+1d8 bonus damage, Critical Threat range expanded by +1, and +100 Max Durability.",
        "armor_perk": "+3 flat Damage Reduction (DR), +25 Max HP, and 15% elemental damage resistance."
    },
    40: {
        "level": 40,
        "title": "Sovereign Crucible Transcendence (+40)",
        "aura_visual": "Corona of Violet Cherenkov Plasma",
        "weapon_perk": "+2d6 bonus damage, bypasses 25% of Boss Break Gauge resistance, and +150 Max Durability.",
        "armor_perk": "+4 flat Damage Reduction (DR), +40 Max HP, and regenerates 5 HP/turn in combat."
    },
    50: {
        "level": 50,
        "title": "Ouroboros Root-Code Mythic Apex (+50)",
        "aura_visual": "Reality-Warping Golden-Black Singularity Halo",
        "weapon_perk": "+2d10 Sovereign True/Elemental damage, unbreakable durability lock, and awakens [Apex Sword Skill Overdrive].",
        "armor_perk": "+6 flat Damage Reduction (DR), +75 Max HP, unbreakable durability lock, and 25% resistance to all damage types."
    }
}


def _build_lisbeth_enhancement_matrix() -> dict:
    """Generates the complete +1 to +50 deterministic smithing table."""
    levels = {}
    for lvl in range(1, 51):
        if lvl <= 10:
            bracket = "Safe (+1 to +10)"
            base_success_pct = max(80, 100 - (lvl - 1) * 2)  # 100% down to 82%
            downgrade_on_fail = 0
            safeguard_available = False
            safeguard_col_cost = 0
            col_cost = lvl * 100
            req_material = "Aether-Shard" if lvl <= 5 else "Refined Warren Pig-Iron"
            req_qty = 1 if lvl <= 5 else 2
        elif lvl <= 20:
            bracket = "High-Grade Tier I (+11 to +20)"
            base_success_pct = max(50, 78 - (lvl - 10) * 2)  # 76% down to 58%
            downgrade_on_fail = 1
            safeguard_available = True
            safeguard_col_cost = lvl * 150
            col_cost = lvl * 220
            req_material = "Aether-Tempered Steel Ingot"
            req_qty = 2
        elif lvl <= 30:
            bracket = "High-Grade Tier II (+21 to +30)"
            base_success_pct = max(35, 55 - (lvl - 20) * 2)  # 53% down to 35%
            downgrade_on_fail = 2
            safeguard_available = True
            safeguard_col_cost = lvl * 250
            col_cost = lvl * 350
            req_material = "Bessemer High-Carbon Alloy"
            req_qty = 2 if lvl <= 25 else 3
        elif lvl <= 40:
            bracket = "Sovereign Mythic Tier I (+31 to +40)"
            base_success_pct = max(25, 35 - (lvl - 30) * 1)  # 34% down to 25%
            downgrade_on_fail = 2
            safeguard_available = True
            safeguard_col_cost = lvl * 450
            col_cost = lvl * 600
            req_material = "Picatinny Ordnance Titanium"
            req_qty = 3
        else:
            bracket = "Sovereign Mythic Apex (+41 to +50)"
            base_success_pct = max(15, 25 - (lvl - 40) * 1)  # 24% down to 15%
            downgrade_on_fail = 3
            safeguard_available = True
            safeguard_col_cost = lvl * 800
            col_cost = lvl * 1000
            req_material = "Pure Mana Core"
            req_qty = 2 if lvl < 48 else 3

        # Cumulative stat bonuses at this enhancement level
        atk_bonus = 1 + (lvl // 3)
        flat_dmg_bonus = lvl
        ac_bonus = 1 + (lvl // 5)
        durability_bonus = lvl * 5

        levels[lvl] = {
            "target_level": lvl,
            "bracket": bracket,
            "base_success_pct": base_success_pct,
            "safeguard_success_pct": min(95, base_success_pct + 25) if safeguard_available else base_success_pct,
            "downgrade_on_fail": downgrade_on_fail,
            "safeguard_available": safeguard_available,
            "safeguard_col_cost": safeguard_col_cost,
            "col_cost": col_cost,
            "required_material": req_material,
            "required_qty": req_qty,
            "cumulative_bonuses": {
                "weapon_atk_bonus": atk_bonus,
                "weapon_flat_dmg": flat_dmg_bonus,
                "armor_ac_bonus": ac_bonus,
                "max_durability_bonus": durability_bonus
            },
            "evolution_breakpoint": ENHANCEMENT_EVOLUTION_BREAKPOINTS.get(lvl)
        }

    return {
        "max_level": 50,
        "safeguard_bonus_pct": 25,
        "evolution_breakpoints": ENHANCEMENT_EVOLUTION_BREAKPOINTS,
        "levels": levels
    }


LISBETH_ENHANCEMENT_MATRIX = _build_lisbeth_enhancement_matrix()


# ==============================================================================
# 4. ALCHEMY & PROVISIONS BOOK (15 CAMPFIRE MEALS + 20 ALCHEMICAL CONCOCTIONS)
# ==============================================================================

ALCHEMY_AND_PROVISIONS_BOOK = {
    # --------------------------------------------------------------------------
    # A. CAMPFIRE CULINARY MEALS (15 Meals)
    # --------------------------------------------------------------------------
    "campfire_culinary_meals": {
        "meal_wolf_heart_marrow_stew": {
            "id": "meal_wolf_heart_marrow_stew",
            "name": "Wolf-Heart Marrow Stew",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Wolf Marrow": 1, "Wild Roots": 1},
            "crafting_dc": 10,
            "build_time_minutes": 15,
            "potency_dice": "2d8+5 HP",
            "buff_effect": "[Wolf-Heart Vigor]: +15 Max HP and +2 STR for 5 turns.",
            "desc": "Thick, steaming marrow broth infused with Pohatcong wild roots that supercharges frontline vigor."
        },
        "meal_roasted_boar_ribs": {
            "id": "meal_roasted_boar_ribs",
            "name": "Charred Dire-Boar Ribs",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Raw Boar Flank": 1, "Salted Moss": 1},
            "crafting_dc": 10,
            "build_time_minutes": 15,
            "potency_dice": "2d10+5 Temp HP",
            "buff_effect": "[Boar's Resilience]: +20 Temporary HP and +2 Physical Damage for 5 turns.",
            "desc": "Crispy fire-charred ribs seasoned with cavern rock-moss, packing dense caloric fortification."
        },
        "meal_spiced_aether_herb_broth": {
            "id": "meal_spiced_aether_herb_broth",
            "name": "Spiced Aether-Herb Infusion",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Aether-Herb": 1, "Bottled Water": 1},
            "crafting_dc": 10,
            "build_time_minutes": 10,
            "potency_dice": "2d6+10 Resource",
            "buff_effect": "[Aetheric Focus]: +20% Combat Resource generation and cleanses [Fatigue] for 5 turns.",
            "desc": "Fragrant herbal tea that clears neural strain and accelerates combat resource flow."
        },
        "meal_dire_scavenger_skewer": {
            "id": "meal_dire_scavenger_skewer",
            "name": "Dire Scavenger Flame-Skewer",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Scrap Meat": 1, "Runic Lichen": 1},
            "crafting_dc": 11,
            "build_time_minutes": 10,
            "potency_dice": "2d6+4 HP",
            "buff_effect": "[Scavenger's Grit]: +10 HP recovery and +10% Critical Strike chance for 5 turns.",
            "desc": "Quick field skewer dusted with luminescent lichen that sharpens predatory twitch reflexes."
        },
        "meal_musconetcong_trout_bake": {
            "id": "meal_musconetcong_trout_bake",
            "name": "Musconetcong Foil-Baked Mana Trout",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Silver-Scale Trout": 1, "Wild Garlic": 1},
            "crafting_dc": 12,
            "build_time_minutes": 15,
            "potency_dice": "3d6+6 HP",
            "buff_effect": "[River-Current Agility]: +2 DEX, +10ft Swim/Move speed, and +1 AC vs Ranged for 6 turns.",
            "desc": "Caught in the cold, mana-charged rapids east of Hackettstown and steamed in wild ramp leaves."
        },
        "meal_pequest_snapping_turtle_soup": {
            "id": "meal_pequest_snapping_turtle_soup",
            "name": "Pequest Armored-Snapper Kettle Soup",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Snapper Shell Meat": 1, "Bog Tubers": 2},
            "crafting_dc": 13,
            "build_time_minutes": 25,
            "potency_dice": "3d8+10 HP",
            "buff_effect": "[Tortoise Shell Poise]: +2 Physical DR and Advantage against Knockdown for 6 turns.",
            "desc": "A rich hunter's stew simmered inside an inverted snapping turtle carapace over glowing coals."
        },
        "meal_great_meadows_onion_braise": {
            "id": "meal_great_meadows_onion_braise",
            "name": "Great Meadows Black-Dirt Venison Braise",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Mutated Venison Loin": 1, "Black-Dirt Sweet Onion": 2},
            "crafting_dc": 13,
            "build_time_minutes": 20,
            "potency_dice": "3d8+8 HP",
            "buff_effect": "[Glacial Fen Endurance]: +2 CON, +15 Max HP, and +2 to Saving Throws vs Disease/Poison for 6 turns.",
            "desc": "Caramelized onions harvested from the fertile glacial lakebed of Great Meadows braised with tender venison."
        },
        "meal_pine_barrens_cranberry_pemmican": {
            "id": "meal_pine_barrens_cranberry_pemmican",
            "name": "Wharton Bog-Cranberry & Tallow Pemmican",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Rendered Beast Tallow": 1, "Tart Bog-Cranberries": 2, "Scrap Meat": 1},
            "crafting_dc": 12,
            "build_time_minutes": 20,
            "potency_dice": "2d8+10 HP",
            "buff_effect": "[Pine-Runner Stamina]: Halves overland travel exhaustion for 12 hours and grants +2 WIS (Perception).",
            "desc": "High-density trail cake pressed from dried game, rendered marrow fat, and acidic red bog-berries."
        },
        "meal_hacklebarney_mushroom_risotto": {
            "id": "meal_hacklebarney_mushroom_risotto",
            "name": "Hacklebarney Glow-Morel Skillet Rice",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Bioluminescent Morel": 2, "Survival Rations": 1, "Bottled Water": 1},
            "crafting_dc": 14,
            "build_time_minutes": 20,
            "potency_dice": "4d6+8 HP",
            "buff_effect": "[Mycelial Mind-Link]: +2 INT, +15 Max Flux/Psi-Strain, and Darkvision (60ft) for 6 turns.",
            "desc": "Earthy forest mushrooms that glow soft violet in the pan, fortifying synaptic pathways against psychic strain."
        },
        "meal_delaware_shad_plank_roast": {
            "id": "meal_delaware_shad_plank_roast",
            "name": "Water-Gap Cedar-Planked Shad",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Delaware River Shad": 1, "Cedar Bark Plank": 1, "Aether-Herb": 1},
            "crafting_dc": 14,
            "build_time_minutes": 25,
            "potency_dice": "4d8+10 HP",
            "buff_effect": "[Updraft Grace]: +2 to Initiative, +2 to Dodge/DEX saves, and +10% Skill Mastery gain for 6 turns.",
            "desc": "Nailed to an aromatic red-cedar plank and slow-roasted beside the campfire in traditional Lenape river style."
        },
        "meal_oxford_miners_cinder_pasty": {
            "id": "meal_oxford_miners_cinder_pasty",
            "name": "Oxford Furnace Miner's Iron-Crust Pasty",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Scrap Meat": 2, "Wild Roots": 2, "Rendered Beast Tallow": 1},
            "crafting_dc": 12,
            "build_time_minutes": 20,
            "potency_dice": "3d8+6 HP",
            "buff_effect": "[Subterranean Grit]: +15 Temp HP and +10 Fire/Heat Resistance inside mines and forges for 8 turns.",
            "desc": "A crimped pastry pocket baked on a heated iron shovel blade, keeping warm for hours in deep adits."
        },
        "meal_bucks_county_pheasant_pot_pie": {
            "id": "meal_bucks_county_pheasant_pot_pie",
            "name": "Ringing-Rocks Pheasant & Herb Pot",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Sonic-Plume Pheasant": 1, "Wild Roots": 1, "Aether-Herb": 1},
            "crafting_dc": 15,
            "build_time_minutes": 25,
            "potency_dice": "4d8+12 HP",
            "buff_effect": "[Harmonic Composure]: Immunity to [Staggered] and [Deafened], plus +1 to all Attack rolls for 6 turns.",
            "desc": "Braised game bird whose acoustic-resonant feathers impart a calm, unshakeable inner rhythm."
        },
        "meal_round_valley_leviathan_ceviche": {
            "id": "meal_round_valley_leviathan_ceviche",
            "name": "Round Valley Abyssal-Eel Citrus Cure",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Abyssal Eel Fillet": 1, "Acidic Citrus Slurry": 1, "Runic Lichen": 1},
            "crafting_dc": 16,
            "build_time_minutes": 15,
            "potency_dice": "5d8+10 HP",
            "buff_effect": "[Hydro-voltaic Surge]: Melee and ranged attacks deal +1d6 bonus Lightning damage for 6 turns.",
            "desc": "Translucent deep-reservoir eel cured in sharp citrus and glowing lichen, tingling with live bio-electricity."
        },
        "meal_kittatinny_storm_roc_omelet": {
            "id": "meal_kittatinny_storm_roc_omelet",
            "name": "Sunfish Crest Storm-Roc Skillet Omelet",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Storm-Roc Egg": 1, "Wild Garlic": 1, "Bioluminescent Morel": 1},
            "crafting_dc": 17,
            "build_time_minutes": 20,
            "potency_dice": "6d8+15 HP",
            "buff_effect": "[Thunderbird Vitality]: +25 Max HP, +10ft Movement Speed, and +15 Lightning Resistance for 8 turns.",
            "desc": "A single speckled egg from the Kittatinny cliffs feeds an entire four-person vanguard party with crackling energy."
        },
        "meal_sovereign_chimera_feast": {
            "id": "meal_sovereign_chimera_feast",
            "name": "Torvald's Sovereign Vanguard Raid-Roast",
            "category": "Campfire Culinary Meal",
            "ingredients": {"Prime Chimera Sirloin": 2, "Rendered Chimera Marrow": 1, "Aether-Herb": 2, "Black-Dirt Sweet Onion": 2},
            "crafting_dc": 19,
            "build_time_minutes": 35,
            "potency_dice": "8d8+25 HP",
            "buff_effect": "[Sovereign Well-Fed Aura]: Party-wide +30 Max HP, +2 to all Core Stats, and +2 DR for 10 turns.",
            "desc": "The ultimate pre-raid banquet recipe from the Iron Spoke Taphouse, basted in liquid aether-marrow."
        }
    },

    # --------------------------------------------------------------------------
    # B. ALCHEMICAL POTIONS, STIMS, ANTIVENOMS, IMMUNOSUPPRESSANTS & BOMBS (20)
    # --------------------------------------------------------------------------
    "alchemical_concoctions": {
        # --- HEALING & RESOURCE POTIONS (5) ---
        "alchemy_crimson_triage_draught": {
            "id": "alchemy_crimson_triage_draught",
            "name": "Crimson Triage Coagulant Vial",
            "category": "Alchemical Potion",
            "ingredients": {"Aether-Herb": 1, "Bottled Water": 1},
            "crafting_dc": 10,
            "build_time_minutes": 10,
            "potency_dice": "2d8+6 HP",
            "buff_effect": "Instantly restores 2d8+6 HP and staunching all active [Bleed] effects.",
            "desc": "Standard ruby-red field potion distilled with astringent aether-root to seal lacerations in seconds."
        },
        "alchemy_high_potency_vita_elixir": {
            "id": "alchemy_high_potency_vita_elixir",
            "name": "Clinton Red-Mill High-Vita Elixir",
            "category": "Alchemical Potion",
            "ingredients": {"Aether-Herb": 2, "Rendered Chimera Marrow": 1, "Bottled Water": 1},
            "crafting_dc": 14,
            "build_time_minutes": 20,
            "potency_dice": "4d10+15 HP",
            "buff_effect": "Restores 4d10+15 HP and grants +5 HP regeneration/turn for 3 turns.",
            "desc": "Centrifuged in the Clinton alchemical mill; glows with dense crimson vitality."
        },
        "alchemy_sapphire_flux_condensate": {
            "id": "alchemy_sapphire_flux_condensate",
            "name": "Sapphire Ley-Flux Condensate",
            "category": "Alchemical Potion",
            "ingredients": {"Runic Lichen": 2, "Quartz Resonance Prism": 1, "Bottled Water": 1},
            "crafting_dc": 13,
            "build_time_minutes": 15,
            "potency_dice": "3d10+15 Resource",
            "buff_effect": "Restores 3d10+15 Flux/Devotion/Poise/Focus or vents -30% Psi-Strain/Heat.",
            "desc": "Chilled liquid mana that hums against the glass vial, instantly replenishing depleted class resources."
        },
        "alchemy_sovereign_panacea_flask": {
            "id": "alchemy_sovereign_panacea_flask",
            "name": "Dr. Varek's Sovereign Cellular Panacea",
            "category": "Alchemical Potion",
            "ingredients": {"Pure Mana Core": 1, "Bioluminescent Morel": 2, "Aether-Herb": 3},
            "crafting_dc": 18,
            "build_time_minutes": 30,
            "potency_dice": "8d10+30 HP",
            "buff_effect": "Restores 8d10+30 HP, cleanses all non-surgical debuffs, and bypasses Divine Healing Penalties.",
            "desc": "A pressurized gold-capped injector of bio-aetheric stem catalyst that heals grafted and organic tissue alike."
        },
        "alchemy_phoenix_marrow_resuscitator": {
            "id": "alchemy_phoenix_marrow_resuscitator",
            "name": "Thermal Marrow Auto-Injector",
            "category": "Alchemical Potion",
            "ingredients": {"Rendered Chimera Marrow": 2, "Anthracite Pyro-Prism": 1},
            "crafting_dc": 16,
            "build_time_minutes": 25,
            "potency_dice": "5d8+20 HP",
            "buff_effect": "Can be administered as a Reaction during the 10-Second Shatter Window to revive a 0 HP ally at 35% HP.",
            "desc": "Spring-loaded cardiac syringe that jump-starts a failing avatar heart before polygon shatter completes."
        },

        # --- COMBAT STIMS (4) ---
        "alchemy_adrenaline_overclock_stim": {
            "id": "alchemy_adrenaline_overclock_stim",
            "name": "Phillipsburg Adrenaline-Overclock Stim",
            "category": "Combat Stim",
            "ingredients": {"Mutated Sinew Cord": 1, "Runic Lichen": 1, "Corroded Micro-Capacitor": 1},
            "crafting_dc": 13,
            "build_time_minutes": 15,
            "potency_dice": "+15ft Speed / +2 ATK",
            "buff_effect": "Grants +2 to Attack rolls, +15ft Movement Speed, and +1 Bonus Action for 3 turns.",
            "desc": "An electro-chemical combat inhalant that dilates time perception into crisp cyan wireframe vectors."
        },
        "alchemy_iron_skin_calcifier": {
            "id": "alchemy_iron_skin_calcifier",
            "name": "Basalt-Salt Epidermal Calcifier",
            "category": "Combat Stim",
            "ingredients": {"Hardened Chitin Plates": 1, "Salted Moss": 2},
            "crafting_dc": 12,
            "build_time_minutes": 15,
            "potency_dice": "3d6+10 Temp HP",
            "buff_effect": "Grants +3 AC and DR 3 Physical for 4 turns, at the cost of -5ft Movement Speed.",
            "desc": "Temporarily hardens skin and outer armor seams into grey basaltic stone."
        },
        "alchemy_neural_clarity_ampoule": {
            "id": "alchemy_neural_clarity_ampoule",
            "name": "Ghost-Lake Neural Clarity Ampoule",
            "category": "Combat Stim",
            "ingredients": {"Bioluminescent Morel": 1, "Aether-Herb": 1, "Silver-Scale Trout": 1},
            "crafting_dc": 14,
            "build_time_minutes": 15,
            "potency_dice": "+3 INT/WIS Saves",
            "buff_effect": "Cures [Cognitive Stress], grants Advantage on WIS/INT saves against cosmic horror, and +2 Spell Attack for 5 turns.",
            "desc": "Snapped under the nose to banish auditory glitches and stabilize the mind inside non-Euclidean rifts."
        },
        "alchemy_berserker_ichor_injector": {
            "id": "alchemy_berserker_ichor_injector",
            "name": "Blood-Shroud Crimson Fury Ichor",
            "category": "Combat Stim",
            "ingredients": {"Rendered Chimera Marrow": 2, "Wolf Marrow": 1},
            "crafting_dc": 15,
            "build_time_minutes": 20,
            "potency_dice": "+2d6 Melee Damage",
            "buff_effect": "+4 STR, +2d6 bonus melee damage, and immunity to Fear for 4 turns, but suffers -2 AC.",
            "desc": "Illicit Scotts Mountain combat stim that floods the musculature with predatory chimera rage."
        },

        # --- ANTIVENOMS & ENVIRONMENTAL PURIFIERS (3) ---
        "alchemy_basilisk_antivenom": {
            "id": "alchemy_basilisk_antivenom",
            "name": "Polyvalent Chimera & Basilisk Antivenom",
            "category": "Antivenom",
            "ingredients": {"Hardened Chitin Plates": 1, "Wild Garlic": 2, "Bottled Water": 1},
            "crafting_dc": 11,
            "build_time_minutes": 10,
            "potency_dice": "Cleanse + 2d6 HP",
            "buff_effect": "Instantly neutralizes all [Poison], [Venom], and [Petrification] buildup; grants Poison Immunity for 5 turns.",
            "desc": "Milked and refined from mutated quarry serpents to halt necrotic venom and stone-curse calcification."
        },
        "alchemy_rad_scrubber_saline": {
            "id": "alchemy_rad_scrubber_saline",
            "name": "Prussian-Blue Aether-Rad Scrubber",
            "category": "Antivenom",
            "ingredients": {"Salted Moss": 2, "Frayed Copper Wiring": 1, "Bottled Water": 1},
            "crafting_dc": 14,
            "build_time_minutes": 15,
            "potency_dice": "Cleanse Radiation/Blight",
            "buff_effect": "Flushes [Irradiated] and [Mana-Sludge Toxicity]; grants +20 Radiant/Necrotic/Acid Resistance for 6 turns.",
            "desc": "Chelation tonic essential for surviving the Hudson mana-sludge and Oyster Creek containment vaults."
        },
        "alchemy_firedamp_lung_gel": {
            "id": "alchemy_firedamp_lung_gel",
            "name": "Anthracite Firedamp Breather-Gel",
            "category": "Antivenom",
            "ingredients": {"Runic Lichen": 2, "Rendered Beast Tallow": 1},
            "crafting_dc": 12,
            "build_time_minutes": 10,
            "potency_dice": "2 Hours Breath Ward",
            "buff_effect": "Coats bronchial passages to grant immunity to subterranean methane, Malboro spores, and toxic swamp gas for 2 hours.",
            "desc": "Applied inside a bandana or respirator before descending into unventilated mine shafts."
        },

        # --- STRAIN IMMUNOSUPPRESSANTS (4) ---
        "alchemy_mercer_strain_suppressant": {
            "id": "alchemy_mercer_strain_suppressant",
            "name": "Doc Mercer's Amber Immunosuppressant",
            "category": "Strain Immunosuppressant",
            "ingredients": {"Aether-Herb": 2, "Bioluminescent Morel": 1, "Rendered Chimera Marrow": 1},
            "crafting_dc": 14,
            "build_time_minutes": 20,
            "potency_dice": "-10 Graft Strain",
            "buff_effect": "Temporarily increases Max Graft Strain capacity by +10 and suppresses [System Rejection] penalties for 6 hours.",
            "desc": "Doc Mercer's signature under-cellar prescription for heavies running one too many golem pistons."
        },
        "alchemy_cellular_reknit_accelerant": {
            "id": "alchemy_cellular_reknit_accelerant",
            "name": "Bio-Splicer Cellular Suture Serum",
            "category": "Strain Immunosuppressant",
            "ingredients": {"Philosopher's Silt": 1, "Aether-Herb": 2, "Bottled Water": 1},
            "crafting_dc": 16,
            "build_time_minutes": 25,
            "potency_dice": "-6h Post-Op Timer",
            "buff_effect": "Accelerates Post-Op Cellular Re-Knitting by 6 hours and grants Advantage on the DC 13 CON save when using graft actives.",
            "desc": "While magical healing cannot cure Post-Op Sickness, this alchemical catalyst feeds raw mineral nucleotides to knitting tissue."
        },
        "alchemy_leyline_myelin_lubricant": {
            "id": "alchemy_leyline_myelin_lubricant",
            "name": "Conductive Myelin-Sheath Tonic",
            "category": "Strain Immunosuppressant",
            "ingredients": {"Silvered Ley-Wire": 1, "Runic Lichen": 2, "Bottled Water": 1},
            "crafting_dc": 15,
            "build_time_minutes": 20,
            "potency_dice": "-15% Graft ASF",
            "buff_effect": "Reduces Arcane Spell Failure (ASF %) from metallic/golem grafts by 15% for 8 turns.",
            "desc": "Insulates organic nerve endings from the electromagnetic interference of heavy brass and iron prosthetics."
        },
        "alchemy_chimera_elemental_stabilizer": {
            "id": "alchemy_chimera_elemental_stabilizer",
            "name": "Biphasic Elemental Equilibrium Draught",
            "category": "Strain Immunosuppressant",
            "ingredients": {"Philosopher's Silt": 1, "Quartz Resonance Prism": 2, "Bioluminescent Morel": 1},
            "crafting_dc": 18,
            "build_time_minutes": 30,
            "potency_dice": "Suppress Elemental Clash",
            "buff_effect": "Prevents lethal rejection between opposing elemental grafts (Fire + Ice) for 4 hours and grants +10 All Elemental Resist.",
            "desc": "Suspends colloidal quartz buffers in the bloodstream to keep rival elemental organs from detonating."
        },

        # --- CORROSIVE & ELEMENTAL BOMBS (4) ---
        "alchemy_thorne_vitriol_flask": {
            "id": "alchemy_thorne_vitriol_flask",
            "name": "Dr. Thorne's Concentrated Vitriol Bomb",
            "category": "Corrosive Bomb",
            "ingredients": {"Acidic Citrus Slurry": 2, "Hardened Chitin Plates": 1, "Corroded Micro-Capacitor": 1},
            "crafting_dc": 13,
            "build_time_minutes": 15,
            "potency_dice": "3d8 Acid",
            "buff_effect": "Thrown (30ft, 10ft radius): Deals 3d8 Acid damage and permanently dissolves 2 points of enemy Armor Class / DR.",
            "desc": "A pressurized borosilicate globe filled with smoking green alchemical acid that eats through golem iron like paper."
        },
        "alchemy_liquid_aether_frost_grenade": {
            "id": "alchemy_liquid_aether_frost_grenade",
            "name": "Glitch-Freeze Cryo-Ampoule Bomb",
            "category": "Corrosive Bomb",
            "ingredients": {"Refined Aether-Flux Vial": 1, "Silver-Scale Trout": 1, "Quartz Resonance Prism": 1},
            "crafting_dc": 14,
            "build_time_minutes": 15,
            "potency_dice": "3d8 Cold",
            "buff_effect": "Thrown (30ft, 15ft radius): Deals 3d8 Cold damage and reduces enemy movement speed by 50% (DC 14 CON or Frozen 1 turn).",
            "desc": "Shatters on impact into a jagged cloud of sub-zero polygon frost."
        },
        "alchemy_thermite_slag_pitch_jar": {
            "id": "alchemy_thermite_slag_pitch_jar",
            "name": "Bethlehem Thermite-Slag Incendiary Jar",
            "category": "Corrosive Bomb",
            "ingredients": {"Scrap Iron Plate": 2, "Rendered Beast Tallow": 1, "Anthracite Pyro-Prism": 1},
            "crafting_dc": 15,
            "build_time_minutes": 20,
            "potency_dice": "4d8 Fire",
            "buff_effect": "Thrown (30ft, 10ft zone): Deals 4d8 Fire damage and creates a 2,500°C molten slag puddle (2d6 fire/turn for 3 turns).",
            "desc": "Ignited by a magnesium-rune fuse; burns underwater and melts through reinforced vault doors."
        },
        "alchemy_uv_flashbang_globe": {
            "id": "alchemy_uv_flashbang_globe",
            "name": "Ogdensburg UV-Willemite Flash-Globe",
            "category": "Corrosive Bomb",
            "ingredients": {"Sterling Hill UV-Willemite": 1, "Corroded Micro-Capacitor": 1, "Acoustic Brass Ingot": 1},
            "crafting_dc": 15,
            "build_time_minutes": 15,
            "potency_dice": "3d6 Radiant-Sonic",
            "buff_effect": "Thrown (40ft, 20ft radius): Deals 3d6 Radiant/Sonic damage, reveals all invisible foes, and Blinds/Stuns (DC 15 CON).",
            "desc": "Combines a shortwave UV willemite discharge with an acoustic brass whistle to overwhelm enemy sensors."
        }
    }
}


# ==============================================================================
# 5. EXTENDED CANONICAL GRAFTS (25 BIO-MECHANICAL & MONSTER GRAFTS)
#    & GOLEM GRAFT SURGERY BOOK
# ==============================================================================
# 4 Canonical Categories:
#   1. "Runic Golem Grafts"
#   2. "Creature/Beast Grafts"
#   3. "MageTech & Aetheric Grafts"
#   4. "Racial/Planar Grafts"
# 6 Strict Anatomical Slots:
#   "Head", "Torso", "Left Arm", "Right Arm", "Legs", "Internal/Spine"

EXTENDED_CANONICAL_GRAFTS = {
    # --------------------------------------------------------------------------
    # CATEGORY 1: RUNIC GOLEM GRAFTS (6 Grafts)
    # --------------------------------------------------------------------------
    "basalt_carapace_plating": {
        "key": "basalt_carapace_plating",
        "name": "Basalt Carapace Plating",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "torso", "dermal"],
        "tier": 1,
        "harvest_dc": 13,
        "surgery_dc": 13,
        "surgery_fee_col": 350,
        "col_cost": 350,
        "procedure_hours": "1d4+2",
        "strain": 12,
        "element": "earth",
        "arcane_spell_failure_pct": 15,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"CON": 2},
        "active_ability": "Lithic Hunker (Bonus Action, 1/turn ICD): Lock basalt plates to gain +4 AC and immunity to forced movement until next turn.",
        "passive_effect": "+2 AC, DR 2 Physical, immunity to subterranean seismic tremors.",
        "effect": "+2 CON, +2 AC, DR 2 Physical, Lithic Hunker active.",
        "source_monster": "Silt-Marrow the Unhewn / Oxford Quarry Golems",
        "description": "Dense hexagonal basalt plates anchored directly to the ribcage and clavicle with runic brass rivets."
    },
    "golem_hydraulic_arm": {
        "key": "golem_hydraulic_arm",
        "name": "Golem Hydraulic Arm",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Right Arm",
        "allowed_slots": ["Left Arm", "Right Arm", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 2,
        "harvest_dc": 15,
        "surgery_dc": 16,
        "surgery_fee_col": 1800,
        "col_cost": 1800,
        "procedure_hours": "1d4+2",
        "strain": 15,
        "element": "physical",
        "arcane_spell_failure_pct": 20,
        "divine_healing_penalty_pct": 15,
        "stat_bonuses": {"STR": 2},
        "active_ability": "Pneumatic Pile-Bunker (Action, 1/turn ICD): Unleash a steam-driven punch dealing 3d8 + STR bludgeoning damage and shredding -2 AC.",
        "passive_effect": "+2 STR, +10 unarmed bludgeoning damage, Advantage on checks to breach doors or bend bars.",
        "effect": "+2 STR, +10 unarmed damage, Pneumatic Pile-Bunker strike.",
        "source_monster": "Bethlehem / Andover Siege Golems",
        "description": "A heavy cast-iron and brass hydraulic prosthetic limb that vents pressurized steam with every clench of the fist."
    },
    "silt_marrow_geothermal_core": {
        "key": "silt_marrow_geothermal_core",
        "name": "Silt-Marrow Geothermal Core",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "Torso", "spine", "torso", "dermal"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2000,
        "col_cost": 2000,
        "procedure_hours": "1d4+2",
        "strain": 15,
        "element": "fire",
        "arcane_spell_failure_pct": 15,
        "divine_healing_penalty_pct": 15,
        "stat_bonuses": {"STR": 1, "CON": 1},
        "active_ability": "Geothermal Geyser Vent (Reaction/Bonus Action, 1/turn ICD): Erupt scalding steam in a 10ft radius for 2d8 Fire damage.",
        "passive_effect": "1d6 Fire retaliation to melee attackers and +10 Fire Resistance.",
        "effect": "+1 STR, +1 CON, 1d6 Fire retaliation, +10 Fire Resist, Geothermal Geyser Vent.",
        "source_monster": "Silt-Marrow the Unhewn (Oxford Mine Boss)",
        "description": "A superheated runic magma-ventricle plumbed into the thoracic aorta, circulating pressurized geothermal energy."
    },
    "vanth_adamantine_shard": {
        "key": "vanth_adamantine_shard",
        "name": "Vanth Adamantine Rib-Shard",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "Internal/Spine", "torso", "dermal", "spine"],
        "tier": 3,
        "harvest_dc": 19,
        "surgery_dc": 20,
        "surgery_fee_col": 7800,
        "col_cost": 7800,
        "procedure_hours": "1d4+2",
        "strain": 18,
        "element": "physical",
        "arcane_spell_failure_pct": 20,
        "divine_healing_penalty_pct": 20,
        "stat_bonuses": {"CON": 3},
        "active_ability": "Adamantine Aegis Lock (Reaction, 1/turn ICD): Reduce the damage of an incoming lethal or critical strike by 50%.",
        "passive_effect": "Turns all Critical Hits against the wearer into normal hits; grants DR 4 Physical.",
        "effect": "+3 CON, Critical Hit Immunity, DR 4 Physical, Adamantine Aegis Lock.",
        "source_monster": "Vanth Reaper-Automaton (Laurel Hill / Raid Stratum)",
        "description": "Subdermal adamantine sternum-plates salvaged from an immortal psychopomp construct."
    },
    "tonberry_grudge_lantern": {
        "key": "tonberry_grudge_lantern",
        "name": "Tonberry Grudge-Heart Furnace",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Left Arm",
        "allowed_slots": ["Left Arm", "Right Arm", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2200,
        "col_cost": 2200,
        "procedure_hours": "1d4+2",
        "strain": 14,
        "element": "shadow",
        "arcane_spell_failure_pct": 10,
        "divine_healing_penalty_pct": 15,
        "stat_bonuses": {"WIS": 1, "CON": 1},
        "active_ability": "Karma Discharge (Action, 1/turn ICD): Project a pale green lantern beam dealing True damage equal to 2x total hits taken this combat.",
        "passive_effect": "Stores +1 Grudge Counter whenever you or a companion takes damage (max 10); +1 damage per counter.",
        "effect": "+1 WIS, +1 CON, Grudge Counter scaling, Karma Discharge beam.",
        "source_monster": "Subterranean Grudge-Stalker (Lost River Caverns)",
        "description": "A wrist-integrated brass-and-bone oil lantern fed by the user's accumulated pain telemetry."
    },
    "bulette_dorsal_carapace": {
        "key": "bulette_dorsal_carapace",
        "name": "Landshark Dorsal Trench-Fin",
        "category": "Runic Golem Grafts",
        "type": "golem",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "Torso", "spine", "torso", "dermal"],
        "tier": 2,
        "harvest_dc": 15,
        "surgery_dc": 16,
        "surgery_fee_col": 1650,
        "col_cost": 1650,
        "procedure_hours": "1d4+2",
        "strain": 13,
        "element": "earth",
        "arcane_spell_failure_pct": 15,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"STR": 1, "CON": 2},
        "active_ability": "Trench-Breach Leap (Action, 1/turn ICD): Leap 25ft and slam down, dealing 3d6 bludgeoning damage in 10ft and knocking foes Prone.",
        "passive_effect": "Tremorsense (30ft) and +2 AC against attacks of opportunity.",
        "effect": "+1 STR, +2 CON, 30ft Tremorsense, Trench-Breach Leap.",
        "source_monster": "I-80 Data-Trench Armored Bulette",
        "description": "A serrated alloy-chitin dorsal fin grafted along the thoracic vertebrae that senses ground vibrations through bedrock."
    },

    # --------------------------------------------------------------------------
    # CATEGORY 2: CREATURE / BEAST GRAFTS (9 Grafts)
    # --------------------------------------------------------------------------
    "chimeric_beast_claws": {
        "key": "chimeric_beast_claws",
        "name": "Chimeric Beast Claws",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Left Arm",
        "allowed_slots": ["Left Arm", "Right Arm", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 1,
        "harvest_dc": 12,
        "surgery_dc": 13,
        "surgery_fee_col": 300,
        "col_cost": 300,
        "procedure_hours": "1d4+2",
        "strain": 8,
        "element": "physical",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"STR": 1, "DEX": 1},
        "active_ability": "Rending Lunge (Bonus Action, 1/turn ICD): Slash for 1d8 + STR/DEX slashing damage and inflict [Bleed 3] for 3 turns.",
        "passive_effect": "Retractable obsidian talons grant 20ft Climb speed and 1d8 unarmed slashing damage.",
        "effect": "+1 STR, +1 DEX, 1d8 Unarmed Slashing + Bleed, 20ft Climb speed.",
        "source_monster": "Pohatcong / Wharton Chimeric Stalker",
        "description": "Razor-honed keratin-obsidian talon sheaths anchored directly into the distal phalanges."
    },
    "stalker_shadow_tendon": {
        "key": "stalker_shadow_tendon",
        "name": "Stalker Shadow-Tendon",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Legs",
        "allowed_slots": ["Legs", "legs", "leg_left", "leg_right"],
        "tier": 1,
        "harvest_dc": 13,
        "surgery_dc": 13,
        "surgery_fee_col": 380,
        "col_cost": 380,
        "procedure_hours": "1d4+2",
        "strain": 10,
        "element": "shadow",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"DEX": 2},
        "active_ability": "Shadow-Pounce Vault (Bonus Action, 1/turn ICD): Leap 20ft through dim light without provoking Opportunity Attacks.",
        "passive_effect": "+15ft Movement Speed and +4 to Stealth checks.",
        "effect": "+2 DEX, +15ft Speed, +4 Stealth, Shadow-Pounce Vault.",
        "source_monster": "Black River Gorge Night-Stalker",
        "description": "Elongated predatory Achilles tendons spliced into the lower legs for silent, explosive bounding leaps."
    },
    "wyrm_scale_sheath": {
        "key": "wyrm_scale_sheath",
        "name": "Wyrm-Scale Dermal Sheath",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "torso", "dermal"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2100,
        "col_cost": 2100,
        "procedure_hours": "1d4+2",
        "strain": 14,
        "element": "fire",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"CON": 1, "CHA": 1},
        "active_ability": "Draconic Presence Pulse (Bonus Action, 1/turn ICD): Force enemies within 15ft to make a DC 15 WIS save or become [Frightened].",
        "passive_effect": "+2 Natural AC, +15 Fire & Lightning Resistance, and Advantage on Intimidation checks.",
        "effect": "+1 CON, +1 CHA, +2 AC, +15 Fire/Lightning Resist, Draconic Presence.",
        "source_monster": "Kittatinny Ridge Wyrm / Delaware Drake",
        "description": "Iridescent draconic scales grafted across the shoulders and chest that refract elemental spellfire."
    },
    "rust_monster_feeler_whip": {
        "key": "rust_monster_feeler_whip",
        "name": "Oxidation Antenna Feeler-Whip",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Left Arm",
        "allowed_slots": ["Left Arm", "Right Arm", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 1,
        "harvest_dc": 13,
        "surgery_dc": 13,
        "surgery_fee_col": 400,
        "col_cost": 400,
        "procedure_hours": "1d4+2",
        "strain": 9,
        "element": "acid",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"DEX": 1},
        "active_ability": "Corrosive Lash (Action, 1/turn ICD): 15ft whip strike dealing 2d6 Acid damage and permanently corroding -2 enemy AC.",
        "passive_effect": "Ferrous Sense (detects metal caches and constructs within 60ft through walls).",
        "effect": "+1 DEX, 60ft Ferrous Sense, Corrosive Lash (-2 enemy AC).",
        "source_monster": "Hibernia Mine Rust-Scavenger",
        "description": "A prehensile, feathery chitinous antenna grafted to the forearm that instantly oxidizes non-mythic metals on contact."
    },
    "phase_spider_ethereal_spinneret": {
        "key": "phase_spider_ethereal_spinneret",
        "name": "Phase-Spider Ethereal Spinneret",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Right Arm",
        "allowed_slots": ["Left Arm", "Right Arm", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 2,
        "harvest_dc": 15,
        "surgery_dc": 16,
        "surgery_fee_col": 1900,
        "col_cost": 1900,
        "procedure_hours": "1d4+2",
        "strain": 12,
        "element": "arcane",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"DEX": 2},
        "active_ability": "Aether-Silk Tether & Blink (Bonus Action, 1/turn ICD): Fire a 40ft phase-web to pull yourself to a surface or [Restrain] a target (DC 15).",
        "passive_effect": "Ignore web/difficult terrain movement penalties; can walk on vertical surfaces.",
        "effect": "+2 DEX, Spider-Climb, Aether-Silk Tether & Blink.",
        "source_monster": "Paulinskill Viaduct Phase-Arachnid",
        "description": "An organic wrist-gland that extrudes tensile silk braided with dimensional phase-threads."
    },
    "malboro_bad_breath_gland": {
        "key": "malboro_bad_breath_gland",
        "name": "Malboro Miasma Pharyngeal Sac",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "Internal/Spine", "head", "ocular", "neural", "spine"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2300,
        "col_cost": 2300,
        "procedure_hours": "1d4+2",
        "strain": 15,
        "element": "poison",
        "arcane_spell_failure_pct": 5,
        "divine_healing_penalty_pct": 5,
        "stat_bonuses": {"CON": 2},
        "active_ability": "Noxious Miasma Cone (Action, 1/turn ICD): Exhale a 15ft cone of green spores; DC 15 CON save or inflict [Poisoned], [Blinded], and [Silenced] for 1 turn.",
        "passive_effect": "Complete immunity to inhaled poisons, nausea, and spore hazards.",
        "effect": "+2 CON, Inhaled Toxin Immunity, Noxious Miasma Cone.",
        "source_monster": "Great Swamp / Wharton Bog Malboro",
        "description": "A pulsating sub-mandibular botanical sac that synthesizes a cocktail of paralytic and hallucinogenic swamp spores."
    },
    "rathalos_flame_marrow_sac": {
        "key": "rathalos_flame_marrow_sac",
        "name": "Apex Wyvern Flame-Marrow Sac",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "Torso", "spine", "torso"],
        "tier": 3,
        "harvest_dc": 18,
        "surgery_dc": 20,
        "surgery_fee_col": 7500,
        "col_cost": 7500,
        "procedure_hours": "1d4+2",
        "strain": 17,
        "element": "fire",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"STR": 2, "CON": 2},
        "active_ability": "Sky-King Napalm Breath (Action, 1/turn ICD): Unleash a 25ft fireball blast dealing 4d10 Fire damage and igniting the ground.",
        "passive_effect": "+20 Fire Resistance; all melee and ranged weapon attacks deal +1d6 bonus Fire damage.",
        "effect": "+2 STR, +2 CON, +1d6 Weapon Fire dmg, +20 Fire Resist, Napalm Breath.",
        "source_monster": "Kittatinny Sovereign Sky-Wyvern",
        "description": "A pyrophoric organ sac implanted beside the lungs that atomizes lipid marrow into white-hot dragonfire."
    },
    "zinogre_fulgur_capacitor": {
        "key": "zinogre_fulgur_capacitor",
        "name": "Thunder-Wolf Fulgurite Dorsal Shell",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "Legs", "torso", "dermal", "legs"],
        "tier": 3,
        "harvest_dc": 18,
        "surgery_dc": 20,
        "surgery_fee_col": 7600,
        "col_cost": 7600,
        "procedure_hours": "1d4+2",
        "strain": 17,
        "element": "lightning",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"DEX": 2, "STR": 2},
        "active_ability": "Fulgur Howl Overcharge (Bonus Action, 1/turn ICD): Enter Thunder-Cloak state for 3 turns (+15ft speed, +1d8 lightning on hits, +2 AC).",
        "passive_effect": "Immunity to Lightning damage; absorbs electrical attacks to restore +10 Combat Resource.",
        "effect": "+2 DEX, +2 STR, Lightning Immunity/Absorption, Fulgur Howl Overcharge.",
        "source_monster": "Delaware Water Gap Fulgur-Garou",
        "description": "Symbiotic electro-chitin ridges housing live fulgur-bugs that supercharge the host's nervous system with blue lightning."
    },
    "displacer_tentacle_mantle": {
        "key": "displacer_tentacle_mantle",
        "name": "Phase-Panther Displacement Tentacles",
        "category": "Creature/Beast Grafts",
        "type": "biological",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "Left Arm", "Right Arm", "torso", "dermal"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2400,
        "col_cost": 2400,
        "procedure_hours": "1d4+2",
        "strain": 14,
        "element": "arcane",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 0,
        "stat_bonuses": {"DEX": 2},
        "active_ability": "Whip-Pad Flurry (Bonus Action, 1/turn ICD): Strike two targets within 10ft with barbed shoulder tentacles for 2d6 piercing damage each.",
        "passive_effect": "Optical Displacement: Projects your image 3ft askew, imposing Disadvantage on the first attack roll against you each round.",
        "effect": "+2 DEX, Optical Displacement (Disadvantage on incoming attacks), Tentacle Flurry.",
        "source_monster": "Pine Barrens Glitch-Panther",
        "description": "A pair of six-foot muscular shoulder tentacles tipped with horny barbs that refract light waves around the torso."
    },

    # --------------------------------------------------------------------------
    # CATEGORY 3: MAGETECH & AETHERIC GRAFTS (5 Grafts)
    # --------------------------------------------------------------------------
    "aether_resonant_ocular": {
        "key": "aether_resonant_ocular",
        "name": "Aether-Resonant Ocular Lens",
        "category": "MageTech & Aetheric Grafts",
        "type": "magetech",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "head", "ocular"],
        "tier": 1,
        "harvest_dc": 12,
        "surgery_dc": 13,
        "surgery_fee_col": 320,
        "col_cost": 320,
        "procedure_hours": "1d4+2",
        "strain": 10,
        "element": "arcane",
        "arcane_spell_failure_pct": 5,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"WIS": 2},
        "active_ability": "Telemetry Weakpoint Ping (Bonus Action, 1/turn ICD): Scan a target within 60ft to reveal its active_debuffs and grant +2 to hit.",
        "passive_effect": "Darkvision (120ft), Ley-Line Sight (+3 to Investigate/Perception for secret doors and traps).",
        "effect": "+2 WIS, 120ft Darkvision, +3 Investigate Secrets, Telemetry Ping.",
        "source_monster": "Scout Automaton / Artificer Synthesis",
        "description": "A multi-aperture brass-and-sapphire replacement eye that overlays glowing cyan rangefinding telemetry onto vision."
    },
    "neural_overclock_cortex": {
        "key": "neural_overclock_cortex",
        "name": "Neural Overclock Cortex",
        "category": "MageTech & Aetheric Grafts",
        "type": "magetech",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "head", "neural"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2500,
        "col_cost": 2500,
        "procedure_hours": "1d4+2",
        "strain": 18,
        "element": "arcane",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 15,
        "stat_bonuses": {"INT": 2},
        "active_ability": "Bullet-Time Co-Processor (Reaction, 1/turn ICD): Add +4 to a DEX saving throw or Initiative roll.",
        "passive_effect": "Expands Matrix Memory by +1 Active Ability Slot; +2 to Magi-Tech Hacking.",
        "effect": "+2 INT, +1 Active Ability Slot, Bullet-Time Co-Processor.",
        "source_monster": "Picatinny Tactical Logic-Core / Bell Labs Construct",
        "description": "A liquid-crystal synaptic bridge implanted at the base of the skull that parallelizes combat calculations."
    },
    "leyline_conduit_spine": {
        "key": "leyline_conduit_spine",
        "name": "Leyline Conduit Spine",
        "category": "MageTech & Aetheric Grafts",
        "type": "magetech",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "spine"],
        "tier": 2,
        "harvest_dc": 15,
        "surgery_dc": 16,
        "surgery_fee_col": 2200,
        "col_cost": 2200,
        "procedure_hours": "1d4+2",
        "strain": 14,
        "element": "arcane",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"INT": 1, "WIS": 1},
        "active_ability": "Spinal Flux Surge (Bonus Action, 1/turn ICD): Immediately restore +20 Combat Resource.",
        "passive_effect": "Harmonizes up to 2 installed Golem/Tech grafts (reducing total Arcane Spell Failure by -30%); +15 Max Combat Resource.",
        "effect": "+1 INT, +1 WIS, -30% Graft ASF, +15 Max Resource, Spinal Flux Surge.",
        "source_monster": "Centenary Collegium / Waterloo Artificer Relay",
        "description": "Gold-threaded quartz wave-guides woven along the spinal column to route pure mana smoothly around metallic grafts."
    },
    "pneuma_filter_gill_lung": {
        "key": "pneuma_filter_gill_lung",
        "name": "Pneuma-Filter Alchemical Gill-Lung",
        "category": "MageTech & Aetheric Grafts",
        "type": "magetech",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "Torso", "spine", "torso"],
        "tier": 1,
        "harvest_dc": 12,
        "surgery_dc": 13,
        "surgery_fee_col": 350,
        "col_cost": 350,
        "procedure_hours": "1d4+2",
        "strain": 9,
        "element": "none",
        "arcane_spell_failure_pct": 5,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"CON": 2},
        "active_ability": "Hyperbaric Oxygen Purge (Bonus Action, 1/turn ICD): Cleanse [Fatigue], [Poisoned], or [Staggered] and restore 2d6 HP.",
        "passive_effect": "Amphibious water-breathing (Round Valley / Delaware River) and complete immunity to toxic gas and smoke.",
        "effect": "+2 CON, Water-Breathing, Gas Immunity, Hyperbaric Purge.",
        "source_monster": "Round Valley Sunken Diver-Construct / Phillipsburg Lab",
        "description": "Lead-lined bronchial scrubbers and artificial gill-membranes that extract breathable oxygen from water or poison mist."
    },
    "beholder_anti_magic_ocular": {
        "key": "beholder_anti_magic_ocular",
        "name": "Null-Ocular Anti-Magic Lens",
        "category": "MageTech & Aetheric Grafts",
        "type": "magetech",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "head", "ocular"],
        "tier": 3,
        "harvest_dc": 19,
        "surgery_dc": 20,
        "surgery_fee_col": 8200,
        "col_cost": 8200,
        "procedure_hours": "1d4+2",
        "strain": 19,
        "element": "arcane",
        "arcane_spell_failure_pct": 10,
        "divine_healing_penalty_pct": 15,
        "stat_bonuses": {"INT": 2, "WIS": 2},
        "active_ability": "Null-Cone Glare (Action/Reaction, 1/turn ICD): Project a 30ft anti-magic cone that counterspells an enemy cast or strips active buffs.",
        "passive_effect": "Advantage on all Saving Throws against spells and magical effects; perceives raw mana weaves.",
        "effect": "+2 INT, +2 WIS, Spell Save Advantage, Null-Cone Glare counterspell.",
        "source_monster": "Central Eye of the Aberrant Overseer (Deep Labyrinth)",
        "description": "A stabilized aberrant central eye encased in a brass iris shutter that projects a dead-zone of pure null-aether."
    },

    # --------------------------------------------------------------------------
    # CATEGORY 4: RACIAL / PLANAR GRAFTS (5 Grafts)
    # --------------------------------------------------------------------------
    "illithid_psionic_tentacle_cortex": {
        "key": "illithid_psionic_tentacle_cortex",
        "name": "Phrenic Mind-Lash Tendril Matrix",
        "category": "Racial/Planar Grafts",
        "type": "planar",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "head", "neural"],
        "tier": 3,
        "harvest_dc": 18,
        "surgery_dc": 20,
        "surgery_fee_col": 7900,
        "col_cost": 7900,
        "procedure_hours": "1d4+2",
        "strain": 18,
        "element": "psionic",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"INT": 3, "CHA": 1},
        "active_ability": "Synaptic Mind-Blast (Action, 1/turn ICD): 20ft cone dealing 4d8 Psychic damage (bypasses AC) and stunning on failed DC 16 INT save.",
        "passive_effect": "60ft Telepathy, +25 Max Psi-Strain/Flux, and immunity to Psychic damage.",
        "effect": "+3 INT, +1 CHA, 60ft Telepathy, Psychic Immunity, Synaptic Mind-Blast.",
        "source_monster": "Astral Mind-Flayer Infiltrator (Montauk / Deep Rift)",
        "description": "Four subtle sub-dermal psionic tendrils grafted into the temporal lobes, humming with astral telepathy."
    },
    "primeval_linnorm_curse_heart": {
        "key": "primeval_linnorm_curse_heart",
        "name": "Primeval Linnorm Cairn-Heart",
        "category": "Racial/Planar Grafts",
        "type": "planar",
        "anatomical_slot": "Internal/Spine",
        "allowed_slots": ["Internal/Spine", "Torso", "spine", "torso"],
        "tier": 3,
        "harvest_dc": 20,
        "surgery_dc": 20,
        "surgery_fee_col": 8500,
        "col_cost": 8500,
        "procedure_hours": "1d4+2",
        "strain": 20,
        "element": "poison",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 5,
        "stat_bonuses": {"CON": 3, "STR": 2},
        "active_ability": "Death-Curse Retribution (Reaction, 1/turn ICD): When struck for >15% Max HP, curse the attacker (-3 to all rolls and 2d8 necrotic/turn).",
        "passive_effect": "Regenerates +5 HP at the start of every turn (unless hit by Cold-Iron); +25 Max HP.",
        "effect": "+3 CON, +2 STR, +25 Max HP, +5 HP/turn Regen, Death-Curse Retribution.",
        "source_monster": "Primeval Crag-Linnorm (Catskill / Shawangunk High Peaks)",
        "description": "A secondary primordial draconic heart that beats six times a minute with ancient, vengeful vitality."
    },
    "wendigo_permafrost_antler": {
        "key": "wendigo_permafrost_antler",
        "name": "Wendigo Permafrost Crown-Antlers",
        "category": "Racial/Planar Grafts",
        "type": "planar",
        "anatomical_slot": "Head",
        "allowed_slots": ["Head", "head"],
        "tier": 2,
        "harvest_dc": 16,
        "surgery_dc": 16,
        "surgery_fee_col": 2400,
        "col_cost": 2400,
        "procedure_hours": "1d4+2",
        "strain": 14,
        "element": "ice",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 5,
        "stat_bonuses": {"STR": 2, "WIS": 1},
        "active_ability": "Howl of the Glitch-Blizzard (Action, 1/turn ICD): 15ft aura of freezing wind dealing 3d6 Cold damage and halving enemy speed.",
        "passive_effect": "+20 Cold Resistance; melee attacks deal +1d6 bonus Cold damage and heal you for 3 HP on kill.",
        "effect": "+2 STR, +1 WIS, +1d6 Cold Weapon dmg, +20 Cold Resist, Blizzard Howl.",
        "source_monster": "Poconos / High Point Frost-Wendigo",
        "description": "Jagged rime-encrusted bone antlers fused to the frontal bone that exhale a perpetual plume of sub-zero mist."
    },
    "leshen_ancient_heartwood": {
        "key": "leshen_ancient_heartwood",
        "name": "Leshen Ancient Heartwood Rib-Weave",
        "category": "Racial/Planar Grafts",
        "type": "planar",
        "anatomical_slot": "Torso",
        "allowed_slots": ["Torso", "Legs", "torso", "dermal", "legs"],
        "tier": 2,
        "harvest_dc": 15,
        "surgery_dc": 16,
        "surgery_fee_col": 2100,
        "col_cost": 2100,
        "procedure_hours": "1d4+2",
        "strain": 13,
        "element": "earth",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": -10,  # Actually enhances natural/divine healing!
        "stat_bonuses": {"WIS": 2, "CON": 1},
        "active_ability": "Briar-Root Snare (Action, 1/turn ICD): Erupt iron-bark roots in a 15ft square; DC 15 STR save or [Restrained] taking 2d6 piercing/turn.",
        "passive_effect": "+2 Natural AC, +10% incoming healing received, and woodland stride (ignore forest difficult terrain).",
        "effect": "+2 WIS, +1 CON, +2 AC, +10% Healing Received, Briar-Root Snare.",
        "source_monster": "Worthington / Stokes Forest Ancient Leshen",
        "description": "Living petrified iron-oak roots woven into the sternum that drink sunlight and groundwater to mend wounds."
    },
    "gleam_eyes_demonic_horn": {
        "key": "gleam_eyes_demonic_horn",
        "name": "The Gleam-Eyes Sovereign Demon Horn",
        "category": "Racial/Planar Grafts",
        "type": "planar",
        "anatomical_slot": "Right Arm",
        "allowed_slots": ["Head", "Left Arm", "Right Arm", "head", "left_arm", "right_arm", "arm_left", "arm_right"],
        "tier": 3,
        "harvest_dc": 20,
        "surgery_dc": 20,
        "surgery_fee_col": 9000,
        "col_cost": 9000,
        "procedure_hours": "1d4+2",
        "strain": 20,
        "element": "lightning",
        "arcane_spell_failure_pct": 0,
        "divine_healing_penalty_pct": 10,
        "stat_bonuses": {"STR": 3, "CON": 2, "CHA": 1},
        "active_ability": "Starburst Demon-Cleave (Action, 1/turn ICD): Execute a 4-hit incandescent blue-flame combo dealing 4d10 Slashing/Force damage.",
        "passive_effect": "Eyes glow with sovereign cyan fire; +2 to all Melee Attack and Damage rolls and immunity to [Fear].",
        "effect": "+3 STR, +2 CON, +1 CHA, +2 Melee ATK/DMG, Starburst Demon-Cleave.",
        "source_monster": "Stratum Sovereign Boss ('The Gleam Eyes' Analog)",
        "description": "A curved, cobalt-burning demonic horn grafted onto the brow or forearm-gauntlet, radiating overwhelming Floor-Boss terror."
    }
}


GOLEM_GRAFT_SURGERY_BOOK = {
    "anatomical_slots": ["Head", "Torso", "Left Arm", "Right Arm", "Legs", "Internal/Spine"],
    "auxiliary_slot_unlock_feat": "Adept Ripper",
    "global_proc_rule": "Procs cannot trigger Procs. A graft effect (heal, damage, phase) cannot trigger another graft effect. Hard 1/turn Internal Cooldown (ICD).",
    "surgery_tiers": {
        1: {
            "tier": 1,
            "name": "Tier 1: Minor Street / Clinic Splice",
            "fee_range_col": (250, 400),
            "medicine_dc": 13,
            "procedure_hours": "1d4+2",
            "level_range": "1-3"
        },
        2: {
            "tier": 2,
            "name": "Tier 2: Major Sub-Dermal & Magetech Implantation",
            "fee_range_col": (1200, 2500),
            "medicine_dc": 16,
            "procedure_hours": "1d4+2",
            "level_range": "4-10"
        },
        3: {
            "tier": 3,
            "name": "Tier 3: Apex Sovereign & Planar Chimera Surgery",
            "fee_range_col": (7500, 12000),
            "medicine_dc": 20,
            "procedure_hours": "1d4+2",
            "level_range": "11+"
        }
    },
    "grafter_feat_tree": {
        "novice_flesh_smith": {
            "tier": 1,
            "name": "Novice Flesh-Smith",
            "effect": "Can safely harvest Level 1-3 organs (+2 Harvest checks). Gains +1 Graft Slot Capacity and +10 Strain Tolerance."
        },
        "adept_ripper": {
            "tier": 2,
            "name": "Adept Ripper",
            "effect": "Can install MageTech and Runic Grafts without immediate Arcane Dissonance. Unlocks +1 Auxiliary Anatomical Slot (7 total slots)."
        },
        "master_thaumaturge": {
            "tier": 3,
            "name": "Master Thaumaturge",
            "effect": "Can fuse 2 organs before implantation. Reduces all graft Strain, ASF %, and Divine Healing penalties by 50%."
        },
        "apex_chimera": {
            "tier": 4,
            "name": "Apex Chimera",
            "effect": "Bypasses elemental Mutual Exclusivity (can stack opposing Fire + Ice grafts without rejection). Gains +2 Graft Slot Capacity and +20 Strain Tolerance."
        }
    },
    "arcano_splicer_feat_tree": {
        "bio_arcane_conduit": {
            "req_level": 1,
            "name": "Bio-Arcane Conduit",
            "effect": "Use biological grafts as an arcane focus. Reduces Arcane Spell Failure (ASF %) of tech/golem grafts by 15%."
        },
        "synthetic_somatics": {
            "req_level": 4,
            "name": "Synthetic Somatics",
            "effect": "Zero (0%) Arcane Spell Failure from all grafts. Can cast somatic components using graft micro-movements (hands-free)."
        },
        "chimera_magus": {
            "req_level": 8,
            "name": "Chimera Magus",
            "effect": "Once per short rest, take 1 Strain to change a spell's damage type to match your graft's element and deal +2d8 bonus damage."
        }
    },
    "post_op_cellular_reknitting": {
        "name": "Post-Op Sickness (Cellular Re-Knitting)",
        "max_hp_penalty_pct": 20,
        "dash_disabled": True,
        "graft_active_con_save_dc": 13,
        "graft_active_fail_damage": "1d6 necrotic",
        "safe_zone_cure_hours": 24,
        "light_travel_cure_hours": 48,
        "magical_healing_bypasses": False
    },
    "grafts": EXTENDED_CANONICAL_GRAFTS
}


# ==============================================================================
# 6. HELPER & EXECUTION FUNCTIONS FOR ITEMIZATION, SMITHING, SOCKETING & ALCHEMY
# ==============================================================================

def get_all_compendium_items_flat() -> dict:
    """Returns a flat dictionary mapping item `id` (and lowercase `name`) to item dict."""
    flat = {}
    for category_list in EQUIPMENT_COMPENDIUM.values():
        for item in category_list:
            flat[item["id"]] = item
            flat[item["name"].lower()] = item
    return flat


def lookup_equipment_item(query: str) -> dict | None:
    """Finds an item from EQUIPMENT_COMPENDIUM by exact ID, name, or substring."""
    if not query:
        return None
    q = str(query).strip().lower()
    flat = get_all_compendium_items_flat()
    if q in flat:
        return copy.deepcopy(flat[q])
    for category_list in EQUIPMENT_COMPENDIUM.values():
        for item in category_list:
            if q in item["id"].lower() or q in item["name"].lower():
                return copy.deepcopy(item)
    return None


def socket_runic_gem(player_state: dict, target_item_query: str, gem_query: str) -> dict:
    """
    Sockets a Runic Socket Gem from inventory into an equipment item's open runic socket.
    Enforces socket capacity (Gr.1=0, Gr.2=1, Gr.3=2, Gr.4=3).
    """
    inv = player_state.setdefault("inventory", [])

    # 1. Locate gem in inventory or compendium
    gem_def = None
    gem_inv_idx = -1
    gq = str(gem_query).strip().lower()
    for g in EQUIPMENT_COMPENDIUM["runic_socket_gems"]:
        if gq == g["id"].lower() or gq in g["name"].lower() or g["name"].lower() in gq:
            gem_def = g
            break

    if not gem_def:
        return {"success": False, "message": f"Runic socket gem '{gem_query}' not recognized."}

    for idx, it in enumerate(inv):
        iname = it.get("name", "") if isinstance(it, dict) else str(it)
        if gem_def["name"].lower() in iname.lower() or gem_def["id"].lower() in iname.lower():
            gem_inv_idx = idx
            break

    if gem_inv_idx == -1:
        return {"success": False, "message": f"Gem '{gem_def['name']}' not found in player inventory."}

    # 2. Locate target equipment in inventory
    target_item = None
    tq = str(target_item_query).strip().lower()
    for it in inv:
        if isinstance(it, dict):
            if tq in it.get("name", "").lower() or tq == str(it.get("id", "")).lower():
                target_item = it
                break

    if not target_item:
        return {"success": False, "message": f"Equipment item '{target_item_query}' not found in inventory."}

    max_sockets = int(target_item.get("runic_sockets", max(0, int(target_item.get("grade", 1)) - 1)))
    socketed_list = target_item.setdefault("socketed_gems", [])

    if max_sockets <= 0:
        return {"success": False, "message": f"'{target_item.get('name')}' (Grade 1) has 0 Runic Sockets."}

    if len(socketed_list) >= max_sockets:
        return {
            "success": False,
            "message": f"All {max_sockets} Runic Sockets on '{target_item.get('name')}' are already occupied."
        }

    # Consume 1 gem from inventory
    gem_entry = inv[gem_inv_idx]
    if isinstance(gem_entry, dict) and gem_entry.get("qty", 1) > 1:
        gem_entry["qty"] -= 1
    else:
        inv.pop(gem_inv_idx)

    socketed_list.append({
        "id": gem_def["id"],
        "name": gem_def["name"],
        "effect": gem_def["special_effect"]
    })

    log = (
        f"[RUNIC SOCKETING: Embedded '{gem_def['name']}' into '{target_item.get('name')}' "
        f"(Sockets: {len(socketed_list)}/{max_sockets}) -> {gem_def['special_effect']}]"
    )
    return {
        "success": True,
        "item": target_item.get("name"),
        "gem": gem_def["name"],
        "sockets_used": len(socketed_list),
        "max_sockets": max_sockets,
        "log": log
    }


def enhance_equipment_plus_50(
    player_state: dict,
    item_query: str,
    use_master_safeguard: bool = False,
    d100_roll: int | None = None
) -> dict:
    """
    Executes a +1 to +50 Lisbeth-style smithing enhancement on an inventory item.
    Enforces Col cost, material consumption, downgrade risk on +11..+50,
    Master Smith Safeguard (+25% success, 0% downgrade), and Evolution Breakpoints (+10, +20, +30, +40, +50).
    """
    inv = player_state.setdefault("inventory", [])
    tq = str(item_query).strip().lower()
    target_item = None
    for it in inv:
        if isinstance(it, dict) and (tq in it.get("name", "").lower() or tq == str(it.get("id", "")).lower()):
            target_item = it
            break

    if not target_item:
        return {"success": False, "message": f"Item '{item_query}' not found in inventory."}

    cur_lvl = int(target_item.get("enhancement_lvl", 0))
    if cur_lvl >= 50:
        return {"success": False, "message": f"'{target_item.get('name')}' has already reached the +50 Sovereign Apex!"}

    next_lvl = cur_lvl + 1
    step_cfg = LISBETH_ENHANCEMENT_MATRIX["levels"][next_lvl]

    total_col = step_cfg["col_cost"]
    if use_master_safeguard and step_cfg["safeguard_available"]:
        total_col += step_cfg["safeguard_col_cost"]

    player_col = int(player_state.get("col", 0))
    if player_col < total_col:
        return {
            "success": False,
            "message": f"Insufficient Col for +{next_lvl} enhancement (Requires {total_col:,} Col, have {player_col:,} Col)."
        }

    # Check required material
    req_mat = step_cfg["required_material"]
    req_qty = step_cfg["required_qty"]
    mat_idx = -1
    have_qty = 0
    for idx, it in enumerate(inv):
        iname = it.get("name", "") if isinstance(it, dict) else str(it)
        if req_mat.lower() in iname.lower():
            mat_idx = idx
            have_qty = it.get("qty", 1) if isinstance(it, dict) else 1
            break

    if mat_idx == -1 or have_qty < req_qty:
        return {
            "success": False,
            "message": f"Missing required enhancement catalyst: {req_qty}x {req_mat}."
        }

    # Deduct Col and materials
    player_state["col"] = player_col - total_col
    mat_entry = inv[mat_idx]
    if isinstance(mat_entry, dict) and mat_entry.get("qty", 1) > req_qty:
        mat_entry["qty"] -= req_qty
    else:
        inv.pop(mat_idx)

    # Calculate success chance
    chance = step_cfg["safeguard_success_pct"] if (use_master_safeguard and step_cfg["safeguard_available"]) else step_cfg["base_success_pct"]
    roll = random.randint(1, 100) if d100_roll is None else int(d100_roll)
    succeeded = roll <= chance

    breakpoint_unlocked = None
    if succeeded:
        target_item["enhancement_lvl"] = next_lvl
        base_name = target_item.get("base_name", target_item.get("name", "Equipment").split(" +")[0])
        target_item["base_name"] = base_name
        target_item["name"] = f"{base_name} +{next_lvl}"
        target_item["max_durability"] = int(target_item.get("max_durability", 100)) + 5
        target_item["durability"] = target_item["max_durability"]

        if next_lvl in ENHANCEMENT_EVOLUTION_BREAKPOINTS:
            breakpoint_unlocked = ENHANCEMENT_EVOLUTION_BREAKPOINTS[next_lvl]
            target_item.setdefault("evolutions", []).append(breakpoint_unlocked["title"])

        log = (
            f"⚒️ [MASTER SMITHING SUCCESS: '{target_item['name']}' forged! "
            f"(Roll {roll} <= {chance}% | Cost: {total_col:,} Col)]"
        )
        if breakpoint_unlocked:
            log += f"\n🌟 [EVOLUTION BREAKPOINT +{next_lvl}: Awakened '{breakpoint_unlocked['title']}' ({breakpoint_unlocked['aura_visual']})!]"
        return {
            "success": True,
            "enhanced": True,
            "old_level": cur_lvl,
            "new_level": next_lvl,
            "roll": roll,
            "chance": chance,
            "breakpoint_unlocked": breakpoint_unlocked,
            "log": log
        }
    else:
        downgrade = 0 if use_master_safeguard else step_cfg["downgrade_on_fail"]
        new_lvl = max(0, cur_lvl - downgrade)
        target_item["enhancement_lvl"] = new_lvl
        base_name = target_item.get("base_name", target_item.get("name", "Equipment").split(" +")[0])
        target_item["base_name"] = base_name
        target_item["name"] = f"{base_name} +{new_lvl}" if new_lvl > 0 else base_name
        prot_str = "Master Smith Safeguard prevented downgrade!" if use_master_safeguard else f"Downgraded by -{downgrade} to +{new_lvl}."
        log = (
            f"💥 [MASTER SMITHING FAILURE: +{next_lvl} attempt failed (Roll {roll} > {chance}%). {prot_str}]"
        )
        return {
            "success": True,
            "enhanced": False,
            "old_level": cur_lvl,
            "new_level": new_lvl,
            "roll": roll,
            "chance": chance,
            "breakpoint_unlocked": None,
            "log": log
        }


def craft_smithing_recipe(player_state: dict, recipe_id: str, d20_roll: int | None = None) -> dict:
    """
    Executes a recipe from SMITHING_RECIPE_BOOK.
    Verifies Field Smithing mastery, consumes required materials, rolls 1d20 + INT/STR mod + mastery bonus vs crafting_dc,
    and appends the crafted item from EQUIPMENT_COMPENDIUM into player_state['inventory'].
    """
    recipe = SMITHING_RECIPE_BOOK.get(recipe_id)
    if not recipe:
        for r_k, r_v in SMITHING_RECIPE_BOOK.items():
            if recipe_id.lower() in r_k.lower() or recipe_id.lower() in r_v["name"].lower():
                recipe = r_v
                break
    if not recipe:
        return {"success": False, "message": f"Smithing recipe '{recipe_id}' not found."}

    skills = player_state.get("skills", {})
    smith_entry = skills.get("Field Smithing", {})
    mastery = int(smith_entry.get("mastery", 1)) if isinstance(smith_entry, dict) else int(smith_entry or 1)

    if mastery < recipe["req_mastery"]:
        return {
            "success": False,
            "message": f"Requires Field Smithing Mastery {recipe['req_mastery']} (Current: {mastery})."
        }

    inv = player_state.setdefault("inventory", [])
    missing = []
    for mat_name, req_q in recipe["materials"].items():
        have_q = 0
        for it in inv:
            iname = it.get("name", "") if isinstance(it, dict) else str(it)
            if mat_name.lower() in iname.lower():
                have_q += it.get("qty", 1) if isinstance(it, dict) else 1
        if have_q < req_q:
            missing.append(f"{mat_name} ({have_q}/{req_q})")

    if missing:
        return {"success": False, "message": f"Missing materials: {', '.join(missing)}."}

    # Consume materials
    for mat_name, req_q in recipe["materials"].items():
        rem = req_q
        for it in inv[:]:
            if rem <= 0:
                break
            iname = it.get("name", "") if isinstance(it, dict) else str(it)
            if mat_name.lower() in iname.lower():
                if isinstance(it, dict):
                    q = it.get("qty", 1)
                    if q <= rem:
                        rem -= q
                        inv.remove(it)
                    else:
                        it["qty"] = q - rem
                        rem = 0
                else:
                    inv.remove(it)
                    rem -= 1

    stats = player_state.get("stats", {})
    stat_mod = max((stats.get("STR", 10) - 10) // 2, (stats.get("INT", 10) - 10) // 2)
    mastery_bonus = mastery // 50
    roll = random.randint(1, 20) if d20_roll is None else int(d20_roll)
    total = roll + stat_mod + mastery_bonus
    dc = recipe["crafting_dc"]

    out_item = lookup_equipment_item(recipe["output_item_id"])
    if not out_item:
        out_item = {
            "id": recipe["output_item_id"],
            "name": recipe["name"].split(": ")[-1],
            "category": recipe["category"],
            "slot": "utility",
            "grade": recipe["grade"],
            "rarity": "Rare" if recipe["grade"] >= 3 else "Uncommon",
            "durability": 100,
            "max_durability": 100,
            "weight_lbs": 5.0,
            "runic_sockets": max(0, recipe["grade"] - 1),
            "col_value": recipe["grade"] * 300,
            "special_effect": recipe.get("trap_effect", "Field-forged tactical equipment."),
            "desc": recipe.get("trap_effect", "Crafted via Field Smithing.")
        }

    out_item["qty"] = 1
    if total >= dc + 5 or roll == 20:
        out_item["max_durability"] = int(out_item.get("max_durability", 100) * 1.2)
        out_item["durability"] = out_item["max_durability"]
        quality_tag = "Masterwork"
    else:
        quality_tag = "Standard"

    inv.append(out_item)
    log = (
        f"[FIELD SMITHING: Crafted {quality_tag} '{out_item['name']}' | "
        f"Roll 1d20({roll}) + Mod({stat_mod}) + Mastery({mastery_bonus}) = {total} vs DC {dc} | "
        f"Build Time: {recipe['build_time_minutes']}m]"
    )
    return {
        "success": True,
        "item": out_item,
        "quality": quality_tag,
        "roll": roll,
        "total": total,
        "dc": dc,
        "build_time_minutes": recipe["build_time_minutes"],
        "log": log
    }


def craft_alchemy_or_meal(player_state: dict, recipe_id: str, d20_roll: int | None = None) -> dict:
    """
    Executes a culinary meal or alchemical concoction from ALCHEMY_AND_PROVISIONS_BOOK.
    """
    recipe = (
        ALCHEMY_AND_PROVISIONS_BOOK["campfire_culinary_meals"].get(recipe_id)
        or ALCHEMY_AND_PROVISIONS_BOOK["alchemical_concoctions"].get(recipe_id)
    )
    if not recipe:
        for sub in ALCHEMY_AND_PROVISIONS_BOOK.values():
            for r_k, r_v in sub.items():
                if recipe_id.lower() in r_k.lower() or recipe_id.lower() in r_v["name"].lower():
                    recipe = r_v
                    break
            if recipe:
                break

    if not recipe:
        return {"success": False, "message": f"Provision/Alchemy recipe '{recipe_id}' not found."}

    inv = player_state.setdefault("inventory", [])
    missing = []
    for ing_name, req_q in recipe["ingredients"].items():
        have_q = 0
        for it in inv:
            iname = it.get("name", "") if isinstance(it, dict) else str(it)
            if ing_name.lower() in iname.lower():
                have_q += it.get("qty", 1) if isinstance(it, dict) else 1
        if have_q < req_q:
            missing.append(f"{ing_name} ({have_q}/{req_q})")

    if missing:
        return {"success": False, "message": f"Missing ingredients: {', '.join(missing)}."}

    for ing_name, req_q in recipe["ingredients"].items():
        rem = req_q
        for it in inv[:]:
            if rem <= 0:
                break
            iname = it.get("name", "") if isinstance(it, dict) else str(it)
            if ing_name.lower() in iname.lower():
                if isinstance(it, dict):
                    q = it.get("qty", 1)
                    if q <= rem:
                        rem -= q
                        inv.remove(it)
                    else:
                        it["qty"] = q - rem
                        rem = 0
                else:
                    inv.remove(it)
                    rem -= 1

    roll = random.randint(1, 20) if d20_roll is None else int(d20_roll)
    stats = player_state.get("stats", {})
    mod = max((stats.get("WIS", 10) - 10) // 2, (stats.get("INT", 10) - 10) // 2)
    total = roll + mod

    crafted_entry = {
        "id": recipe["id"],
        "name": recipe["name"],
        "category": recipe["category"],
        "rarity": "Uncommon" if recipe["crafting_dc"] >= 14 else "Common",
        "durability": 1,
        "max_durability": 1,
        "weight_lbs": 0.5,
        "qty": 2 if (roll == 20 or total >= recipe["crafting_dc"] + 6) else 1,
        "potency_dice": recipe["potency_dice"],
        "buff_effect": recipe["buff_effect"],
        "desc": f"{recipe['desc']} ({recipe['buff_effect']})"
    }
    inv.append(crafted_entry)

    log = (
        f"[PROVISIONS & ALCHEMY: Prepared {crafted_entry['qty']}x '{recipe['name']}' | "
        f"Roll 1d20({roll})+{mod}={total} vs DC {recipe['crafting_dc']} | Effect: {recipe['buff_effect']}]"
    )
    return {
        "success": True,
        "item": crafted_entry,
        "roll": roll,
        "total": total,
        "dc": recipe["crafting_dc"],
        "log": log
    }
