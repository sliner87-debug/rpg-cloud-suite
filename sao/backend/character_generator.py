"""
Pre-to-Post Integration Character Generator Engine
Translates real-world Earth knowledge, vocations, and physical conditioning into LitRPG parameters.
Fully integrated with the 1-1000 Skill Mastery and Mechanics Engine.
Supports 18 Lifestyle Presets, 20 Vocations, 20 Lineages, 17+ Relics,
an interactive Custom Life Collaboration Parser, and Character-Folder Save Management.
"""

import json
import os
import time
import re
import base64
import copy
import random
import urllib.request
import urllib.error
from backend.mechanics import (
    calculate_encumbrance, calculate_ac, CANONICAL_MILESTONES,
    SIZE_CATEGORIES, get_size_category, format_height_inches, calculate_size_relative_weight,
    DEFAULT_PHYSICAL, get_physical_profile, normalize_gender
)

# --- 70 QUICK-LIFESTYLE QUESTIONNAIRE PRESETS (Auto-Distribute 20 Points) ---
# All 70 presets allocate exactly 20 points across the 6 core stats: STR, DEX, CON, INT, WIS, CHA.
# Each preset provides bespoke starting feats and skill bonuses reflecting Pre-Integration careers and fantasy archetypes.
PRESET_LIFESTYLES = {
    "desk_bound": {
        "title": "🛋️ Desk Bound / Sedentary (+Mental)",
        "desc": "Long hours at keyboards, low physical strain, high cognitive and analytical conditioning.",
        "points": {"STR": 1, "DEX": 1, "CON": 2, "INT": 6, "WIS": 6, "CHA": 4},
        "starting_feat": "Analytical Hyper-Focus",
        "feat_desc": "+15% experience gain when analyzing lore, blueprints, magical terminals, or technical schematics.",
        "skill_bonuses": {"Magi-Tech Hacking": 45, "Aether-Circuit Query": 35}
    },
    "athletic": {
        "title": "🏃 Athletic / Field Sports (+Agility)",
        "desc": "High cardiovascular fitness, agile footwork, kinetic discipline, and team communication.",
        "points": {"STR": 5, "DEX": 6, "CON": 4, "INT": 1, "WIS": 2, "CHA": 2},
        "starting_feat": "Burst Sprint Acceleration",
        "feat_desc": "Movement speed increased by 15% during the first 3 combat rounds; free disengage once per encounter.",
        "skill_bonuses": {"Tactical Reflexes": 40, "Acrobatics & Balance": 40}
    },
    "heavy_labor": {
        "title": "🔨 Heavy Labor / Trades (+STR/CON)",
        "desc": "Repetitive heavy lifting, calloused endurance, mechanical resistance, and tool wielding.",
        "points": {"STR": 7, "DEX": 3, "CON": 6, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Unyielding Spine",
        "feat_desc": "Carry capacity increased by 50 lbs; immune to knockdown from enemies of equal or smaller size category.",
        "skill_bonuses": {"Structural Breach": 45, "Trench Hammers": 35}
    },
    "first_responder": {
        "title": "🎖️ First Responder / Combat (+Combat)",
        "desc": "Crisis tactical response, rapid triage decision-making, and high adrenaline composure.",
        "points": {"STR": 5, "DEX": 5, "CON": 4, "INT": 2, "WIS": 3, "CHA": 1},
        "starting_feat": "Crisis Adrenaline Gate",
        "feat_desc": "When HP drops below 30%, gain 20 Temporary HP and +2 to all saving throws for 3 turns.",
        "skill_bonuses": {"Arcane Triage": 45, "Tactical Reflexes": 35}
    },
    "academic_scholar": {
        "title": "📚 Academic Scholar / Researcher (+INT/WIS)",
        "desc": "Archival synthesis, methodological logic, rigorous deductive reasoning, and deep theory.",
        "points": {"STR": 0, "DEX": 1, "CON": 1, "INT": 8, "WIS": 7, "CHA": 3},
        "starting_feat": "Epistemological Memory",
        "feat_desc": "Can identify enemy weaknesses, monster traits, and spell mechanics with 0 action cost.",
        "skill_bonuses": {"Ancient Arcana": 45, "Cartography": 35}
    },
    "night_security": {
        "title": "🔦 Night Shift Security / Sentry (+WIS/CON)",
        "desc": "Perimeter vigilance, sleep deprivation resistance, darkness adaptation, and acute hearing.",
        "points": {"STR": 3, "DEX": 4, "CON": 5, "INT": 1, "WIS": 6, "CHA": 1},
        "starting_feat": "Dark-Adapted Perimeter",
        "feat_desc": "Cannot be surprised while conscious; darkvision range extended by 30 feet in subterranean darkness.",
        "skill_bonuses": {"Field Trapping": 40, "Tactical Reflexes": 40}
    },
    "offgrid_homesteader": {
        "title": "🌲 Off-Grid Homesteader / Survivalist (+CON/WIS)",
        "desc": "Timber felling, well digging, food preservation, weather reading, and stubborn endurance.",
        "points": {"STR": 4, "DEX": 3, "CON": 6, "INT": 1, "WIS": 5, "CHA": 1},
        "starting_feat": "Primitive Self-Sufficiency",
        "feat_desc": "Rations and clean water consume 50% slower; natural foraging yield doubled in the wild.",
        "skill_bonuses": {"Provisions & Alchemy": 45, "Field Trapping": 35}
    },
    "yoga_contortionist": {
        "title": "🧘 Yoga Instructor / Contortionist (+DEX/WIS)",
        "desc": "Supreme core balance, ligament elasticity, breath regulation, and joint freedom.",
        "points": {"STR": 1, "DEX": 8, "CON": 4, "INT": 1, "WIS": 4, "CHA": 2},
        "starting_feat": "Limber Kinetic Flow",
        "feat_desc": "Escape grapple DC reduced by 5; gain advantage on Dexterity saving throws against area-of-effect hazards.",
        "skill_bonuses": {"Acrobatics & Balance": 45, "Tactical Reflexes": 35}
    },
    "esports_gamer": {
        "title": "🎮 Esports Athlete / Speedrunner (+DEX/INT)",
        "desc": "Micro-second twitch reactions, spatial routing, predictive framing, and APM dexterity.",
        "points": {"STR": 0, "DEX": 7, "CON": 1, "INT": 7, "WIS": 3, "CHA": 2},
        "starting_feat": "Predictive Frame Buffer",
        "feat_desc": "Gain +3 bonus to initiative rolls; can parry projectile attacks once per combat.",
        "skill_bonuses": {"Magi-Tech Hacking": 45, "Tactical Reflexes": 35}
    },
    "stage_performer": {
        "title": "🎭 Performing Musician / Stage Actor (+CHA/DEX)",
        "desc": "Magnetic crowd presence, acoustic projection, physical choreography, and empathetic resonance.",
        "points": {"STR": 1, "DEX": 4, "CON": 2, "INT": 2, "WIS": 3, "CHA": 8},
        "starting_feat": "Charismatic Stage Presence",
        "feat_desc": "Shopkeeper buy prices reduced by 15%; can taunt or fascinate an enemy using a minor action.",
        "skill_bonuses": {"Faction Diplomacy": 45, "Resource Barter": 35}
    },
    "longhaul_trucker": {
        "title": "🚛 Long-Haul Trucker / Highway Specialist (+CON/WIS)",
        "desc": "Iron highway stamina, solitary mental resilience, situational radar, and route planning.",
        "points": {"STR": 3, "DEX": 2, "CON": 7, "INT": 1, "WIS": 5, "CHA": 2},
        "starting_feat": "White-Line Iron Will",
        "feat_desc": "Immune to natural exhaustion stages 1 and 2; travel overland 25% faster without slowing down.",
        "skill_bonuses": {"Cartography": 40, "Field Smithing": 40}
    },
    "extreme_sports": {
        "title": "🏂 Extreme Sports / Adrenaline Junkie (+DEX/STR)",
        "desc": "High-velocity downhill balance, rapid kinetic recovery, and zero fear of terminal velocity.",
        "points": {"STR": 5, "DEX": 7, "CON": 5, "INT": 1, "WIS": 1, "CHA": 1},
        "starting_feat": "Terminal Velocity Roll",
        "feat_desc": "Fall damage reduced by 50%; landing on feet is automatic from any height under 40 feet.",
        "skill_bonuses": {"Acrobatics & Balance": 45, "Tactical Reflexes": 35}
    },
    "commercial_diver": {
        "title": "🤿 Commercial Diver / Hyperbaric Welder (+CON/STR)",
        "desc": "Hyperbaric lung fortitude, freezing water tolerance, deep darkness composure, and torch work.",
        "points": {"STR": 5, "DEX": 2, "CON": 8, "INT": 1, "WIS": 3, "CHA": 1},
        "starting_feat": "Deep-Atmosphere Lung Capacity",
        "feat_desc": "Can hold breath 5x longer than normal; immune to pressure crushing damage in deep abyssal waters.",
        "skill_bonuses": {"Field Smithing": 45, "Structural Breach": 35}
    },
    "line_cook": {
        "title": "🍳 Line Cook / Kitchen Warrior (+DEX/CON)",
        "desc": "Blistering stove endurance, multi-pan micro-timing, knife agility, and battle-cry tempo.",
        "points": {"STR": 2, "DEX": 6, "CON": 6, "INT": 1, "WIS": 3, "CHA": 2},
        "starting_feat": "Iron Sauté Pan Reflexes",
        "feat_desc": "Fire and burning damage taken reduced by 3 flat; food and cooked meals restore 30% more HP.",
        "skill_bonuses": {"Provisions & Alchemy": 45, "Tactical Reflexes": 35}
    },
    "highschool_educator": {
        "title": "👨‍🏫 High School Educator / Counselor (+CHA/INT/WIS)",
        "desc": "Infinite crisis patience, behavioral de-escalation, group discipline, and clear instruction.",
        "points": {"STR": 1, "DEX": 1, "CON": 2, "INT": 5, "WIS": 5, "CHA": 6},
        "starting_feat": "De-Escalation Authority",
        "feat_desc": "Can calm hostile sentient humanoid opponents before combat triggers; party members gain +1 to saves.",
        "skill_bonuses": {"Faction Diplomacy": 45, "Ancient Arcana": 35}
    },
    "park_ranger": {
        "title": "🧭 Park Ranger / Forestry Tracker (+WIS/DEX)",
        "desc": "Topographical wilderness mastery, predator track reading, brush navigation, and fire watching.",
        "points": {"STR": 3, "DEX": 5, "CON": 4, "INT": 1, "WIS": 6, "CHA": 1},
        "starting_feat": "Wilderness Pathfinding",
        "feat_desc": "Party ignores difficult terrain in outdoor forests and scrubland; automatic tracking of beasts.",
        "skill_bonuses": {"Field Trapping": 45, "Cartography": 35}
    },
    "blacksmith_sculptor": {
        "title": "⚒️ Blacksmith / Metal Sculptor (+STR/CON)",
        "desc": "Ten-pound hammer swinging, radiant heat endurance, steel quenching, and structural vision.",
        "points": {"STR": 7, "DEX": 2, "CON": 6, "INT": 2, "WIS": 2, "CHA": 1},
        "starting_feat": "Master Anvil Tempering",
        "feat_desc": "Repaired weapons deal +2 flat damage on their first hit; metal armor durability decay slowed by 30%.",
        "skill_bonuses": {"Field Smithing": 50, "Structural Breach": 30}
    },
    "mma_fighter": {
        "title": "🥊 Combat Sports Fighter / MMA Striker (+STR/DEX)",
        "desc": "Explosive hip drive, choke defense, pain suppression, and bone-crushing striking accuracy.",
        "points": {"STR": 6, "DEX": 6, "CON": 5, "INT": 1, "WIS": 1, "CHA": 1},
        "starting_feat": "Octagon Clinch Mastery",
        "feat_desc": "Unarmed strikes deal 1d6+STR bludgeoning damage; grapple checks made with advantage.",
        "skill_bonuses": {"One-Handed Axes": 40, "Tactical Reflexes": 40}
    },
    "woodsman": {
        "title": "🪓 Woodsman / Forest Forager (+STR/WIS)",
        "desc": "Deep woodland timber harvesting, wilderness survival, tree felling, and axe handling.",
        "points": {"STR": 5, "DEX": 4, "CON": 5, "INT": 1, "WIS": 4, "CHA": 1},
        "starting_feat": "Lumberjack Cleave",
        "feat_desc": "Axe attacks ignore 3 points of natural armor; timber and wooden obstacles broken in one strike.",
        "skill_bonuses": {"One-Handed Axes": 45, "Field Trapping": 35}
    },
    "monastery_ascetic": {
        "title": "🧘 Monastery Ascetic / Martial Monk (+WIS/DEX)",
        "desc": "Disciplined fasting, internal ki meditation, temple balance forms, and mental clarity.",
        "points": {"STR": 3, "DEX": 5, "CON": 4, "INT": 1, "WIS": 6, "CHA": 1},
        "starting_feat": "Ascetic Mind Harmony",
        "feat_desc": "Immune to fear and charm effects; short rest meditation restores 50% more combat resources.",
        "skill_bonuses": {"Tactical Reflexes": 45, "Acrobatics & Balance": 35}
    },
    "hearth_apothecary": {
        "title": "🌿 Hearth Apothecary / Herbalist (+WIS/INT)",
        "desc": "Medicinal flora foraging, salve blending, mortar grinding, and organic toxin neutralization.",
        "points": {"STR": 1, "DEX": 2, "CON": 3, "INT": 6, "WIS": 6, "CHA": 2},
        "starting_feat": "Holistic Poultice Craft",
        "feat_desc": "Healing potions brewed heal 25% more HP and cure mild poisons automatically upon use.",
        "skill_bonuses": {"Provisions & Alchemy": 50, "Arcane Triage": 30}
    },
    "dungeon_delver": {
        "title": "⛏️ Dungeon Delver / Spelunker (+DEX/CON)",
        "desc": "Subterranean cavern squeezing, rope rappel, darkness navigation, and torch-bearing grit.",
        "points": {"STR": 4, "DEX": 5, "CON": 6, "INT": 2, "WIS": 2, "CHA": 1},
        "starting_feat": "Subterranean Trap Sense",
        "feat_desc": "Gain +3 bonus to detect hidden pressure plates, tripwires, and false dungeon floors.",
        "skill_bonuses": {"Field Trapping": 45, "Structural Breach": 35}
    },
    "arena_gladiator": {
        "title": "⚔️ Arena Gladiator / Pit Fighter (+STR/CON)",
        "desc": "Brutal crowd spectacle combat, shield bash kinetic leverage, and relentless weapon clashes.",
        "points": {"STR": 7, "DEX": 4, "CON": 6, "INT": 1, "WIS": 1, "CHA": 1},
        "starting_feat": "Colosseum Roar",
        "feat_desc": "On scoring a critical hit, fear nearby enemies for 1 turn and restore 15 Poise.",
        "skill_bonuses": {"Trench Hammers": 45, "Tactical Reflexes": 35}
    },
    "courtier_emissary": {
        "title": "👑 Courtier Emissary / Diplomat (+CHA/INT)",
        "desc": "Noble salon intrigue, political protocol, etiquette posture, and psychological persuasion.",
        "points": {"STR": 1, "DEX": 2, "CON": 2, "INT": 5, "WIS": 3, "CHA": 7},
        "starting_feat": "Diplomatic Immunity Aura",
        "feat_desc": "Guards and city sentries will not detain or question you without direct sovereign royal orders.",
        "skill_bonuses": {"Faction Diplomacy": 50, "Resource Barter": 30}
    },
    "blacksmith_apprentice": {
        "title": "🔥 Blacksmith Apprentice / Foundry Worker (+STR/CON)",
        "desc": "Bellows pumping, anvil striking, hot metal quenching, and crucible hauling endurance.",
        "points": {"STR": 6, "DEX": 3, "CON": 6, "INT": 2, "WIS": 2, "CHA": 1},
        "starting_feat": "Crucible Heat Resistance",
        "feat_desc": "+20% resistance to all fire damage; forging costs reduced by 25% Col at any active anvil.",
        "skill_bonuses": {"Field Smithing": 45, "Trench Hammers": 35}
    },
    "archive_scribe": {
        "title": "📜 Archive Scribe / Cryptographer (+INT/WIS)",
        "desc": "Scroll preservation, illumination drafting, ancient glyph deciphering, and archival filing.",
        "points": {"STR": 1, "DEX": 3, "CON": 1, "INT": 7, "WIS": 6, "CHA": 2},
        "starting_feat": "Decipher Ancient Script",
        "feat_desc": "Can read forgotten languages, encrypted runes, and ancient tablets without an interpreter.",
        "skill_bonuses": {"Ancient Arcana": 45, "Cartography": 35}
    },
    "trauma_surgeon": {
        "title": "🩺 Trauma Surgeon / Chief of Surgery (+INT/WIS)",
        "desc": "Emergency triage in high-pressure operating rooms, micro-suturing, and anatomical precision.",
        "points": {"STR": 1, "DEX": 4, "CON": 2, "INT": 7, "WIS": 5, "CHA": 1},
        "starting_feat": "Arterial Hemostasis",
        "feat_desc": "Stop severe bleeding instantly on touch with no medical tools required; critical heals restore +25% HP.",
        "skill_bonuses": {"Arcane Triage": 50, "Field Surgery": 40}
    },
    "electrical_lineman": {
        "title": "⚡ High-Voltage Electrical Lineman (+STR/CON)",
        "desc": "Ascending utility pylons during thunderstorms, handling 500kV conductors with dielectric gloves.",
        "points": {"STR": 5, "DEX": 4, "CON": 6, "INT": 3, "WIS": 1, "CHA": 1},
        "starting_feat": "Dielectric Grounding",
        "feat_desc": "+30% resistance to lightning and shock damage; touch attacks discharge a 1d8 electrical arc.",
        "skill_bonuses": {"Aether-Circuit Query": 45, "Structural Breach": 35}
    },
    "competitive_marksman": {
        "title": "🎯 Competitive Marksman / Precision Shooter (+DEX/WIS)",
        "desc": "Mastery of ballistic drop, windage drift, respiratory hold, and extreme long-range trigger discipline.",
        "points": {"STR": 1, "DEX": 8, "CON": 2, "INT": 2, "WIS": 6, "CHA": 1},
        "starting_feat": "Sub-MOA Precision",
        "feat_desc": "Ranged weapon attacks ignore half cover; critical strike threat range expands to 19-20 on aimed shots.",
        "skill_bonuses": {"Tactical Reflexes": 45, "Cartography": 35}
    },
    "highrise_ironworker": {
        "title": "🏗️ High-Rise Ironworker / Spiderman (+STR/DEX)",
        "desc": "Walking eight-inch steel I-beams 80 stories above the city street with zero vertigo.",
        "points": {"STR": 6, "DEX": 6, "CON": 5, "INT": 1, "WIS": 1, "CHA": 1},
        "starting_feat": "Girdersmith Balance",
        "feat_desc": "Never lose footing from winds or narrow ledges; advantage on saving throws to prevent falling.",
        "skill_bonuses": {"Structural Breach": 45, "Acrobatics & Balance": 35}
    },
    "cybersecurity_analyst": {
        "title": "💻 Red-Team Cybersecurity Analyst (+INT/DEX)",
        "desc": "Penetration testing corporate mainframes, exploit crafting, buffer overflows, and zero-day disclosures.",
        "points": {"STR": 0, "DEX": 5, "CON": 1, "INT": 8, "WIS": 5, "CHA": 1},
        "starting_feat": "Zero-Day Exploit Injection",
        "feat_desc": "Terminal and security puzzle bypass DC lowered by 5; bypass ward traps without triggering alarms.",
        "skill_bonuses": {"Magi-Tech Hacking": 50, "Aether-Circuit Query": 40}
    },
    "wilderness_survivalist": {
        "title": "🏕️ Primitive Survivalist / Bushcraft Master (+WIS/CON)",
        "desc": "Thriving in arctic tundras with only a knife, friction fire craft, shelter construction, and deadfall traps.",
        "points": {"STR": 3, "DEX": 3, "CON": 7, "INT": 1, "WIS": 5, "CHA": 1},
        "starting_feat": "Friction Spark Ignition",
        "feat_desc": "Can start campfires in driving rain without fuel; outdoor rest produces double well-rested HP bonuses.",
        "skill_bonuses": {"Field Trapping": 45, "Provisions & Alchemy": 35}
    },
    "metal_fabricator": {
        "title": "⚙️ Custom Metal Fabricator / CNC Machinist (+STR/INT)",
        "desc": "Plasma torch cutting, TIG welding aircraft aluminum, and milling high-tolerance alloy components.",
        "points": {"STR": 5, "DEX": 3, "CON": 4, "INT": 5, "WIS": 2, "CHA": 1},
        "starting_feat": "TIG Bead Precision",
        "feat_desc": "Can craft metal tools and armor reinforcement plating in half the normal workshop time.",
        "skill_bonuses": {"Field Smithing": 45, "Structural Breach": 35}
    },
    "watchmaker_horologist": {
        "title": "⏱️ Master Watchmaker / Horologist (+DEX/INT)",
        "desc": "Manipulating tourbillon escapements, hairsprings, micro-gears, and microscopic gemstone bearings.",
        "points": {"STR": 0, "DEX": 8, "CON": 1, "INT": 6, "WIS": 4, "CHA": 1},
        "starting_feat": "Chronometric Micro-Precision",
        "feat_desc": "Disarming clockwork traps and picking mechanical locks never breaks lockpicks; +3 to fine dexterity.",
        "skill_bonuses": {"Magi-Tech Hacking": 40, "Acrobatics & Balance": 40}
    },
    "stunt_performer": {
        "title": "🎬 Hollywood Stunt Performer (+DEX/CON)",
        "desc": "Crashing through plate glass, taking high falls onto cardboard boxes, and choreographed vehicle rolls.",
        "points": {"STR": 4, "DEX": 7, "CON": 6, "INT": 1, "WIS": 1, "CHA": 1},
        "starting_feat": "Breakaway Impact Absorb",
        "feat_desc": "Bludgeoning damage from falls and collisions reduced by 50%; stand up from prone with zero movement cost.",
        "skill_bonuses": {"Acrobatics & Balance": 45, "Tactical Reflexes": 35}
    },
    "emergency_room_nurse": {
        "title": "💉 Emergency Room Trauma Nurse (+WIS/CON)",
        "desc": "Twelve-hour shifts in mass-casualty triage, venous cannulation under pressure, and mental stamina.",
        "points": {"STR": 1, "DEX": 3, "CON": 6, "INT": 3, "WIS": 6, "CHA": 1},
        "starting_feat": "Code Blue Resilience",
        "feat_desc": "Revive downed allies with 25% more initial HP; immune to panic when teammates take fatal damage.",
        "skill_bonuses": {"Arcane Triage": 45, "Field Surgery": 35}
    },
    "aerospace_engineer": {
        "title": "🚀 Aerospace Propulsion Engineer (+INT/WIS)",
        "desc": "Cryogenic rocket plumbing, combustion chamber dynamics, atmospheric telemetry, and orbital mechanics.",
        "points": {"STR": 0, "DEX": 2, "CON": 1, "INT": 9, "WIS": 6, "CHA": 2},
        "starting_feat": "Orbital Vector Calculus",
        "feat_desc": "Can calculate ballistic trajectory of falling objects, spells, and siege projectiles with pinpoint accuracy.",
        "skill_bonuses": {"Aether-Circuit Query": 50, "Ancient Arcana": 35}
    },
    "wildland_firefighter": {
        "title": "🔥 Wildland Hotshot Firefighter (+CON/STR)",
        "desc": "Carrying 60lb packs up burning ridges, digging firebreaks with Pulaskis, and enduring smoke plumes.",
        "points": {"STR": 6, "DEX": 3, "CON": 7, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Pulaski Fireline Break",
        "feat_desc": "Clear combustible terrain in seconds; completely immune to smoke inhalation and suffocating air.",
        "skill_bonuses": {"Structural Breach": 45, "One-Handed Axes": 35}
    },
    "crane_heavy_operator": {
        "title": "🚜 Heavy Machinery & Crane Operator (+STR/WIS)",
        "desc": "Operating 50-ton hydraulic booms, understanding load moment indicators, and managing massive balance.",
        "points": {"STR": 6, "DEX": 2, "CON": 5, "INT": 2, "WIS": 4, "CHA": 1},
        "starting_feat": "Fulcrum Leverage Sight",
        "feat_desc": "Can lift or topple massive rubble, portcullises, and boulders exceeding standard STR limits by 3x.",
        "skill_bonuses": {"Trench Hammers": 45, "Structural Breach": 35}
    },
    "forensic_locksmith": {
        "title": "🗝️ Forensic Locksmith / Safe Technician (+DEX/INT)",
        "desc": "Decoding wafer tumblers, safe manipulation by sound, scoping drill points, and non-destructive entry.",
        "points": {"STR": 1, "DEX": 7, "CON": 2, "INT": 6, "WIS": 3, "CHA": 1},
        "starting_feat": "Acoustic Tumbler Decode",
        "feat_desc": "Can hear lock tumbler clicks in silent environments; lockpicking checks gain a +4 bonus.",
        "skill_bonuses": {"Magi-Tech Hacking": 45, "Tactical Reflexes": 35}
    },
    "arborist_tree_surgeon": {
        "title": "🌳 Arborist / Tree Surgeon (+STR/DEX)",
        "desc": "Rigging ropes in canopy tops, swinging chainsaws at 100 feet, and precision felling near power lines.",
        "points": {"STR": 5, "DEX": 6, "CON": 4, "INT": 1, "WIS": 3, "CHA": 1},
        "starting_feat": "Canopy Grapple Rig",
        "feat_desc": "Climbing vertical trees and cliffs consumes no extra movement; axe strikes against wood deal 2x damage.",
        "skill_bonuses": {"One-Handed Axes": 45, "Acrobatics & Balance": 35}
    },
    "deep_sea_submariner": {
        "title": "⚓ Deep-Sea Submariner / Sonar Tech (+WIS/CON)",
        "desc": "Months in sealed metal hulls under the Mariana Trench, acoustic signature identification, and isolation.",
        "points": {"STR": 2, "DEX": 2, "CON": 6, "INT": 3, "WIS": 6, "CHA": 1},
        "starting_feat": "Acoustic Sonar Hearing",
        "feat_desc": "Can detect invisible or sneaking enemies within 30 feet by ambient acoustic vibration.",
        "skill_bonuses": {"Cartography": 45, "Tactical Reflexes": 35}
    },
    "demolition_blaster": {
        "title": "🧨 Demolition Blaster / Explosives Tech (+INT/CON)",
        "desc": "Precision blasting with shaped dynamite charges, non-electric shock tube timing, and blast physics.",
        "points": {"STR": 3, "DEX": 3, "CON": 5, "INT": 6, "WIS": 2, "CHA": 1},
        "starting_feat": "Shaped Charge Direction",
        "feat_desc": "Explosives crafted deal +30% structural damage and have cone-shaped directional focus instead of radius.",
        "skill_bonuses": {"Structural Breach": 50, "Field Smithing": 35}
    },
    "underground_spelunker": {
        "title": "🪨 Cave Explorer & Speleologist (+CON/DEX)",
        "desc": "Squeezing through submerged limestone crevices, mapping unexplored sinkholes, and cold mud endurance.",
        "points": {"STR": 3, "DEX": 6, "CON": 6, "INT": 2, "WIS": 2, "CHA": 1},
        "starting_feat": "Squeeze Passage Elasticity",
        "feat_desc": "Can squeeze through openings one size category smaller with zero penalty to movement or attack.",
        "skill_bonuses": {"Acrobatics & Balance": 45, "Cartography": 35}
    },
    "veterinary_surgeon": {
        "title": "🐾 Wildlife Veterinary Surgeon (+WIS/DEX)",
        "desc": "Tranquilizing apex predators, repairing broken wings, rabies handling, and cross-species pharmacology.",
        "points": {"STR": 2, "DEX": 4, "CON": 3, "INT": 4, "WIS": 6, "CHA": 1},
        "starting_feat": "Beast Calming Touch",
        "feat_desc": "Beast-type monsters will not initiate combat unless provoked or starving; treatment checks succeed easily.",
        "skill_bonuses": {"Arcane Triage": 45, "Provisions & Alchemy": 35}
    },
    "combat_medic": {
        "title": "🩹 Frontline Combat Medic (+CON/WIS)",
        "desc": "Dragging wounded under active machine-gun fire, applying tourniquets with muddy gloves, and combat grit.",
        "points": {"STR": 4, "DEX": 3, "CON": 6, "INT": 2, "WIS": 4, "CHA": 1},
        "starting_feat": "Firefight Tourniquet",
        "feat_desc": "Apply emergency stabilization while moving full speed without triggering enemy opportunity attacks.",
        "skill_bonuses": {"Arcane Triage": 45, "Field Surgery": 35}
    },
    "smokejumper": {
        "title": "🪂 Airborne Smokejumper (+STR/DEX)",
        "desc": "Parachuting into uncontained forest fires behind mountain lines, chainsaw drops, and perimeter containment.",
        "points": {"STR": 5, "DEX": 6, "CON": 5, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Rough Terrain Drop",
        "feat_desc": "Take zero damage from falls onto foliage or rocky slopes up to 50 feet; gain initiative in brush.",
        "skill_bonuses": {"Acrobatics & Balance": 40, "One-Handed Axes": 40}
    },
    "bounty_hunter": {
        "title": "🎯 Bail Recovery Agent & Manhunter (+WIS/STR)",
        "desc": "Skip tracing fugitive footprints across slums, tactical breaching, zip-cuffing, and ruthless tracking.",
        "points": {"STR": 5, "DEX": 4, "CON": 4, "INT": 2, "WIS": 4, "CHA": 1},
        "starting_feat": "Manhunter's Quarry",
        "feat_desc": "Choose one marked target: deal +2 bonus damage on all strikes and track their trail indefinitely.",
        "skill_bonuses": {"Field Trapping": 45, "Tactical Reflexes": 35}
    },
    "tunnel_rat_sapper": {
        "title": "🕳️ Combat Sapper / Tunnel Rat (+DEX/CON)",
        "desc": "Crawling through pitch-black enemy trenches with a flashlight and pistol, booby-trap clearance.",
        "points": {"STR": 3, "DEX": 6, "CON": 6, "INT": 2, "WIS": 2, "CHA": 1},
        "starting_feat": "Cramped Space Lethality",
        "feat_desc": "In enclosed hallways and tunnels, your weapon attacks deal +3 flat damage and cannot be parried.",
        "skill_bonuses": {"Field Trapping": 45, "Tactical Reflexes": 35}
    },
    "alchemical_brewer": {
        "title": "🧪 Master Distiller & Alchemical Brewer (+INT/WIS)",
        "desc": "Controlling multi-column copper stills, extracting botanicals, calculating fermentation yields, and brews.",
        "points": {"STR": 1, "DEX": 2, "CON": 3, "INT": 7, "WIS": 5, "CHA": 2},
        "starting_feat": "High-Proof Elixir Ferment",
        "feat_desc": "All consumable potions and tonics crafted last 50% longer and grant +1 bonus to random saving throw.",
        "skill_bonuses": {"Provisions & Alchemy": 50, "Ancient Arcana": 35}
    },
    "siege_engineer": {
        "title": "🏰 Castellan Siege Engineer (+INT/STR)",
        "desc": "Calculating trebuchet counterweights, ballistic arcs against stone battlements, and battering ram physics.",
        "points": {"STR": 5, "DEX": 2, "CON": 3, "INT": 7, "WIS": 2, "CHA": 1},
        "starting_feat": "Fortification Shatter",
        "feat_desc": "Attacks against stone walls, heavy oak doors, and metal gates automatically deal double damage.",
        "skill_bonuses": {"Structural Breach": 50, "Trench Hammers": 35}
    },
    "runic_engraver": {
        "title": "✍️ Runic Engraver & Ward Inscriber (+INT/DEX)",
        "desc": "Carving microscopic protective sigils into mythril blades and etching ward circles into granite floor slabs.",
        "points": {"STR": 1, "DEX": 5, "CON": 1, "INT": 8, "WIS": 4, "CHA": 1},
        "starting_feat": "Permanent Sigil Weave",
        "feat_desc": "Magical wards and inscribed runes crafted do not decay over time and require double dispel checks.",
        "skill_bonuses": {"Ancient Arcana": 50, "Field Smithing": 35}
    },
    "highway_patrol_interceptor": {
        "title": "🚨 High-Speed Pursuit Interceptor (+DEX/WIS)",
        "desc": "High-speed PIT maneuvers, night highway situational awareness, and precision vehicle interception.",
        "points": {"STR": 3, "DEX": 7, "CON": 4, "INT": 1, "WIS": 4, "CHA": 1},
        "starting_feat": "PIT Maneuver Ram",
        "feat_desc": "Charge attacks knock enemies off balance; mounted movement speed increased by 20%.",
        "skill_bonuses": {"Tactical Reflexes": 45, "Cartography": 35}
    },
    "air_traffic_controller": {
        "title": "📡 Radar Air Traffic Controller (+INT/WIS)",
        "desc": "Guiding 40 commercial jets through stormy airspace simultaneously, holding vectors, and instant sequencing.",
        "points": {"STR": 0, "DEX": 2, "CON": 2, "INT": 8, "WIS": 7, "CHA": 1},
        "starting_feat": "Multi-Vector Threat Radar",
        "feat_desc": "Allies within 30 feet cannot be flanked; warning callouts give allies +2 to AC against opportunity attacks.",
        "skill_bonuses": {"Ancient Arcana": 45, "Cartography": 40}
    },
    "hazmat_technician": {
        "title": "☣️ CBRN Hazmat Specialist (+CON/INT)",
        "desc": "Entering chemical spill zones in Level-A encapsulated suits, decontamination scrubbing, and gas physics.",
        "points": {"STR": 2, "DEX": 2, "CON": 8, "INT": 5, "WIS": 2, "CHA": 1},
        "starting_feat": "Bio-Chemical Immunity",
        "feat_desc": "+50% resistance to acid, necrotic, and biological poison damage; immune to airborne spores.",
        "skill_bonuses": {"Provisions & Alchemy": 45, "Structural Breach": 35}
    },
    "deep_core_miner": {
        "title": "⛏️ Deep Core Hard-Rock Miner (+STR/CON)",
        "desc": "Handling pneumatic jacklegs 2,000 meters down, rock-burst survival, and heavy ore mucking.",
        "points": {"STR": 7, "DEX": 2, "CON": 7, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Vein-Buster Tremor Strike",
        "feat_desc": "Pickaxe and warhammer strikes ignore 5 points of physical DR; natural tremor detection through stone.",
        "skill_bonuses": {"Trench Hammers": 50, "Structural Breach": 35}
    },
    "wind_turbine_technician": {
        "title": "💨 Offshore Wind Turbine Technician (+DEX/STR)",
        "desc": "Climbing 300-foot nacelles in North Sea gales, rope transfers, and high-torque gearbox overhauls.",
        "points": {"STR": 5, "DEX": 6, "CON": 5, "INT": 2, "WIS": 1, "CHA": 1},
        "starting_feat": "Gale-Force Pylon Grip",
        "feat_desc": "Strong winds have no effect on physical movement or ranged weapon attacks; +3 on climb checks.",
        "skill_bonuses": {"Acrobatics & Balance": 45, "Structural Breach": 35}
    },
    "black_hat_infiltrator": {
        "title": "🕶️ Dark-Web Infiltrator & Shadow Broker (+INT/CHA)",
        "desc": "Identity laundering, exploiting human vulnerabilities, social engineering, and exfiltrating encrypted data.",
        "points": {"STR": 0, "DEX": 3, "CON": 1, "INT": 7, "WIS": 3, "CHA": 6},
        "starting_feat": "Social Engineering Spoof",
        "feat_desc": "Can forge credentials, pass phrases, and faction identities; NPCs hesitate before reporting you.",
        "skill_bonuses": {"Magi-Tech Hacking": 45, "Faction Diplomacy": 40}
    },
    "tactical_k9_handler": {
        "title": "🐕 Tactical K9 Police Handler (+WIS/CHA)",
        "desc": "Working with Belgian Malinois in bite work, scent tracking narcotics and explosives, and rapid pursuit.",
        "points": {"STR": 3, "DEX": 4, "CON": 3, "INT": 1, "WIS": 5, "CHA": 4},
        "starting_feat": "Pack Alpha Command",
        "feat_desc": "Summoned animal companions and tame beasts gain +20% HP and deal +3 bonus damage.",
        "skill_bonuses": {"Field Trapping": 45, "Faction Diplomacy": 35}
    },
    "executive_protection_agent": {
        "title": "🕴️ Executive Close-Protection Agent (+CON/CHA)",
        "desc": "Diamond formation motorcade escorts, catching bullets for VIPs, concealed carry, and threat assessment.",
        "points": {"STR": 4, "DEX": 4, "CON": 5, "INT": 1, "WIS": 2, "CHA": 4},
        "starting_feat": "Bodyguard Intercept",
        "feat_desc": "Once per round, take the damage meant for an adjacent ally, reducing that damage by 25%.",
        "skill_bonuses": {"Tactical Reflexes": 45, "Faction Diplomacy": 35}
    },
    "tundra_sled_expeditioner": {
        "title": "❄️ Arctic Sled & Glacier Expeditioner (+CON/WIS)",
        "desc": "Navigating crevasses in Antarctic whiteouts, frostbite prevention, dog sled pacing, and sub-zero survival.",
        "points": {"STR": 3, "DEX": 3, "CON": 8, "INT": 1, "WIS": 4, "CHA": 1},
        "starting_feat": "Permafrost Insulation",
        "feat_desc": "Completely immune to hypothermia and cold weather penalties; +25% cold damage resistance.",
        "skill_bonuses": {"Provisions & Alchemy": 40, "Field Trapping": 40}
    },
    "combat_diver_frogman": {
        "title": "🏊 Special Operations Combat Frogman (+DEX/STR)",
        "desc": "Sub-surface midget sub deployments, stealth beach landings, limpet mine placement, and rebreathers.",
        "points": {"STR": 5, "DEX": 6, "CON": 5, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Silent Hydrodynamic Strike",
        "feat_desc": "Attacking from water or rain grants total surprise; no movement penalty when swimming.",
        "skill_bonuses": {"Tactical Reflexes": 45, "Acrobatics & Balance": 35}
    },
    "cryptographic_analyst": {
        "title": "🔐 NSA Cryptographic Number Theorist (+INT/WIS)",
        "desc": "Elliptic curve cryptography, prime factorization breakthroughs, quantum key distribution, and ciphers.",
        "points": {"STR": 0, "DEX": 1, "CON": 1, "INT": 10, "WIS": 6, "CHA": 2},
        "starting_feat": "Quantum Cipher Breaker",
        "feat_desc": "Can solve complex runic puzzles and decipher ancient inscriptions in a single glance.",
        "skill_bonuses": {"Ancient Arcana": 50, "Magi-Tech Hacking": 40}
    },
    "salvage_scavenger": {
        "title": "🧲 Ruin Scavenger & Scrap Magnate (+WIS/STR)",
        "desc": "Prowling radioactive ruins, stripping rare alloys from downed dreadnoughts, and junk trading.",
        "points": {"STR": 5, "DEX": 3, "CON": 4, "INT": 2, "WIS": 4, "CHA": 2},
        "starting_feat": "Scrap Gold Finder",
        "feat_desc": "Loot containers yield 35% more Col and have double chance of dropping rare component scraps.",
        "skill_bonuses": {"Resource Barter": 45, "Structural Breach": 35}
    },
    "clockwork_automaton_smith": {
        "title": "🤖 Golem & Clockwork Automaton Smith (+INT/STR)",
        "desc": "Assembling gear-driven mechanical limbs, pneumatic brass golems, and spring-wound defense drones.",
        "points": {"STR": 5, "DEX": 3, "CON": 3, "INT": 7, "WIS": 1, "CHA": 1},
        "starting_feat": "Golem Graft Tuning",
        "feat_desc": "Construct and mech allies gain +15% maximum HP; repairing automatons costs zero resources.",
        "skill_bonuses": {"Field Smithing": 50, "Aether-Circuit Query": 35}
    },
    "beast_master_tamer": {
        "title": "🦅 Frontier Beastmaster & Falconer (+WIS/CHA)",
        "desc": "Raising hunting hawks, calming dire-wolves, understanding animal body language, and pack hierarchy.",
        "points": {"STR": 2, "DEX": 4, "CON": 3, "INT": 1, "WIS": 5, "CHA": 5},
        "starting_feat": "Apex Predator Rapport",
        "feat_desc": "Can tame a wild beast of challenge rating equal to level/2; companion gains bonus attack dice.",
        "skill_bonuses": {"Field Trapping": 45, "Faction Diplomacy": 35}
    },
    "astronomer_navigator": {
        "title": "🔭 Celestial Astronomer & Navigator (+INT/WIS)",
        "desc": "Navigating open oceans by sextant and stars, planetary alignment predictions, and cosmic charts.",
        "points": {"STR": 0, "DEX": 2, "CON": 1, "INT": 9, "WIS": 7, "CHA": 1},
        "starting_feat": "Starlight Navigation",
        "feat_desc": "Cannot be lost under open sky; gain +2 on all initiative rolls when operating at night.",
        "skill_bonuses": {"Cartography": 50, "Ancient Arcana": 35}
    },
    "battlefield_quartermaster": {
        "title": "📦 Warfront Logistics Quartermaster (+CON/CHA)",
        "desc": "Managing supply trains through siege lines, inventory stockpiles, rationing, and supply line security.",
        "points": {"STR": 3, "DEX": 1, "CON": 5, "INT": 3, "WIS": 3, "CHA": 5},
        "starting_feat": "Stockpile Hoarder",
        "feat_desc": "Inventory slots increased by +5; ammunition and consumable items have 20% chance not to be expended.",
        "skill_bonuses": {"Resource Barter": 50, "Provisions & Alchemy": 35}
    },
    "urban_parkour_courier": {
        "title": "🏙️ Urban Rooftop Parkour Courier (+DEX/CON)",
        "desc": "Leaping between high-rise fire escapes, delivery drops across locked district zones, and cat leaps.",
        "points": {"STR": 3, "DEX": 8, "CON": 5, "INT": 1, "WIS": 2, "CHA": 1},
        "starting_feat": "Rooftop Cat Leap",
        "feat_desc": "Sprint and climb over urban barricades without slowing down; fall damage halved across all surfaces.",
        "skill_bonuses": {"Acrobatics & Balance": 50, "Tactical Reflexes": 35}
    },
    "combat_heavy_artillery": {
        "title": "💣 Field Artillery Gunner & Mortarman (+STR/INT)",
        "desc": "Aiming 155mm howitzer tubes, computing azimuth and elevation adjustments, and firing high explosives.",
        "points": {"STR": 6, "DEX": 2, "CON": 5, "INT": 5, "WIS": 1, "CHA": 1},
        "starting_feat": "Indirect Barrage Math",
        "feat_desc": "Thrown weapons and indirect explosive attacks gain +4 to range and ignore intervening low cover.",
        "skill_bonuses": {"Structural Breach": 45, "Trench Hammers": 35}
    }
}

# --- ANOMALOUS OUTLIER PRESETS & 1-IN-35 CALIBRATION RULE ---
OUTLIER_THRESHOLD = 35
STANDARD_POINT_BUDGET = 20
ANOMALOUS_POINT_BUDGET = 30

ANOMALOUS_LIFESTYLES = {
    "rift_singularity_survivor": {
        "title": "🌀 Rift Singularity Survivor (Anomalous Outlier +All)",
        "desc": "Neuro-quantum turbulence survivor with hyper-resonant aetheric imprint. Rare high-potential calibration.",
        "points": {"STR": 5, "DEX": 5, "CON": 5, "INT": 5, "WIS": 5, "CHA": 5}
    }
}


def check_anomalous_outlier(seed=None) -> bool:
    """Evaluates whether an avatar roll triggers the 1-in-35 anomalous outlier state (~2.86%)."""
    rng = random.Random(seed) if seed is not None else random
    return rng.randint(1, OUTLIER_THRESHOLD) == 1


def validate_attribute_point_allocation(stats: dict, is_outlier: bool = False) -> tuple[bool, str]:
    """
    Validates attribute point allocation across 6 core stats.
    - Standard specimens (is_outlier=False): must sum to exactly 20 points.
    - Anomalous outliers (is_outlier=True): may sum between 20 and 30 points (capped at 30).
    """
    required_stats = {"STR", "DEX", "CON", "INT", "WIS", "CHA"}
    if not isinstance(stats, dict) or not required_stats.issubset(stats.keys()):
        missing = required_stats - set(stats.keys()) if isinstance(stats, dict) else required_stats
        return False, f"Missing required core attributes: {missing}"

    if any(v < 0 for v in stats.values()):
        return False, "Attribute point allocations cannot be negative."

    total = sum(stats[s] for s in required_stats)

    if is_outlier:
        if total < STANDARD_POINT_BUDGET:
            return False, f"Allocation is below standard baseline of {STANDARD_POINT_BUDGET} points (allocated: {total})."
        if total > ANOMALOUS_POINT_BUDGET:
            return False, f"Anomalous allocation exceeds ceiling of {ANOMALOUS_POINT_BUDGET} points (allocated: {total})."
        return True, f"Valid Anomalous Outlier allocation ({total}/{ANOMALOUS_POINT_BUDGET} points)."
    else:
        if total != STANDARD_POINT_BUDGET:
            return False, f"Standard allocation must sum to exactly {STANDARD_POINT_BUDGET} points (allocated: {total})."
        return True, "Valid Standard allocation (20/20 points)."

# --- 20 PRE-INTEGRATION VOCATIONAL BACKGROUNDS ---
class BackgroundsDict(dict):
    """Dictionary supporting backward-compatible alias lookups for vocations."""
    def __getitem__(self, item):
        if item == "hunter_tracker" and "hunter_tracker" not in self:
            return self["hunter_outdoorsman"]
        return super().__getitem__(item)

    def get(self, item, default=None):
        if item == "hunter_tracker" and "hunter_tracker" not in self:
            return self["hunter_outdoorsman"]
        return super().get(item, default)

    def __contains__(self, item):
        if item == "hunter_tracker":
            return True
        return super().__contains__(item)


PRESET_BACKGROUNDS = BackgroundsDict({
    # Original 8 Vocations
    "software_engineer": {
        "title": "Software Engineer / Sysadmin",
        "description": "Spent years analyzing network protocols, debugging logic leaks, and writing terminal scripts.",
        "stat_recommendations": {"INT": 3, "WIS": 2, "STR": 0, "DEX": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Magi-Tech Hacking": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Bypassing arcane firewalls, terminal encryption, and logic wards.",
                "milestones_unlocked": []
            },
            "Aether-Circuit Query": {
                "mastery": 30,
                "tier": "Novice",
                "description": "Tracing leyline data flows and construct signal routing.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Logic Probe (Passive): Enhanced perception when analyzing corrupted terminals, cyber-doors, and security subroutines."
    },
    "nurse_paramedic": {
        "title": "Nurse / Paramedic / EMT",
        "description": "Trained under intense trauma conditions to triage wounds, administer emergency aid, and maintain calm under pressure.",
        "stat_recommendations": {"WIS": 3, "CON": 2, "INT": 1, "STR": 0, "DEX": 0, "CHA": 0},
        "skills": {
            "Arcane Triage": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Stabilizing biological vitals, treating traumatic bleeding, and neutralizing aetheric shock.",
                "milestones_unlocked": [50]
            },
            "Field Surgery": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Physical repair of damaged tissue and extraction of crystalline shrapnel.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Tourniquet Protocol (Passive): Treating bleeding or trauma wounds consumes 50% fewer medical supplies."
    },
    "mechanic_machinist": {
        "title": "Machinist / Auto-Mechanic",
        "description": "Hands-on mastery of mechanical assemblies, torque specs, hydraulic rigging, and metal fabrication.",
        "stat_recommendations": {"STR": 2, "CON": 2, "INT": 2, "DEX": 0, "WIS": 0, "CHA": 0},
        "skills": {
            "Field Smithing": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Reforging weapons, repairing armor plates, and maintaining mechanical gear.",
                "milestones_unlocked": [50]
            },
            "Golem-Graft Rigging": {
                "mastery": 35,
                "tier": "Novice",
                "description": "Tuning prosthetic joints, hydraulic seals, and aether-couplings.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Structural Assessment (Passive): Instantly evaluate fracture points on armor, barricades, and constructs."
    },
    "hunter_outdoorsman": {
        "title": "Hunter / Outdoor Guide",
        "description": "Lifelong experience tracking game, surviving freezing wilderness, reading terrain, and rigging snares.",
        "stat_recommendations": {"WIS": 3, "DEX": 2, "CON": 1, "STR": 0, "INT": 0, "CHA": 0},
        "skills": {
            "Field Trapping": {
                "mastery": 60,
                "tier": "Apprentice",
                "description": "Deployment and concealment of wire snares, tripwires, and perimeter traps.",
                "milestones_unlocked": [50]
            },
            "Cartography": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Topographical parsing, terrain mapping, and landmark navigation.",
                "milestones_unlocked": [50]
            }
        },
        "innate_perk": "Snare Concealment (Passive): Deployed traps and ambushes receive a +3 bonus to their stealth detection DC."
    },
    "hunter_tracker": {
        "title": "Hunter / Outdoor Guide",
        "description": "Lifelong experience tracking game, surviving freezing wilderness, reading terrain, and rigging snares.",
        "stat_recommendations": {"WIS": 3, "DEX": 2, "CON": 1, "STR": 0, "INT": 0, "CHA": 0},
        "skills": {
            "Field Trapping": {
                "mastery": 60,
                "tier": "Apprentice",
                "description": "Deployment and concealment of wire snares, tripwires, and perimeter traps.",
                "milestones_unlocked": [50]
            },
            "Cartography": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Topographical parsing, terrain mapping, and landmark navigation.",
                "milestones_unlocked": [50]
            }
        },
        "innate_perk": "Snare Concealment (Passive): Deployed traps and ambushes receive a +3 bonus to their stealth detection DC."
    },
    "construction_trades": {
        "title": "Heavy Construction / Tradesperson",
        "description": "Conditioned by heavy physical labor, tool operation, and high-impact structural demolition.",
        "stat_recommendations": {"STR": 4, "CON": 3, "DEX": 0, "INT": 0, "WIS": 0, "CHA": 0},
        "skills": {
            "Trench Hammers": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Bludgeoning armor-crush strikes and heavy structural demolition attacks.",
                "milestones_unlocked": [50]
            },
            "Structural Breach": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Targeting load-bearing structures, stone barriers, and reinforced bulkheads.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Kinetic Impact (Passive): Bludgeoning attacks against constructs, golems, and armored carapaces deal +2 bonus damage."
    },
    "martial_artist_veteran": {
        "title": "Martial Artist / Combat Veteran",
        "description": "Rigorous tactical discipline, weapon choreography, instinctive reaction times, and situational awareness.",
        "stat_recommendations": {"STR": 3, "DEX": 3, "CON": 2, "INT": 0, "WIS": 0, "CHA": 0},
        "skills": {
            "One-Handed Axes": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Fast, brutal chops, hooks, and cleaves with single-handed blades.",
                "milestones_unlocked": [50]
            },
            "Tactical Reflexes": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Close-quarters footwork and split-second dodging.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Hewing Grip (Passive): Off-hand accuracy penalty is reduced by 50% when dual-wielding light or medium weapons."
    },
    "corporate_negotiator": {
        "title": "Corporate Executive / Sales Lead",
        "description": "Master of leverage, contract phrasing, reading psychological tells, and resource valuation.",
        "stat_recommendations": {"CHA": 4, "WIS": 2, "INT": 1, "STR": 0, "DEX": 0, "CON": 0},
        "skills": {
            "Resource Barter": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Assessing market value, haggling with scavengers, and securing favorable trade contracts.",
                "milestones_unlocked": [50]
            },
            "Faction Diplomacy": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Navigating guild politics, feudal alliances, and executive syndicates.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Extortion Bypass (Passive): Safe-zone automated merchant casualty markups are permanently discounted by 15%."
    },
    "artist_chef": {
        "title": "Artist / Musician / Culinary Chef",
        "description": "Trained in sensory perception, delicate hand-eye coordination, emotional resonance, and nutritional synthesis.",
        "stat_recommendations": {"DEX": 2, "WIS": 2, "CHA": 2, "STR": 0, "CON": 0, "INT": 0},
        "skills": {
            "Aether-Weaving": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Spinning ambient mana threads into protective meshes, musical resonances, and visual illusions.",
                "milestones_unlocked": []
            },
            "Provisions & Alchemy": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Brewing restorative elixirs, preserving aetheric ingredients, and preparing nutritious stamina rations.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Comforting Ration (Passive): Consumed food buffs grant double stamina recovery and restore +5 focus."
    },

    # 12 Brand New Pre-Packaged Vocations
    "electrician_lineworker": {
        "title": "Electrician / High-Voltage Lineworker",
        "description": "Scaled utility poles and worked with lethal voltages, high-amperage breakers, and transformer coils.",
        "stat_recommendations": {"DEX": 2, "CON": 2, "INT": 2, "STR": 0, "WIS": 0, "CHA": 0},
        "skills": {
            "Magi-Tech Wiring": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Rigging electrical conduits, grounding leyline circuits, and channeling static mana.",
                "milestones_unlocked": [50]
            },
            "Kinetic Insulation": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Insulating apparel and weaponry against electro-shock and lightning surges.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Dielectric Grounding (Passive): Suffer 25% reduced lightning/shock damage and never suffer paralysis from stun-traps."
    },
    "veterinarian_handler": {
        "title": "Veterinarian / Animal Care Specialist",
        "description": "Decades of diagnostic medicine, vaccine preparation, and surgical triage on feral and domestic beasts.",
        "stat_recommendations": {"WIS": 3, "INT": 2, "CHA": 1, "STR": 0, "DEX": 0, "CON": 0},
        "skills": {
            "Beast Empathy": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Pacifying agitated monsters, reading predator body language, and taming mounts.",
                "milestones_unlocked": [50]
            },
            "Field Xenobiology": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Dissecting monster anatomies and identifying organ gland vulnerabilities.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Beast-Whisperer (Passive): Wild predators hesitate before attacking; +3 bonus to all animal handling and taming checks."
    },
    "locksmith_security": {
        "title": "Locksmith / Physical Security Specialist",
        "description": "Decoded pin tumblers, bypass shims, electronic keypads, safe dials, and reinforced vault doors.",
        "stat_recommendations": {"DEX": 3, "INT": 2, "WIS": 1, "STR": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Tumbler Decryption": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Picking mechanical lock tumblers and bypassing runic keyholes.",
                "milestones_unlocked": [50]
            },
            "Perimeter Intrusion": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Detecting hidden floor pressure plates, tripwires, and intrusion wards.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Skeleton Key Insight (Passive): Lockpicks and bypass probes never break upon a failed check."
    },
    "chemist_pharmacist": {
        "title": "Chemist / Industrial Pharmacist",
        "description": "Handled reagent purity, exothermic titrations, compound crystallization, and pharmacology.",
        "stat_recommendations": {"INT": 4, "WIS": 2, "STR": 0, "DEX": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Chemical Distillation": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Refining raw aetheric minerals and solvent extractions into stable reagents.",
                "milestones_unlocked": [50]
            },
            "Toxicological Neutralization": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Synthesizing antivenoms and neutralizing environmental toxins and vapors.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Catalytic Reaction (Passive): Crafted potions, poisons, and solvent bombs have +20% potency or duration."
    },
    "librarian_archivist": {
        "title": "Librarian / Antiquarian Archivist",
        "description": "Curated ancient manuscripts, cross-referenced forgotten histories, and translated dead languages.",
        "stat_recommendations": {"INT": 3, "WIS": 3, "STR": 0, "DEX": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Ancient Glyph Deciphering": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Translating forgotten pre-collapse scripts and magical rune matrices.",
                "milestones_unlocked": [50]
            },
            "Lore Cataloging": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Cross-referencing monster codices to reveal enemy resistances and loot tables.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Eidetic Index (Passive): Instantly identify the tier, origin, and hidden curse of any discovered magical grimoire or parchment."
    },
    "trucker_highwayman": {
        "title": "Long-Haul Trucker / Logistics Hauler",
        "description": "Mastered interstate convoy logistics, diesel mechanics, and sleepless cross-country hauls.",
        "stat_recommendations": {"CON": 3, "STR": 2, "WIS": 1, "DEX": 0, "INT": 0, "CHA": 0},
        "skills": {
            "Heavy Vehicle Rigging": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Operating, maintaining, and hot-wiring motorized carts and heavy salvage crawlers.",
                "milestones_unlocked": [50]
            },
            "Interstate Navigation": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Plotting the most efficient transit routes and chokepoints between distant sectors.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Highballing (Passive): Overland convoy and travel speeds are increased by 20%; driver travel fatigue is halved."
    },
    "architect_planner": {
        "title": "Architect / Structural Engineer",
        "description": "Designed high-rise foundations, cantilever trusses, blueprint schematics, and load limits.",
        "stat_recommendations": {"INT": 3, "WIS": 2, "STR": 1, "DEX": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Structural Assessment": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Identifying foundational stress points, collapse hazards, and bunker layouts.",
                "milestones_unlocked": [50]
            },
            "Homestead Engineering": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Designing reinforced fortifications, automated defenses, and vault expansions.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Blueprinter (Passive): Homestead room construction costs are reduced by 15%, and base bunker durability is increased by 25%."
    },
    "detective_forensics": {
        "title": "Detective / Forensic Investigator",
        "description": "Reconstructed ballistic trajectories, analyzed blood spatter, and cracked criminal conspiracies.",
        "stat_recommendations": {"WIS": 3, "INT": 3, "STR": 0, "DEX": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Crime Scene Reconstruction": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Deducing what occurred in a ruined room from blood patterns and footprints.",
                "milestones_unlocked": [50]
            },
            "Ballistic Telemetry": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Calculating sniper lines of fire and anticipating enemy ranged trajectories.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Forensic Eye (Passive): Clues, tracks, and concealed cache markers glow with faint residual phosphor under examination."
    },
    "botanist_horticulturist": {
        "title": "Botanist / Hydroponics Cultivator",
        "description": "Mastered soil chemistry, cross-pollination, mycorrhizal networks, and greenhouse pruning.",
        "stat_recommendations": {"WIS": 3, "INT": 2, "CON": 1, "STR": 0, "DEX": 0, "CHA": 0},
        "skills": {
            "Flora Harvesting": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Harvesting delicate medicinal plants and toxic spores without damaging yields.",
                "milestones_unlocked": [50]
            },
            "Mycelial Grafting": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Cultivating bioluminescent mushrooms and graftable fungal symbiotes.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Green Thumb (Passive): Greenhouse harvest yields in the Homestead are doubled, with a 25% chance for mutant rare strains."
    },
    "firefighter_smokejumper": {
        "title": "Firefighter / Smokejumper",
        "description": "Ran into burning buildings, wielded Halligan breach bars, and survived suffocating thermal storms.",
        "stat_recommendations": {"STR": 3, "CON": 3, "DEX": 1, "INT": 0, "WIS": 0, "CHA": 0},
        "skills": {
            "Hazard Breaching": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Forcing open warped steel blast doors and chopping through burning debris.",
                "milestones_unlocked": [50]
            },
            "Pyric Suppression": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Extinguishing arcane flame hazards and handling pressurized hose lines.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Thermal Resistance (Passive): Take 20% reduced fire damage and ignore smoke inhalation and choking penalties."
    },
    "pilot_avionics": {
        "title": "Commercial Pilot / Avionics Technician",
        "description": "Mastered instrument flight ratings, three-axis aerodynamics, gyroscopic navigation, and engine diagnostics.",
        "stat_recommendations": {"DEX": 3, "INT": 2, "WIS": 1, "STR": 0, "CON": 0, "CHA": 0},
        "skills": {
            "Aerodynamic Navigation": {
                "mastery": 50,
                "tier": "Apprentice",
                "description": "Glider steering, calculating wind shear, and high-altitude drift control.",
                "milestones_unlocked": [50]
            },
            "Gyroscopic Balance": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Maintaining spatial orientation during falls, zero-G, or disorienting spins.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Horizon Lock (Passive): Immune to vertigo and disorientation; fall damage is reduced by 25%."
    },
    "tailor_leathercrafter": {
        "title": "Master Tailor / Leathercrafter",
        "description": "Stitched heavy hide armors, handled delicate silk weaves, and reinforced load-bearing seams.",
        "stat_recommendations": {"DEX": 3, "WIS": 2, "CHA": 1, "STR": 0, "CON": 0, "INT": 0},
        "skills": {
            "Weave Reinforcement": {
                "mastery": 55,
                "tier": "Apprentice",
                "description": "Stitching protective aether-threading and Kevlar backing into light armors.",
                "milestones_unlocked": [50]
            },
            "Hide Tanning & Curing": {
                "mastery": 40,
                "tier": "Novice",
                "description": "Processing beast pelts, chitin plates, and sinew cords into wearable gear.",
                "milestones_unlocked": []
            }
        },
        "innate_perk": "Seamless Stitch (Passive): Fabric and leather armor repaired by you gains +10% bonus durability over maximum."
    }
})

# --- 20 RACIAL MUTATIONS & LINEAGES (Fantasy & Sci-Fi) ---
RACIAL_LINEAGES = {
    # Original 6 Lineages
    "pure_human": {
        "name": "Pure Human",
        "genre": "Universal",
        "desc": "Resisted genetic mutation during the Aetheric Rift collapse. Highly adaptable, tenacious, and versatile.",
        "stat_mods": {"STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1},
        "racial_abilities": [
            "Tenacious Will: +10% bonus experience gain from all combat and discovery actions.",
            "Versatile Conditioning: +1 additional starting Feat slot."
        ]
    },
    "phrenic_human": {
        "name": "Phrenic Human",
        "genre": "Psionic / Sci-Fi",
        "desc": "Awakened latent psionic neural pathways when flooded by atmospheric mana. Projects telekinetic forces.",
        "stat_mods": {"INT": 2, "WIS": 2, "DEX": 1, "STR": 0, "CON": 0, "CHA": 0},
        "racial_abilities": [
            "Aether-Telepathy: Communicate silently with party members within 60ft.",
            "Telekinetic Grip: Manipulate lightweight objects remotely and recall thrown weapons to your hand.",
            "Psionic Shielding: Project a minor kinetic barrier to absorb incoming impacts.",
            "Flaw - Sensory Overload: Vulnerable to high-frequency sonic or psychic distortion."
        ]
    },
    "deepforged_dwarf": {
        "name": "Deepforged Dwarf",
        "genre": "Fantasy",
        "desc": "Underground heritage fused with aether-furnaces. Unmatched physical fortitude and geological intuition.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 1, "DEX": -1, "INT": 0, "CHA": -1},
        "racial_abilities": [
            "Stone-Sense: Instantly detect structural hollows, secret vaults, and ore seams in subterranean sectors.",
            "Toxic Hardening: Advantage on saving throws against atmospheric poisons, radiation, and spores."
        ]
    },
    "scrapper_goblinoid": {
        "name": "Scrapper Goblinoid",
        "genre": "Fantasy / Steampunk",
        "desc": "Warped into an agile, sharp-eyed industrial scavenger. Masters of salvage, stealth, and evasion.",
        "stat_mods": {"DEX": 3, "INT": 2, "STR": -1, "CON": 0, "WIS": 0, "CHA": 0},
        "racial_abilities": [
            "Junk-Engine Intuition: Assemble and repair crude weapons/tools using 50% fewer materials.",
            "Scurry: Disengage from melee combat without drawing free hostile attacks."
        ]
    },
    "aether_elf": {
        "name": "Aether-Touched Elf",
        "genre": "Fantasy",
        "desc": "Infused with raw ambient leyline energy. Graceful, sharp-eyed, and inherently sensitive to magic.",
        "stat_mods": {"DEX": 2, "INT": 2, "CHA": 1, "STR": -1, "CON": 0, "WIS": 0},
        "racial_abilities": [
            "Mana Resonance: Low-light vision and natural passive detection of magical wardings.",
            "Quickstep: Base overland travel speed increased by +15%."
        ]
    },
    "golem_reborn": {
        "name": "Golem Reborn",
        "genre": "MageTech / Construct",
        "desc": "Organic consciousness salvaged into a heavy mechanized construct of blackened steel and runic stone.",
        "stat_mods": {"CON": 4, "STR": 2, "DEX": -2, "CHA": -2, "INT": 0, "WIS": 0},
        "racial_abilities": [
            "Living Construct: Immune to biological diseases, starvation, and natural sleep exhaustion.",
            "Reinforced Chassis: Natural Armor Class increased by +2.",
            "Flaw - Machine Maintenance: Biological healing items are only 50% effective; requires tool repairs."
        ]
    },

    # 14 Brand New Lineages (Fantasy & Sci-Fi)
    "hellforged_tiefling": {
        "name": "Hellforged Fiendblood (Tiefling)",
        "genre": "Fantasy",
        "desc": "Infernal heritage manifested when the rift tore into planar fire-realms. Curled obsidian horns, sulfurous blood, and fiery resilience.",
        "stat_mods": {"CHA": 2, "INT": 2, "DEX": 1, "STR": 0, "CON": 0, "WIS": -1},
        "racial_abilities": [
            "Hellfire Flare: Can ignite melee weapon strikes with +1d4 infernal fire damage once per encounter.",
            "Infernal Resistance: Gain 25% passive damage reduction against fire and heat hazards.",
            "Darkvision: See clearly in non-magical darkness up to 60ft."
        ]
    },
    "celestial_aasimar": {
        "name": "Celestial Radiant (Aasimar)",
        "genre": "Fantasy",
        "desc": "Blessed with ambient astral light from uncorrupted celestial planes. Faint golden luminescence, halo-reflections, and purifying grace.",
        "stat_mods": {"WIS": 2, "CHA": 3, "CON": 1, "STR": 0, "DEX": 0, "INT": -1},
        "racial_abilities": [
            "Luminescent Touch: Release a burst of healing light restoring 15 HP to an ally (once per rest).",
            "Radiant Resistance: Passive 25% damage reduction against necrotic and void corruption.",
            "Celestial Visage: +2 on diplomacy and leadership checks."
        ]
    },
    "draconic_scion": {
        "name": "Draconic Scion (Dragonborn)",
        "genre": "Fantasy",
        "desc": "Dormant primeval reptile genomes mutated into thick iridescent dragon scales, slit pupils, and an elemental breath organ.",
        "stat_mods": {"STR": 3, "CHA": 2, "CON": 1, "DEX": -1, "INT": 0, "WIS": 0},
        "racial_abilities": [
            "Draconic Breath: Exhale a 15ft cone of elemental energy dealing 2d6 damage (once per rest).",
            "Dragon-Scale Armor: Natural AC increased by +1; resistant to elemental blasts.",
            "Intimidating Roar: Advantage on Intimidation checks against beasts and humanoids."
        ]
    },
    "changeling_mimic": {
        "name": "Changeling / Faceless Mimic",
        "genre": "Fantasy / Sci-Fi",
        "desc": "Unstable cellular matrix allowing rapid restructuring of facial features, voice chords, skin pigmentation, and body height.",
        "stat_mods": {"CHA": 3, "DEX": 2, "INT": 1, "STR": -1, "CON": 0, "WIS": 0},
        "racial_abilities": [
            "Cellular Shift: Magically alter facial appearance, voice, and build to impersonate any humanoid.",
            "Slippery Identity: +4 bonus to Deception and Stealth checks when undercover.",
            "Flaw - Identity Dissonance: Takes double psychic strain from mental probes."
        ]
    },
    "neuromancer_cyborg": {
        "name": "MageTech Cyborg (Crucible Conscript)",
        "genre": "MageTech / Biomechanical",
        "desc": "Survivors whose catastrophic trauma or pre-collapse medical implants were seized during Initialization and forcibly welded to high-torque pneumatic servos, runic copper conduits, and an aether-ocular reticle by the Cardinal System's auto-forges. Rebuilt as frontline biomechanical conscripts of the Crucible.",
        "stat_mods": {"STR": 2, "CON": 2, "INT": 1, "DEX": 1, "WIS": -1, "CHA": -1},
        "racial_abilities": [
            "Cardinal Telemetry Ocular: Retinal HUD crosshair scans enemy armor seams and weakpoints, granting +1 to hit against analyzed targets and displaying exact enemy HP percentages.",
            "Pneumatic Endoskeleton: Heavy titanium-composite bone reinforcement grants +1 Natural Armor Class, adds +25 lbs carrying capacity before encumbrance penalties, and grants +2 on Strength checks to break barriers or resist grappling.",
            "Innate Graft-Tolerance: Biomechanical conditioning increases baseline Golem-Graft Strain threshold by +15, allowing the character to install advanced cybernetic and monster grafts without neuro-vascular rejection.",
            "Flaw - Arc & EMP Conductivity: Lightning damage, electric arc spells, and electromagnetic pulse hazards deal +20% bonus damage and cause motor-servo jitter (-1 DEX penalty for 1 round following electrical damage)."
        ]
    },
    "mantid_insectoid": {
        "name": "Mantid Insectoid (Chittering Carapace)",
        "genre": "Sci-Fi / Alien",
        "desc": "Radical insectoid metamorphosis featuring chitinous armor plates, compound eyes, compound antennae, and barbed forearms.",
        "stat_mods": {"DEX": 3, "CON": 2, "STR": 1, "INT": 0, "WIS": 0, "CHA": -2},
        "racial_abilities": [
            "Chitinous Exoskeleton: Natural +2 AC against slashing and piercing attacks.",
            "Wall-Climber: Climb vertical surfaces and ceilings without movement speed penalties.",
            "Compound Vision: Cannot be flanked or caught flat-footed from behind."
        ]
    },
    "shade_touched": {
        "name": "Shade-Touched (Shadowstalker)",
        "genre": "Fantasy / Umbral",
        "desc": "Soul fused with umbral rift energies. Casts no natural shadow; skin has a faint dusky hue that absorbs direct light.",
        "stat_mods": {"DEX": 3, "WIS": 2, "INT": 1, "STR": -1, "CON": 0, "CHA": 0},
        "racial_abilities": [
            "Shadowstep: Teleport up to 30ft between two areas of dim light or darkness (once per encounter).",
            "Umbral Camouflage: Advantage on Stealth checks in dark or subterranean environments.",
            "Flaw - Photosensitivity: -1 to attack rolls in direct blinding sunlight without eye protection."
        ]
    },
    "ironjaw_orc": {
        "name": "Iron-Jaw Orc / Savage Born",
        "genre": "Fantasy",
        "desc": "Hulking muscular frame, prominent lower tusk canines, and a volcanic battle fury that shrugs off mortal wounds.",
        "stat_mods": {"STR": 4, "CON": 3, "WIS": 0, "DEX": -1, "INT": -1, "CHA": -1},
        "racial_abilities": [
            "Relentless Endurance: When reduced to 0 HP, drop to 1 HP instead (once per long rest).",
            "Savage Critical: Melee weapon critical hits roll an extra weapon damage die.",
            "Menacing Presence: +2 to Intimidation and morale break checks."
        ]
    },
    "nanite_host": {
        "name": "Nanite Swarm Symbiote",
        "genre": "Sci-Fi",
        "desc": "Ingested military nanite colonies in pre-integration research, now sustained by ambient aether and living tissue.",
        "stat_mods": {"CON": 3, "INT": 2, "DEX": 1, "STR": 0, "WIS": 0, "CHA": -1},
        "racial_abilities": [
            "Cellular Regeneration: Passively regenerates 2 HP per minute when out of active combat.",
            "Micro-Tool Extrusion: Extrude lockpicks, scalpel blades, or soldering tips directly from fingertips.",
            "Flaw - High Caloric Drain: Starvation and dehydration accumulate at double the normal rate."
        ]
    },
    "sylph_windstrider": {
        "name": "Sylph (Zephyr-Born)",
        "genre": "Fantasy",
        "desc": "Airy, buoyant biology infused with elemental aer-spirits. Unusually light on their feet, with hair that drifts as if caught in a breeze.",
        "stat_mods": {"DEX": 3, "WIS": 2, "CHA": 1, "STR": -2, "CON": 0, "INT": 0},
        "racial_abilities": [
            "Feather Fall: Naturally glide down from any height, immune to standard falling damage.",
            "Zephyr Burst: Increase movement speed by +50% for 2 rounds (once per encounter).",
            "Wind Guidance: Ranged arrow and spell accuracy penalty from heavy winds is ignored."
        ]
    },
    "sylvan_dryad": {
        "name": "Sylvan Thornborn (Fey-Touched)",
        "genre": "Fantasy",
        "desc": "Flesh intertwined with living chlorophytic vines, bark-like knuckles, and deep connection to wild flora and leyline root-networks.",
        "stat_mods": {"WIS": 3, "CON": 2, "CHA": 1, "STR": 0, "DEX": 0, "INT": -1},
        "racial_abilities": [
            "Root-Mend: Heal 10 HP when resting directly on fertile earth or natural soil.",
            "Thorn Bramble Skin: Melee attackers that strike you without reach suffer 1d4 piercing recoil damage.",
            "Flora Rapport: Communicate basic concepts with natural plants and trees."
        ]
    },
    "void_walker": {
        "name": "Void-Walker (Singularity Drifter)",
        "genre": "Sci-Fi / Cosmic",
        "desc": "Exposed directly to a zero-point spatial rift. Reality slightly bends around their periphery with faint distortion ripples.",
        "stat_mods": {"WIS": 3, "INT": 2, "DEX": 1, "STR": 0, "CON": -1, "CHA": 0},
        "racial_abilities": [
            "Phase Shift: Become incorporeal for 1 turn, avoiding all non-magical physical damage (once per combat).",
            "Spatial Anchor: Immune to being forcibly pushed, pulled, or banished through rifts.",
            "Flaw - Gravity Drift: Takes +25% increased fall damage if phase shift is on cooldown."
        ]
    },
    "amphibian_lizardfolk": {
        "name": "Saurian Dredge (Lizardfolk)",
        "genre": "Fantasy",
        "desc": "Cold-blooded scaled hunter adapted to marshlands, sewers, and flooded subway tunnels. Serrated claws and swimming tail.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 1, "DEX": 0, "INT": -1, "CHA": -1},
        "racial_abilities": [
            "Amphibious Vigor: Hold breath for up to 30 minutes underwater; swim speed matches land speed.",
            "Natural Jaws: Secondary bite attack in melee dealing 1d6 piercing damage.",
            "Scavenger Guts: Immune to food poisoning and diseases from stale or raw meat."
        ]
    },
    "synthetic_android": {
        "name": "Synthetic Android (Printed Soul-Vessel)",
        "genre": "Pathfinder / Bio-Synthetic",
        "desc": "Derived from Pathfinder's Numerian synthetic humanoids and the Cardinal System's automated bio-foundries. Fabricated in deep subterranean print-vats from living carbon polymers, nanite circulatory fluid, and cold-forged porcelain/composite dermal plating. Created as disposable automated conscripts for the death-game, the planetary mana rupture unexpectedly seeded emergent souls and mortal consciousness into their logic cores.",
        "stat_mods": {"INT": 3, "DEX": 2, "CON": 1, "STR": 0, "WIS": 0, "CHA": -2},
        "racial_abilities": [
            "Synthetic Biology (Dual Nature): Counts as both Humanoid and Construct. Fully immune to biological diseases, atmospheric spores, and magical sleep effects. Biological healing and nanite repair items both function at full efficiency.",
            "Nanite Surge: Once per combat encounter or short rest, can trigger an internal nanite circulatory burst as a free action, adding a +4 bonus to any single attack roll, saving throw, or skill check, or immediately self-stabilizing at 1 HP upon falling unconscious.",
            "Logic-Core Discipline: Emotional suppression grants complete immunity to fear, intimidation, and charm/confusion spells. Grants +2 on tactical deduction, cryptography, and complex system query checks.",
            "Flaw - Empathy Void & Core Flush: Suffers a -2 penalty on Charisma (Persuasion, Animal Handling, and Empathy) checks with organic survivors. Requires a 4-hour stationary diagnostic stasis during long rests to cycle internal coolant and vent memory buffers."
        ]
    }
}

# --- CLASS PATHS & THEMED WEAPONS ---
CLASS_PATHS = {
    "warrior": {
        "title": "Warrior (Frontline Anchor)",
        "description": "Specialized in absorbing enemy aggro, breaking shields, controlling battlefield positioning, and anchoring frontlines.",
        "starting_feats": ["Shield Wall Stance", "Taunting War-Cry"],
        "combat_resource": {"name": "Poise & Threat", "max": 100, "current": 0, "type": "poise"},
        "base_hp": 120,
        "hp_per_lvl": 35,
        "native_armor": ["Heavy", "Medium"],
        "favored_skills": ["Trench Hammers", "One-Handed Axes", "Field Smithing"]
    },
    "mage": {
        "title": "Mage (Aether-Weaver)",
        "description": "Channels raw atmospheric mana into concentrated force projectiles, protective wards, and catastrophic elemental singularities.",
        "starting_feats": ["Arcane Ward", "Aetheric Dart"],
        "combat_resource": {"name": "Aetheric Flux", "max": 50, "current": 50, "type": "flux"},
        "base_hp": 80,
        "hp_per_lvl": 20,
        "native_armor": ["Cloth", "Light"],
        "favored_skills": ["Aether-Weaving", "Arcane Triage", "Provisions & Alchemy"]
    },
    "cleric": {
        "title": "Cleric (Spire Templar)",
        "description": "Battlefield medic and sanctified inquisitor wielding protective auras, emergency trauma restoration, and crushing mace strikes.",
        "starting_feats": ["Sanctified Ward", "Purifying Grace"],
        "combat_resource": {"name": "Devotion & Grace", "max": 100, "current": 50, "type": "devotion"},
        "base_hp": 105,
        "hp_per_lvl": 28,
        "native_armor": ["Medium", "Heavy"],
        "favored_skills": ["Arcane Triage", "Trench Hammers", "Provisions & Alchemy"]
    },
    "thief": {
        "title": "Thief (Shadow Infiltrator)",
        "description": "Acrobatic guerrilla rogue executing serrated backstabs, smoke-screen evasions, and fluid momentum chaining.",
        "starting_feats": ["Shadow Footwork", "Serrated Backstab"],
        "combat_resource": {"name": "Momentum Dice", "max": 5, "current": 1, "type": "momentum"},
        "base_hp": 90,
        "hp_per_lvl": 24,
        "native_armor": ["Light"],
        "favored_skills": ["One-Handed Axes", "Tactical Reflexes", "Field Trapping"]
    },
    "ranger": {
        "title": "Ranger (Wilderness Marksman)",
        "description": "Scout and sniper dominating extreme range, deploying lethal wire snares, and exploiting elevated vantage points.",
        "starting_feats": ["Hunter's Mark", "Deadeye Aim"],
        "combat_resource": {"name": "Focus & Vantage", "max": 5, "current": 3, "type": "focus"},
        "base_hp": 95,
        "hp_per_lvl": 28,
        "native_armor": ["Light", "Medium"],
        "favored_skills": ["Field Trapping", "Cartography", "Tactical Reflexes"]
    },
    "engineer": {
        "title": "Engineer / Artificer",
        "description": "Combat mechanist deploying automated sentry turrets, explosive traps, and venting superheated overclock steam.",
        "starting_feats": ["Deploy Sentry Turret", "Vent Overclock"],
        "combat_resource": {"name": "Heat & Overclock", "max": 100, "current": 0, "type": "heat"},
        "base_hp": 100,
        "hp_per_lvl": 28,
        "native_armor": ["Medium", "Heavy"],
        "favored_skills": ["Field Smithing", "Golem-Graft Rigging", "Magi-Tech Hacking"]
    },
    "psion": {
        "title": "Psion / Phrenic",
        "description": "Awakened mentalist projecting mind-shattering kinetic repulsion and psychic lances, walking the edge of cognitive strain.",
        "starting_feats": ["Kinetic Repulsion Barrier", "Mind Spike"],
        "combat_resource": {"name": "Psi-Strain", "max": 100, "current": 0, "type": "strain"},
        "base_hp": 85,
        "hp_per_lvl": 24,
        "native_armor": ["Cloth", "Light"],
        "favored_skills": ["Aether-Circuit Query", "Tactical Reflexes"]
    },
    "pathless": {
        "title": "Pathless (Freeform Anomaly)",
        "description": "Refuses to be bound by system constraints. Free to combine any weapons, spells, and doctrines across every level.",
        "starting_feats": ["Adaptive Weapon Mastery", "Unshackled Potential"],
        "combat_resource": {"name": "Anomaly Resonance", "max": 100, "current": 0, "type": "resonance"},
        "base_hp": 100,
        "hp_per_lvl": 25,
        "native_armor": ["Adaptive"],
        "favored_skills": ["Universal Versatility"]
    }
}

# Legacy aliases for backwards compatibility with tests and older saves
CLASS_PATHS["vanguard"] = dict(CLASS_PATHS["warrior"])
CLASS_PATHS["vanguard"]["title"] = "Vanguard (Heavy Frontliner)"
CLASS_PATHS["vanguard"]["base_hp"] = 100  # Preserved baseline for test calibration
CLASS_PATHS["magi_saboteur"] = dict(CLASS_PATHS["engineer"])
CLASS_PATHS["magi_saboteur"]["title"] = "Magi-Tech Saboteur"
CLASS_PATHS["aether_slinger"] = dict(CLASS_PATHS["mage"])
CLASS_PATHS["aether_slinger"]["title"] = "Aether-Slinger"
CLASS_PATHS["wilderness_ranger"] = dict(CLASS_PATHS["ranger"])
CLASS_PATHS["wilderness_ranger"]["title"] = "Wilderness Ranger"

CLASS_WEAPONS = {
    "warrior": {
        "main_hand": "Heavy Scavenged Mace",
        "off_hand": "Scrap-Plate Shield",
        "desc": "A dense rebar-reinforced iron mace paired with a riveted industrial scrap shield."
    },
    "mage": {
        "main_hand": "Aetheric Focusing Wand",
        "off_hand": "None",
        "desc": "A conductive brass-and-quartz resonator wand designed to project raw kinetic spells."
    },
    "cleric": {
        "main_hand": "Sanctified Flail",
        "off_hand": "Scrap-Plate Shield",
        "desc": "A heavy iron flail engraved with cleansing wards, paired with a reinforced scrap shield."
    },
    "thief": {
        "main_hand": "Concealed Trench Daggers",
        "off_hand": "Tanto Combat Knife",
        "desc": "Dual razor-sharp carbon trench blades tailored for high-speed puncture strikes."
    },
    "ranger": {
        "main_hand": "Recurve Hunting Bow",
        "off_hand": "Chipped Wood-Axe",
        "desc": "A composite outdoor hunting bow (with 20 carbon arrows) and a utility wood-axe."
    },
    "engineer": {
        "main_hand": "Arcane Stun-Pistol",
        "off_hand": "Tanto Combat Knife",
        "desc": "A low-charge shock-pulse sidearm paired with a serrated carbon combat knife."
    },
    "psion": {
        "main_hand": "Kinetic Shock-Staff",
        "off_hand": "None",
        "desc": "A resonant quartz-tipped walking staff that projects and channels telekinetic pulses."
    },
    "pathless": {
        "main_hand": "Rusted Iron Sword",
        "off_hand": "None",
        "desc": "A jagged, balance-heavy salvage blade scavenged from highway guardrails."
    }
}

CLASS_WEAPONS["vanguard"] = CLASS_WEAPONS["warrior"]
CLASS_WEAPONS["magi_saboteur"] = CLASS_WEAPONS["engineer"]
CLASS_WEAPONS["aether_slinger"] = CLASS_WEAPONS["mage"]
CLASS_WEAPONS["wilderness_ranger"] = CLASS_WEAPONS["ranger"]

STARTER_WEAPON_OPTIONS = [
    "Rusted Iron Sword",
    "Heavy Scavenged Mace",
    "Scrap-Plate Shield",
    "Arcane Stun-Pistol",
    "Tanto Combat Knife",
    "Aetheric Focusing Wand",
    "Recurve Hunting Bow",
    "Chipped Wood-Axe",
    "Sanctified Flail",
    "Concealed Trench Daggers",
    "Kinetic Shock-Staff",
    "Reinforced Spear",
    "Twin Scavenger Daggers",
    "None"
]

# --- 17 PRE-INTEGRATION PERSONAL RELICS ---
PERSONAL_RELICS = {
    # Original 5 Relics
    "smartphone": {
        "name": "Earth Smartphone (99% Battery, No Signal)",
        "rarity": "Unique",
        "category": "Psychological Anchor & Illuminator",
        "durability": 99,
        "max_durability": 100,
        "qty": 1,
        "desc": "A personal flagship smartphone with a spiderweb fracture across the Gorilla Glass screen. Held in an otterbox case, it displays 99% battery, zero cellular bars, and the offline calendar locked onto the final afternoon before the Rift collapse. Its memory stores unread text messages from family ('Where are you? Dinner is cold'), offline music playlists, photos of pets, and an encrypted corporate employee app.",
        "mechanics": "Psychological Anchor: Gazing at family photos during a short rest cures 1 level of cognitive stress / psychological despair and provides advantage on the next saving throw against cosmic madness or horror. Emergency Lumens: Emits a 20ft cone of LED light without open flame. Encrypted Cache: Once per day, querying offline notes grants +2 on an INT check regarding pre-collapse Earth history or engineering. Battery drains 1% per 10 active uses (99 charges total; cannot recharge until MageTech dynamo power is discovered)."
    },
    "multitool": {
        "name": "Mechanic's Heavy Multi-Tool",
        "rarity": "Uncommon",
        "category": "Field Crafting & Rigging",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Hardened carbon-steel pliers, wire-strippers, carbide wire-cutters, serrated wood/bone saw, can opener, and magnetic bit driver with hardened hex heads in a ballistic nylon belt sheath.",
        "mechanics": "Field Maintenance: Permanent +2 bonus on all Field Smithing and mechanical repair checks. Reduces Col repair costs at field anvils by 25%. Improvised Rigging: Deploy or disarm mechanical wire traps and snares without requiring specialized thieves' tools (+5 to disarm trap checks). Pry & Lever: Advantage on STR checks to pry open jammed vehicle doors, locked junction boxes, and rusted scrap grates."
    },
    "first_aid_pouch": {
        "name": "Trauma First-Aid Pouch",
        "rarity": "Uncommon",
        "category": "Emergency Medical Triage",
        "durability": 3,
        "max_durability": 3,
        "qty": 1,
        "desc": "A zippered olive-drab ripstop nylon medical pouch stamped with a faded red cross. Contains sterile trauma dressings, celox hemostatic clotting powder, a compact windlass tourniquet, antiseptic burn wash, and nitrile gloves.",
        "mechanics": "Rapid Hemostasis (3 Charges): Bonus action or reaction in combat to immediately cure [Bleeding] or [Hemorrhage] on self or adjacent ally, and restore 1d8+2 HP. Antiseptic Wash: Applying wash to infected wounds grants immediate advantage on target's next saving throw against gangrene, sepsis, or monster biological venom. Depletes 1 durability charge per field triage use."
    },
    "city_map": {
        "name": "Laminated Regional Topo-Map",
        "rarity": "Uncommon",
        "category": "Tactical Navigation & Cartography",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Waterproof, double-sided USGS topographical quadrangle map of Warren County, New Jersey (covering Washington Borough, Pohatcong Mountain, Oxford, and Delaware Water Gap) marked with elevation contour lines, river basins, power substations, and grease pencil circles.",
        "mechanics": "Terrain Mastery: Grants +5 starting mastery to Cartography and reveals hidden topographical waypoints, freshwater springs, and high-ground vantage points on the Sector 1 Map overlay. Overland Efficiency: Party overland travel speed across Sector 1 is increased by 15%; immune to becoming naturally lost in non-magical terrain. Tactical Chokepoints: Studying map before combat grants +2 to party initiative."
    },
    "pocket_watch": {
        "name": "Heirloom Pocket-Watch",
        "rarity": "Rare",
        "category": "Spatial & Temporal Detection",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Heavy, hand-wound Swiss mechanical pocket-watch in an antiqued solid brass hunter case with Albert chain. Its ruby-jeweled movement ticks with rhythmic precision, immune to electromagnetic pulses or atmospheric aether static.",
        "mechanics": "Glitch-Rift Resonance: The escapement wheel vibrates and chimes loudly within 100ft of an unstable Aetheric Rift, spatial anomaly, or phased entity, preventing surprise attacks. Chrono-Pacing: Displays exact astronomical time and minutes to dawn/dusk, ensuring party is never caught unprepared by night-cycle difficulty escalations. Temporal Focus (1/Long Rest): Gain +2 on all Reaction saving throws for 10 minutes."
    },

    # 12 Brand New Thematic Relics
    "noise_cancelling_headphones": {
        "name": "Noise-Cancelling Headphones",
        "rarity": "Uncommon",
        "category": "Auditory & Sensory Defense",
        "durability": 80,
        "max_durability": 100,
        "qty": 1,
        "desc": "Over-ear cushioned headset with memory foam protein leather ear pads and active hybrid acoustic noise-cancellation circuitry. Scuffed along the headband from rapid evacuation.",
        "mechanics": "Acoustic Dampening: Complete immunity to auditory sensory overload, disorienting supersonic bangs, and monster sonic shrieks (Banshee wails, Harpy calls, Bat-fiend pulses). Psychological Bubble: Wearing while resting blocks out distressing environmental noises (howling wind, dark dungeon growls), ensuring uninterrupted rest. Trade-off: Suffers -2 penalty on passive Perception checks reliant strictly on ambient sound."
    },
    "tritium_compass": {
        "name": "Military Tritium Lensatic Compass",
        "rarity": "Uncommon",
        "category": "Leyline & Night Navigation",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Rugged olive-drab aluminum casing lensatic compass with sighting wire and self-luminous radioactive gaseous tritium vials (green glow) that require no sunlight exposure or battery power to glow in total darkness.",
        "mechanics": "Leyline Divergence Gauge: Magnetic needle responds to both Earth's magnetic poles and ambient mana gradients; wobbles and points toward nearest leyline convergence or magical node. Night Navigation: Green tritium vials permit silent, zero-light compass navigation in pitch-black caves without torches. Dead-Reckoning: Advantage on Survival checks to navigate through blinding blizzards, fogs, and toxic ash clouds."
    },
    "zippo_lighter": {
        "name": "Engraved Brass Zippo Lighter",
        "rarity": "Uncommon",
        "category": "Pyrotechnic & Gas Detection",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Windproof brushed brass lighter with a satisfying snap-lid click and engraved motto ('Keep Moving Forward'). Smelling faintly of naphtha fuel, its cotton wick and flint spark wheel are battle-tested and reliable.",
        "mechanics": "Instant Ignition: Lights campfires, torches, and stoves instantly in any weather conditions, bypassing wind, rain, and damp wood penalties. Vapor Detection: Holding flame low detects invisible natural gas, methane pockets, and swamp fumes before detonation (flame flares bright blue to warn party). Combat Spark: Free action in combat to ignite oil flasks, molotov cocktails, or alchemical haze pellets."
    },
    "dogeared_novel": {
        "name": "Dog-Eared Sci-Fi Paperback",
        "rarity": "Uncommon",
        "category": "Psychological Refresh & Ingenuity",
        "durability": 50,
        "max_durability": 50,
        "qty": 1,
        "desc": "A battered mass-market paperback novel (classic speculative fiction) with creased yellow pulp pages, split spine glue, and penciled margins. Smells of vanilla paper lignin and old-world bookstore nostalgia.",
        "mechanics": "Cognitive Refresh: Reading one chapter during a short rest (30 min) clears mental fatigue, granting +10 Focus/Mana and a +1 bonus to INT and WIS saving throws for 2 hours. Imaginative Blueprinting: Exposure to speculative tropes grants +1 bonus to Magi-Tech Hacking and unconventional puzzle solving. Emergency Tinder: In sub-zero emergencies, pages can be torn out to kindle 5 separate emergency fires (+2 to frostbite survival checks)."
    },
    "chalk_carabiners": {
        "name": "Climber's Carabiners & Chalk Bag",
        "rarity": "Uncommon",
        "category": "Athletics & Weapon Grip",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Two heavy-duty, screw-gate asymmetrical D-shaped aluminum climbing carabiners paired with a fleece-lined ripstop waist pouch filled with compressed magnesium carbonate chalk powder.",
        "mechanics": "Grip Assurance: Chalking hands ensures a secure hold, preventing held weapons from being disarmed or dropped due to monster slime, slick blood, or torrential rain. Climbing Anchor: Advantage on Athletics checks to ascend sheer rock faces, elevator shafts, and collapsed highway overpasses. Silent Rappel Rigging: Reduces time required to set up a safe rope descent by 50%."
    },
    "polaroid_camera": {
        "name": "Vintage Polaroid Camera (3 Films Left)",
        "rarity": "Rare",
        "category": "Paranormal Detection & Flash Stun",
        "durability": 3,
        "max_durability": 3,
        "qty": 1,
        "desc": "An analog instant camera from the late 1980s with textured gray housing, rainbow stripe logo, and built-in optical flash bar. Loaded with an authentic vintage film cartridge with exactly 3 remaining chemical exposures.",
        "mechanics": "Specter-Capture Exposure (3 Charges): Snapping a photo and developing the chemical print (60 sec) captures invisible entities, phased stalkers, hidden illusion doors, or arcane sigils invisible to the naked human eye. Flash Stun (Reaction): Pyrotechnic flash can be discharged in combat to inflict [Blinded] on an adjacent attacker for 1 turn (costs 1 film charge). Photos become permanent inventory proof of paranormal encounters."
    },
    "tactical_flashlight": {
        "name": "2000-Lumen Tactical Strobe Flashlight",
        "rarity": "Uncommon",
        "category": "Illumination & Combat Disorientation",
        "durability": 75,
        "max_durability": 100,
        "qty": 1,
        "desc": "Matte black aircraft-grade anodized aluminum tactical flashlight featuring an ultra-bright Cree XHP LED emitter, strike bezel ring with glass-breaker crenellations, and IP68 waterproof tail-switch.",
        "mechanics": "Target Dazzle / Strobe: 15Hz strobe forces a DC 14 CON save on light-sensitive subterranean beasts or humanoids within 30ft; on failure, target suffers [Dazzled] (-2 to attack rolls for 2 rounds). Deep High-Beam: Illuminates 150ft beam of daylight-equivalent white light, penetrating supernatural gloom. Strike Bezel: Functions as an improvised light bludgeoning weapon in melee dealing 1d4+STR damage (10% stun chance on crit). 75/100 battery remaining."
    },
    "guitar_tuning_fork": {
        "name": "Harmonic Steel Tuning Fork (440Hz)",
        "rarity": "Uncommon",
        "category": "Acoustic Disruption & Sonar",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Precision-machined, nickel-plated surgical steel acoustic tuning fork calibrated to Concert Pitch A (440 Hz). Produces a pure, crystalline sine wave that hums through bone and air when struck.",
        "mechanics": "Resonant Disruptor: Striking fork and holding near active magical ward, barrier, or rune trap creates destructive acoustic interference, reducing DC to dispel/disarm by 3. False-Wall Sonar: Placing vibrating stem against dungeon walls detects hollow chambers and hidden doors via frequency shifts. Aetheric Calibration: Grants +5% bonus experience gain to all sound-based or sonic magic skills."
    },
    "thermos_coffee": {
        "name": "Vacuum-Insulated Coffee Thermos",
        "rarity": "Uncommon",
        "category": "Thermal Sustenance & Cold Ward",
        "durability": 3,
        "max_durability": 3,
        "qty": 1,
        "desc": "Heavy double-walled 18/8 kitchen-grade stainless steel thermos bottle with powder-coated hunter green finish. Miraculously, its airtight silicone seal preserved piping-hot dark roast drip coffee from the morning of Integration.",
        "mechanics": "Thermal Stamina Draught (3 Sips Left): Taking a hot sip in the field instantly restores 15 Stamina/Mana, clears 1 level of physical exhaustion, and provides a +2 bonus to Initiative rolls for 1 hour. Hypothermia Ward: Consuming a sip during freezing weather or Glitch Freeze grants complete immunity to Frostbite damage for 4 hours. Indestructible Flask: Empty container can be refilled with boiling liquids or broths without degrading."
    },
    "santoku_knife": {
        "name": "Black Ceramic Chef's Santoku Knife",
        "rarity": "Uncommon",
        "category": "Non-Metallic Stealth & Butchery",
        "durability": 60,
        "max_durability": 60,
        "qty": 1,
        "desc": "7-inch Japanese-style culinary knife made from ultra-hard zirconium oxide ceramic with an ebony composite handle. Mirror-smooth and impervious to rust, acids, or biological rot, with a razor edge.",
        "mechanics": "Non-Metallic Stealth Weapon: Undetectable by metal detectors, magnetic traps, and ferro-kinetic magic. Equippable as off-hand blade dealing 1d6 piercing/slashing damage. Pristine Edge: Does not lose durability cutting flesh or herbs; grants +2 on all Field Butchery and skinning checks to harvest pristine beast hides. Brittle Seam: Striking solid steel plate armor or stone causes 5 points of durability damage."
    },
    "usb_family_drive": {
        "name": "Keychain USB (Home Videos & Photos)",
        "rarity": "Rare",
        "category": "Psychological Bastion & Defiance",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": "Waterproof, shockproof aluminum thumb drive on a split-ring key loop labeled 'Family Archive 2010-2024'. Stores 64GB of home videos, Thanksgiving dinners, wedding vows, road trips, and baby laughs.",
        "mechanics": "Sentimental Bastion: Advantage on all saving throws against mind control, psychic horror, despair, and sanity erosion. Unbreakable Hope (1/Encounter Reaction): When player HP is reduced to 0 by a lethal attack, grasping the drive allows a DC 12 WIS check; on success, player clings to life with 1 HP instead. Terminal Compatibility: Can be plugged into pre-collapse Earth computers to unlock personal lore logs."
    },
    "laser_rangefinder": {
        "name": "Hunting Laser Rangefinder",
        "rarity": "Uncommon",
        "category": "Ballistic Telemetry & Ranging",
        "durability": 85,
        "max_durability": 100,
        "qty": 1,
        "desc": "Rubber-armored digital monocular laser rangefinder used by precision marksmen. Features an LCD reticle displaying line-of-sight distance in yards, true horizontal angle compensation, and scan mode.",
        "mechanics": "Ballistic Ranging: Spending a minor action to range an enemy before firing eliminates distance penalties for bows, crossbows, and firearms up to 200 yards, and grants +2 on the next ranged attack roll. True Elevation: Automatically calculates horizontal distance when aiming up or down steep cliffs or towers. Operates on CR2 lithium cell with 85/100 battery remaining (1 charge per 10 range scans)."
    }
}

def create_custom_relic(name, desc, ability_text="Sentimental Anchor"):
    """Creates a custom write-in personal relic with user-provided flavor and ability."""
    safe_name = name.strip() if name and name.strip() else "Pre-Integration Keepsake"
    safe_desc = desc.strip() if desc and desc.strip() else "A sentimental relic carried through the rift."
    safe_ability = ability_text.strip() if ability_text and ability_text.strip() else "Carries emotional warmth from Earth."
    return {
        "name": safe_name,
        "rarity": "Custom Relic",
        "category": "Custom Keepsake",
        "durability": 100,
        "max_durability": 100,
        "qty": 1,
        "desc": f"{safe_desc} (Effect: {safe_ability})",
        "mechanics": safe_ability,
        "custom_ability": safe_ability
    }

# --- CUSTOM BACKGROUND COLLABORATIVE PARSER & CONSULTANT ---
def parse_custom_background(text):
    """
    Procedurally maps arbitrary custom Earth vocation descriptions into 2 balanced 1-1000 skills
    and a unique passive perk using rich semantic keyword analysis.
    """
    t = text.lower() if text else ""
    
    if any(k in t for k in ["electric", "circuit", "cable", "tech", "computer", "hack", "network", "code", "cyber"]):
        s1 = ("Magi-Tech Hacking", 45, "Bypassing arcane firewalls, terminal encryption, and logic wards.")
        s2 = ("Aether-Circuit Query", 35, "Tracing energy lines and construct signal routing.")
        perk = "Circuit Intuition (Passive): Gain +2 on checks to manipulate, decrypt, or repair aetheric terminals."
    elif any(k in t for k in ["medic", "doctor", "nurse", "surgery", "hospital", "clinic", "heal", "paramedic", "emt"]):
        s1 = ("Arcane Triage", 50, "Stabilizing biological vitals and treating acute aetheric trauma.")
        s2 = ("Field Surgery", 40, "Extracting crystalline shrapnel and repairing damaged tissue.")
        perk = "Triage Discipline (Passive): Healing checks take half as much time and reduce bleeding DC by 2."
    elif any(k in t for k in ["mechanic", "machinist", "weld", "engine", "car", "fix", "repair", "craft", "metal"]):
        s1 = ("Field Smithing", 50, "Reforging weapons, repairing armor plates, and maintaining mechanical gear.")
        s2 = ("Golem-Graft Rigging", 40, "Tuning prosthetic joints, hydraulic seals, and aether-couplings.")
        perk = "Structural Assessment (Passive): Instantly evaluate fracture points on armor, barricades, and constructs."
    elif any(k in t for k in ["hunt", "fish", "camp", "outdoor", "woods", "forest", "scout", "track", "ranger"]):
        s1 = ("Field Trapping", 50, "Deployment and concealment of wire snares and perimeter traps.")
        s2 = ("Cartography", 45, "Topographical parsing, terrain mapping, and landmark navigation.")
        perk = "Wilderness Instinct (Passive): Gain advantage on initiative checks when ambushed in natural terrain."
    elif any(k in t for k in ["construct", "carpenter", "build", "mason", "labor", "demolition", "roof"]):
        s1 = ("Trench Hammers", 50, "Bludgeoning armor-crush strikes and heavy structural demolition attacks.")
        s2 = ("Structural Breach", 40, "Targeting load-bearing structures and reinforced bulkheads.")
        perk = "Kinetic Impact (Passive): Bludgeoning attacks against constructs and barriers deal +2 bonus damage."
    elif any(k in t for k in ["martial", "combat", "fight", "box", "soldier", "military", "guard", "bjj", "wrestling"]):
        s1 = ("One-Handed Axes", 50, "Fast, brutal chops, hooks, and cleaves with single-handed blades.")
        s2 = ("Tactical Reflexes", 45, "Close-quarters footwork and split-second dodging.")
        perk = "Combat Readiness (Passive): +2 bonus to passive Armor Class during the first round of melee."
    elif any(k in t for k in ["cook", "chef", "bake", "food", "kitchen", "brew", "cater", "culinary"]):
        s1 = ("Provisions & Alchemy", 50, "Brewing restorative elixirs and preparing nutritious stamina rations.")
        s2 = ("Aether-Weaving", 40, "Refining organic materials with ambient mana.")
        perk = "Comforting Ration (Passive): Consumed food buffs grant double stamina recovery and restore focus."
    elif any(k in t for k in ["sales", "negotiat", "law", "business", "exec", "manag", "hr", "finance", "trade"]):
        s1 = ("Resource Barter", 50, "Assessing market value and securing favorable trade contracts.")
        s2 = ("Faction Diplomacy", 40, "Navigating guild politics and safe-zone syndicates.")
        perk = "Silver Tongue (Passive): Safe-zone automated merchant casualty markups are discounted by 15%."
    elif any(k in t for k in ["teach", "school", "profess", "educat", "counsel", "coach"]):
        s1 = ("Leadership & Rally", 45, "Bolstering ally morale, synchronizing combat formations, and clearing fear.")
        s2 = ("Lore Cataloging", 45, "Analytical deduction of monster behaviors and identifying environmental hazards.")
        perk = "Pedagogical Clarity (Passive): When calling out targets, all allies receive +1 to hit against that enemy."
    elif any(k in t for k in ["plant", "garden", "botan", "farm", "crop", "florist"]):
        s1 = ("Flora Harvesting", 50, "Extracting delicate herbs, spores, and sap without damaging specimen yields.")
        s2 = ("Provisions & Alchemy", 40, "Synthesizing herbal poultices and organic tonics.")
        perk = "Symbiotic Harmony (Passive): Harvest yields from wild vegetation are increased by 50%."
    elif any(k in t for k in ["art", "paint", "music", "draw", "dance", "actor"]):
        s1 = ("Aether-Weaving", 50, "Manipulating harmonic leyline frequencies and weaving visual illusions.")
        s2 = ("Tactical Reflexes", 40, "Acrobatic spatial agility, stage footwork, and balance.")
        perk = "Resonant Expression (Passive): Bardic and acoustic abilities have their area of effect doubled."
    elif any(k in t for k in ["drive", "truck", "pilot", "fly", "plane", "racing", "boat", "sail"]):
        s1 = ("Vehicle Rigging & Transit", 50, "Operating, repairing, and steering overland crawlers and carts.")
        s2 = ("Cartography", 40, "Interstate navigation, route optimization, and chokepoint awareness.")
        perk = "Throttle Sense (Passive): Travel speed with any mount or vehicle is boosted by +20%."
    else:
        # Balanced generalist fallback
        s1 = ("Survival Conditioning", 45, "Endurance, foraging, and improvised threat response.")
        s2 = ("Tactical Reflexes", 40, "Close-quarters footwork and situational awareness.")
        perk = "Adaptable Survivor (Passive): Reroll one failed skill check per long rest."
        
    skills = {
        s1[0]: {
            "mastery": s1[1],
            "tier": "Apprentice" if s1[1] >= 50 else "Novice",
            "description": s1[2],
            "milestones_unlocked": [50] if s1[1] >= 50 else []
        },
        s2[0]: {
            "mastery": s2[1],
            "tier": "Apprentice" if s2[1] >= 50 else "Novice",
            "description": s2[2],
            "milestones_unlocked": [50] if s2[1] >= 50 else []
        }
    }
    
    return {
        "title": f"Custom Background: {text[:32]}..." if len(text) > 32 else f"Custom: {text}",
        "description": text,
        "skills": skills,
        "innate_perk": perk
    }

KOBOLD_BASE_URLS = [
    os.environ.get("KOBOLD_API_URL", "http://136.87.179.80:5001/v1"),
    "http://10.138.0.3:5001/v1",
    "http://127.0.0.1:5001/v1"
]
KOBOLD_MODEL = os.environ.get("KOBOLD_MODEL_NAME", "TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf")


def consult_custom_background(user_text, api_key=None, follow_up_notes=None, timeout_sec: float = 3.0):
    """
    Consults with the player to collaborate on custom 1-1000 skills and perks.
    Routes to self-hosted KoboldCpp server (model: TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf)
    with a non-blocking 3.0s timeout, falling back gracefully to deterministic rule-based
    heuristic parsing when offline ($0.00 cost, zero commercial API dependencies).
    Returns:
      {
        "evaluation_message": str,
        "skill_1": {"name": str, "mastery": int, "description": str},
        "skill_2": {"name": str, "mastery": int, "description": str},
        "innate_perk": str
      }
    """
    if not user_text or not user_text.strip():
        user_text = "General survivor with diverse civilian life experiences."

    system_prompt = (
        "You are the Cardinal System, the all-seeing LitRPG AI governing The Fractured Overlay. "
        "The player is an Earth civilian undergoing the Biometric Calibration Protocol. "
        "Work collaboratively with the player. Propose two balanced 1-1000 skills and one unique passive perk. "
        "Return ONLY valid raw JSON without markdown formatting."
    )
    user_prompt = f"""Player's Pre-Integration Life Description:
"{user_text}"

Player's Desired Custom Direction / Collaboration Notes:
"{follow_up_notes or 'None provided. Evaluate based on life description.'}"

Propose two balanced 1-1000 skills and one unique passive perk.
- Skill 1: Primary vocation skill (Mastery between 45 and 60, Apprentice tier).
- Skill 2: Secondary support or survival skill (Mastery between 35 and 45, Novice tier).
- Innate Perk: Balanced passive trait named "Perk Name (Passive): Short effect description".
- Evaluation Message: 2-3 sentences of immersive, atmospheric Cardinal System diagnostic voice addressing the player.

Return ONLY valid JSON matching this schema:
{{
  "evaluation_message": "Biometric neural trace parsed...",
  "skill_1": {{"name": "Skill Name", "mastery": 50, "description": "Short description"}},
  "skill_2": {{"name": "Skill Name", "mastery": 40, "description": "Short description"}},
  "innate_perk": "Perk Title (Passive): Description..."
}}"""

    payload = {
        "model": KOBOLD_MODEL,
        "temperature": 0.3,
        "max_tokens": 400,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    }
    data_bytes = json.dumps(payload).encode("utf-8")

    # Attempt query to KoboldCpp endpoint with 3.0s timeout
    for base_url in KOBOLD_BASE_URLS:
        endpoint = f"{base_url.rstrip('/')}/chat/completions"
        try:
            req = urllib.request.Request(
                endpoint,
                data=data_bytes,
                headers={"Content-Type": "application/json", "User-Agent": "CardinalSystem/2.0"},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
                if resp.status == 200:
                    raw_json = json.loads(resp.read().decode("utf-8"))
                    content = raw_json["choices"][0]["message"]["content"].strip()
                    if content.startswith("```"):
                        content = re.sub(r"^```(?:json)?\s*", "", content)
                        content = re.sub(r"\s*```$", "", content)
                    data = json.loads(content)
                    if "skill_1" in data and "skill_2" in data and "innate_perk" in data:
                        if not data.get("evaluation_message"):
                            data["evaluation_message"] = (
                                f"Neural trace parsed. Pre-collapse vocational imprint confirmed: '{user_text[:60]}...'. "
                                "Synthesized two foundational 1-1000 skills and innate perk."
                            )
                        return data
        except Exception:
            continue

    # Resilient Deterministic Rule-Based Fallback ($0.00 cost, zero network calls)
    parsed = parse_custom_background(user_text)
    s_names = list(parsed["skills"].keys())
    s1_data = parsed["skills"][s_names[0]]
    s2_data = parsed["skills"][s_names[1]]

    return {
        "evaluation_message": (
            f"Biometric anomaly scan complete. Synaptic memory query confirms pre-collapse vocation imprint: '{user_text[:60]}...'. "
            "Cardinal translation matrix has synthesized two foundational 1-1000 skills and an innate survival trait for your avatar."
        ),
        "skill_1": {
            "name": s_names[0],
            "mastery": s1_data["mastery"],
            "description": s1_data["description"]
        },
        "skill_2": {
            "name": s_names[1],
            "mastery": s2_data["mastery"],
            "description": s2_data["description"]
        },
        "innate_perk": parsed["innate_perk"]
    }

# --- CHARACTER-FOLDER SAVE SYSTEM HELPERS ---
def sanitize_character_slug(name):
    """Sanitizes character name for filesystem directory names."""
    if not name or not name.strip():
        return "Survivor"
    slug = re.sub(r'[^a-zA-Z0-9_\- ]', '', name).strip().replace(' ', '_')
    return slug if slug else "Survivor"

def get_character_save_dir(base_dir, character_name):
    """Returns absolute path to a specific character's save folder: <base_dir>/saves/<character_slug>"""
    slug = sanitize_character_slug(character_name)
    saves_root = os.path.join(base_dir, 'saves')
    os.makedirs(saves_root, exist_ok=True)
    char_dir = os.path.join(saves_root, slug)
    os.makedirs(char_dir, exist_ok=True)
    return char_dir

def extract_and_save_message_images(base_dir, character_name, messages):
    """
    Extracts inline base64 image_data from messages, writes them to
    assets/generated_images/<character_slug>/turn_<idx>.png, and replaces
    image_data with lightweight image_path. Returns the updated messages list.
    """
    if not messages:
        return messages
    slug = sanitize_character_slug(character_name)
    img_dir = os.path.join(base_dir, 'assets', 'generated_images', slug)
    os.makedirs(img_dir, exist_ok=True)
    
    cleaned_messages = []
    for idx, msg in enumerate(messages):
        m = copy.deepcopy(msg) if isinstance(msg, dict) else msg
        if isinstance(m, dict):
            img_data = m.get("image_data")
            if img_data and isinstance(img_data, str) and ("base64," in img_data or len(img_data) > 500):
                try:
                    b64_str = img_data.split("base64,")[1] if "base64," in img_data else img_data
                    raw_bytes = base64.b64decode(b64_str)
                    img_filename = f"turn_{idx}.png"
                    img_path = os.path.join(img_dir, img_filename)
                    with open(img_path, "wb") as f_img:
                        f_img.write(raw_bytes)
                    rel_path = os.path.relpath(img_path, base_dir).replace("\\", "/")
                    m["image_path"] = rel_path
                    m["image_data"] = None
                except Exception:
                    pass
        cleaned_messages.append(m)
    return cleaned_messages

def save_character_to_folder(base_dir, player_state, messages=None, extra_meta=None, mirror_to_root=False):
    """
    Saves character gamestate into a dedicated folder: saves/<character_name>/save_game.json.
    Also updates saves/<character_name>/profile.json.
    Optionally mirrors to root save_game.json if mirror_to_root=True (defaults to False to protect root saves).
    Extracts inline base64 image_data to disk assets so save files remain lightweight (< 100KB).
    """
    p_name = player_state.get("name", "Survivor")
    char_dir = get_character_save_dir(base_dir, p_name)
    save_file = os.path.join(char_dir, "save_game.json")
    profile_file = os.path.join(char_dir, "profile.json")
    
    clean_messages = extract_and_save_message_images(base_dir, p_name, messages)
    
    full_data = {
        "player": player_state,
        "messages": clean_messages or [],
        "last_saved": time.time()
    }
    if extra_meta:
        full_data.update(extra_meta)
        
    with open(save_file, 'w', encoding="utf-8") as f:
        json.dump(full_data, f, indent=4)
        
    # Write quick summary manifest for rapid profile picking
    manifest = {
        "name": p_name,
        "slug": sanitize_character_slug(p_name),
        "level": player_state.get("level", 1),
        "race": player_state.get("race", "Pure Human"),
        "class": player_state.get("class", "Pathless (Freeform Anomaly)"),
        "hp": f"{player_state.get('hp', 100)} / {player_state.get('max_hp', 100)}",
        "col": player_state.get("col", 100),
        "location": player_state.get("location", "Sector 1 Safe-Zone: Washington Borough, NJ"),
        "last_saved": full_data["last_saved"]
    }
    with open(profile_file, 'w', encoding="utf-8") as f:
        json.dump(manifest, f, indent=4)
        
    # Mirror to root save_game.json only if explicitly requested (e.g. legacy scripts/opt-in)
    if mirror_to_root:
        root_save = os.path.join(base_dir, "save_game.json")
        try:
            with open(root_save, 'w', encoding="utf-8") as f:
                json.dump(full_data, f, indent=4)
        except Exception:
            pass
        
    return save_file

def migrate_all_save_images(base_dir):
    """
    Scans root save_game.json and all folders in saves/ to extract
    any inline base64 image_data to assets/generated_images/ and shrink save files.
    """
    migrated_count = 0
    # 1. Root save_game.json
    root_save = os.path.join(base_dir, "save_game.json")
    if os.path.exists(root_save):
        try:
            with open(root_save, "r", encoding="utf-8") as f:
                d = json.load(f)
            if isinstance(d, dict) and "messages" in d:
                char_name = d.get("player", {}).get("name", "Banki")
                d["messages"] = extract_and_save_message_images(base_dir, char_name, d["messages"])
                with open(root_save, "w", encoding="utf-8") as f:
                    json.dump(d, f, indent=4)
                migrated_count += 1
        except Exception:
            pass

    # 2. Check saves/ directory
    saves_root = os.path.join(base_dir, "saves")
    if os.path.exists(saves_root):
        for item in os.listdir(saves_root):
            item_path = os.path.join(saves_root, item)
            if os.path.isdir(item_path):
                s_file = os.path.join(item_path, "save_game.json")
                if os.path.exists(s_file):
                    try:
                        with open(s_file, "r", encoding="utf-8") as f:
                            d = json.load(f)
                        if isinstance(d, dict) and "messages" in d:
                            char_name = d.get("player", {}).get("name", item)
                            d["messages"] = extract_and_save_message_images(base_dir, char_name, d["messages"])
                            with open(s_file, "w", encoding="utf-8") as f:
                                json.dump(d, f, indent=4)
                            migrated_count += 1
                    except Exception:
                        pass
            elif os.path.isfile(item_path) and item.endswith(".json") and item != "profile.json":
                try:
                    with open(item_path, "r", encoding="utf-8") as f:
                        d = json.load(f)
                    if isinstance(d, dict) and "messages" in d:
                        char_name = d.get("player", {}).get("name", os.path.splitext(item)[0])
                        d["messages"] = extract_and_save_message_images(base_dir, char_name, d["messages"])
                        with open(item_path, "w", encoding="utf-8") as f:
                            json.dump(d, f, indent=4)
                        migrated_count += 1
                except Exception:
                    pass
    return migrated_count

def load_character_from_folder(base_dir, character_name):
    """Loads gamestate from saves/<character_name>/save_game.json."""
    char_dir = get_character_save_dir(base_dir, character_name)
    save_file = os.path.join(char_dir, "save_game.json")
    if os.path.exists(save_file):
        with open(save_file, 'r', encoding="utf-8") as f:
            return json.load(f)
    return None

def list_all_character_folders(base_dir):
    """
    Discovers all character save folders in saves/.
    Auto-migrates any legacy flat files (saves/<slug>.json) into dedicated folders.
    Returns list of manifest dictionaries sorted by most recent save.
    """
    saves_root = os.path.join(base_dir, 'saves')
    if not os.path.exists(saves_root):
        os.makedirs(saves_root, exist_ok=True)
        
    # 1. Check for legacy flat .json files in saves/ and migrate to dedicated folder
    for item in list(os.listdir(saves_root)):
        item_path = os.path.join(saves_root, item)
        if os.path.isfile(item_path) and item.endswith('.json'):
            slug = os.path.splitext(item)[0]
            target_dir = os.path.join(saves_root, slug)
            if not os.path.exists(target_dir):
                os.makedirs(target_dir, exist_ok=True)
                try:
                    with open(item_path, 'r', encoding="utf-8") as f_old:
                        c_data = json.load(f_old)
                    with open(os.path.join(target_dir, "save_game.json"), 'w', encoding="utf-8") as f_new:
                        json.dump(c_data, f_new, indent=4)
                    os.remove(item_path)
                except Exception:
                    pass

    # 2. Collect all directories containing save_game.json
    profiles = []
    for item in os.listdir(saves_root):
        char_dir = os.path.join(saves_root, item)
        if os.path.isdir(char_dir):
            save_file = os.path.join(char_dir, "save_game.json")
            if os.path.exists(save_file):
                prof_manifest = os.path.join(char_dir, "profile.json")
                if os.path.exists(prof_manifest):
                    try:
                        with open(prof_manifest, 'r', encoding="utf-8") as f:
                            profiles.append(json.load(f))
                            continue
                    except Exception:
                        pass
                # Fallback: parse save_game.json directly
                try:
                    with open(save_file, 'r', encoding="utf-8") as f:
                        data = json.load(f)
                    p = data.get("player", {})
                    profiles.append({
                        "name": p.get("name", item),
                        "slug": item,
                        "level": p.get("level", 1),
                        "race": p.get("race", "Unknown"),
                        "class": p.get("class", "Unknown"),
                        "hp": f"{p.get('hp', 100)} / {p.get('max_hp', 100)}",
                        "col": p.get("col", 0),
                        "location": p.get("location", "Sector 1"),
                        "last_saved": data.get("last_saved", 0)
                    })
                except Exception:
                    pass
                    
    profiles.sort(key=lambda x: x.get("last_saved", 0), reverse=True)
    return profiles

# --- WIZARD HELPER SYMBOLS & CHIMERA GENE-SPLICE ENGINE ---
CHIMERA_RACE_KEY = "spliced_apex_chimera"
CHIMERA_MAX_TRAITS = 3
CHIMERA_POINT_BUDGET = 5
CHIMERA_STAT_KEYS = ("STR", "DEX", "CON", "INT", "WIS", "CHA")
CHIMERA_REGEN_CAP_RULE = "Chimera Regeneration Cap: Regeneration from multiple bloodline feats is capped at 10 HP per combat round."

CHIMERA_PHYSICAL_SLOTS = {
    "head": {
        "label": "Head & Sensory Organs",
        "troll": {
            "name": "Troll Cranium",
            "ability": "Troll Cranium: Thickened skull granting +1 CON and Darkvision 60ft."
        },
        "kreen": {
            "name": "Thri-Kreen Antennae",
            "ability": "Thri-Kreen Antennae: Compound sensory antennae granting +2 Initiative and Tremorsense 30ft."
        }
    },
    "torso": {
        "label": "Torso & Outer Carapace",
        "troll": {
            "name": "Troll Hyper-Metabolism",
            "ability": "Troll Hyper-Metabolism: Accelerated tissue repair (+2 HP regen per combat turn)."
        },
        "kreen": {
            "name": "Chitinous Exoskeleton",
            "ability": "Chitinous Exoskeleton: Hardened outer shell granting +2 Natural Armor AC."
        }
    },
    "arms": {
        "label": "Arm Configuration & Claws",
        "troll": {
            "name": "Apex Troll Claws",
            "ability": "Apex Troll Claws: Elongated claws dealing 1d6 slashing damage + STR."
        },
        "kreen": {
            "name": "Quad-Arm Mantis Claws",
            "ability": "Quad-Arm Mantis Claws: Secondary set of agile arms allowing dual-wielding without offhand penalty."
        }
    },
    "legs": {
        "label": "Leg Structure & Locomotion",
        "troll": {
            "name": "Bipedal Prowler Stride",
            "ability": "Bipedal Prowler Stride: Powerful haunches granting +10 ft sprint speed."
        },
        "kreen": {
            "name": "Hydraulic Leaping Limbs",
            "ability": "Hydraulic Leaping Limbs: Kinetic leg spring allowing vertical jumps up to 25ft without check."
        }
    },
    "tail_carapace": {
        "label": "Tail / Dorsal Exoskeleton",
        "troll": {
            "name": "Prehensile Tail",
            "ability": "Prehensile Tail: Muscular tail capable of tripping opponents (DC 14 Reflex)."
        },
        "kreen": {
            "name": "Chameleon Dorsal Plates",
            "ability": "Chameleon Dorsal Plates: Dynamic color-shifting plates granting +2 Stealth in natural terrain."
        }
    }
}

CHIMERA_BLOODLINE_OPTIONS = {
    "offense": {
        "label": "Offensive Mutation",
        "options": {
            "rending_claws": {
                "name": "Rending Claws",
                "ability": "Rending Claws: Critical hits inflict Bleed (1d4 damage/turn for 3 turns)."
            },
            "venom_injectors": {
                "name": "Mandible Venom Glands",
                "ability": "Mandible Venom Glands: Melee strikes can poison targets (DC 13 Fortitude or 1d6 toxic damage)."
            },
            "kinetic_impact": {
                "name": "Kinetic Exoskeleton Slam",
                "ability": "Kinetic Exoskeleton Slam: Unarmed attacks knock targets back 5 feet."
            }
        }
    },
    "defense": {
        "label": "Defensive Mutation",
        "options": {
            "chitin_plates": {
                "name": "Ablative Chitin Plating",
                "ability": "Ablative Chitin Plating: DR 2 against slashing and piercing attacks."
            },
            "cellular_regeneration": {
                "name": "Cellular Regeneration",
                "ability": "Cellular Regeneration: Recover 2 HP per turn while below 50% HP (subject to 10 HP cap)."
            },
            "toxic_immunity": {
                "name": "Metabolic Antidote Wards",
                "ability": "Metabolic Antidote Wards: Immunity to natural poisons and diseases."
            }
        }
    },
    "utility": {
        "label": "Utility Mutation",
        "options": {
            "chameleon_scales": {
                "name": "Optical Refraction Shifting",
                "ability": "Optical Refraction Shifting: Advantage on Stealth checks when stationary."
            },
            "pheromonal_radar": {
                "name": "Pheromonal Scent Tracking",
                "ability": "Pheromonal Scent Tracking: Track bleeding or stressed targets up to 1 mile."
            },
            "aetheric_graft_affinity": {
                "name": "Biomechanical Graft Tolerance",
                "ability": "Biomechanical Graft Tolerance: +15 maximum Graft Metabolic Strain threshold."
            }
        }
    }
}

CHIMERA_FLAWS = {
    "flame_vulnerability": {
        "name": "Thermal Sensitivity",
        "ability": "Thermal Sensitivity (Flaw): Take 50% extra damage from fire and pyric effects."
    },
    "metabolic_hunger": {
        "name": "Voracious Metabolism",
        "ability": "Voracious Metabolism (Flaw): Must consume double rations and water daily or suffer exhaustion."
    },
    "brittle_carapace": {
        "name": "Brittle Chitin",
        "ability": "Brittle Chitin (Flaw): -1 Natural Armor AC against blunt bludgeoning impacts."
    },
    "sensory_overload": {
        "name": "Compound Sensory Overload",
        "ability": "Compound Sensory Overload (Flaw): Disadvantage on saving throws against sonic and flash effects."
    }
}

DEFAULT_CHIMERA_CHOICES = {
    "head": "troll",
    "torso": "kreen",
    "arms": "troll",
    "legs": "kreen",
    "tail_carapace": "troll",
    "offense": "rending_claws",
    "defense": "chitin_plates",
    "utility": "chameleon_scales",
    "flaw": "flame_vulnerability",
    "flaw_2": None,
    "flaw_2_reward": "stats",
    "reward_stats": ["STR", "CON", "DEX"],
    "reward_feat": None
}


def normalize_chimera_choices(raw: dict = None) -> dict:
    """Normalizes chimera slot/bloodline/flaw configuration."""
    cfg = copy.deepcopy(DEFAULT_CHIMERA_CHOICES)
    if isinstance(raw, dict):
        for k, v in raw.items():
            if v is not None:
                cfg[k] = v
    return cfg


def get_unpicked_bloodline_options(cur_choices: dict = None) -> list:
    """Returns list of (category, option_key) pairs not picked in cur_choices."""
    choices = normalize_chimera_choices(cur_choices)
    unpicked = []
    for cat_k, cat_d in CHIMERA_BLOODLINE_OPTIONS.items():
        picked_opt = choices.get(cat_k)
        for opt_k in cat_d["options"].keys():
            if opt_k != picked_opt:
                unpicked.append((cat_k, opt_k))
    return unpicked


def resolve_racial_lineage(primary_key: str, secondary_key=None, chimera_choices: dict = None, **kwargs) -> dict:
    """
    Resolves effective lineage dictionary, handling Spliced Apex Chimera dynamically.
    Accepts 2 or 3 arguments:
      - resolve_racial_lineage(race_key, chimera_choices)
      - resolve_racial_lineage(primary_key, secondary_key, chimera_choices)
    """
    if isinstance(secondary_key, dict) and chimera_choices is None:
        chimera_choices = secondary_key
        secondary_key = None

    race_key = primary_key or "pure_human"
    if race_key == CHIMERA_RACE_KEY:
        choices = normalize_chimera_choices(chimera_choices)
        stat_mods = {"STR": 2, "DEX": 2, "CON": 2, "INT": 0, "WIS": -1, "CHA": -1}

        # Apply 2nd flaw reward stats if active
        if choices.get("flaw_2") and choices.get("flaw_2_reward") == "stats":
            for s in choices.get("reward_stats", []):
                if s in stat_mods:
                    stat_mods[s] += 1

        abilities = []
        for slot_k, slot_d in CHIMERA_PHYSICAL_SLOTS.items():
            choice_v = choices.get(slot_k, "troll")
            if choice_v in slot_d:
                abilities.append(slot_d[choice_v]["ability"])

        for cat_k, cat_d in CHIMERA_BLOODLINE_OPTIONS.items():
            chosen_opt = choices.get(cat_k)
            if chosen_opt in cat_d["options"]:
                abilities.append(cat_d["options"][chosen_opt]["ability"])

        flaw_k = choices.get("flaw", "flame_vulnerability")
        if flaw_k in CHIMERA_FLAWS:
            abilities.append(CHIMERA_FLAWS[flaw_k]["ability"])

        if choices.get("flaw_2") and choices["flaw_2"] in CHIMERA_FLAWS:
            abilities.append(CHIMERA_FLAWS[choices["flaw_2"]]["ability"])
            if choices.get("flaw_2_reward") == "feat" and choices.get("reward_feat"):
                rf = choices["reward_feat"]
                if ":" in rf:
                    c_cat, c_opt = rf.split(":", 1)
                    if c_cat in CHIMERA_BLOODLINE_OPTIONS and c_opt in CHIMERA_BLOODLINE_OPTIONS[c_cat]["options"]:
                        abilities.append(CHIMERA_BLOODLINE_OPTIONS[c_cat]["options"][c_opt]["ability"])

        return {
            "name": "Spliced Apex Chimera",
            "desc": "An engineered genetic hybridization fusing apex troll regenerative physiology with thri-kreen chitinous anatomy.",
            "genre": "Bio-Horror / Chimera",
            "stat_mods": stat_mods,
            "racial_abilities": abilities,
            "size_category": "Medium",
            "base_height_in": 78.0,
            "base_weight_lbs": 230.0,
            "space_ft": 5.0,
            "reach_ft": 5.0,
            "max_hp_bonus": 10,
        }

    lineage = copy.deepcopy(RACIAL_LINEAGES.get(race_key, RACIAL_LINEAGES.get("pure_human", {})))
    if secondary_key and secondary_key in RACIAL_LINEAGES:
        sec = RACIAL_LINEAGES[secondary_key]
        lineage["name"] = f"Hybrid ({lineage.get('name', race_key)} / {sec.get('name', secondary_key)})"
        for s in ("STR", "DEX", "CON", "INT", "WIS", "CHA"):
            lineage["stat_mods"][s] = round((lineage["stat_mods"].get(s, 0) + sec["stat_mods"].get(s, 0)) / 2)
        lineage["racial_abilities"] = list(set(lineage.get("racial_abilities", []) + sec.get("racial_abilities", [])))
    return lineage


def get_character_creation_lineages() -> dict:
    """Returns available playable creation lineages."""
    return RACIAL_LINEAGES


LEGACY_RACE_FALLBACKS = {
    "human": "pure_human",
    "dwarf": "deepforged_dwarf",
    "elf": "aether_elf",
    "goblin": "scrapper_goblinoid",
    "orc": "ironjaw_orc",
    "tiefling": "hellforged_tiefling",
    "aasimar": "celestial_aasimar",
}

HYBRID_CONCEPT_ART = {}


def compute_starting_max_hp(*args, **kwargs) -> int:
    """
    Computes starting max HP derived from class base HP, CON score/modifier, lineage bonuses, and physical profile.
    Supports signatures:
      - (con_score, class_key, lineage_key=None)
      - (race_obj_or_key, class_obj_or_key, stats_or_con, physical=None)
    """
    race_obj = None
    class_obj = None
    stats = None
    physical = None
    con_score = None

    if len(args) == 3 and isinstance(args[0], (int, float)):
        # Signature: compute_starting_max_hp(con_score, class_key, lineage_key)
        con_score = int(args[0])
        class_obj = args[1]
        race_obj = args[2]
    elif len(args) >= 3:
        # Signature: compute_starting_max_hp(race_obj, class_obj, stats, physical=None)
        race_obj = args[0]
        class_obj = args[1]
        stats = args[2]
        if len(args) > 3:
            physical = args[3]
    else:
        con_score = kwargs.get("con_score")
        class_obj = kwargs.get("class_obj") or kwargs.get("class_key", "pathless")
        race_obj = kwargs.get("race_obj") or kwargs.get("lineage_key", kwargs.get("race_key", "pure_human"))
        stats = kwargs.get("stats")
        physical = kwargs.get("physical")

    # Resolve CON score
    if con_score is None:
        if isinstance(stats, dict):
            con_score = int(stats.get("CON", 10))
        elif isinstance(stats, (int, float)):
            con_score = int(stats)
        else:
            con_score = 10

    # Resolve Base Class HP
    if isinstance(class_obj, dict):
        base_hp = int(class_obj.get("base_hp", 100))
    elif isinstance(class_obj, str) and class_obj in CLASS_PATHS:
        base_hp = int(CLASS_PATHS[class_obj].get("base_hp", 100))
    else:
        base_hp = 100

    # Resolve Lineage HP bonus
    lineage_hp_bonus = 0
    if isinstance(race_obj, dict):
        lineage_hp_bonus = int(race_obj.get("max_hp_bonus", 0))
    elif isinstance(race_obj, str) and race_obj in RACIAL_LINEAGES:
        lineage_hp_bonus = int(RACIAL_LINEAGES[race_obj].get("max_hp_bonus", 0))

    # CON Modifier
    con_mod = (con_score - 10) // 2
    hp = base_hp + (con_mod * 10) + lineage_hp_bonus

    return max(10, hp)


def build_system_initialization_welcome_message(character_dict: dict) -> str:
    """Constructs the atmospheric Cardinal System opening announcement for newly linked avatars."""
    name = character_dict.get("name", "Survivor")
    race = character_dict.get("race", "Human")
    c_class = character_dict.get("class", "Pathless")
    hp = character_dict.get("hp", 100)
    loc = character_dict.get("location", "Sector 1 Safe-Zone: Washington Borough, NJ")
    return (
        f"### ⚡ CARDINAL SYSTEM INITIALIZATION // LINK START\n\n"
        f"**Subject Identification:** `{name}`\n"
        f"**Genetic Lineage:** `{race}` | **Combat Doctrine:** `{c_class}`\n"
        f"**Biometric Vital Signs:** `{hp}/{hp} HP` | **Current Grid:** `{loc}`\n\n"
        f"Neural bridge synchronization confirmed at 99.8% fidelity. "
        f"The Aetheric Overlay has integrated your biometric parameters into the planetary matrix. "
        f"Logout interface: **UNAVAILABLE**. All vital damage is persistent. "
        f"Survive, adapt, and claim your destiny."
    )


def build_character_unique_url(name: str) -> str:
    """Generates query parameter URL for direct character load."""
    return f"?character={sanitize_character_slug(name)}"


def resolve_character_profile_name(slug: str) -> str:
    """Resolves character display name from slug."""
    return str(slug).replace('_', ' ').strip()


def persist_turn_image_to_disk(base_dir: str, char_name: str, turn_idx: int, img_bytes: bytes) -> str:
    """Saves turn image bytes to assets/generated_images/<slug>/."""
    try:
        slug = sanitize_character_slug(char_name)
        img_dir = os.path.join(base_dir, "assets", "generated_images", slug)
        os.makedirs(img_dir, exist_ok=True)
        filename = f"turn_{turn_idx}_{int(time.time())}.png"
        file_path = os.path.join(img_dir, filename)
        with open(file_path, "wb") as f:
            f.write(img_bytes)
        return os.path.relpath(file_path, base_dir)
    except Exception:
        return ""


def migrate_messages_images_to_disk(base_dir: str, char_name: str, messages: list) -> list:
    """Migrates inline base64 images from messages to disk storage."""
    slug = sanitize_character_slug(char_name)
    img_dir = os.path.join(base_dir, "assets", "generated_images", slug)
    for idx, msg in enumerate(messages):
        img_data = msg.get("image_data")
        if img_data and isinstance(img_data, str) and img_data.startswith("data:image"):
            try:
                os.makedirs(img_dir, exist_ok=True)
                b64_content = img_data.split(",", 1)[1]
                img_bytes = base64.b64decode(b64_content)
                rel_path = persist_turn_image_to_disk(base_dir, char_name, idx, img_bytes)
                if rel_path:
                    msg["image_path"] = rel_path
                    msg.pop("image_data", None)
            except Exception:
                pass
    return messages


# --- CHARACTER SHEET GENERATOR ---
def generate_starting_character(*args, **kwargs) -> dict:
    """
    Constructs a complete, valid player character dictionary ready for save_game.json.
    Supports:
      - Canonical Dispatch Signature:
        generate_starting_character(name, lifestyle_key, lineage_key, class_key, background_key, relic_key,
                                    custom_background_text="", chimera_choices=None, physical=None,
                                    gender="Non-Binary", start_tutorial=True)
      - Legacy Point-Buy Signature:
        generate_starting_character(name, point_alloc, background_key, race_key, class_key, relic_key, ...)
      - Streamlit Calibration Wizard keyword parameters (app.py).
    """
    # 1. Resolve arguments across signatures
    name = kwargs.get("name")
    lifestyle_key = kwargs.get("lifestyle_key")
    lineage_key = kwargs.get("lineage_key") or kwargs.get("race_key")
    class_key = kwargs.get("class_key")
    background_key = kwargs.get("background_key")
    relic_key = kwargs.get("relic_key")
    custom_bg_text = kwargs.get("custom_background_text")
    chimera_choices = kwargs.get("chimera_choices")
    physical = kwargs.get("physical")
    gender = kwargs.get("gender")
    start_tutorial = kwargs.get("start_tutorial", True)
    point_alloc = kwargs.get("point_alloc")
    starting_weapons = kwargs.get("starting_weapons")
    custom_relic_data = kwargs.get("custom_relic_data")
    custom_collab_data = kwargs.get("custom_collaborated_data")

    # Parse positional args if provided
    if len(args) > 0:
        if name is None:
            name = args[0]
    if len(args) > 1:
        second_arg = args[1]
        if isinstance(second_arg, dict):
            # Legacy positional: (name, point_alloc, background_key, race_key, class_key, relic_key, ...)
            if point_alloc is None:
                point_alloc = second_arg
            if len(args) > 2 and background_key is None:
                background_key = args[2]
            if len(args) > 3 and lineage_key is None:
                lineage_key = args[3]
            if len(args) > 4 and class_key is None:
                class_key = args[4]
            if len(args) > 5 and relic_key is None:
                relic_key = args[5]
            if len(args) > 6 and custom_bg_text is None:
                custom_bg_text = args[6]
            if len(args) > 7 and starting_weapons is None:
                starting_weapons = args[7]
            if len(args) > 8 and custom_relic_data is None:
                custom_relic_data = args[8]
            if len(args) > 9 and custom_collab_data is None:
                custom_collab_data = args[9]
        else:
            # Dispatch positional: (name, lifestyle_key, lineage_key, class_key, background_key, relic_key, custom_bg_text, chimera_choices, physical, gender, start_tutorial)
            if lifestyle_key is None:
                lifestyle_key = second_arg
            if len(args) > 2 and lineage_key is None:
                lineage_key = args[2]
            if len(args) > 3 and class_key is None:
                class_key = args[3]
            if len(args) > 4 and background_key is None:
                background_key = args[4]
            if len(args) > 5 and relic_key is None:
                relic_key = args[5]
            if len(args) > 6 and custom_bg_text is None:
                custom_bg_text = args[6]
            if len(args) > 7 and chimera_choices is None:
                chimera_choices = args[7]
            if len(args) > 8 and physical is None:
                physical = args[8]
            if len(args) > 9 and gender is None:
                gender = args[9]
            if len(args) > 10 and start_tutorial is True:
                start_tutorial = args[10]

    name = str(name).strip() if name and str(name).strip() else "Survivor"
    lifestyle_key = lifestyle_key or "desk_bound"
    lineage_key = lineage_key or "pure_human"
    class_key = class_key or "pathless"
    background_key = background_key or "software_engineer"
    relic_key = relic_key or "smartphone"
    gender = normalize_gender(gender or "Non-Binary")
    if custom_bg_text is None:
        custom_bg_text = ""

    # Point allocation resolution
    if point_alloc is None:
        if lifestyle_key in PRESET_LIFESTYLES:
            point_alloc = dict(PRESET_LIFESTYLES[lifestyle_key]["points"])
        elif lifestyle_key in ANOMALOUS_LIFESTYLES:
            point_alloc = dict(ANOMALOUS_LIFESTYLES[lifestyle_key]["points"])
        else:
            point_alloc = {"STR": 0, "DEX": 0, "CON": 0, "INT": 0, "WIS": 0, "CHA": 0}

    # Lineage resolution (handles chimera)
    race = resolve_racial_lineage(lineage_key, chimera_choices=chimera_choices)
    r_mods = race.get("stat_mods", {})

    # Final stats calculation
    final_stats = {
        "STR": 10 + point_alloc.get("STR", 0) + r_mods.get("STR", 0),
        "DEX": 10 + point_alloc.get("DEX", 0) + r_mods.get("DEX", 0),
        "CON": 10 + point_alloc.get("CON", 0) + r_mods.get("CON", 0),
        "INT": 10 + point_alloc.get("INT", 0) + r_mods.get("INT", 0),
        "WIS": 10 + point_alloc.get("WIS", 0) + r_mods.get("WIS", 0),
        "CHA": 10 + point_alloc.get("CHA", 0) + r_mods.get("CHA", 0),
    }

    # Chosen class
    chosen_class = CLASS_PATHS.get(class_key, CLASS_PATHS.get("pathless", {}))

    # Physical profile
    if physical is not None:
        phys_profile = get_physical_profile(physical)
        player_height_in = phys_profile["height_in"]
        player_height_formatted = format_height_inches(player_height_in)
        player_weight_lbs = phys_profile["weight_lbs"]
        size_cat = race.get("size_category") or phys_profile["size"]
    else:
        size_cat = race.get("size_category", "Medium")
        player_height_in = float(race.get("base_height_in", 69.0))
        player_height_formatted = format_height_inches(player_height_in)
        base_weight = float(race.get("base_weight_lbs", 165.0))
        weight_range = race.get("weight_range_lbs", (110.0, 250.0))
        con_score = final_stats.get("CON", 10)
        con_mod = (con_score - 10) // 2
        player_weight_lbs = calculate_size_relative_weight(
            base_weight, player_height_in, player_height_in, con_mod, weight_range
        )
        phys_profile = {
            "height_cm": round(player_height_in * 2.54),
            "height_in": player_height_in,
            "height_formatted": player_height_formatted,
            "weight_kg": round(player_weight_lbs / 2.20462),
            "weight_lbs": player_weight_lbs,
            "age": 20,
            "size": size_cat,
            "age_category": "Prime",
            "stat_modifiers": {}
        }
    space_ft = race.get("space_ft", 5.0)
    reach_ft = race.get("reach_ft", 5.0)

    # Max HP
    max_hp = compute_starting_max_hp(race, chosen_class, final_stats, phys_profile)

    # Skills and Feats
    skills_dict = {}
    feats_list = list(race.get("racial_abilities", []))

    if background_key == "custom":
        if custom_collab_data:
            s1_info = custom_collab_data.get("skill_1", {})
            s2_info = custom_collab_data.get("skill_2", {})
            perk = custom_collab_data.get("innate_perk", "Adaptable Survivor (Passive)")
            s1_name = s1_info.get("name", "Survival Conditioning")
            s1_mst = s1_info.get("mastery", 50)
            skills_dict[s1_name] = {
                "mastery": s1_mst,
                "tier": "Apprentice" if s1_mst >= 50 else "Novice",
                "description": s1_info.get("description", "Improvised survival."),
                "milestones_unlocked": [50] if s1_mst >= 50 else []
            }
            s2_name = s2_info.get("name", "Tactical Reflexes")
            s2_mst = s2_info.get("mastery", 40)
            skills_dict[s2_name] = {
                "mastery": s2_mst,
                "tier": "Apprentice" if s2_mst >= 50 else "Novice",
                "description": s2_info.get("description", "Situational awareness."),
                "milestones_unlocked": [50] if s2_mst >= 50 else []
            }
            if perk:
                feats_list.append(perk)
        elif custom_bg_text:
            bg = parse_custom_background(custom_bg_text)
            if bg.get("innate_perk"):
                feats_list.append(bg["innate_perk"])
            for s_name, s_data in bg.get("skills", {}).items():
                skills_dict[s_name] = dict(s_data)
        else:
            bg = PRESET_BACKGROUNDS["software_engineer"]
            if bg.get("innate_perk"):
                feats_list.append(bg["innate_perk"])
            for s_name, s_data in bg.get("skills", {}).items():
                skills_dict[s_name] = dict(s_data)
    else:
        bg = PRESET_BACKGROUNDS.get(background_key, PRESET_BACKGROUNDS["software_engineer"])
        if bg.get("innate_perk"):
            feats_list.append(bg["innate_perk"])
        for s_name, s_data in bg.get("skills", {}).items():
            skills_dict[s_name] = dict(s_data)

    # Class starting feats
    for f in chosen_class.get("starting_feats", []):
        feats_list.append(f)

    # Lifestyle Starting Feat & Skill Bonuses
    ls_data = PRESET_LIFESTYLES.get(lifestyle_key) or ANOMALOUS_LIFESTYLES.get(lifestyle_key)
    if ls_data:
        ls_feat = ls_data.get("starting_feat")
        if ls_feat and ls_feat not in feats_list:
            feats_list.append(ls_feat)
        for s_name, bonus in ls_data.get("skill_bonuses", {}).items():
            if s_name in skills_dict:
                skills_dict[s_name]["mastery"] = min(1000, skills_dict[s_name]["mastery"] + bonus)
                if skills_dict[s_name]["mastery"] >= 50 and 50 not in skills_dict[s_name].get("milestones_unlocked", []):
                    skills_dict[s_name].setdefault("milestones_unlocked", []).append(50)
                if skills_dict[s_name]["mastery"] >= 100 and 100 not in skills_dict[s_name].get("milestones_unlocked", []):
                    skills_dict[s_name].setdefault("milestones_unlocked", []).append(100)
            else:
                tier = "Novice"
                if bonus >= 100:
                    tier = "Journeyman"
                elif bonus >= 50:
                    tier = "Apprentice"
                skills_dict[s_name] = {
                    "mastery": bonus,
                    "tier": tier,
                    "description": f"Conditioned from {ls_data.get('title', 'lifestyle')}.",
                    "milestones_unlocked": [50] if bonus >= 50 else []
                }

    # Weapons
    class_def_weapons = CLASS_WEAPONS.get(class_key, CLASS_WEAPONS.get("pathless", {"main_hand": "Improvised Club", "off_hand": "None"}))
    main_hand_w = (starting_weapons.get("main_hand") if starting_weapons else None) or class_def_weapons["main_hand"]
    off_hand_w = (starting_weapons.get("off_hand") if starting_weapons else None) or class_def_weapons["off_hand"]

    # Personal Relic
    if relic_key == "custom" and custom_relic_data:
        relic = custom_relic_data
        if "custom_ability" in custom_relic_data:
            feats_list.append(f"Keepsake Resonator: {custom_relic_data['custom_ability']}")
    else:
        relic = PERSONAL_RELICS.get(relic_key, PERSONAL_RELICS["smartphone"])
        if "mechanics" in relic:
            feats_list.append(f"Relic Attunement ({relic['name']}): {relic['mechanics']}")

    starter_inventory = [
        relic,
        {
            "name": main_hand_w,
            "rarity": "Common",
            "durability": 45,
            "max_durability": 50,
            "qty": 1,
            "desc": f"Starting Grade 1 weapon ({main_hand_w})."
        },
        {
            "name": "Bottled Water",
            "rarity": "Common",
            "durability": 1,
            "max_durability": 1,
            "qty": 2,
            "desc": "Clean, sealed drinking water from before the collapse."
        },
        {
            "name": "Survival Rations",
            "rarity": "Common",
            "durability": 1,
            "max_durability": 1,
            "qty": 2,
            "desc": "Vacuum-sealed nutrient paste and dried trail mix."
        }
    ]

    if off_hand_w and off_hand_w != "None":
        starter_inventory.append({
            "name": off_hand_w,
            "rarity": "Common",
            "durability": 45,
            "max_durability": 50,
            "qty": 1,
            "desc": f"Starting Grade 1 off-hand equipment ({off_hand_w})."
        })

    equipped = {
        "head": "None",
        "chest": "Threadbare Scavenger Tunic",
        "main_hand": main_hand_w,
        "off_hand": off_hand_w,
        "accessory": relic["name"] if any(k in relic["name"] for k in ["Watch", "Tool", "Headphones", "Compass", "USB", "Rangefinder"]) else "None"
    }

    gear_durability = {
        "head": {"cur": 50, "max": 50},
        "chest": {"cur": 100, "max": 100},
        "main_hand": {"cur": 45, "max": 50},
        "off_hand": {"cur": 45, "max": 50} if off_hand_w != "None" else {"cur": 0, "max": 0},
        "accessory": {"cur": 100, "max": 100}
    }

    res_def = chosen_class.get("combat_resource", {
        "name": "Poise & Threat", "max": 100, "current": 0, "type": "poise"
    })
    combat_resource = dict(res_def)

    player_sheet = {
        "name": name,
        "gender": gender,
        "level": 1,
        "xp": 0,
        "hp": max_hp,
        "max_hp": max_hp,
        "combat_resource": combat_resource,
        "free_attribute_points": 0,
        "col": 100,
        "race": race.get("name", "Human"),
        "lineage_key": lineage_key,
        "lifestyle": lifestyle_key,
        "size_category": size_cat,
        "height_in": player_height_in,
        "height_formatted": player_height_formatted,
        "weight_lbs": player_weight_lbs,
        "space_ft": space_ft,
        "reach_ft": reach_ft,
        "physical": phys_profile,
        "class": chosen_class.get("title", "Pathless (Freeform Anomaly)"),
        "class_key": class_key,
        "favored_skills": list(chosen_class.get("favored_skills", [])),
        "native_armor": list(chosen_class.get("native_armor", [])),
        "stats": final_stats,
        "skills": skills_dict,
        "spells": [],
        "feats": feats_list,
        "racial_abilities": race.get("racial_abilities", []),
        "inventory": starter_inventory,
        "equipped": equipped,
        "gear_durability": gear_durability,
        "quests": [],
        "location": "Sector 1 Safe-Zone: Washington Borough, NJ",
        "companions": {},
        "is_paused": False,
        "start_tutorial": start_tutorial,
        "chimera_choices": chimera_choices
    }

    return player_sheet


# --- V2 MASTER EXPANSION: 45+ PLAYABLE & WORLD FANTASY LINEAGES WITH GRAFT/STRAIN RULES ---
try:
    from backend.progression_expansion import EXTENDED_RACIAL_LINEAGES
    for _lin_key, _lin_val in EXTENDED_RACIAL_LINEAGES.items():
        if _lin_key not in RACIAL_LINEAGES:
            RACIAL_LINEAGES[_lin_key] = _lin_val
        else:
            # Enrich existing 20 lineages with size, height, weight, space, reach, enclave_zones, and graft_interaction
            for _extra_k in (
                "size_category", "base_height_in", "height_range_in", "base_weight_lbs",
                "weight_range_lbs", "space_ft", "reach_ft", "enclave_zones", "graft_interaction"
            ):
                if _extra_k in _lin_val and _extra_k not in RACIAL_LINEAGES[_lin_key]:
                    RACIAL_LINEAGES[_lin_key][_extra_k] = _lin_val[_extra_k]
except ImportError:
    pass

