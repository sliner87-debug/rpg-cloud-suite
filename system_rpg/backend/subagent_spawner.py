"""
Dynamic NPC, Enemy, and Beast SubAgent Spawner & Tier-Director Engine for [Cardinal System War].
Implements the Hybrid 2-Layer SubAgent Architecture on the Webserver (NVIDIA L4 24GB GPU + Multi-AI Switch):
  1. 100% Dynamic Individual SubAgents for ALL encountered NPCs (auto-extracted from turn narrative or spawned on-demand).
  2. Individual Unique SubAgents for Elite/Boss Enemies, Tactical Pairs (e.g., Crossroads Arc-Stalker Alpha & Beta),
     and Tamed/Bondable Beasts (e.g., the 2x Tamed Arcane-Flux Black Bear Cubs 'Bjorn' & 'Ursa').
  3. 5 Tier-Based Enemy & Beast Director SubAgents (Tier-1 Swarm, Tier-2 Vanguard, Tier-3 Apex/Boss,
     <Sy-ERR0R!> Glitch-Hive Overmind, and Primordial Fauna/Taming Director) that govern background packs
     at <200 context tokens and dynamically 'Spotlight-Fork' any mob into a Unique Individual SubAgent when targeted,
     crippled, harvested, or tamed!
"""

import json
import re
import time
from typing import Any, Dict, List, Optional, Tuple

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False


# =====================================================================
# 1. THE 5 TIER-BASED ENEMY & BEAST DIRECTOR SUBAGENTS
# =====================================================================
DEFAULT_TIER_DIRECTORS: List[Dict[str, Any]] = [
    {
        "id": "tier_director_1_swarm",
        "name": "Tier-1 Swarm & Minion Director (Pack/Brood Controller)",
        "tier": "Tier 1",
        "domain": "Feral Chitin Crawlers, Phase-Volt Hounds, & Low-Tier Rift Packs",
        "ai_model_preference": "gemini-3.5-flash-lite",
        "token_footprint": "~120 tokens",
        "behavior_protocol": (
            "Coordinates pack encirclement, pheromone aggro, and morale breaks. Automatically 'Spotlight-Forks' "
            "any individual minion into a Unique Individual SubAgent if crippled, grappled, or targeted for taming/harvesting."
        ),
        "active": True,
    },
    {
        "id": "tier_director_2_vanguard",
        "name": "Tier-2 Elite Vanguard Director (Tactical Hunter Controller)",
        "tier": "Tier 2",
        "domain": "Crossroads Arc-Stalkers, JCP&L Line-Wraiths, & Armored Brood-Guards",
        "ai_model_preference": "gemini-3.8-flash",
        "token_footprint": "~180 tokens",
        "behavior_protocol": (
            "Executes synchronized 2-unit pincer maneuvers (e.g., 20-ft High-Voltage Laser-Wire Tether), "
            "cover exploitation, and DT-shielding. Spawns Individual SubAgents for every active Tier-2 combatant in range."
        ),
        "active": True,
    },
    {
        "id": "tier_director_3_boss",
        "name": "Tier-2.5 / Tier-3 Siege & Boss Architect (<Sy-ERR0R!> Apex Controller)",
        "tier": "Tier 2.5 - Tier 3",
        "domain": "Corrupted Broadcast Relay Spire, Subterranean Brood-Queens, & Sector Bosses",
        "ai_model_preference": "gemini-3.8-flash",
        "token_footprint": "~240 tokens",
        "behavior_protocol": (
            "Enforces mandatory 1-Turn Boss Telegraphs (e.g., Mach-4 Rail-Arc Beam, 30-ft Cryo-Freon Backwash), "
            "multi-phase structural DT destruction, cooldown tracking, and Mythic Core drop tables."
        ),
        "active": True,
    },
    {
        "id": "tier_director_4_fauna",
        "name": "Primordial Fauna & Beast-Taming Director (Yggdrasil Ecology Controller)",
        "tier": "Tier 1 - Tier 2.5",
        "domain": "Mutated Wildlife, Tameable Beasts, & Symbiotic Familiars",
        "ai_model_preference": "gemini-3.5-flash-lite",
        "token_footprint": "~140 tokens",
        "behavior_protocol": (
            "Tracks beast instinct, alpha dominance checks vs. Banki's [Pack-Leader & Apex Intimidation — Rank I], "
            "and anatomical organ/pelt harvesting yields. Converts tamed beasts directly into Allied Individual SubAgents."
        ),
        "active": True,
    },
    {
        "id": "tier_director_5_glitch_hive",
        "name": "<Sy-ERR0R! 3R0R1010!!!!> Glitch-Hive Overmind (Parasitic System AI)",
        "tier": "Systemic Overmind",
        "domain": "Sector-07882 Quarantine Nodes, Phase-Static Anomalies, & Hunter-Seeker Dispatch",
        "ai_model_preference": "gemini-3.8-flash",
        "token_footprint": "~160 tokens",
        "behavior_protocol": (
            "Adapts enemy elemental resistance and dispatches targeted interceptors whenever Jarl Banki's "
            "Soul-Core Density (84.6%) or Yggdrasil Runic Jurisdiction spikes."
        ),
        "active": True,
    },
]


# =====================================================================
# 2. INITIAL ACTIVE INDIVIDUAL ENEMY & BEAST SUBAGENTS (CROSSROADS SCENE)
# Encounter Rating: Level 3 Equivalent (CR 3 Boss Anchor + 2x CR 1.5 Vanguard Hunters)
# =====================================================================
DEFAULT_ACTIVE_ENEMY_SUBAGENTS: List[Dict[str, Any]] = [
    {
        "id": "enemy_subagent_relay_spire",
        "category": "Boss Structure (Individual Enemy SubAgent)",
        "tier": "Level 3 Boss (CR 3)",
        "encounter_rating": "Level 3 Equivalent",
        "name": "[<Sy-ERR0R!> Corrupted Broadcast Relay Spire]",
        "role": "40-Ft Biomechanical Phase-Static Artillery Tower & Quarantine Anchor",
        "hp": "60/85 (Wounded — 2x Ley-Capacitors Ruptured)",
        "dt": "Base Girder DT: 3 (Vulnerable to Thermal-Shock & 20,000V Stag-Antler Ram)",
        "location": "Route 31 / Route 57 Crossroads Center Island (150 Feet North of Banki)",
        "cooldowns": "Calibrated Line-of-Sight Rail-Arc Beam (2d10+3): ON COOLDOWN (2 Turns Remaining)",
        "telegraph": "Venting a 20-ft hemisphere of Sub-Zero Freon & Phase-Static Backwash around its base girders (2d8 Cold/Static, DC 12 Reflex for half).",
        "harvestable_loot": "1x Level-3 <Sy-ERR0R!> Master Relay Core, 2x High-Capacity Superconductor Coils, +8% Yggdrasil Jurisdiction",
        "active": True,
    },
    {
        "id": "enemy_subagent_arc_stalker_alpha",
        "category": "Elite Hunter (Individual Enemy SubAgent)",
        "tier": "Level 3 Vanguard (CR 1.5)",
        "encounter_rating": "Level 3 Equivalent",
        "name": "[<Sy-ERR0R!> Crossroads Arc-Stalker Alpha — Left Pincer]",
        "role": "Left-Flank Tether Anchor & High-Voltage Quadruped Predator",
        "hp": "18/40 (Bloodied / Crippled)",
        "dt": "Insulated Copper-Chitin DT: 2",
        "location": "60 Feet North-West on Belvidere Ave (Sprinting South at 50 ft/turn)",
        "cooldowns": "20-Ft High-Voltage Laser-Wire Collar Tether: ACTIVE (Linked to Arc-Stalker Beta)",
        "telegraph": "[Twin-Hound Clothesline & Pin]: Sprinting down the left lane to sweep the 20-ft laser-wire tether across Banki's chest (2d6+2 Slicing/Lightning + DC 12 Pin next turn)!",
        "harvestable_loot": "1x Level-3 Voltaic Stalker Core, 2x Copper-Chitin Forelimb Blades, 10-ft Insulated Laser-Wire Spool",
        "active": True,
    },
    {
        "id": "enemy_subagent_arc_stalker_beta",
        "category": "Elite Hunter (Individual Enemy SubAgent)",
        "tier": "Level 3 Vanguard (CR 1.5)",
        "encounter_rating": "Level 3 Equivalent",
        "name": "[<Sy-ERR0R!> Crossroads Arc-Stalker Beta — Right Pincer]",
        "role": "Right-Flank Tether Anchor & Phase-Capacitor Pouncer",
        "hp": "40/40",
        "dt": "Insulated Copper-Chitin DT: 2",
        "location": "60 Feet North-East on Belvidere Ave (Sprinting South at 50 ft/turn)",
        "cooldowns": "20-Ft High-Voltage Laser-Wire Collar Tether: ACTIVE (Linked to Arc-Stalker Alpha)",
        "telegraph": "[Twin-Hound Clothesline & Pin]: Mirroring Alpha's sprint down the right curb to pull the 20-ft laser-wire taut across the intersection!",
        "harvestable_loot": "1x Level-3 Voltaic Stalker Core, 2x Copper-Chitin Forelimb Blades, Phase-Discharge Collar",
        "active": True,
    },
]


DEFAULT_INDIVIDUAL_BEAST_SUBAGENTS: List[Dict[str, Any]] = [
    {
        "id": "beast_subagent_bear_cub_bjorn",
        "unit_group": "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)",
        "name": "Bjorn (Tamed Tier-1 Arcane-Flux Black Bear Cub #1 — Male)",
        "role": "Citadel Courtyard Ward-Beast & Pack-Leader Mauler",
        "level": 3,
        "hp": "45/45 (Slate-Fur DT 4 +1 Pack-Leader Rank I)",
        "stance": "Anvil Guard (Left Flank)",
        "loadout": "Miniaturized Slate-Crystal Shoulder Scutes | 1d8+3 Arcane-Flux Claw Swipe | Buffed by Banki's [Pack-Leader — Rank I (+2 Hit/Save)] — Guarding 100 Belvidere Ave Courtyard with Officer Danbury",
        "active": True,
    },
    {
        "id": "beast_subagent_bear_cub_ursa",
        "unit_group": "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)",
        "name": "Ursa (Tamed Tier-1 Arcane-Flux Black Bear Cub #2 — Female)",
        "role": "Citadel Courtyard Scent-Tracker & Sanctuary Guardian",
        "level": 3,
        "hp": "44/44 (Slate-Fur DT 4 +1 Pack-Leader Rank I)",
        "stance": "Tactical Overwatch",
        "loadout": "Acute Ley-Scent Tracking (120-ft Stealth Detection) | 1d8+3 Arcane-Flux Bite | Bonded to Nathaniel (6) & Alarah (5) at 100 Belvidere Ave",
        "active": True,
    },
    {
        "id": "beast_subagent_voltaic_drake",
        "unit_group": "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)",
        "name": "Spark-Fang (Julian Karrick's Bonded Tier-1 Frilled Voltaic Drake)",
        "role": "Shoulder-Mounted Arc-Discharger & Thermal Spotter",
        "level": 4,
        "hp": "38/38 (Insulated Scale DT 5)",
        "stance": "All-Out Assault",
        "loadout": "[Voltaic Stun-Flash: 15-ft Cone, DC 14 CON or 1-Turn Stagger] | Perched on the insulated copper pad of Julian's Voltaic Vanguard Assault Plate inside Mack Anthem #1!",
        "active": True,
    },
    {
        "id": "beast_subagent_shadow_viper",
        "unit_group": "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)",
        "name": "Nyx (Maya Lin-Vance's Bonded Tier-1 Arcane-Viridian Shadow-Viper)",
        "role": "Stealth Camouflage Conduit & Neuro-Venom Striker",
        "level": 4,
        "hp": "32/32 (Phase-Scale DT 4 / +6 Stealth)",
        "stance": "Tactical Overwatch",
        "loadout": "[Viridian Shadow-Meld: Grants +3 Stealth to Maya] | [Neuro-Paralytic Fang Strike: 1d6+2 Piercing + DC 15 Paralytic Venom] — Coiled around Maya's Viridian Shadow-Weave Carapace on Mack #1!",
        "active": True,
    },
]


DEFAULT_NAMED_ALLY_NPCS: List[Dict[str, Any]] = [
    {
        "id": "npc_subagent_nathaniel",
        "unit_group": "Rescued Truckers & Citadel Garrison",
        "name": "Nathaniel (Jarl Banki's 6-Year-Old Son — Citadel Sanctuary VIP)",
        "role": "Heir of the Slag-Citadel & Latent Yggdrasil Runic Conduit",
        "level": 2,
        "hp": "24/24 (Protected by Ursa & Citadel Slag-Wall DT 10)",
        "stance": "Tactical Overwatch",
        "loadout": "Miniaturized Algiz Ward-Charm (Etched by Banki) | Bonded to Ursa (Bear Cub #2) inside 100 Belvidere Ave Sanctuary",
        "active": True,
    },
    {
        "id": "npc_subagent_alarah",
        "unit_group": "Rescued Truckers & Citadel Garrison",
        "name": "Alarah (Jarl Banki's 5-Year-Old Daughter — Citadel Sanctuary VIP)",
        "role": "Primordial Beast-Empathy Savant & Ley-Resonance Listener",
        "level": 2,
        "hp": "22/22 (Protected by Bjorn & Citadel Slag-Wall DT 10)",
        "stance": "Tactical Overwatch",
        "loadout": "Algiz + Berkano Amber Pendant | Intuitively senses <Sy-ERR0R!> subterranean tremors 2 turns early — Guarded at 100 Belvidere Ave",
        "active": True,
    },
    {
        "id": "npc_subagent_marcus_vance",
        "unit_group": "Rescued Truckers & Citadel Garrison",
        "name": "Marcus Vance (Zone 2 ShopRite Fortress Commander — Maya's Brother)",
        "role": "Allied Outpost Tactician & Heavy Crossbow Overwatch",
        "level": 5,
        "hp": "64/64 (Riot-Plate & Chitin Vest DT 6)",
        "stance": "Choke-Point Suppression",
        "loadout": "Compound Leaf-Spring Arbalest (2d8+3 Piercing) | Short-Wave Radio Link to 100 Belvidere Ave — Holds 2 Club House Dr (ShopRite)",
        "active": True,
    },
    {
        "id": "npc_subagent_master_chen",
        "unit_group": "Rescued Truckers & Citadel Garrison",
        "name": "Master Herbalist Lin-Chen (Route 57 Sanctuary Apothecary)",
        "role": "Tier-2 Alchemist & Hemostatic Salve / Panacea Synthesizer",
        "level": 4,
        "hp": "42/42 (Alchemist Carapace Apron DT 4)",
        "stance": "Medic & Extraction",
        "loadout": "Cryo-Distillation Rig | Brews +1 Herbalist Hemostatic Salve & cools -2% Metabolic Strain every 3 turns at 100 Belvidere Ave Infirmary",
        "active": True,
    },
    {
        "id": "npc_subagent_arthur_pendelton",
        "unit_group": "Rescued Truckers & Citadel Garrison",
        "name": "Chief Engineer Arthur Pendelton (Retired JCP&L Substation Foreman)",
        "role": "100 Belvidere Ave High-Voltage Grid & Capacitor Architect",
        "level": 4,
        "hp": "46/46 (Arc-Flash Lineman Suit DT 5)",
        "stance": "Tactical Overwatch",
        "loadout": "50,000V Substation Bypass Switchboard | Harvests +500 BC/3-turns from JCP&L transformer banks & advises on Spire grounding",
        "active": True,
    },
]


DEFAULT_COSMIC_AND_SPONSOR_NPCS: List[Dict[str, Any]] = [
    {
        "id": "sponsor_subagent_warlord_skarl",
        "name": "Warlord Skarl // 'The Blood-Forged' (Valkyrie-7 Arena Conglomerate)",
        "role": "Apex Tier-8 Syndicate Sponsor — Bloodsport & Heavy Melee Patron",
        "disposition": "Allied / Bloodthirsty (Obsessed with Weaver-Breaker & Mack Truck Rams)",
        "signature_perk": "Tips +1,000 to +3,500 BC for brutal melee executions, structural demolition, and zero-mercy boss kills.",
        "current_intent": "Leaning over his obsidian balcony on Valhalla-7, roaring for Banki to shatter the Crossroads Relay Spire in under 3 turns!",
        "active": True,
    },
    {
        "id": "sponsor_subagent_aethelgard",
        "name": "Aethelgard, The Cinder-Weaver (Svartalfaheimr Runic Guild)",
        "role": "Tier-9 Mythic Craft-Master Sponsor — Elder Futhark & Dvergr Patron",
        "disposition": "Allied / Reverent (Fascinated by Bindrune #4 & Ormundr's Ginnungagap Breath)",
        "signature_perk": "Grants -20% Trade & Forge Discounts and rewards Elder Futhark bindrune synthesis with rare Dvergr ingots.",
        "current_intent": "Studying the zero-strain symbiotic flow between Jarl Banki and Ormundr, ready to drop Svartalfaheimr schematics.",
        "active": True,
    },
    {
        "id": "sponsor_subagent_executive_vex",
        "name": "Executive Vex // 'The Gilded Maw' (Syndicate Debt & Audit Bureau)",
        "role": "Hostile Syndicate Sub-Director & Corporate Saboteur",
        "disposition": "HOSTILE ADVERSARY (Furious over Banki's 85% PPV Royalty Clerical Heist)",
        "signature_perk": "Colludes with Hostile Viewer Whales to subsidize Paid Ambush Drop-Pods and audit penalties whenever Banki falters.",
        "current_intent": "Frantically routing corporate slush funds to @Baron_Krax_Vul to bankrupt or assassinate Jarl Banki on live TV!",
        "active": True,
    },
    {
        "id": "sponsor_subagent_maestro_vox9",
        "name": "Maestro Vox-9 // 'The Announcer' (Sector-07882 Showrunner AI)",
        "role": "Galactic Play-by-Play Broadcast Commentator & Hype Engine",
        "disposition": "Chaotic Ratings-Maximizer (Loves 50.00x Hype & Near-Death Clutches)",
        "signature_perk": "Amplifies Viewer Rating surges and announces [NEW ACHIEVEMENT!] loot boxes across 900 galaxies.",
        "current_intent": "Screaming into his golden omni-mic as multi-angle camera drones zoom in on the 20-ft laser-wire tether!",
        "active": True,
    },
]

# =====================================================================
# 2B. DEDICATED BROADCAST HEADS & SHOWRUNNER DESK SUBAGENTS
# =====================================================================
DEFAULT_BROADCAST_HEAD_SUBAGENTS: List[Dict[str, Any]] = [
    {
        "id": "head_subagent_maestro_vox9",
        "title": "🎙️ Lead Showrunner & Play-by-Play Commentator",
        "name": "Maestro Vox-9 // 'The Announcer'",
        "affiliation": "Sector-07882 Broadcast Directorate & Showrunner AI",
        "stance": "Hype-Maximizer / Ratings Sensationalist",
        "signature_line": "'DON'T BLINK, NINE HUNDRED BILLION SAPIONS! We've got 50.00x friction at the Crossroads!'",
        "agenda": "Pump viewer numbers, manufacture sudden-death drama, call out instant replays, and egg on reckless offensive gambits.",
        "active": True,
    },
    {
        "id": "head_subagent_executive_vex",
        "title": "⚖️ Chief Syndicate Compliance & Debt Auditor",
        "name": "Executive Vex // 'The Gilded Maw'",
        "affiliation": "Syndicate Debt, Compliance & Regulatory Enforcement Bureau",
        "stance": "Hostile Auditor / Fiscal Predator",
        "signature_line": "'Clause 88-Alpha: That truck ram exceeded kinetic emissions caps. Preparing a 15% revenue clawback!'",
        "agenda": "Audit Banki's 85% royalty split, search for regulatory infractions, freeze prize payouts, and subsidize hostile sabotage drop-pods.",
        "active": True,
    },
    {
        "id": "head_subagent_arch_commissioner_valravn",
        "title": "⚔️ High Commissioner of Bloodsport & Gladiator Rules",
        "name": "Arch-Commissioner Valravn // 'The Iron Talon'",
        "affiliation": "Valhalla-7 Grand Arena Directorate",
        "stance": "Brutal Traditionalist / Martial Purist",
        "signature_line": "'True warriors do not hide behind stone walls! Strike them with cold iron or perish with honor!'",
        "agenda": "Enforce melee aggression, reward decapitations and desperate last stands, penalize cowardice or prolonged cover camping.",
        "active": True,
    },
    {
        "id": "head_subagent_chancellor_vane_solis",
        "title": "👑 Patrician Archon & High Runic Aesthetic Arbiter",
        "name": "Lady High Chancellor Vane-Solis",
        "affiliation": "Asgard-Prime High Aristocracy & Runic Syndicate Council",
        "stance": "Patrician Aesthetician / Ormundr Bloodline Patron",
        "signature_line": "'Observe the runic harmonics of that strike. Primitive mortal clay fusing with elder starlight—exquisite.'",
        "agenda": "Evaluate bindrune craftsmanship, protect Ormundr's genetic and spiritual purity, and counter tacky commercial interruptions.",
        "active": True,
    },
]

# =====================================================================
# 2C. DEDICATED AUDIENCE MEMBERS (PRO, ANTI, & NEUTRAL PARTIES)
# =====================================================================
DEFAULT_VIEWER_SUBAGENTS: List[Dict[str, Any]] = [
    # --- 1. LOYALIST FANS (PRO-BANKI / PRO-EARTH) ---
    {
        "id": "viewer_subagent_lady_seraphina",
        "handle": "@Lady_Seraphina_Vane",
        "name": "[Friendly Superfan Whale] Lady Seraphina Vane // 'The Valkyrie Patron'",
        "faction_group": "LOYALIST_FAN",
        "faction": "Asgard-Prime Aristocrat & Official Ormundr Fanclub President (3.8M Followers)",
        "alignment": "FRIENDLY LOYALIST (Counter-Bids Haters with BC & Stamina Care-Drops)",
        "wallet_power": "Aristocrat Whale (950K BC Liquid)",
        "behavior": (
            "Die-hard Jarl Banki & Ormundr superfan. Aggressively counter-bids @Baron_Krax_Vul in the chat war, "
            "sending +750 BC Super-Chat surges, Stamina restores, and early warnings when haters buy an ambush."
        ),
        "live_comment": "'Eat vacuum, Krax-Vul! +750 BC Super-Chat to Jarl Banki! Unleash Ormundr's frostfire and turn those Stalkers into slag!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_iron_axle_union",
        "handle": "@Iron_Axle_Union_800K",
        "name": "[Friendly Chat Union] 'The Iron-Axle Union' (800,000 Asteroid Riggers)",
        "faction_group": "LOYALIST_FAN",
        "faction": "Blue-Collar Galactic Freight & Heavy-Hauler Union",
        "alignment": "FRIENDLY LOYALIST (Funds Vehicle Armor, 40mm Ammo & Diesel Drops)",
        "wallet_power": "Union Strike Fund (510K BC Liquid)",
        "behavior": (
            "Worships Big Mike, Sal, Dave, and the 3x armored Mack Anthem semi-trucks. Whenever a truck rams a boss "
            "or Banki uses heavy hardware tools, they flood the tip jar and sponsor ammo/repair crates."
        ),
        "live_comment": "'EIGHTEEN WHEELS AND FIFTY THOUSAND VOLTS! Put the hammer down, Big Mike! The Union's got your diesel tab covered!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_cleric_zero",
        "handle": "@Cleric_Zero_GlitchFree",
        "name": "[Dissident Liberationist] Cleric Zero // 'The Code-Breaker'",
        "faction_group": "LOYALIST_FAN",
        "faction": "Sector Liberation Underground & Free-System Hackers (1.2M Viewers)",
        "alignment": "FRIENDLY LIBERATIONIST (Tips Exploit Codes & Cardinal Loop Bypasses)",
        "wallet_power": "Decentralized Crypto-Vault (380K BC)",
        "behavior": (
            "Roots for Earth to break the Cardinal simulation once and for all. Bypasses broadcast paywalls to feed Banki "
            "decompiled boss firmware data, telemetry glitch warnings, and decryption cipher fragments."
        ),
        "live_comment": "'The Cardinal System isn't invincible! Look at that memory leak on the Relay Spire! Crack the bus and tear down the broadcast!'",
        "active": True,
    },

    # --- 2. HOSTILE SABOTEURS (ANTI-BANKI / HATERS & WHALES) ---
    {
        "id": "viewer_subagent_baron_krax_vul",
        "handle": "@Baron_Krax_Vul",
        "name": "[Hostile Whale] Baron Krax-Vul // 'The Earth-Breaker'",
        "faction_group": "HOSTILE_SABOTEUR",
        "faction": "Core-World Short-Seller Syndicate (Betting 1.4M BC AGAINST Banki)",
        "alignment": "HOSTILE SABOTEUR (Pays BC to Drop Enemies & Orbital Hazards on Banki)",
        "wallet_power": "Ultra-Whale (1.4M BC Liquid)",
        "behavior": (
            "Shorted Earth's survival index before Banki hit 50.00x Rating. Actively spends his own BC on the "
            "Hostile Viewer Switchboard to orbital-drop Paid Syndicate 'Kill-Switch' Hounds and target-locks onto Banki!"
        ),
        "live_comment": "'25,000 BC wired to the Sabotage Pool! Drop a Kill-Switch Hound right behind his Mack truck! Wipe that 85% royalty smirk off his face!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_matriarch_xylar",
        "handle": "@Matriarch_Xylar_Hive09",
        "name": "[Hostile Saboteur] Matriarch Xylar of Hive-09 // 'The Brood-Backer'",
        "faction_group": "HOSTILE_SABOTEUR",
        "faction": "Arachnid & <Sy-ERR0R!> Swarm Sympathizer Bloc (1.9M Viewers)",
        "alignment": "HOSTILE SABOTEUR (Pays BC to Mutate & Overclock Active Monsters)",
        "wallet_power": "High-Tier Hive Treasury (680K BC)",
        "behavior": (
            "Furious that Banki slaughtered the Void-Weaver Matriarch and forged her fangs into 'Fafnir's Tooth'. "
            "Crowdfunds Paid Adrenal Mutations (+20 Temp HP & Frenzy) for active <Sy-ERR0R!> enemies!"
        ),
        "live_comment": "'He wears our cousin's chitin on his shoulders! Inject 18,500 BC into the Arc-Stalkers' capacitors—slice him in half!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_null_pointer_99",
        "handle": "@Null_Pointer_99",
        "name": "[Chaotic Saboteurs] 'Null-Pointer_99' & The Glitch-Cult Chat Syndicate",
        "faction_group": "HOSTILE_SABOTEUR",
        "faction": "4.2 Million Kernel Anarchists & Rating Sadists",
        "alignment": "CHAOTIC SABOTEUR (Crowdfunds Paradox Storms & Environmental Hazards)",
        "wallet_power": "Crowd-Pooled Micro-Donations (420K BC)",
        "behavior": (
            "They don't care who dies—they want 95%+ Tri-System Friction and reality-tearing explosions. "
            "Pool micro-tips to trigger Localized Phase-Static Flares, acid squalls, and live-mic position leaks."
        ),
        "live_comment": "'SPAM ⚡ IN CHAT TO OVERLOAD THE RELAY SPIRE! LET'S SEE A THREE-WAY KERNEL CRASH AT THE CROSSROADS!'",
        "active": True,
    },

    # --- 3. NEUTRAL / OPPORTUNISTIC PARTIES ---
    {
        "id": "viewer_subagent_odds_maker_zee",
        "handle": "@Odds_Maker_Zee",
        "name": "[Opportunistic Bookie] 'Odds-Maker Zee' // Sector-07882 Live Parlay Desk",
        "faction_group": "NEUTRAL_OPPORTUNIST",
        "faction": "18.4 Million High-Rollers & Prop-Bet Degenerates",
        "alignment": "NEUTRAL BOOKIE (Pays Parlay Jackpots on Crits; Funds Sudden-Death if Stalled)",
        "wallet_power": "Galactic Sportsbook Liquidity Pool (8.2M BC)",
        "behavior": (
            "Runs live prop-bets on every turn. Rewards Clean/Critical Executions with Parlay Bonus BC, "
            "but if Banki misses or stalls, angry bettors dump funds into the Hostile Sabotage Pool!"
        ),
        "live_comment": "'LIVE LINE: Banki to sever the tether this turn is +240! Under 2.5 turns for Spire collapse is steaming hot at -180! Get your tickets in!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_scrapper_mog",
        "handle": "@Interstellar_Scrapper_Mog",
        "name": "[Neutral Scavenger] Scrapper Mog // 'The Rust-Vulture'",
        "faction_group": "NEUTRAL_OPPORTUNIST",
        "faction": "Belter Salvage & Scrap Consortium (2.5M Riggers)",
        "alignment": "NEUTRAL SCAVENGER (Bids on Battlefield Wreckage & Dead Boss Scrap)",
        "wallet_power": "Independent Scrap Liquidity (290K BC)",
        "behavior": (
            "Only cares about salvageable alloys, copper coils, and battery cores. Appraises battlefield debris in real-time "
            "and buys destroyed enemy hulls or spent ammunition casings at wholesale rates."
        ),
        "live_comment": "'If that Mack Anthem crushes the Stalker Alpha, I'll pay 3,200 BC for the intact capacitor coils! Don't torch the copper wiring!'",
        "active": True,
    },
    {
        "id": "viewer_subagent_tech_critic",
        "handle": "@Galactic_Consumer_Reports",
        "name": "[Neutral Reviewer] 'Galactic Tech Review' // Bureau of Applied Hardware",
        "faction_group": "NEUTRAL_OPPORTUNIST",
        "faction": "Interstellar Consumer Tech Guild (6.1M Subscribers)",
        "alignment": "NEUTRAL CRITIC (Pedantically Rates Weapons & Earth Ingenuity 1-10)",
        "wallet_power": "Institutional Review Fund (150K BC)",
        "behavior": (
            "Provides hilariously snooty tech teardowns of Banki's jury-rigged post-apocalyptic gear vs. galactic military standards. "
            "Grants bonus BC if Banki's duct-taped innovations outperform corporate mil-spec weaponry."
        ),
        "live_comment": "'Weaver-Breaker teardown: Welded leaf springs, stolen JCP&L copper, and a void-fang. Ergonomics: 2/10. Raw kinetic lethality: 9.8/10. Impressive barbarian pragmatism.'",
        "active": True,
    },
]


def ensure_enemy_and_director_state(world_state: Dict[str, Any], squad: List[Dict[str, Any]]) -> Tuple[Dict[str, Any], List[Dict[str, Any]]]:
    """
    Ensures world_state contains `tier_directors`, `enemy_subagents`, `npc_and_sponsor_subagents` (Skarl, Aethelgard, Vex, Vox-9),
    `broadcast_heads` (Vox-9, Vex, Valravn, Vane-Solis), `viewer_subagents` (Fans, Hostile Saboteurs, Neutral Opportunists),
    and `live_stream_chat`, and ensures `squad` includes the 4 Individual Tamed Beast SubAgents + 5 Named Allied NPC SubAgents.
    """
    if "tier_directors" not in world_state or not isinstance(world_state["tier_directors"], list):
        world_state["tier_directors"] = [dict(d) for d in DEFAULT_TIER_DIRECTORS]
    if "enemy_subagents" not in world_state or not isinstance(world_state["enemy_subagents"], list):
        world_state["enemy_subagents"] = [dict(e) for e in DEFAULT_ACTIVE_ENEMY_SUBAGENTS]
    if "npc_and_sponsor_subagents" not in world_state or not isinstance(world_state["npc_and_sponsor_subagents"], list):
        world_state["npc_and_sponsor_subagents"] = [dict(s) for s in DEFAULT_COSMIC_AND_SPONSOR_NPCS]
    if "broadcast_heads" not in world_state or not isinstance(world_state["broadcast_heads"], list):
        world_state["broadcast_heads"] = [dict(h) for h in DEFAULT_BROADCAST_HEAD_SUBAGENTS]
    if "viewer_subagents" not in world_state or not isinstance(world_state["viewer_subagents"], list):
        world_state["viewer_subagents"] = [dict(v) for v in DEFAULT_VIEWER_SUBAGENTS]
    if "live_stream_chat" not in world_state or not isinstance(world_state["live_stream_chat"], list):
        world_state["live_stream_chat"] = [
            {"handle": "@Lady_Seraphina_Vane", "type": "LOYALIST_FAN", "badge": "🌟 SUPERFAN", "text": "Unleash Ormundr's frostfire, Jarl Banki! Asgard-Prime is betting big on you!"},
            {"handle": "@Baron_Krax_Vul", "type": "HOSTILE_SABOTEUR", "badge": "💀 HATER", "text": "25,000 BC wired into the Sabotage Pool! Drop a Kill-Switch Hound on his truck!"},
            {"handle": "@Odds_Maker_Zee", "type": "NEUTRAL_OPPORTUNIST", "badge": "🎲 BOOKIE", "text": "LIVE LINE: Banki severing the tether this turn is +240! Get your wagers locked!"},
            {"handle": "@Iron_Axle_Union_800K", "type": "LOYALIST_FAN", "badge": "🌟 UNION", "text": "PUT THE PEDAL TO THE METAL, BIG MIKE! 50,000 VOLTS OF DETROIT STEEL!"},
        ]

    existing_ids = {s.get("id") for s in squad if s.get("id")}
    existing_names = {s.get("name") for s in squad if s.get("name")}
    for beast in DEFAULT_INDIVIDUAL_BEAST_SUBAGENTS:
        if beast["id"] not in existing_ids and beast["name"] not in existing_names:
            squad.append(dict(beast))
            existing_ids.add(beast["id"])
            existing_names.add(beast["name"])
    for npc in DEFAULT_NAMED_ALLY_NPCS:
        if npc["id"] not in existing_ids and npc["name"] not in existing_names:
            squad.append(dict(npc))
            existing_ids.add(npc["id"])
            existing_names.add(npc["name"])

    return world_state, squad


def stage_viewer_and_sponsor_intents(
    action_text: str,
    world_state: Dict[str, Any],
    api_key: Optional[str] = None,
    ai_cfg: Optional[Dict[str, Any]] = None,
    character: Optional[Dict[str, Any]] = None,
    combat_report: Optional[Dict[str, Any]] = None,
) -> List[Dict[str, Any]]:
    """
    Stages turn reactions from:
      1. Dedicated Broadcast Studio Heads (e.g. Maestro Vox-9 vs Executive Vex vs Arch-Commissioner Valravn)
      2. Dedicated Audience SubAgents:
         - Loyalist Fan SubAgent (@Lady_Seraphina_Vane, @Iron_Axle_Union_800K, @Cleric_Zero_GlitchFree)
         - Hostile Saboteur SubAgent (@Baron_Krax_Vul, @Matriarch_Xylar_Hive09, @Null_Pointer_99)
         - Neutral / Opportunistic SubAgent (@Odds_Maker_Zee, @Interstellar_Scrapper_Mog, @Galactic_Consumer_Reports)
    Updates `world_state['live_stream_chat']` and `world_state['showrunner_desk_dialogue']`.
    """
    act_low = (action_text or "").lower()
    heads = world_state.get("broadcast_heads", DEFAULT_BROADCAST_HEAD_SUBAGENTS)
    if not heads:
        heads = DEFAULT_BROADCAST_HEAD_SUBAGENTS
    sponsors = [s for s in world_state.get("npc_and_sponsor_subagents", []) if s.get("active", True)]
    viewers = [v for v in world_state.get("viewer_subagents", []) if v.get("active", True)]
    if not viewers:
        viewers = DEFAULT_VIEWER_SUBAGENTS

    staged: List[Dict[str, Any]] = []

    # 1. Select Two Broadcast Heads for Studio Desk Commentary
    head_lead = heads[0]  # Maestro Vox-9 by default
    head_rival = heads[1] if ("audit" in act_low or "money" in act_low or "bc" in act_low) else heads[2] if any(k in act_low for k in ("cleave", "crush", "ram", "smash", "hammer")) else heads[3] if any(k in act_low for k in ("rune", "bindrune", "ormundr", "wyrm")) else heads[1]

    # 2. Select 3 Distinct Audience Members (Fan, Hostile, Neutral)
    fans = [v for v in viewers if v.get("faction_group") == "LOYALIST_FAN" or "FRIENDLY" in str(v.get("alignment", "")).upper()]
    haters = [v for v in viewers if v.get("faction_group") == "HOSTILE_SABOTEUR" or "HOSTILE" in str(v.get("alignment", "")).upper() or "CHAOTIC" in str(v.get("alignment", "")).upper()]
    neutrals = [v for v in viewers if v.get("faction_group") == "NEUTRAL_OPPORTUNIST" or "NEUTRAL" in str(v.get("alignment", "")).upper() or "OPPORTUNISTIC" in str(v.get("alignment", "")).upper()]

    if not fans:
        fans = [v for v in viewers if "Lady" in v.get("handle", "")]
    if not haters:
        haters = [v for v in viewers if "Krax" in v.get("handle", "")]
    if not neutrals:
        neutrals = [v for v in viewers if "Odds" in v.get("handle", "")]

    # Pick based on action context or rotation
    t_seed = int(time.time())
    if any(k in act_low for k in ("truck", "mack", "ram", "diesel", "wrench", "hammer")):
        sel_fan = next((f for f in fans if "Iron_Axle" in f.get("handle", "")), fans[0])
    elif any(k in act_low for k in ("hack", "code", "bypass", "terminal", "scan", "radio")):
        sel_fan = next((f for f in fans if "Cleric" in f.get("handle", "")), fans[0])
    else:
        sel_fan = fans[t_seed % len(fans)]

    if any(k in act_low for k in ("spider", "weaver", "chitin", "fang", "venom", "acid")):
        sel_hater = next((h for h in haters if "Matriarch" in h.get("handle", "")), haters[0])
    elif any(k in act_low for k in ("glitch", "static", "spark", "overload", "error")):
        sel_hater = next((h for h in haters if "Null_Pointer" in h.get("handle", "")), haters[0])
    else:
        sel_hater = haters[t_seed % len(haters)]

    if any(k in act_low for k in ("scrap", "salvage", "strip", "loot", "harvest")):
        sel_neutral = next((n for n in neutrals if "Scrapper" in n.get("handle", "")), neutrals[0])
    elif any(k in act_low for k in ("duct tape", "jury-rig", "welder", "pipe", "wire", "custom")):
        sel_neutral = next((n for n in neutrals if "Consumer" in n.get("handle", "")), neutrals[0])
    else:
        sel_neutral = neutrals[t_seed % len(neutrals)]

    # 3. Dynamic Staging vs. Procedural Generation
    did_cloud = False
    if ai_cfg and ai_cfg.get("enable_cloud_subagent_staging", False) and api_key and HAS_GENAI:
        try:
            client = genai.Client(api_key=api_key)
            prompt = (
                f"You are the Showrunner Engine for [System RPG - Galactic Stream Broadcast].\n"
                f"Player action: \"{action_text[:200]}\".\n"
                f"Produce a JSON object containing short in-character broadcast reactions (1 sentence each):\n"
                f"{{\n"
                f'  "vox9": "Maestro Vox-9 dramatic announcer reaction",\n'
                f'  "head_rival": "{head_rival["name"]} reacting according to their stance ({head_rival["stance"]})",\n'
                f'  "fan_comment": "{sel_fan["handle"]} cheering/tipping",\n'
                f'  "hater_comment": "{sel_hater["handle"]} mocking/sabotaging",\n'
                f'  "neutral_comment": "{sel_neutral["handle"]} betting odds or appraisal"\n'
                f"}}"
            )
            resp = client.models.generate_content(
                model=ai_cfg.get("staging_model", "gemini-2.5-flash"),
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.7,
                    max_output_tokens=350,
                ),
            )
            raw = (resp.text or "").strip()
            data = json.loads(raw)
            vox_text = data.get("vox9", head_lead.get("signature_line", ""))
            rival_text = data.get("head_rival", head_rival.get("signature_line", ""))
            fan_comment = data.get("fan_comment", sel_fan.get("live_comment", ""))
            hater_comment = data.get("hater_comment", sel_hater.get("live_comment", ""))
            neutral_comment = data.get("neutral_comment", sel_neutral.get("live_comment", ""))
            did_cloud = True
        except Exception:
            did_cloud = False

    if not did_cloud:
        # Procedural fallback with dynamic variation
        vox_text = f"'{head_lead.get('signature_line', '')} Banki commits to [{action_text[:40]}...] on live feed!'"
        rival_text = f"'{head_rival.get('signature_line', '')}'"
        fan_comment = sel_fan.get("live_comment", "'Let's go Jarl Banki!'")
        hater_comment = sel_hater.get("live_comment", "'Take him down!'")
        neutral_comment = sel_neutral.get("live_comment", "'Odds are shifting!'")

    # Save to showrunner desk dialogue
    world_state["showrunner_desk_dialogue"] = {
        "host_lead": head_lead["name"],
        "host_lead_text": vox_text,
        "host_rival": head_rival["name"],
        "host_rival_text": rival_text,
        "timestamp": time.strftime("%H:%M:%S"),
    }

    # Record into live stream chat
    chat_stream = world_state.setdefault("live_stream_chat", [])
    chat_stream.append({"handle": sel_fan["handle"], "type": "LOYALIST_FAN", "badge": "🌟 FAN", "text": fan_comment})
    chat_stream.append({"handle": sel_hater["handle"], "type": "HOSTILE_SABOTEUR", "badge": "💀 HATER", "text": hater_comment})
    chat_stream.append({"handle": sel_neutral["handle"], "type": "NEUTRAL_OPPORTUNIST", "badge": "🎲 NEUTRAL", "text": neutral_comment})
    # Keep stream to last 18 messages
    if len(chat_stream) > 18:
        world_state["live_stream_chat"] = chat_stream[-18:]

    # Stage for context injection into turn narrative
    staged.append({
        "name": f"STUDIO HEAD: {head_lead['name']}",
        "role": head_lead.get("title", "Lead Announcer"),
        "intent": vox_text,
    })
    staged.append({
        "name": f"STUDIO HEAD: {head_rival['name']}",
        "role": head_rival.get("title", "Studio Commentator"),
        "intent": rival_text,
    })
    staged.append({
        "name": f"AUDIENCE [LOYALIST FAN]: {sel_fan['handle']}",
        "role": sel_fan.get("alignment", "Friendly Loyalist"),
        "intent": fan_comment,
    })
    staged.append({
        "name": f"AUDIENCE [HOSTILE SABOTEUR]: {sel_hater['handle']}",
        "role": sel_hater.get("alignment", "Hostile Saboteur"),
        "intent": hater_comment,
    })
    staged.append({
        "name": f"AUDIENCE [NEUTRAL OPPORTUNIST]: {sel_neutral['handle']}",
        "role": sel_neutral.get("alignment", "Neutral Party"),
        "intent": neutral_comment,
    })

    return staged


def stage_enemy_and_director_intents(
    action_text: str,
    world_state: Dict[str, Any],
    api_key: str,
    ai_cfg: Dict[str, Any],
) -> List[Dict[str, Any]]:
    """
    Executes the Hybrid Enemy SubAgent pass:
      - Generates individual tactical reactions for each active Individual Enemy SubAgent
        (e.g., Relay Spire, Arc-Stalker Alpha, Arc-Stalker Beta)
      - Plus a coordinated directive from the active Tier-Based Director.
      - Defaults to 0ms deterministic telegraph staging for Single-Pass Turn Pipeline speed,
        with optional cloud staging when `enable_cloud_subagent_staging` is True.
    """
    enemy_units = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
    if not enemy_units:
        return []

    act_low = action_text.lower()
    is_stasis = any(k in act_low for k in ("red-phone", "red phone", "temporal stasis", "zero-time"))

    if ai_cfg.get("enable_cloud_subagent_staging", False) and api_key and HAS_GENAI and not is_stasis:
        sdk_map = {
            "gemini-3.5-flash-lite": "gemini-2.5-flash-lite",
            "gemini-3.8-flash": "gemini-2.5-flash",
        }
        staging_model = ai_cfg.get("staging_model", "gemini-2.5-flash-lite")
        for m_try in (staging_model, "gemini-2.5-flash"):
            real_model = sdk_map.get(m_try, m_try)
            try:
                client = genai.Client(api_key=api_key)
                enemy_txt = "\n".join(
                    f"- {e['name']} ({e.get('tier', 'Tier 2')}, HP: {e.get('hp')}, DT: {e.get('dt')}): {e.get('telegraph', '')}"
                    for e in enemy_units
                )
                prompt = (
                    f"Jarl Banki's Action: {action_text}\n"
                    f"Active Individual Hostile SubAgents:\n{enemy_txt}\n\n"
                    "Return a JSON array of objects with keys 'name', 'tier', and 'counter_intent' "
                    "(1 vivid sentence per individual enemy describing its exact counter-maneuver or telegraph this turn)."
                )
                resp = client.models.generate_content(
                    model=real_model,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.25,
                        response_mime_type="application/json",
                        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
                    ),
                )
                parsed = json.loads(resp.text or "[]")
                if isinstance(parsed, list) and len(parsed) > 0:
                    return parsed
            except Exception:
                continue

    # Fast 0ms Deterministic Telegraph Staging for Individual Enemy SubAgents
    results: List[Dict[str, Any]] = []
    for e in enemy_units:
        if is_stasis:
            intent_str = (
                f"[LOCKED IN 0.00-SECOND RED-PHONE TEMPORAL STASIS] — Frozen mid-frame while preparing: "
                f"{e.get('telegraph', 'Hostile maneuver.')}"
            )
        else:
            intent_str = f"[HP: {e.get('hp', '100%')} | {e.get('cooldowns', 'Ready')}] {e.get('telegraph', 'Advances to intercept Jarl Banki.')}"
        results.append(
            {
                "name": e.get("name", "Hostile Unit"),
                "tier": e.get("tier", "Tier 2"),
                "counter_intent": intent_str,
            }
        )
    return results


def auto_extract_and_spawn_dynamic_subagents(
    action_text: str,
    narrative_text: str,
    squad: List[Dict[str, Any]],
    world_state: Dict[str, Any],
    api_key: str,
    ai_cfg: Dict[str, Any],
) -> Dict[str, List[str]]:
    """
    Scans the resolved turn narrative and player action to dynamically spawn:
      1. New Individual NPC SubAgents for ANY newly encountered survivor/NPC.
      2. New Individual Enemy/Beast SubAgents whenever a new named/elite monster appears or a pack mob is 'Spotlight-Forked'
         (targeted for taming, grappling, organ harvesting, or 1-on-1 combat).
    Only invokes a separate cloud extraction pass when `enable_cloud_subagent_staging` is enabled
    and explicit recruitment/taming keywords appear in the player's action.
    """
    spawned_npcs: List[str] = []
    spawned_enemies: List[str] = []

    if not ai_cfg.get("enable_cloud_subagent_staging", False):
        return {"spawned_npcs": spawned_npcs, "spawned_enemies": spawned_enemies}

    existing_squad_names = {s.get("name", "").lower() for s in squad}
    existing_enemy_names = {e.get("name", "").lower() for e in world_state.get("enemy_subagents", [])}

    # Check if the player explicitly initiates recruitment, taming, or spotlighting
    combined = f"{action_text}\n{narrative_text}"
    trigger_keywords = ("rescued", "survivor", "npc", "recruit", "tame", "bond", "capture", "interrogate")
    if not any(k in action_text.lower() for k in trigger_keywords):
        return {"spawned_npcs": spawned_npcs, "spawned_enemies": spawned_enemies}

    if api_key and HAS_GENAI:
        try:
            client = genai.Client(api_key=api_key)
            prompt = (
                "Analyze this RPG turn narrative from Sector-07882 (Washington, NJ). "
                "Identify ONLY brand-new named NPCs/Survivors or brand-new Spotlight/Elite Enemies/Beasts "
                "that are NOT already in the existing roster.\n"
                f"Existing Allied Roster: {', '.join(list(existing_squad_names)[:30])}\n"
                f"Existing Enemy Roster: {', '.join(list(existing_enemy_names)[:15])}\n"
                f"Turn Text:\n{combined[:2500]}\n\n"
                "Return JSON object with keys:\n"
                "  'new_npcs': list of objects {'name', 'role', 'level', 'hp', 'stance', 'loadout'}\n"
                "  'new_enemies': list of objects {'name', 'tier', 'role', 'hp', 'dt', 'location', 'telegraph', 'harvestable_loot'}\n"
                "If none, return empty lists."
            )
            resp = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.1,
                    response_mime_type="application/json",
                    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
                ),
            )
            data = json.loads(resp.text or "{}")
            for npc in data.get("new_npcs", []) or []:
                n_name = str(npc.get("name", "")).strip()
                if n_name and n_name.lower() not in existing_squad_names:
                    squad.append(
                        {
                            "id": f"subagent_dyn_npc_{int(time.time() * 1000)}_{len(squad)}",
                            "unit_group": "Dynamically Encountered NPCs & Tamed Beasts",
                            "name": n_name,
                            "role": npc.get("role", "Sector-07882 Encountered Survivor"),
                            "level": int(npc.get("level", 3)),
                            "hp": npc.get("hp", "40/40 (DT 3)"),
                            "stance": npc.get("stance", "Tactical Overwatch"),
                            "loadout": npc.get("loadout", "Scavenged Route 57 Gear | Dynamic Individual SubAgent"),
                            "active": True,
                        }
                    )
                    existing_squad_names.add(n_name.lower())
                    spawned_npcs.append(n_name)

            for enm in data.get("new_enemies", []) or []:
                e_name = str(enm.get("name", "")).strip()
                if e_name and e_name.lower() not in existing_enemy_names:
                    world_state.setdefault("enemy_subagents", []).append(
                        {
                            "id": f"enemy_dyn_{int(time.time() * 1000)}",
                            "category": "Spotlight-Forked Individual Enemy/Beast SubAgent",
                            "tier": enm.get("tier", "Tier 2"),
                            "name": e_name,
                            "role": enm.get("role", "Sector-07882 Hostile Anomaly"),
                            "hp": enm.get("hp", "75/75"),
                            "dt": enm.get("dt", "DT: 5"),
                            "location": enm.get("location", world_state.get("current_location", "Sector-07882")),
                            "cooldowns": "Active",
                            "telegraph": enm.get("telegraph", "Locking onto Jarl Banki!"),
                            "harvestable_loot": enm.get("harvestable_loot", "1x Monster Ley-Core & Chitin Carapace"),
                            "active": True,
                        }
                    )
                    existing_enemy_names.add(e_name.lower())
                    spawned_enemies.append(e_name)
        except Exception:
            pass

    return {"spawned_npcs": spawned_npcs, "spawned_enemies": spawned_enemies}


def spawn_custom_individual_subagent(
    entity_type: str,
    name: str,
    role_or_species: str,
    tier_or_level: int,
    hp_str: str,
    dt_str: str,
    loadout_or_telegraph: str,
    squad: List[Dict[str, Any]],
    world_state: Dict[str, Any],
) -> str:
    """
    Allows 1-click manual or Spotlight-Forked creation of a Unique Individual SubAgent
    for ANY encountered NPC, Tamed Beast, or Spotlight Enemy.
    """
    clean_name = name.strip()
    if entity_type in ("NPC / Survivor (Allied Individual SubAgent)", "Tamed Beast / Familiar (Allied Individual SubAgent)"):
        grp = (
            "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)"
            if "Beast" in entity_type
            else "Dynamically Encountered NPCs & Tamed Beasts"
        )
        squad.append(
            {
                "id": f"subagent_custom_{int(time.time() * 1000)}",
                "unit_group": grp,
                "name": clean_name,
                "role": role_or_species.strip(),
                "level": int(tier_or_level),
                "hp": f"{hp_str} ({dt_str})",
                "stance": "Tactical Overwatch",
                "loadout": loadout_or_telegraph.strip(),
                "active": True,
            }
        )
        return f"Spawned Allied Individual SubAgent: {clean_name} ({grp})"
    else:
        world_state.setdefault("enemy_subagents", []).append(
            {
                "id": f"enemy_custom_{int(time.time() * 1000)}",
                "category": "Spotlight-Forked Individual Enemy/Beast SubAgent",
                "tier": f"Tier {tier_or_level}",
                "name": clean_name,
                "role": role_or_species.strip(),
                "hp": hp_str.strip(),
                "dt": dt_str.strip(),
                "location": world_state.get("current_location", "Route 31/57 Crossroads"),
                "cooldowns": "Ready",
                "telegraph": loadout_or_telegraph.strip(),
                "harvestable_loot": f"1x Tier-{tier_or_level} Ley-Core & Harvestable Anatomy",
                "active": True,
            }
        )
        return f"Spawned Individual Enemy/Beast SubAgent: {clean_name} (Tier {tier_or_level})"
