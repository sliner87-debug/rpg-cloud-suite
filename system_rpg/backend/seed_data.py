"""
Canonical [Cardinal System War] / [System] RPG Seed Data from Google Notebook (14ae8644-81d6-467c-b394-d196af32f80b).
Synchronized with the exact latest scene in `Forging Banki's Runic Banner` (2026-10-25 16:32:50):
  1. "jarl_banki_lv6_citadel": Latest Canonical Scene — 150 Feet South of the Route 31/57 Crossroads Relay Spire
     after the Double Frame-Skip Blink (`HP: 25/62 | STA: 134/167 | MP: 0/47 + 10/22 Ormundr Blood-MP | Strain: 10%`),
     facing 2x Tier-2 Crossroads Arc-Stalkers with a 20-ft High-Voltage Laser-Wire Tether while Big Mike, Julian,
     Officer Miller ("The Wall"), and Maya barrel up Belvidere Ave at 60 MPH in Mack Anthem #1 ("The Iron Chariot")!
  2. "banki_turn0_dollar_tree": Turn 0 Initialization at 401 Route 57 East Dollar Tree (2026-10-23 02:56:25)
  3. Complete 24 Elder Futhark Runic Registry & Active Faction Bindrunes (#1–#4)
"""

from typing import Any, Dict, List


ELDER_FUTHARK_REGISTRY: List[Dict[str, str]] = [
    {"number": "01", "glyph": "ᚠ", "name": "Fehu", "aett": "Freyr's Aett", "domain": "Mobile Wealth / Kinetic Force Transfer"},
    {"number": "02", "glyph": "ᚢ", "name": "Uruz", "aett": "Freyr's Aett", "domain": "Aurochs Vigor / Structural Carapace Density"},
    {"number": "03", "glyph": "ᚦ", "name": "Thurisaz", "aett": "Freyr's Aett", "domain": "Giant's Thorn / Reactive Piercing Shock"},
    {"number": "04", "glyph": "ᚨ", "name": "Ansuz", "aett": "Freyr's Aett", "domain": "Odin's Breath / System Telemetry & Galdr Link"},
    {"number": "05", "glyph": "ᚱ", "name": "Raidho", "aett": "Freyr's Aett", "domain": "Wagon Wheel / Ballistic & Spatial Vector Velocity"},
    {"number": "06", "glyph": "ᚲ", "name": "Kenaz", "aett": "Freyr's Aett", "domain": "Forge Torch / Thermal Plasma Ignition"},
    {"number": "07", "glyph": "ᚷ", "name": "Gebo", "aett": "Freyr's Aett", "domain": "Sacred Gift / Equal Symbiotic Family Exchange"},
    {"number": "08", "glyph": "ᚹ", "name": "Wunjo", "aett": "Freyr's Aett", "domain": "Clan Banner / Squad Morale & Harmony"},
    {"number": "09", "glyph": "ᚺ", "name": "Hagalaz", "aett": "Hagal's Aett", "domain": "Hailstone / Crystalline Armor Fracture"},
    {"number": "10", "glyph": "ᚾ", "name": "Nauthiz", "aett": "Hagal's Aett", "domain": "Need-Fire / Friction & Desperation Ward"},
    {"number": "11", "glyph": "ᛁ", "name": "Isa", "aett": "Hagal's Aett", "domain": "Glacial Ice / Niflheim Cryo-Stasis"},
    {"number": "12", "glyph": "ᛃ", "name": "Jera", "aett": "Hagal's Aett", "domain": "Harvest Cycle / Rebound Momentum Return"},
    {"number": "13", "glyph": "ᛇ", "name": "Eihwaz", "aett": "Hagal's Aett", "domain": "Yew World-Axis / Víðarr's Immovable Pillar"},
    {"number": "14", "glyph": "ᛈ", "name": "Perthro", "aett": "Hagal's Aett", "domain": "Dice Cup / Phase-Static Probability Shift"},
    {"number": "15", "glyph": "ᛉ", "name": "Algiz", "aett": "Hagal's Aett", "domain": "Elk-Sedge / Sovereign Deflective Shield"},
    {"number": "16", "glyph": "ᛋ", "name": "Sowilo", "aett": "Hagal's Aett", "domain": "Sun-Bolt / Arc-Light Purge"},
    {"number": "17", "glyph": "ᛏ", "name": "Tiwaz", "aett": "Tyr's Aett", "domain": "Tyr's Spear / True Armor-Piercing Vector"},
    {"number": "18", "glyph": "ᛒ", "name": "Berkano", "aett": "Tyr's Aett", "domain": "Birch Renewal / Cellular Hemostasis"},
    {"number": "19", "glyph": "ᛖ", "name": "Ehwaz", "aett": "Tyr's Aett", "domain": "Twin Steed / Fóstbræðralag Familiar Soul-Link"},
    {"number": "20", "glyph": "ᛗ", "name": "Mannaz", "aett": "Tyr's Aett", "domain": "Human Order / Tactical Neural Relay"},
    {"number": "21", "glyph": "ᛚ", "name": "Laguz", "aett": "Tyr's Aett", "domain": "Tidal Current / Hydraulic Blood-MP Flow"},
    {"number": "22", "glyph": "ᛜ", "name": "Ingwaz", "aett": "Tyr's Aett", "domain": "Seed Capacitor / Delayed Detonation Charge"},
    {"number": "23", "glyph": "ᛞ", "name": "Dagaz", "aett": "Tyr's Aett", "domain": "Twilight Flash / Frame-Skip Phase Blink"},
    {"number": "24", "glyph": "ᛟ", "name": "Othala", "aett": "Tyr's Aett", "domain": "Ancestral Estate / Slag-Citadel Sovereignty"},
]


def get_seed_campaigns() -> Dict[str, Dict[str, Any]]:
    """Returns the canonical campaign checkpoints ready for SQLite initialization."""
    return {
        "jarl_banki_lv6_citadel": _build_lv6_citadel_checkpoint(),
        "banki_turn0_dollar_tree": _build_turn0_dollar_tree_checkpoint(),
    }


def _build_lv6_citadel_checkpoint() -> Dict[str, Any]:
    character = {
        "name": "Brett Marrus // \"Jarl Banki\"",
        "title": "Sovereign Jarl of Sector-07882 (Sub-Node_Terra_07882_Prime) // Executive Producer",
        "level": 6,
        "xp_current": 1305,
        "xp_next": 1500,
        "archetype": "Meta-System Architect / Master Runesmith / Mythic Wyrm-Binder",
        "active_form": "HUMANOID_TECH_JARL",
        "attributes": {
            "STR": 12,
            "DEX": 14,
            "CON": 12,
            "INT": 18,
            "WIS": 10,
            "CHA": 12,
        },
        "hidden_values": {
            "Annexation_Origin_Flag": "ERR_CLERICAL_TYPO_9901",
            "Soul_Core_Density_Index": "84.6% [APEX-GRADE ANOMALY]",
            "Rival_OS_Threat_Priority": "CRITICAL [TARGET_LOCKED BY <Sy-ERR0R!>]",
            "Martyrs_Aegis_Progress": "2 / 3 Crucible Triggers",
            "Fafnirs_Apotheosis_Progress": "2 / 3 Crucible Triggers (-50% Hybrid Shift Strain)",
            "Kernel_Parse_Rate": "142% (Superhuman)",
            "Runic_Score_Add": "+10 Flat (Full WIS Score added to Runology)",
        },
        "resources": {
            "hp_current": 25,
            "hp_max": 62,
            "sta_current": 134,
            "sta_max": 167,
            "mp_current": 0,
            "mp_max": 47,
            "ormundr_blood_mp_current": 10,
            "ormundr_blood_mp_max": 22,
            "metabolic_strain_pct": 10,
        },
        "injuries": [
            "Blistered/Frost-Burned Palms (-1 Fine Aim until healed; Aegis-Injector ready in pouch)",
            "Spatial Displacement Nosebleed (from 500-Yard Double Frame-Skip Blink)",
            "Metabolic Graft Strain: 10% / 26% Safe Tolerance",
        ],
        "unspent_upgrades": {
            "attribute_points": 4,
            "skill_evolution_tokens": 1,
        },
        "broadcast": {
            "viewership_multiplier": 50.00,
            "bc_wallet": 12510,
            "ppv_royalty_pct": 85,
            "red_phone_tokens": 9,
            "red_phone_max": 10,
            "plot_hole_vouchers": 1,
            "temporal_stasis_available": True,
            "privacy_blackout_available": True,
            "sponsors": [
                {
                    "name": "Warlord Skarl (Valhalla-7 War-Syndicate)",
                    "disposition": "Ecstatic Blood-Brother Patron (First-Person Ride-Along Active)",
                    "active_wager": "Cheering the Crossroads Spire charge after paying out the 10,000 BC Rodeo Lineman Bomb + Tomahawk-Thunderbolt jackpot!",
                },
                {
                    "name": "Lady Vexia (The 9th Ring)",
                    "disposition": "Thrilled High-Roller VIP (First-Person Ride-Along Active)",
                    "active_wager": "Co-signed the VIP Mythic Engraving Token used to evolve Ormundr into the Ginnungagap Shadow-Wyrm; watching the Arc-Stalker clash!",
                },
                {
                    "name": "War-Skald Harek & Svartálfaheimr Trade Feed",
                    "disposition": "Syndication Partner (+250 BC/hr Passive Royalties)",
                    "active_wager": "Broadcasting the 16-suit Black-and-Green Faction Panoply & Mythic Arsenal showcase across the Orion Nebula.",
                },
            ],
        },
        "skills": [
            {"name": "Esoteric Norse Runology & Occult Lore", "rank": "Rank II (Adept, +19 Mod)", "rank_bonus": 5, "keywords": ["rune", "carve", "bindrune", "futhark", "inscribe", "galdr", "blink", "door"]},
            {"name": "Seiðr & Galdr Blood-Weaving", "rank": "Rank II (Adept, +20 Mod)", "rank_bonus": 5, "keywords": ["galdr", "seidr", "blot", "odin", "thor", "vidar", "freya", "tyr", "thurisaz", "kenaz", "isa"]},
            {"name": "Systems & Crafting Heuristics (Vector Prime)", "rank": "Rank II (Adept)", "rank_bonus": 4, "keywords": ["examine", "vector", "forge", "anvil", "analyze", "spire", "tether", "circuit", "charge"]},
            {"name": "Ballistic & Ranged Marksmanship", "rank": "Rank II (Adept, +4 Hit / -25% DT)", "rank_bonus": 4, "keywords": ["hel-typer", "typewriter", "shoot", "burst", "fire", "tommy", "drum", "aim"]},
            {"name": "Outdoors Craft & Bushcraft (Butcher's Eye)", "rank": "Rank II (Adept, -2 Enemy DT)", "rank_bonus": 4, "keywords": ["harvest", "butcher", "weak", "joint", "collar", "eye", "throat", "loot"]},
            {"name": "Professor's Rage & Pendulum/Jump Cleave", "rank": "Rank I (Custom Macros, +4 INT to Melee)", "rank_bonus": 4, "keywords": ["weaver-breaker", "twin fang", "hammer", "axe", "cleave", "smash", "slam", "rage", "pendulum"]},
            {"name": "Pack-Leader & Familiar Synchronization", "rank": "Rank I (+2 Hit/DT to All Familiars)", "rank_bonus": 3, "keywords": ["ormundr", "wyrm", "breath", "blink", "drake", "viper", "cubs", "pack"]},
            {"name": "Heavy Vehicle & Armored Convoy Ramming", "rank": "Rank I (+2 Ram / -50% Collision Dmg)", "rank_bonus": 3, "keywords": ["mack", "truck", "iron chariot", "ram", "bull-bar", "antler", "convoy", "big mike"]},
            {"name": "Kinetic Fulcrum Rip", "rank": "Rank I (+50% Rending / 0 DT)", "rank_bonus": 3, "keywords": ["rip", "wrench", "pry", "yank", "web", "tether", "lasso"]},
            {"name": "Fourth-Wall Crowd-Worker", "rank": "Rank II (Adept, 20% Kiosk Discount)", "rank_bonus": 4, "keywords": ["wager", "sponsor", "skarl", "vexia", "camera", "stream", "toast", "skal"]},
        ],
        "equipment": [
            {
                "name": "The Aesir Tech-Jarl Harness (Suit 1 — Level 5 Field-Grade +4)",
                "slot": "Armor / Reinforced Exo-Rig (8 Black & Green Stripes, Bronze/Indigo Trim, Blood-Red Bindrune #4)",
                "stats": "Base DT 5 (4 Armor Plate + 1 Ormundr Chitin; DT 6 w/ Squad; DT 7 in Dome) | 50% Caustic Acid Resistance | 30-ft Mechanical Wrist-Caster (Weaver-Silk)",
                "durability": "85/100",
            },
            {
                "name": "\"Hel-Typer\" // M1928A1 Glitch-Dynamo SMG (Level 5 Tech-Tuned +3)",
                "slot": "Primary Ranged (30/50 Drum Magazine | Standard Brass Feeder)",
                "stats": "1d8+3 Ballistic + 1d4 Spark-Discharge | <Calibrated Phase-Burst> (Bypasses 1 Enemy DT on Burst Fire; Range: 60 ft)",
                "durability": "90/100",
            },
            {
                "name": "\"Weaver-Breaker\" // Level 5 Arcane Field Pole-Hammer (+4)",
                "slot": "Primary Heavy Melee (-10% STA Cost | +5 Max MP | 10-ft Ground Vibrations)",
                "stats": "1d10+4 Crushing + 1d4 Arcane Shockwave (Bypasses 1 DT on Two-Handed Swing) | Rear Chitin-Beak: 1d6+3 Piercing + DC 12 Numbing Toxin",
                "durability": "92/100",
            },
            {
                "name": "\"Void-Stalker's Twin Fang\" // Level 5 Double-Bit Felling Axe (+4)",
                "slot": "Primary Cleaver / Thrown Double-Bit Felling Axe (Two-Bladed Heavy Axe — NOT a sword | -10% STA Cost | +1 Initiative | Reinforced Braided Lanyard)",
                "stats": "Twin Felling Axe Blades: 1d10+4 Slashing + 1d4 Static (Halts Light Regen) | Top Fang-Spike: 1d6+3 Piercing + DC 12 Neurotoxin",
                "durability": "88/100",
            },
            {
                "name": "Tactical Belt, Stims & Ordnance Cache (Level 5 Kit)",
                "slot": "Quick-Draw Rig & Drop-Leg Pouch",
                "stats": "1x Field Combat Auto-Injector (+12 HP/+20 STA/+5 MP) | 2x Military Breaching Charges (20 AoE Dmg) | 4.8kV Copper Whip-Cable | Bearded Tomahawk (65% Cond) | Runic Chisel (+1)",
                "durability": "85/100",
            },
            {
                "name": "Monster Core & Trophy Vault (Level 5 Stash)",
                "slot": "Pouch & Citadel Cache",
                "stats": "1x Level-3 Spire Relay Core | 1x Level-3 Stalker Core | 2x Low-Yield Glitch Shards | 2x Phase-Volt Coils | 8x Void-Static Flakes | Twin Reliquary Urn (Alan & Paul)",
                "durability": "100/100",
            },
        ],
        "bindrunes": [
            {
                "id": "Bindrune #1",
                "name": "Uruz + Algiz + Eihwaz + Isa (Víðarr's Immovable Carapace Ward)",
                "effect": "+4 Footing/Grapple Stability; 100% Immunity to Caustic Acid, Venom, & Thermal Splash.",
            },
            {
                "id": "Bindrune #2",
                "name": "Thurisaz + Kenaz + Tiwaz (Thor & Freya's Thermal-Lightning Strike)",
                "effect": "Channels +40,000V Mjölnir Grounding or Kenaz Plasma Tracers into weapons.",
            },
            {
                "id": "Bindrune #3",
                "name": "Ansuz + Raidho + Dagaz (Odin's Sight & Frame-Skip Spatial Vector)",
                "effect": "Reveals structural weak points/DT and powers Ormundr's Frame-Skip Phase-Blinks.",
            },
            {
                "id": "Bindrune #4",
                "name": "Tiwaz + Algiz + Gebo + Wunjo + Ansuz ('The Juggernaut War-Rig' Faction Emblem)",
                "effect": "Glittering Blood-Red emblem on Green Circle over 8 Black/Green stripes: +1 DT within 30 ft of allies, +2 vs. Fear/Lag, 120-ft Galdr Command Link, & 0%-Strain Ormundr Blood-MP.",
            },
        ],
    }

    world_state = {
        "campaign_id": "jarl_banki_lv6_citadel",
        "campaign_title": "Sector-07882: Route 31/57 Crossroads Relay Spire Assault (2026-10-25 16:32:50)",
        "current_zone": "Zone 3 — Route 31 / Route 57 Crossroads (150 Feet South of Relay Spire)",
        "current_location": "Belvidere Ave / Rt 31-57 Intersection Kill-Box (Mack #1 Closing 200 Yards Behind at 60 MPH)",
        "timestamp": "2026-10-25 16:32:50 EST",
        "atmosphere": "Glowing molten-glass Rail-Arc trench smoking down Belvidere Ave; cyan frost-crystals and crimson embers swirling around Banki & Ormundr 150 ft from the humming 40-ft <Sy-ERR0R!> Relay Spire.",
        "active_threat": "2x Level-3 [<Sy-ERR0R!> Crossroads Arc-Stalkers] (Alpha 18/40 HP, Beta 40/40 HP, DT 2, Speed 50 ft) charging 60 ft ahead in pincer formation with a 20-Foot Laser-Wire Tether ([Twin-Hound Clothesline]: 2d6+2 Slicing/Lightning + DC 12 Pin), while Big Mike, Julian, Officer Miller, & Maya barrel toward the intersection at 60 MPH in Mack Anthem #1 to crush the Level-3 Relay Spire (60/85 HP, DT 3)!",
        "encounter_rating": "Level 3 Equivalent",
        "zones": [
            {"id": "Zone 1", "name": "401 Route 57 East (Dollar Tree / CB Pet Market / Herbalist & Alchemist)", "status": "Cleared & Extracted via 53-Ft Trailer"},
            {"id": "Zone 2", "name": "2 Club House Dr (ShopRite Plaza & Walk-In Freezer Depot)", "status": "Cleared — 68 Survivors Rescued to Citadel"},
            {"id": "Zone 3A", "name": "100 Belvidere Ave (Tier-2.5 Slag-Bedrock Citadel Dome — DT 12)", "status": "Secured by 10x Veteran Raiders, Sal, Chief Rossi & 2x Ley-Turrets"},
            {"id": "Zone 3B", "name": "Route 31 / Route 57 Crossroads (<Sy-ERR0R!> Corrupted Broadcast Relay Spire)", "status": "ACTIVE BOSS ASSAULT (Level 3 Equivalent) — 150 Feet Out (Spire HP: 60/85, DT 3)"},
            {"id": "Zone 4", "name": "Shabbecong Creek & Morris Canal Subterranean Culverts", "status": "Anomalous Outflow Monitoring"},
            {"id": "Zone 5", "name": "Pohatcong Mountain Ridge Broadcast Overlook", "status": "High-Altitude Syndicate Relay Vector"},
        ],
    }

    squad = [
        # =====================================================================
        # CORE STRIKE VANGUARD & SYMBIOTE AT THE ROUTE 31/57 CROSSROADS (5 UNITS)
        # =====================================================================
        {
            "id": "subagent_ormundr",
            "unit_group": "Crossroads Assault Strike Force",
            "name": "Ormundr (\"The Ginnungagap Shadow-Wyrm\")",
            "role": "Tier-2.5 Mythic Chimeric Wyrm-Drake (Nidhogg & Frostfire Aspect)",
            "level": 6,
            "hp": "95/95 (Scale DT 8)",
            "stance": "Symbiotic Vanguard",
            "loadout": "10/22 Reserve Blood-MP | [Ginnungagap Thermal-Shock Breath: 4d8+6 Fire/Cold + 3d6 Shatter] | [Frame-Skip Blink] | +2 Passive DT to Banki | Old Norse Galdr Link",
            "active": True,
        },
        {
            "id": "subagent_miller",
            "unit_group": "Crossroads Assault Strike Force",
            "name": "Officer Miller (\"The Wall\" — Vanguard Shield-Sergeant)",
            "role": "Core Vanguard Guardian (Washington Borough PD Sergeant)",
            "level": 5,
            "hp": "64/64 (Armor DT 8 / Shield DT 9)",
            "stance": "Anvil Guard (Left Flank)",
            "loadout": "Suit 2: 'Jötunn-Breaker Aegis Plate & Tower Shield' (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4, DT 9 / 120 HP Bear-Claw Shield, 2d8+4 Seismic Bash) | Remington 870 12ga | Glock 22 — On Mack #1 Running Board!",
            "active": True,
        },
        {
            "id": "subagent_julian",
            "unit_group": "Crossroads Assault Strike Force",
            "name": "Julian Karrick (\"Heavy Striker\" & Frilled Voltaic Drake)",
            "role": "Core Vanguard Heavy Ordnance Breacher (Age 21)",
            "level": 5,
            "hp": "78/78 (Armor DT 8)",
            "stance": "All-Out Assault",
            "loadout": "Suit 3: 'Voltaic Vanguard Assault Plate' (+1 DEX, +10 ft Speed, 60-ft Python Thermal Visor, Blood-Red Bindrune #4) | Valhalla-7 'Fenrir-Breaker' 40mm Rotary Grenade Launcher (3/6 Thermobaric) | Bonded Frilled Voltaic Drake — Aiming out Mack #1 Window!",
            "active": True,
        },
        {
            "id": "subagent_maya",
            "unit_group": "Crossroads Assault Strike Force",
            "name": "Maya Lin-Vance (\"Scout & Surgeon\" & Viridian Shadow-Viper)",
            "role": "Core Vanguard Recon, Trauma Surgeon & Beast-Handler (Age 22)",
            "level": 5,
            "hp": "50/50 (Weightless DT 7 / +6 Stealth)",
            "stance": "Tactical Overwatch",
            "loadout": "Suit 4: 'Viridian Shadow-Weave Carapace' (Weightless DT 7, Red-Fox Cloak, Blood-Red Bindrune #4) | Tier-2 Serrated Stag-Mandible Cleaver (2d8+3, ignores 2 DT) | 1x Viridian Neuro-Acid Vial | 8x Panacea Auto-Injectors | Bonded Viridian Shadow-Viper — On Mack #1!",
            "active": True,
        },
        {
            "id": "subagent_raider_01_big_mike",
            "unit_group": "Crossroads Assault Strike Force",
            "name": "Veteran Raider #1: Big Mike (Lead CDL War-Driver // Mack Anthem #1)",
            "role": "Heavy-Haul Siege Driver — 'The Iron Chariot' (50,000V Stag Antler Arc-Ram)",
            "level": 5,
            "hp": "58/58 (Panoply DT 5+1 | Mack Hull 100%)",
            "stance": "All-Out Assault",
            "loadout": "20-Ton Mack Anthem Day-Cab #1 w/ Welded 12-Point Porcelain & Transformer Stag Antler Bull-Bar | Veteran Raider Brigandine #1 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | [Heavy Vehicle Ramming — Rank I] | Silver-Edged Breaching War-Pick (2d6+2) — 200 yds south, charging at 60 MPH!",
            "active": True,
        },
        # =====================================================================
        # INDIVIDUAL VETERAN RAIDERS #2–#12 (CONVOY & CITADEL SALLY-PORT VANGUARD)
        # =====================================================================
        {
            "id": "subagent_raider_02_sal",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #2: Sal (Second CDL War-Driver // Mack Anthem #2)",
            "role": "Armored Convoy Commander — 'The Slag-Hauler' & 53-Ft Great Dane Trailer",
            "level": 4,
            "hp": "54/54 (Panoply DT 5+1 | Mack Hull 100%)",
            "stance": "Choke-Point Suppression",
            "loadout": "20-Ton Mack Anthem Day-Cab #2 coupled to 53-Ft Dollar Tree Supply Trailer & 40,000-lb ShopRite Butcher Reefer | Veteran Raider Brigandine #2 (8 Black/Green Stripes, Blood-Red Bindrune #4) | [Heavy Vehicle Ramming — Rank I] | Silver-Edged Breaching War-Pick (2d6+2)",
            "active": True,
        },
        {
            "id": "subagent_raider_03_mac",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #3: Marcus \"Mac\" Vance (Sally-Port Point Halberdier)",
            "role": "Former ShopRite Butcher-Dock Foreman // Phalanx Point-Man",
            "level": 4,
            "hp": "52/52 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Anvil Guard (Left Flank)",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #3 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Monitor-Talon Breaching Halberd (2d6+2 Piercing/Cleaving, ignores 2 DT) | Meat-Locker Cleaver Backup",
            "active": True,
        },
        {
            "id": "subagent_raider_04_rey",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #4: Carlos \"Rey\" Reyes (Hydraulic Hook-Halberdier)",
            "role": "Wakefern Forklift & Heavy Rigging Specialist // Armor-Snare Breacher",
            "level": 4,
            "hp": "50/50 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Choke-Point Suppression",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #4 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Lynx-Talon Breaching War-Pick (2d6+2) | High-Tension Steel Tow-Chain & Ratchet Snare",
            "active": True,
        },
        {
            "id": "subagent_raider_05_torch",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #5: Tommy \"Torch\" Kowalski (Combat Welder & Halberdier)",
            "role": "Warren Plaza Stock-Crew Welder // Bull-Bar Fabricator & Transformer Guard",
            "level": 4,
            "hp": "49/49 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Choke-Point Suppression",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #5 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Septic-Fang Breaching Halberd (2d6+2 + Bio-Acid Edge) | Portable Oxy-Acetylene Torch & Magnesium Road-Flares",
            "active": True,
        },
        {
            "id": "subagent_raider_06_elena",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #6: Elena Rostova (Right-Flank Shock Halberdier)",
            "role": "ShopRite Night-Shift Freight Lead // Fast-Reaction Flank Interceptor",
            "level": 4,
            "hp": "48/48 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Tactical Overwatch",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #6 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Monitor-Talon Breaching Halberd (2d6+2) | Reinforced Dock-Plate Buckler",
            "active": True,
        },
        {
            "id": "subagent_raider_07_dtrain",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #7: Devon \"D-Train\" Brooks (Heavy War-Pick Linebacker)",
            "role": "Receiving Dock Unloader // Heavy Gate-Pillar Anchor",
            "level": 4,
            "hp": "55/55 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Anvil Guard (Left Flank)",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #7 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Septic-Fang Breaching War-Pick (2d6+2) | Steel Pallet-Guard Forearm Bracer",
            "active": True,
        },
        {
            "id": "subagent_raider_08_bree",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #8: Brianna \"Bree\" Gallagher (Turret Spotter & Halberdier)",
            "role": "Hardware & Garden Center Loader // Rooftop Ley-Turret Rangefinder",
            "level": 4,
            "hp": "46/46 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Tactical Overwatch",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #8 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Lynx-Talon Breaching Halberd (2d6+2) | Laser Rangefinder & Municipal Walkie-Talkie",
            "active": True,
        },
        {
            "id": "subagent_raider_09_hector",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #9: Hector Morales (Conduit Engineer & War-Pick)",
            "role": "Cold-Chain Reefer Mechanic // Porcelain-Bell Grounding & Generator Tech",
            "level": 4,
            "hp": "50/50 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Choke-Point Suppression",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #9 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Monitor-Talon Breaching War-Pick (2d6+2) | Insulated Porcelain-Bell Grounding Clamps & Lineman Gloves",
            "active": True,
        },
        {
            "id": "subagent_raider_10_hammer",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #10: Hannah \"Hammer\" Lindqvist (Phalanx Shield-Wall Anchor)",
            "role": "Warehouse Pallet-Jack Operator // Center-Line Halberdier",
            "level": 4,
            "hp": "51/51 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Anvil Guard (Left Flank)",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #10 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Septic-Fang Breaching Halberd (2d6+2) | Heavy Steel Pry-Bar",
            "active": True,
        },
        {
            "id": "subagent_raider_11_ironhead",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #11: Ray \"Ironhead\" Castellano (DPW Pickup Driver & Rear-Guard)",
            "role": "Municipal DPW Pickup Driver // Rapid-Response Utility Truck & War-Pick",
            "level": 4,
            "hp": "52/52 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Choke-Point Suppression",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #11 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Lynx-Talon Breaching War-Pick (2d6+2) | Municipal DPW Heavy Pickup Truck Keys",
            "active": True,
        },
        {
            "id": "subagent_raider_12_tara",
            "unit_group": "Veteran Raider Vanguard (Individual Panoply #2–#12)",
            "name": "Veteran Raider #12: Tara Chen (Alchemical Vat Loader & Grenadier)",
            "role": "Herbalist & Alchemist Extraction Loader // Ethanol Incendiary & Med-Runner",
            "level": 4,
            "hp": "47/47 (Panoply DT 5 + 1 Bindrune #4 Synergy)",
            "stance": "Medic & Extraction",
            "loadout": "Veteran Raider Brigandine & Visored Half-Helm #12 (8 Black/Green Stripes, Silver Trim, Blood-Red Bindrune #4) | Monitor-Talon Breaching Halberd (2d6+2) | 3x 190-Proof Alchemical Ethanol Molotovs & Trauma Dressings",
            "active": True,
        },
        # =====================================================================
        # INDIVIDUAL RESCUED TRUCK DRIVERS & 100 BELVIDERE CITADEL GARRISON (6 UNITS)
        # =====================================================================
        {
            "id": "subagent_driver_dave",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Dave (Rescued Peterbilt Long-Haul Teamster — Route 31/57 Survivor)",
            "role": "Veteran Commercial Truck Driver // AWD Nissan Rogue SV & Motor-Pool Reserve",
            "level": 3,
            "hp": "42/42 (Leather & Scrap Vest DT 3)",
            "stance": "Tactical Overwatch",
            "loadout": "2018 Gun-Metal Grey AWD Nissan Rogue SV (Staged at Sally-Port) | Heavy Tire-Thumper & Lug-Wrench | CB Radio Channel 19 Relay to Big Mike & Sal",
            "active": True,
        },
        {
            "id": "subagent_driver_kenny",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Kenny (Rescued Peterbilt Co-Driver — Route 31/57 Overpass Survivor)",
            "role": "Junior Commercial Co-Driver // Convoy Fuel-Transfer & Diesel Generator Tech",
            "level": 3,
            "hp": "38/38 (Healed Collarbone / Work Vest DT 3)",
            "stance": "Medic & Extraction",
            "loadout": "Diesel Siphon & Emergency Fuel-Transfer Rig | Town Hall Courtyard Spotlight Controls | Spare 12-Gauge Ammo Bandolier",
            "active": True,
        },
        {
            "id": "subagent_chief_rossi",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Police Chief Tom Rossi (Washington Borough PD Commander)",
            "role": "100 Belvidere Ave Citadel EOC Commander & Rooftop Ley-Turret Director",
            "level": 4,
            "hp": "48/48 (PD Kevlar DT 4 | Citadel Dome DT 12)",
            "stance": "Choke-Point Suppression",
            "loadout": "2x Tier-1 Boar-Hound Monster Cores (Gifted by Banki) | Direct Fire-Control for 2x Automated Rooftop Ley-Turrets | Patrol AR-15 Carbine & Borough Police Dispatch Console",
            "active": True,
        },
        {
            "id": "subagent_officer_danbury",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Officer Danbury (Washington Borough PD Patrolman)",
            "role": "Citadel Interior Security & Auditorium Safe-Zone Warden",
            "level": 3,
            "hp": "44/44 (PD Kevlar DT 4)",
            "stance": "Anvil Guard (Left Flank)",
            "loadout": "Glock 22 (.40 S&W) & Riot Baton | 2x Tamed Tier-1 Arcane-Flux Black Bear Cubs (Courtyard Patrol) | Guarding 68 Rescued ShopRite Civilians",
            "active": True,
        },
        {
            "id": "subagent_sarah_miller",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Pharmacist Sarah Miller (Town Hall Med-Matrix & Alchemical Lead)",
            "role": "Chief Triage Pharmacist (Officer Miller's Sister) & Inner-Circle Caretaker",
            "level": 3,
            "hp": "36/36 (Citadel Sanctuary Ward)",
            "stance": "Medic & Extraction",
            "loadout": "Town Hall Med-Matrix (+5 HP/hr Aura) | ShopRite Pharmacy Narcotics/Antibiotics Vault | 1,500+ Gal Herbalist & Alchemist Tincture Stocks | Caring for Amanda Howey, Nathaniel (6), Alarah (5), Jessica & Robert Karrick",
            "active": True,
        },
        {
            "id": "subagent_keith",
            "unit_group": "Rescued Truckers & Citadel Garrison",
            "name": "Keith (Dollar Tree Coworker & Safe-Zone Quartermaster)",
            "role": "Burgundy Dodge Grand Caravan Driver & Family Sanctuary Escort",
            "level": 3,
            "hp": "40/40 (Reinforced Work Jacket DT 3)",
            "stance": "Medic & Extraction",
            "loadout": "2014 Burgundy Dodge Grand Caravan | Dollar Tree & ShopRite Ration Inventory Ledger | Personal Bodyguard for Amanda, Nathaniel & Alarah inside the 2nd-Floor Council Chambers",
            "active": True,
        },
    ]

    initial_turns = [
        {
            "turn_index": 1,
            "timestamp": "2026-10-24 20:02:18 EST",
            "player_action": "[System: Resume the Galaxy.] Initiate the 5-Minute Live Televised Forging of the 3 Mythic Weapons ('Hel-Typer', 'Weaver-Breaker', 'Void-Stalker's Twin Fang') and the 16 Black-and-Green Faction Panoplies emblazoned with Blood-Red Bindrune #4!",
            "kernel_block": (
                "[KERNEL TELEMETRY]\n"
                "• Attempted Action: Terminate Selective Temporal Stasis + Execute 05:00 Live Masterwork Synthesis (3x Mythic Weapons + 16x Faction Panoply Sets: 1x Aesir Tech-Jarl Harness, 3x Core Vanguard Lieutenant Sets for Miller/Julian/Maya, 12x Veteran Raider Brigandines & Breaching War-Picks for Big Mike, Sal & 10 Loaders)\n"
                "• Resolution Math: d20(19) + 4 (INT 18) + 4 (Vector Prime Rank II) + 3 (Esoteric Norse Runology Rank II) + 2 (Runic Etching Chisel) + 1 (Ormundr Conduit) = 33 vs. Masterwork DC 24\n"
                "• Outcome Tier: [CLEAN SUCCESS] (Margin: +9)\n"
                "• SYSTEM WAR-TITHE: <ERR_LETHALITY_SPIKE // 16x_BINDRUNE_4_BLACK_AND_GREEN_PANOPLIES_ONLINE>"
            ),
            "announcer_block": (
                "«BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882»\n"
                "\"AND WE ARE LIVE FROM THE COURTYARD OF SECTOR-07882! Five minutes on the board, a two-ton Dwarven Forge roaring like a blue star, and Jarl Banki swinging that runesmith hammer like Thor himself just clocked in for a double shift in New Jersey! Watch him stamp his brand-new blood-red Bind-Rune #4 across sixteen suits of black-and-green Viking battle armor for Officer Miller, Julian, Maya, Big Mike, Sal, and the ten Veteran Raiders!\""
            ),
            "narrative_block": (
                "The Dvergr Hydraulic Armor-Press opens in a cloud of ionized steam, sliding out the sixteen completed armor racks: twelve [Veteran Raider Brigandine Rigs (DT: 5)] and twelve [Silver-Edged Breaching War-Picks (2d6+2)] for Big Mike, Sal, and the 10 Volunteer Loaders—each chest-plate layered in eight alternating horizontal bands of matte raven-black and Yggdrasil hunter-green, trimmed in polished silver, with Bindrune #4 blazing in glittering blood-red inside a central green circle.\n\n"
                "Alongside them gleam the three [Core Vanguard Elite Panoplies] for Officer Miller ('Jötunn-Breaker Aegis Plate & Tower Shield' — Armor DT 8 / Bear-Claw Tower Shield DT 9), Julian Karrick ('Voltaic Vanguard Assault Plate' — DT 8 / Thermal Visor / 40mm Grenade Launcher), and Maya Lin-Vance ('Viridian Shadow-Weave Carapace' — Weightless DT 7 / +6 Stealth / Serrated Mandible Cleaver), while you strap on the royal Gold-and-Indigo trimmed [Aesir Tech-Jarl Harness] and hoist ['Hel-Typer'], ['Weaver-Breaker'], and ['Void-Stalker's Twin Fang']."
            ),
            "hud_block": (
                "[SYSTEM HUD]\n"
                "• HP: 94% (51/54) | STAMINA: 80% (126/157) | MANA: 34% (14/41) [+12/12 Ormundr Blood-MP]\n"
                "• ACTIVE INJURIES & STRAIN: None | Runic Metabolic Strain: 0%\n"
                "• FACTION FORCE: 16/16 Black-and-Green Bindrune #4 Panoplies Active (+1 Squad DT, +2 vs. Lag, 120-ft Command Link)"
            ),
            "model_used": "canonical-notebook-forging",
            "tokens_used": 1650,
        },
        {
            "turn_index": 2,
            "timestamp": "2026-10-25 14:21:26 EST",
            "player_action": "\"This is for you Bud\" — Crush 1x Tier-2 Corrupted Glitch-Core + 3x Tier-1 Cryogenic Freon Ley-Cores + 1x VIP High-Roller Mythic Engraving Token and weave the Runic Threads into Ormundr after the Level-6 Rodeo Lineman Bomb & 'SKÁL!' Canteen Toast!",
            "kernel_block": (
                "[KERNEL TELEMETRY]\n"
                "• Attempted Action: Dual-Core Chimeric Catalysis (Glitch-Hunter Path + Frostfire Paradox Path + VIP High-Roller Mythic Engraving Token) & Runic-Thread Infusion into [Ormundr]\n"
                "• Resolution Math: d20(18) + 19 (Esoteric Norse Runology Rank II) + 4 (Vector Prime Rank II) + 1 (Ormundr Conduit) = 42 vs. Chimeric Paradox DC 26\n"
                "• Outcome Tier: [COSTLY SUCCESS] (Margin: +16 // Paradoxical Frost-Burn & Static Backlash: -6 HP, -10 MP, -15 STA)\n"
                "• SYSTEM WAR-TITHE: <ERR_CHIMERA_COMPILATION // ORMUNDR_EVOLVED_TO_TIER_2.5_GINNUNGAGAP_SHADOW_WYRM>"
            ),
            "announcer_block": (
                "«BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882»\n"
                "\"HE DIDN'T PICK ONE PATH—HE SMASHED THE GLITCH-HUNTER AND THE FROSTFIRE PARADOX TOGETHER WITH THE TEN-THOUSAND-CREDIT VIP TOKEN! That’s not a pet snake anymore, galaxy—that’s a six-foot, winged Nidhogg Rime-Pyre Shadow-Drake wrapped around his shoulders! And timing could NOT be tighter, because up at the Route 31/57 crossroads, that Relay Spire just finished charging its Rail-Arc Cannon and fired a beam the size of a subway train straight down Belvidere Avenue!\""
            ),
            "narrative_block": (
                "Coiled around your left arm, Ormundr arches his spine as his mass triples—lengthening into a six-foot, winged Nordic Wyrm-Drake (Amphiptere) whose obsidian scales are veined with molten crimson magma on his left flank, glowing cyan glacier-rime on his right flank, and flickering violet phase-static along his leathery pinions (HP: 95/95 | Scale DT: 8 | Reserve Blood-MP: 22/22 | Unlocks [Frame-Skip Blink] & [Ginnungagap Thermal-Shock Breath]).\n\n"
                "« Ice to freeze the iron... Fire to crack the stone... and the Void-Step to walk between the lightning. Look North, Blood-Brother—the tower strikes! »\n\n"
                "Up at the Route 31 / Route 57 Crossroads (0.7 miles North), the wounded [<Sy-ERR0R!> Corrupted Broadcast Relay Spire] (HP: 145/200) discharges its Mach-4 [Overclocked Line-of-Sight Rail-Arc Beam] straight down the center of Belvidere Avenue at you and Mack Anthem #1 ('The Iron Chariot')!"
            ),
            "hud_block": (
                "[SYSTEM HUD]\n"
                "• HP: 48% (30/62) | STAMINA: 91% (152/167) | MANA: 17% (8/47) [+22/22 FULL Ormundr Blood-MP]\n"
                "• BONDED SYMBIOTE: Ormundr — Tier-2.5 Ginnungagap Shadow-Wyrm (HP: 95/95 | DT: 8 | Grants +2 DT -> Base DT 10)\n"
                "• VIEWERSHIP & WALLET: 50.00x (Sector Cap) | 12,510 BC"
            ),
            "model_used": "canonical-notebook-ormundr-evo",
            "tokens_used": 1820,
        },
        {
            "turn_index": 3,
            "timestamp": "2026-10-25 16:32:50 EST",
            "player_action": "Option A: Trigger Ormundr's [Frame-Skip Blink #1] on me and Mack Anthem #1 to sidestep the Rail-Arc Beam, then push Ormundr's ability a second time ([Frame-Skip Blink #2]) to phase-hop us 500 yards straight up Belvidere Ave toward the Crossroads Relay Spire to Annihilate!",
            "kernel_block": (
                "[KERNEL TELEMETRY]\n"
                "• Attempted Action: Execute Symbiotic Reaction [Frame-Skip Blink #1] (0 MP -> Phase Player + Mack Anthem #1 'The Iron Chariot' w/ Big Mike, Julian, Officer Miller, & Maya 15 ft East out of Rail-Arc Beam Corridor) + Overclocked Cooldown Bypass [Frame-Skip Blink #2] (-12 Ormundr Reserve Blood-MP, -8 Player MP, -5 HP Spatial Shear -> Sequential 500-Yard Phase-Hop North up Belvidere Ave toward Crossroads Spire)\n"
                "• Resolution Math: d20(17) + 19 (Runology Rank II) + 2 (Pack-Leader Sync) = 38 vs. Spatial Overclock DC 24\n"
                "• Outcome Tier: [COSTLY SUCCESS] (Margin: +14 // Rail-Arc Evaded & 500-Yard Forward Teleport Executed; Spatial Displacement Trauma: -5 HP, -18 STA, +10% Metabolic Strain)\n"
                "• SYSTEM WAR-TITHE: <ERR_SPATIAL_BREACH // HOST_150_FEET_FROM_CROSSROADS_SPIRE // 2x_ARC_STALKERS_INTERCEPTING>"
            ),
            "announcer_block": (
                "«BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882»\n"
                "\"WHAT JUST HAPPENED TO THE CAMERA FEED?! The Relay Spire fired a Mach-Four bolt of pure deletion straight down Belvidere Avenue, and right before impact, Jarl Banki slaps the fender of a twenty-ton Mack semi-truck and PHASES THE ENTIRE RIG FIFTEEN FEET SIDEWAYS THROUGH SOLID REALITY! The beam vaporizes a fire hydrant and a mailbox behind them without scratching the paint! And does Banki wait for the cooldown?! HELL NO! He forces Ormundr to rip a SECOND hole through the fabric of space-time before the first one even closes—burning blood and essence to skip half a mile up the road in two jagged, bone-rattling phase-jumps! Look out, Crossroads Spire—he’s fifty yards from your front porch, and Big Mike is flooring the Mack right behind him!\""
            ),
            "narrative_block": (
                "1. BLINK #1 — THE TWENTY-TON SIDESTEP (0 MP REACTION):\n"
                "As the blinding five-foot-wide cylinder of violet-white rail-lightning hurtles down Belvidere Avenue at Mach 4, your blistered right hand slams flat against the steel front fender of Mack Anthem #1 ('The Iron Chariot'). Ormundr's six-foot frost-and-ember wings flare wide across your back, wrapping you, Big Mike, Julian, Officer Miller, Maya, and the entire roaring eighteen-wheeler in violet phase-static and Niflheim mist. VWHOOOOMP-SKIP! You and the twenty-ton rig re-materialize 15 feet to the right in the clear northbound lane (0 Damage Taken) as the Rail-Arc Beam digs a glowing trench of molten glass where you just stood! Inside the cab, Big Mike lets out a wild trucker's war-whoop and stomps the accelerator to the floorboards, the turbo-diesel roaring as the Mack's Twelve-Point Stag Antler Bull-Bar charges north at 55–60 MPH!\n\n"
                "2. BLINK #2 — FORCING THE COOLDOWN OVERCLOCK (THE 500-YARD SHORTCUT):\n"
                "Refusing to wait two turns for the spatial membrane to stabilize, you and Ormundr dump 12 of Ormundr's 22 Reserve Blood-MP (22 -> 10/22) and all 8 of your Active Essence (8 -> 0/47 MP) into the ᚱ (Raidho) and ᛞ (Dagaz) runes on your palms! Blood bursts from your nose and ears (-5 True Spatial Shear -> HP: 25/62 | -18 STA -> 134/167 | Metabolic Strain: 10%/26%) as you skip three times up Belvidere Avenue in a shower of cyan frost-crystals and crimson embers—skidding to a halt at the southern edge of the Route 31 / Route 57 Crossroads, just 150 feet (50 yards) south of the [<Sy-ERR0R!> Corrupted Broadcast Relay Spire] (HP: 145/200 | Base Girder DT: 8 | Rail-Arc Beam on 2-Turn Cooldown)!\n\n"
                "⚠️ [THE CROSSROADS KILL-BOX — 1-TURN TELEGRAPH (150 FEET OUT)]:\n"
                "• IMMEDIATE INTERCEPTORS (60 Feet Ahead): Two [<Sy-ERR0R!> Crossroads Arc-Stalkers — Tier 2 Vanguard Guards] (HP: 90/90 each | Insulated Copper-Chitin DT: 6 | Speed: 60 ft/turn) leap down from the Spire's lower transformer cross-beams and sprint toward you in a pincer formation—stretching a 20-Foot High-Voltage Laser-Wire Tether taut between their collars ([Twin-Hound Clothesline & Pin]: 4d8 Slicing/Lightning Damage + Pin next turn unless you cut/shoot the tether, web-yank one into the other, leap/fly over the wire, or smash one off-course)!\n"
                "• YOUR REINFORCEMENTS (200 Yards Behind — Closing at 60 MPH!): Big Mike is barreling straight toward the intersection in Mack Anthem #1 (with Julian aiming the 40mm Rotary Grenade Launcher out the window and Officer Miller & Maya on the running boards)—ready to slam into the crossroads next turn!"
            ),
            "hud_block": (
                "[SYSTEM HUD]\n"
                "• HP: 40% (25/62) | STAMINA: 80% (134/167) | MANA: 0% (0/47 [Essence Depleted: -1 Spellcasting] + [10/22 Ormundr Reserve Blood-MP])\n"
                "• BONDED SYMBIOTE: Ormundr — Tier-2.5 Ginnungagap Shadow-Wyrm (HP: 95/95 | Scale DT: 8 | Grants +2 DT -> Base DT 10 | [Ginnungagap Thermal-Shock Breath] Ready!)\n"
                "• ACTIVE INJURIES & STRAIN: Blistered/Frost-Burned Palms (-1 Fine Aim), Spatial Nosebleed | Metabolic Graft Strain: 10% / 26%\n"
                "• UNSPENT UPGRADES: +4 Unspent Attribute Points | 1x Lv.6 Skill Evolution Token\n"
                "• VIEWERSHIP & WALLET: 50.00x (Sector Cap) | 12,510 BC (85% Executive Producer Cut)"
            ),
            "model_used": "canonical-notebook-latest-scene-2026-10-25-16:32:50",
            "tokens_used": 2140,
        },
    ]

    return {
        "campaign_id": "jarl_banki_lv6_citadel",
        "title": "Jarl Banki — Lv.6 Crossroads Relay Spire Assault (Latest Scene: 2026-10-25 16:32:50)",
        "character": character,
        "world_state": world_state,
        "squad": squad,
        "turns": initial_turns,
    }


def _build_turn0_dollar_tree_checkpoint() -> Dict[str, Any]:
    character = {
        "name": "Brett Marrus // \"Banki\"",
        "title": "Unregistered Survivor — Sector-07882",
        "level": 1,
        "xp_current": 0,
        "xp_next": 100,
        "archetype": "Awakened Runic Improviser",
        "active_form": "HUMANOID_TECH_JARL",
        "attributes": {
            "STR": 11,
            "DEX": 13,
            "CON": 11,
            "INT": 15,
            "WIS": 10,
            "CHA": 11,
        },
        "resources": {
            "hp_current": 28,
            "hp_max": 28,
            "sta_current": 100,
            "sta_max": 100,
            "mp_current": 25,
            "mp_max": 25,
            "ormundr_blood_mp_current": 0,
            "ormundr_blood_mp_max": 10,
            "metabolic_strain_pct": 0,
        },
        "injuries": [],
        "unspent_upgrades": {
            "attribute_points": 0,
            "skill_evolution_tokens": 0,
        },
        "broadcast": {
            "viewership_multiplier": 1.00,
            "bc_wallet": 0,
            "ppv_royalty_pct": 0,
            "red_phone_tokens": 0,
            "red_phone_max": 10,
            "plot_hole_vouchers": 0,
            "temporal_stasis_available": False,
            "privacy_blackout_available": False,
            "sponsors": [
                {
                    "name": "Warlord Skarl (Valhalla-7 Arena)",
                    "disposition": "Channel Surfing / Watching First Blood",
                    "active_wager": "+100 BC if Survivor #07882-B kills the Lv.2 Rift-Crawler using hardware aisle tools.",
                }
            ],
        },
        "skills": [
            {"name": "Runic Engraving (Novice)", "rank": "Rank I", "rank_bonus": 2, "keywords": ["rune", "carve", "futhark", "etch"]},
            {"name": "Improvised Brawl & Hardware Weapons", "rank": "Rank I", "rank_bonus": 2, "keywords": ["hammer", "prybar", "strike", "smash", "swing", "dodge"]},
        ],
        "equipment": [
            {
                "name": "All-Steel Bec-de-Corbin Warhammer & Double-Bit Woodsman's Axe",
                "slot": "Primary Melee (Route 57 Hardware Cache)",
                "stats": "1d10+1 Armor-Breaching (Ignores 50% Tier-1 DT)",
                "durability": "100/100",
            },
            {
                "name": "AWS Tactical MOLLE Belt & Heavy Work Jacket",
                "slot": "Armor / Webbing",
                "stats": "DT 2 vs Bite/Slash | S&W H.R.T. Spear-Point Knife",
                "durability": "100/100",
            },
        ],
        "bindrunes": [],
    }

    world_state = {
        "campaign_id": "banki_turn0_dollar_tree",
        "campaign_title": "Sector-07882: Turn 0 Dollar Tree Initialization (Lv.1 Start)",
        "current_zone": "Zone 1 — 401 Route 57 East (Washington, NJ)",
        "current_location": "Dollar Tree — Aisle 4 (Hardware & Receiving Stockroom)",
        "timestamp": "2026-10-23 02:56:25 EST",
        "atmosphere": "Flickering fluorescent tubes humming with crimson System initialization static; shattered acoustic ceiling tiles.",
        "active_threat": "1x Level 2 Chitin Rift-Crawler (HP 22/22, DT 3) dropping from the HVAC duct onto the pegboard tool rack 8 feet away!",
        "zones": [
            {"id": "Zone 1", "name": "401 Route 57 East (Dollar Tree / CB Pet Market / Herbalist & Alchemist)", "status": "ACTIVE — Tutorial Initialization"},
            {"id": "Zone 2", "name": "2 Club House Dr (ShopRite Plaza)", "status": "Unknown / Smoke Rising"},
            {"id": "Zone 3", "name": "Rt 57/31 Crossroads & 100 Belvidere Ave", "status": "Unknown / Sirens Wailing"},
            {"id": "Zone 4", "name": "Shabbecong Creek & Morris Canal", "status": "Unexplored"},
            {"id": "Zone 5", "name": "Pohatcong Mountain Ridge", "status": "Unexplored"},
        ],
    }

    squad: List[Dict[str, Any]] = []

    initial_turns = [
        {
            "turn_index": 1,
            "timestamp": "2026-10-23 02:56:25 EST",
            "player_action": "[SYSTEM INITIALIZATION: EARTH SEASON 1 — SECTOR-07882 (WASHINGTON, NJ)]",
            "kernel_block": (
                "[KERNEL TELEMETRY]\n"
                "• Attempted Action: Planetary Formatting & Survivor Soul-Core Registration (401 Route 57 East)\n"
                "• Resolution Math: d20(15) +2 (INT 15) + 2 (Runic Engraving) = 19 vs. DC 12\n"
                "• Outcome Tier: [CLEAN SUCCESS] (Margin: +7)\n"
                "• SYSTEM WAR-TITHE: <ERR_CLERICAL_TYPO_9901 // SECTOR_07882_LIVE_FEED_INITIALIZED>"
            ),
            "announcer_block": (
                "«BROADCAST OVERLAY — EARTH: SEASON 1 // INITIALIZATION»\n"
                "\"WELCOME, TRILLIONS OF BLOODTHIRSTY VIEWERS, TO EARTH: SEASON 1! Due to Clerical Filing Typo #9901, "
                "Sector-07882 (Washington, New Jersey) is officially LIVE! Let's zoom into Aisle 4 of the Route 57 Dollar Tree, "
                "where local survivor Brett is staring down his very first Level 2 Chitin Rift-Crawler!\""
            ),
            "narrative_block": (
                "The fluorescent lights overhead pop in a shower of violet sparks as crimson holographic glyphs burn across "
                "your retinas. Outside the plate-glass storefront of the Dollar Tree at 401 Route 57 East, traffic on the "
                "two-lane highway screeches to a twisted halt.\n\n"
                "Directly above Aisle 4, the galvanized HVAC duct tears open. A dog-sized Level 2 Chitin Rift-Crawler "
                "slams onto the metal shelving eight feet in front of you, mandibles clicking as acidic saliva drips onto "
                "a bin of drop-forged claw hammers and steel prybars.\n\n"
                "⚠️ [1-TURN THREAT TELEGRAPH]: The Level 2 Rift-Crawler crouches on the bent shelf, coiling its six barbed "
                "legs to pounce straight for your throat!"
            ),
            "hud_block": (
                "[SYSTEM HUD]\n"
                "• HP: 100% (28/28) | STAMINA: 100% (100/100) | MANA: 100% (25/25) [+0/10 Familiar Blood-MP]\n"
                "• ACTIVE INJURIES & STRAIN: None | Runic Metabolic Strain: 0%\n"
                "• UNSPENT UPGRADES: All Allocations Committed\n"
                "• VIEWERSHIP & WALLET: 1.00x | 0 BC (0% Standard Contestant Cut)"
            ),
            "model_used": "canonical-notebook-turn0",
            "tokens_used": 980,
        }
    ]

    return {
        "campaign_id": "banki_turn0_dollar_tree",
        "title": "Brett 'Banki' — Lv.1 Dollar Tree Initialization (Turn 0 Start)",
        "character": character,
        "world_state": world_state,
        "squad": squad,
        "turns": initial_turns,
    }
