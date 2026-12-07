"""
Progression, Dynamic Achievements, Tiered Sponsor Loot Boxes, Rolling Episodic Memory Compressor (Memories V2),
100 Belvidere Ave Citadel Territory Core, Off-Screen Garrison Tick, and Hostile/Friendly Viewer Intervention Engine
for [Cardinal System War] (Sector-07882).
"""

import random
import re
import time
from typing import Any, Dict, List, Optional, Tuple


# =====================================================================
# 1. DYNAMIC [NEW ACHIEVEMENT!] CATALOG (DUNGEON CRAWLER CARL STYLE)
# =====================================================================
ACHIEVEMENTS_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "ach_executive_typo_sovereign",
        "title": "THE 85% CLERICAL HEIST",
        "condition_desc": "Exploit a Syndicate initialization typo to lock in an 85% PPV Royalty Split and 50.00x Sector Rating Cap.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [THE 85% CLERICAL HEIST]! Some Junior Intern on Orbital Relay-09 forgot a decimal point, "
            "and now a barefoot New Jersey Jarl owns 85% of his own snuff-stream! Executive Vex is currently vomiting blood!"
        ),
        "reward_box": "Gold",
        "passive_perk": "+5% Broadcast Credit Yield & Immune to Syndicate Contract Revocation",
        "bc_bonus": 1000,
    },
    {
        "id": "ach_overkill_architect",
        "title": "OVERKILL IS UNDERRATED",
        "condition_desc": "Inflict 100+ total combat damage to hostile subagents in a single turn.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [OVERKILL IS UNDERRATED]! The physics engine asked for a damage roll; you handed it a "
            "structural demolition permit! Warlord Skarl just crushed his goblet in approval!"
        ),
        "reward_box": "Gold",
        "passive_perk": "+2 Bonus Rending/Crushing Damage on all Critical & Clean Successes",
        "bc_bonus": 1500,
    },
    {
        "id": "ach_grid_unplugged",
        "title": "UNPLUGGED THE QUARANTINE",
        "condition_desc": "Eliminate a Tier-2 or Tier-2.5 <Sy-ERR0R!> Elite/Boss entity and harvest its core.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [UNPLUGGED THE QUARANTINE]! You just ripped the beating Ley-Core out of a high-voltage "
            "nightmare and stuffed it into your backpack like copper scrap on Route 57!"
        ),
        "reward_box": "Mythic",
        "passive_perk": "-1 Enemy DT against all <Sy-ERR0R!> Biomechanical Constructs",
        "bc_bonus": 2500,
    },
    {
        "id": "ach_blood_on_the_lens",
        "title": "BLOOD ON THE CAMERA LENS",
        "condition_desc": "Execute a victorious combat turn while below 50% maximum HP.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [BLOOD ON THE CAMERA LENS]! You're leaking arterial red across the Belvidere asphalt "
            "and STILL swinging! The Core-World ratings algorithms love a desperate underdog!"
        ),
        "reward_box": "Silver",
        "passive_perk": "+2 Tenacity Save Bonus when below 50% HP",
        "bc_bonus": 800,
    },
    {
        "id": "ach_paradox_hacker",
        "title": "THREE-BODY KERNEL PANIC",
        "condition_desc": "Push Tri-System Systemic Friction to 80%+ or execute a Cross-System Paradox Clash.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [THREE-BODY KERNEL PANIC]! You forced the Syndicate Broadcast, Yggdrasil Root, and "
            "<Sy-ERR0R!> Glitch-Hive to audit each other at the exact same millisecond! Reality smells like burnt ozone!"
        ),
        "reward_box": "Gold",
        "passive_perk": "+1 Exploit Bonus on all Elder Futhark & Paradox Invocations",
        "bc_bonus": 1200,
    },
    {
        "id": "ach_saboteur_survivor",
        "title": "HATER-PROOF RATING KING",
        "condition_desc": "Survive or counter a Paid Hostile Viewer Sabotage Event funded by galactic haters.",
        "announcer_snark": (
            "NEW ACHIEVEMENT! [HATER-PROOF RATING KING]! Baron Krax-Vul paid good Broadcast Credits to have you "
            "vaporized on live television, and you turned his paid ambush into free content!"
        ),
        "reward_box": "Gold",
        "passive_perk": "+300 BC Refund whenever a Hostile Viewer Sabotage Event triggers",
        "bc_bonus": 1400,
    },
]


# =====================================================================
# 2. TIERED SPONSOR LOOT BOX TABLES (BRONZE / SILVER / GOLD / MYTHIC)
# =====================================================================
SPONSOR_LOOT_BOX_TABLES: Dict[str, List[Dict[str, Any]]] = {
    "Bronze": [
        {
            "name": "Syndicate Field Med-Patch & 600 BC",
            "desc": "+1 Herbalist Hemostatic Salve, +1 Smelling Salts, and +600 BC.",
            "deltas": {"bc_delta": 600, "salves": 1, "salts": 1},
        },
        {
            "name": "Surplus .45 ACP Drum & Stamina Chew",
            "desc": "+1 Spare Hel-Typer 50-Rd Drum, +20 Stamina, and +500 BC.",
            "deltas": {"bc_delta": 500, "sta_delta": 20, "spare_drums": 1},
        },
    ],
    "Silver": [
        {
            "name": "Iron-Axle Union Riggers' Care Crate",
            "desc": "+1,500 BC, +2 Spare .45 ACP Drums, +1 Breaching Charge, and +15 HP.",
            "deltas": {"bc_delta": 1500, "hp_delta": 15, "spare_drums": 2, "breaching_charges": 1},
        },
        {
            "name": "Lady Seraphina's Frost-Silk Stim Pack",
            "desc": "+1,800 BC, +1 Panacea Auto-Injector, -5% Metabolic Strain, and +6 Ormundr Blood-MP.",
            "deltas": {"bc_delta": 1800, "blood_mp_delta": 6, "strain_delta": -5, "panacea": 1},
        },
    ],
    "Gold": [
        {
            "name": "Warlord Skarl's 'Blood-Arena' Champion Chest",
            "desc": "+3,500 BC, +1 Unspent Attribute Point, +1 Aegis Injector, and +20 HP!",
            "deltas": {"bc_delta": 3500, "hp_delta": 20, "attr_pts": 1, "aegis": 1},
        },
        {
            "name": "Aethelgard's Svartalfaheimr Runic Ingot Cache",
            "desc": "+3,000 BC, +1 Harvested Tier-2 Dvergr Resonator Core (added to Trophy Vault), and -8% Strain!",
            "deltas": {"bc_delta": 3000, "strain_delta": -8, "trophy": "Tier-2 Svartalfaheimr Runic Ingot & Resonator Core"},
        },
    ],
    "Mythic": [
        {
            "name": "Mythic Executive Producer's Platinum Vault",
            "desc": "+7,500 BC, +2 Unspent Attribute Points, +1 Red-Phone Token, Full HP/MP/Blood-MP Restore, & 1x Tier-2.5 Apex Core!",
            "deltas": {
                "bc_delta": 7500,
                "hp_delta": 62,
                "mp_delta": 47,
                "blood_mp_delta": 22,
                "strain_delta": -15,
                "attr_pts": 2,
                "red_phone_delta": 1,
                "trophy": "Tier-2.5 Mythic Star-Stream Overmind Core",
            },
        },
    ],
}


# =====================================================================
# 3. 100 BELVIDERE AVE SLAG-CITADEL TERRITORY CORE (DEFIANCE OF THE FALL)
# =====================================================================
DEFAULT_CITADEL_STATE: Dict[str, Any] = {
    "citadel_name": "100 Belvidere Ave Slag-Citadel (Zone 3 Sanctuary Core)",
    "core_level": 2,
    "defense_rating": 78,
    "garrison_morale": 94,
    "protected_civilians": 43,  # 41 ShopRite Refugees + Nathaniel (6) & Alarah (5)
    "turns_since_last_garrison_tick": 0,
    "last_garrison_report": (
        "Officer Danbury, Sal, Dave, and the 2x Tamed Bear Cubs (Bjorn & Ursa) hold the 100 Belvidere Ave courtyard "
        "perimeter; Chief Engineer Pendelton stabilized the substation capacitor tap (+450 BC salvage)."
    ),
    "facilities": {
        "dvergr_forge": {
            "id": "dvergr_forge",
            "name": "🔨 Dvergr Runic Forge & Substation Tap",
            "level": 1,
            "max_level": 3,
            "upgrade_bc_cost": 2500,
            "effect_summary": "+1 Gear Synergy & +500 BC/3-turns from salvaged JCP&L copper/chitin smelting.",
        },
        "slag_wall_perimeter": {
            "id": "slag_wall_perimeter",
            "name": "🛡️ Slag-Wall & 50,000V Ley-Capacitor Perimeter",
            "level": 2,
            "max_level": 3,
            "upgrade_bc_cost": 3000,
            "effect_summary": "+15 Citadel Defense Rating; zaps <Sy-ERR0R!> culvert scouts before they reach the 43 civilians.",
        },
        "herbalist_infirmary": {
            "id": "herbalist_infirmary",
            "name": "🧪 Master Chen & Doc Patel's Runic Infirmary",
            "level": 1,
            "max_level": 3,
            "upgrade_bc_cost": 2200,
            "effect_summary": "Synthesizes +1 Herbalist Hemostatic Salve & cools -2% Strain every 3 turns.",
        },
        "broadcast_recon_array": {
            "id": "broadcast_recon_array",
            "name": "📡 Belvidere Broadcast & Saboteur Firewall Array",
            "level": 1,
            "max_level": 3,
            "upgrade_bc_cost": 2800,
            "effect_summary": "Intercepts Hostile Viewer Sabotage bids (-15% Sabotage Pool growth) & +600 BC/3-turns.",
        },
    },
}


# =====================================================================
# 3B-0. FINITE CORPORATE SPONSOR SEASONAL BUDGETS (TACTICAL GROUNDING)
# =====================================================================
DEFAULT_SPONSOR_SEASONAL_BUDGETS: Dict[str, Dict[str, Any]] = {
    "@Baron_Krax_Vul": {
        "name": "@Baron_Krax_Vul ('The Earth-Breaker')",
        "faction": "Syndicate Short-Selling Consortium",
        "seasonal_budget_bc": 30000,
        "remaining_budget_bc": 30000,
        "total_spent_bc": 0,
        "status": "Active (Hostile Bidding)",
    },
    "@Lady_Seraphina_Vane": {
        "name": "@Lady_Seraphina_Vane ('The High Castellan')",
        "faction": "Loyalist Patron Matron",
        "seasonal_budget_bc": 25000,
        "remaining_budget_bc": 25000,
        "total_spent_bc": 0,
        "status": "Active (Care-Package Logistics)",
    },
    "@Iron_Axle_Union_800K": {
        "name": "@Iron_Axle_Union_800K",
        "faction": "Riggers & Teamsters Union",
        "seasonal_budget_bc": 20000,
        "remaining_budget_bc": 20000,
        "total_spent_bc": 0,
        "status": "Active (Crowdfunded Support)",
    },
    "@Odds_Maker_Zee": {
        "name": "@Odds_Maker_Zee",
        "faction": "Galactic Parlay Syndicate",
        "seasonal_budget_bc": 18000,
        "remaining_budget_bc": 18000,
        "total_spent_bc": 0,
        "status": "Active (Arbitrage Desk)",
    },
    "@Matriarch_Xylar_Hive09": {
        "name": "@Matriarch_Xylar_Hive09",
        "faction": "Hive-09 Deep Space Brood",
        "seasonal_budget_bc": 16000,
        "remaining_budget_bc": 16000,
        "total_spent_bc": 0,
        "status": "Active (Subversive Splicing)",
    },
}

# =====================================================================
# 3B. SYMMETRICAL PAID ASSISTANCE ENGINE vs. HOSTILE SABOTAGE ENGINE
# (Grounded Tactical Drops: Finite Budgets, Reentry Delay, Tactical Supplies)
# =====================================================================
HOSTILE_SABOTAGE_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "sab_spawn_paid_hunter",
        "title": "💀 Tier-I Sabotage: Orbital Chitin Spotter-Hound Pod",
        "sponsor": "@Baron_Krax_Vul",
        "cost_bc": 5500,
        "bc_spent": 5500,
        "event_type": "SPAWN_PAID_HUNTER",
        "enemy": {
            "id": "enemy_viewer_paid_hound",
            "category": "Viewer-Paid Sabotage Recon (Hostile Pod Drop)",
            "tier": "Tier 1 Scout",
            "name": "[Syndicate Chitin Spotter-Hound]",
            "role": "Orbital-Dropped Reconnaissance Unit Funded by @Baron_Krax_Vul",
            "hp": "28/28",
            "dt": "Light Ablative Plating DT: 3",
            "location": "Sector-07882 Frontline",
            "cooldowns": "Ready",
            "telegraph": "Descends in a scorched entry capsule paid for by @Baron_Krax_Vul (-5,500 BC budget), painting target vectors for hostiles!",
            "harvestable_loot": "1x Syndicate Tracking Relay (+350 BC) & Silt Chitin Plate",
            "active": True,
        },
        "alert": (
            "💀 [TACTICAL VIEWER SABOTAGE]: @Baron_Krax_Vul authorized 5,500 BC for an **Orbital Chitin Spotter-Hound Pod** "
            "(Lv.4, 28/28 HP, DT 3) descending into the combat zone!"
        ),
    },
    {
        "id": "sab_emp_scramble",
        "title": "📡 Tier-II Sabotage: Atmospheric Comms-Jamming Flare",
        "sponsor": "@Matriarch_Xylar_Hive09",
        "cost_bc": 4000,
        "bc_spent": 4000,
        "event_type": "JAMMING_FLARE",
        "alert": (
            "📡 [TACTICAL VIEWER SABOTAGE]: @Matriarch_Xylar_Hive09 expended 4,000 BC to detonate an **Atmospheric Comms-Jamming Flare** "
            "(-10 Stamina to squad, +4% Tri-System Friction)!"
        ),
    },
    {
        "id": "sab_paradox_hazard",
        "title": "⚡ Tier-III Sabotage: Localized Micro-Static Paradox Burst",
        "sponsor": "@Baron_Krax_Vul",
        "cost_bc": 4500,
        "bc_spent": 4500,
        "event_type": "PARADOX_HAZARD",
        "alert": (
            "⚡ [TACTICAL VIEWER SABOTAGE]: Hostile syndicate bidders pooled 4,500 BC to trigger a "
            "**Localized Micro-Static Burst** (+3% Tri-System Friction, +300 BC hazard bounty to Banki)!"
        ),
    },
]


PAID_ASSISTANCE_CATALOG: List[Dict[str, Any]] = [
    {
        "id": "ast_tactical_resupply_pod",
        "title": "📦 Tier-I Paid Assistance: Syndicate Tactical Resupply Capsule",
        "sponsor": "@Iron_Axle_Union_800K",
        "cost_bc": 4500,
        "bc_spent": 4500,
        "event_type": "TACTICAL_RESUPPLY_POD",
        "alert": (
            "📦 [TACTICAL AUDIENCE ASSISTANCE]: @Iron_Axle_Union_800K pooled 4,500 BC to orbital-drop a **Tactical Resupply Capsule** "
            "(+1 Trauma Hemostatic Salve, +1 Panacea Auto-Injector, +2 Spare .45 ACP Drums, and Aerosol Smoke Screen +3 Cover DT for 1 turn)!"
        ),
    },
    {
        "id": "ast_target_painter_ping",
        "title": "🎯 Tier-II Paid Assistance: Orbital Satellite Target-Painter Ping",
        "sponsor": "@Lady_Seraphina_Vane",
        "cost_bc": 6000,
        "bc_spent": 6000,
        "event_type": "TARGET_PAINTER_PING",
        "alert": (
            "🎯 [TACTICAL AUDIENCE ASSISTANCE]: @Lady_Seraphina_Vane spent 6,000 BC to lock an **Orbital Target-Painter Ping** onto the frontline "
            "hostile (strips -3 Enemy DT and grants +2 to Hit for 1 turn) while wiring +400 BC field stipend to Banki!"
        ),
    },
    {
        "id": "ast_coolant_power_cell",
        "title": "❄️ Tier-III Paid Assistance: Cryo-Coolant Canister & Kinetic Surge",
        "sponsor": "@Odds_Maker_Zee",
        "cost_bc": 5000,
        "bc_spent": 5000,
        "event_type": "COOLANT_AND_SURGE",
        "alert": (
            "❄️ [TACTICAL AUDIENCE ASSISTANCE]: @Odds_Maker_Zee deployed a 5,000 BC **Cryo-Coolant Canister Drop** "
            "(cools -8% Runic Metabolic Strain, restores +20 Stamina, and grants +1 Action Point next turn)!"
        ),
    },
]

# =====================================================================
# 3B-2. SYNDICATE COUNTERMEASURES & ANTI-INFLATION BC SINKS
# =====================================================================
SYNDICATE_DEFENSE_COUNTERMEASURES: List[Dict[str, Any]] = [
    {
        "id": "cm_ecm_jamming",
        "title": "📡 Orbital ECM Jamming & Telemetry Scrambler",
        "cost_bc": 1200,
        "effect": "Slashes -50% from Hostile Sabotage Pool & silences hostile whale drop-pods.",
        "type": "ANTI_SABOTAGE",
    },
    {
        "id": "cm_audit_defense",
        "title": "📑 Retainer for Syndicate Clerk (Bribe Executive Vex's Staff)",
        "cost_bc": 2000,
        "effect": "Freezes Executive Vex's audit clock for 5 turns & restores +1 Red-Phone token.",
        "type": "AUDIT_DEFENSE",
    },
    {
        "id": "cm_orbital_battery",
        "title": "💥 Valhalla-7 Heavy Orbital Artillery Fire Mission",
        "cost_bc": 3500,
        "effect": "Calls in a 40 True Damage kinetic strike on the lead enemy and breaches armor DT.",
        "type": "TACTICAL_STRIKE",
    },
]


# =====================================================================
# 3C. OFF-SCENARIO GRAND STRATEGY: EARTH & GALACTIC SUBAGENT PLOTTING ENGINE
# =====================================================================
DEFAULT_OFF_SCENARIO_PLOTS: List[Dict[str, Any]] = [
    # --- GALACTIC THEATER (4 PLOTS: 2 HOSTILE SCHEMES, 2 GREY-PERSPECTIVE 'ALLIED' AGENDAS) ---
    {
        "plot_id": "plot_galactic_vex_krax_spore_tow",
        "title": "The Warren County Liquidation & Asteroid Spore-Tow",
        "theater": "Galactic Theater (Syndicate Core-Worlds & Earth L2 Lagrange Orbit)",
        "perspective": "Hostile / Antagonist Scheme (Corporate Survival from Vex's Perspective)",
        "conspirators": ["Executive Vex // 'The Gilded Maw'", "@Baron_Krax_Vul // 'The Earth-Breaker'"],
        "motive_perspective": (
            "From Vex's perspective, Banki's 85% PPV Royalty clerical heist will bankrupt Sector-07882's Q4 audit and "
            "get Vex executed by the Syndicate Board; Krax-Vul has 250,000 BC shorted on Earth. To them, liquidating Banki is 'fiscal self-defense.'"
        ),
        "active_maneuver": (
            "Bribing Syndicate Orbital Tug-Captains in Earth's Lagrange-2 orbit to tow a dormant Tier-3 <Sy-ERR0R!> Spore-Meteorite "
            "toward Warren County, NJ while filing a secret 'Royalty Clawback' injunction in the Galactic High Court."
        ),
        "segments_current": 3,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Injects +40% into Hostile Sabotage Pool & attempts a -600 BC Audit Garnish (unless countered into a +1,800 BC Short-Squeeze!).",
        "last_log": "Orbital tug 'Gilded Claw-04' altered trajectory by 1.4 degrees toward North American entry vector.",
    },
    {
        "plot_id": "plot_galactic_skarl_bloodsport_monopoly",
        "title": "Project: Mid-Atlantic Gladiator Super-Dome & Limiter Removal",
        "theater": "Galactic Theater (Valhalla-7 Broadcast Conglomerate & Sector-07882 Feed)",
        "perspective": "Allied / Grey-Perspective Agenda ('Support' That Breeds Deadlier Bosses)",
        "conspirators": ["Warlord Skarl // 'The Blood-Forged'", "Maestro Vox-9 // 'The Announcer'"],
        "motive_perspective": (
            "Skarl genuinely backs Banki with heavy weapons and BC—because Banki's brutality prints billions in Valhalla-7 ad revenue. "
            "From Skarl's perspective, a safe Banki is a boring Banki: he is secretly lobbying to remove Tier-3 Boss limiters across NJ/PA!"
        ),
        "active_maneuver": (
            "Buying 51% controlling interest in the Lehigh Valley & Route 57 Broadcast Hazard Router to double Boss bounty payouts "
            "while secretly baiting apex predators toward Banki's highway corridor for prime-time ratings."
        ),
        "segments_current": 4,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Grants +1 [Gold Sponsor Loot Box], +1,500 BC Royalties, & +2.50x Rating—while raising Sector Threat intensity!",
        "last_log": "Valhalla-7 lawyers finalized the hostile takeover of Sector-07882's East Coast PPV distribution node.",
    },
    {
        "plot_id": "plot_galactic_aethelgard_ley_annexation",
        "title": "The Svartalfaheimr North American Ley-Vein Sovereignty Claim",
        "theater": "Galactic Theater (Svartalfaheimr Runic Guild & Yggdrasil Root-Conduit)",
        "perspective": "Allied / Grey-Perspective Agenda (Runic Patronage for Mineral Sovereignty)",
        "conspirators": ["Aethelgard, The Cinder-Weaver", "@Lady_Seraphina_Vane // 'The Valkyrie Patron'"],
        "motive_perspective": (
            "Aethelgard and Lady Seraphina revere Banki and Ormundr—because every Elder Futhark Bindrune Banki carves in New Jersey "
            "lets the Svartalfaheimr Guild legally claim Earth's tectonic mana-veins under Yggdrasil treaty law, cutting out both the Syndicate and human nations!"
        ),
        "active_maneuver": (
            "Smuggling Dvergr resonance pylons through Yggdrasil root-rifts into Warren County while filing an ancient "
            "Nine-Realms mineral lien over the Musconetcong River ley-line."
        ),
        "segments_current": 4,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Boosts Yggdrasil Authority, cools -6% Metabolic Strain, restores +8 Ormundr Blood-MP, & wires +1,200 BC Guild Stipend.",
        "last_log": "Svartalfaheimr root-surveyors locked onto Bindrune #4's harmonic signature beneath Route 57.",
    },
    {
        "plot_id": "plot_galactic_xylar_null_kernel_hijack",
        "title": "Hive-09 & Glitch-Cult 'Zero-Day' Relay Liberation Protocol",
        "theater": "Galactic Theater (Hive-09 Deep-Space Brood-Nexus & Dark-Net Stream)",
        "perspective": "Hostile / Antagonist Scheme (Arachnid Liberation & Kernel Anarchism)",
        "conspirators": ["@Matriarch_Xylar_Hive09", "@Null_Pointer_99", "<3R0R1010> Corruption Overmind"],
        "motive_perspective": (
            "From Matriarch Xylar's perspective, the Galactic Syndicate enslaves her insectoid kin as disposable dungeon fodder. "
            "She is collaborating with @Null_Pointer_99's 4.2M Glitch-Cult anarchists to sever Syndicate control collars so Earth's swarms become a sovereign Hive-Empire!"
        ),
        "active_maneuver": (
            "Injecting encrypted <3R0R1010> hexadecimal liberation packets into the Sector-07882 satellite feed to evolve "
            "feral brood-mothers in the New Jersey Highlands."
        ),
        "segments_current": 3,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Spikes <3R0R1010> Systemic Friction & mutates frontline enemies (+15 HP), or yields a Tier-2 Glitch Core if intercepted.",
        "last_log": "Dark-net Glitch-Cult botnets flooded Sector-07882 Sub-Channel 9 with corrupted hexadecimal carrier waves.",
    },
    # --- EARTH THEATER (4 PLOTS: 2 GREY-PERSPECTIVE ALLIED AGENDAS, 2 HOSTILE/RIVAL SCHEMES) ---
    {
        "plot_id": "plot_earth_marcus_danbury_route57_tithe",
        "title": "The Route 57 Iron-Corridor Annexation & Survivor Tithe",
        "theater": "Earth Theater (Zone 2 ShopRite Fortress & Washington Borough Perimeter)",
        "perspective": "Allied / Grey-Perspective Agenda (Ruthless Feudal Pragmatism for the 43 Civilians)",
        "conspirators": ["Marcus Vance (ShopRite Commander)", "Officer Danbury", "Sal & Dave (Mack #2 & #3)"],
        "motive_perspective": (
            "While Banki battles bosses on live TV, Marcus Vance and Officer Danbury must feed 43 civilians and guard Nathaniel (6) & Alarah (5). "
            "Without asking Banki's permission, they have imposed martial law along Route 57—seizing abandoned FEMA/pharmacy caches and taxing passing survivor groups!"
        ),
        "active_maneuver": (
            "Fortifying the Route 57 & Broad Street choke-points with spiked municipal dump trucks, confiscating surplus .45 ACP / diesel stock, "
            "and conscripting vetted local marksmen into the Slag-Citadel militia."
        ),
        "segments_current": 4,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Adds +10 Citadel Defense Rating, +1,000 BC Tithe Salvage, +1 Spare .45 ACP Drum, & +3 Protected Civilians.",
        "last_log": "Marcus Vance's ShopRite scouts annexed the abandoned Route 57 hardware annex and levied a 20% ammo tithe on a passing convoy.",
    },
    {
        "plot_id": "plot_earth_pendelton_chen_black_lab",
        "title": "Project: Basement Live-Chitin Vivisection & 50,000V Ley-Siphon",
        "theater": "Earth Theater (100 Belvidere Ave Sub-Basement Substation & Apothecary)",
        "perspective": "Allied / Grey-Perspective Agenda (Forbidden Bio-Runic Experimentation)",
        "conspirators": ["Chief Engineer Arthur Pendelton", "Master Herbalist Lin-Chen", "Doc Patel"],
        "motive_perspective": (
            "Pendelton and Master Chen know that channeling three clashing [Systems] could eventually rupture Banki's nervous system. "
            "In a locked sub-basement at 100 Belvidere Ave, they are secretly wiring live <Sy-ERR0R!> nerve-ganglia into JCP&L transformers to synthesize forbidden Zero-Strain elixirs!"
        ),
        "active_maneuver": (
            "Siphoning 50,000V ley-current through harvested Void-Weaver glands to brew high-purity Panacea injectors and "
            "harmonize the Citadel's Broadcast Saboteur Firewall."
        ),
        "segments_current": 3,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Synthesizes +1 Panacea Auto-Injector, +1 Hemostatic Salve, cools -6% Strain, & suppresses -25% Hostile Sabotage Pool.",
        "last_log": "Arthur Pendelton & Master Chen completed Trial #4 on a live Arc-Stalker nerve node in the Belvidere sub-basement.",
    },
    {
        "plot_id": "plot_earth_merrill_creek_sapping_tunnel",
        "title": "The Shabbecong Creek Limestone Sapping & Culvert Bypass",
        "theater": "Earth Theater (Shabbecong Creek Storm-Drains & Merrill Creek Deep-Nest)",
        "perspective": "Hostile / Antagonist Scheme (Subterranean Flanking Strategy)",
        "conspirators": ["Tier-2 Elite Pack Director (Arc-Stalker Overmind)", "Tier-1 Swarm Director"],
        "motive_perspective": (
            "Recognizing that Banki's Mack Anthem convoy and 50,000V Slag-Wall dominate the surface roads, the local <Sy-ERR0R!> Overmind Directors "
            "are quietly burrowing through Washington Borough's limestone storm-sewers to open a sinkhole behind the lines."
        ),
        "active_maneuver": (
            "Directing acid-mandible worker packs through the Shabbecong culvert network while masking their vibrations under "
            "the hum of the Crossroads Relay Spire."
        ),
        "segments_current": 3,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Tests Citadel Slag-Wall Defense (either inflicts -6 Citadel Defense or yields +900 BC Chitin Core Salvage if Alarah & Bear Cubs intercept!).",
        "last_log": "Alarah's amber pendant vibrated faintly as subterranean scraping echoed 40 feet beneath the Shabbecong culvert.",
    },
    {
        "plot_id": "plot_earth_i78_rogue_claimant_coalition",
        "title": "The I-78 'Iron-Trophy' Rival Human Claimant Syndicate",
        "theater": "Earth Theater (Interstate-78 Corridor / Phillipsburg-Easton Border)",
        "perspective": "Hostile / Grey-Rival Scheme (Rival Human Survivors Backed by Hater Whales)",
        "conspirators": ["Captain Kaelen Voss (I-78 Rogue Claimant Warlord)", "@Baron_Krax_Vul"],
        "motive_perspective": (
            "To Captain Kaelen Voss and his 30 initialized ex-PMC survivors in Phillipsburg, Jarl Banki is hoarding 85% of Sector-07882's "
            "PPV royalties and sponsor drops while neighboring towns starve for BC. Secretly funded by @Baron_Krax_Vul, Voss is plotting to hijack Banki's supply drops!"
        ),
        "active_maneuver": (
            "Setting up encrypted Syndicate signal-spoofers on Pohatcong Ridge to intercept Warren County sponsor drop-pods "
            "and scouting Route 57 West with camouflaged Spotter Drones."
        ),
        "segments_current": 2,
        "segments_max": 6,
        "stage": 1,
        "payoff_summary": "At 6/6: Launches a Rival Claimant Supply Hijack (or yields +1,400 BC & a Captured I-78 Recon Drone if Maya Lin-Vance & Nyx counter-ambush!).",
        "last_log": "Maya Lin-Vance's shadow-viper Nyx detected encrypted human radio chatter originating from Pohatcong Ridge (6 miles SW).",
    },
]


def ensure_citadel_and_progression_state(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Ensures `character` has `achievements` and `loot_boxes`, and `world_state` has
    `citadel_state`, `episodic_chronicle`, `viewer_intervention_ledger`, and `off_scenario_plots`.
    """
    if "achievements" not in character or not isinstance(character.get("achievements"), list):
        first_ach = dict(ACHIEVEMENTS_CATALOG[0])
        first_ach["unlocked_at"] = "Turn #1 (Initialization)"
        character["achievements"] = [first_ach]

    if "loot_boxes" not in character or not isinstance(character.get("loot_boxes"), dict):
        character["loot_boxes"] = {
            "Bronze": 1,
            "Silver": 1,
            "Gold": 1,
            "Mythic": 0,
        }

    if "citadel_state" not in world_state or not isinstance(world_state.get("citadel_state"), dict):
        import json
        world_state["citadel_state"] = json.loads(json.dumps(DEFAULT_CITADEL_STATE))

    if "viewer_intervention_ledger" not in world_state or not isinstance(world_state.get("viewer_intervention_ledger"), dict):
        world_state["viewer_intervention_ledger"] = {
            "hostile_sabotage_pool_pct": 10,  # Tactical Grounding: Begins low, builds via viral spectacle
            "friendly_fan_pool_pct": 15,      # Tactical Grounding: Begins low, builds via viral spectacle
            "total_sabotage_events_triggered": 0,
            "total_fan_drops_triggered": 0,
            "last_assistance_tier": "Tactical Pod On Standby",
            "last_sabotage_tier": "None",
            "last_viewer_ticker": (
                "💬 [GALACTIC STREAM TICKER]: 📊 Corporate sponsors monitoring Sector-07882. Seasonal orbital launch caps enforced."
            ),
        }

    if "sponsor_budgets" not in world_state or not isinstance(world_state.get("sponsor_budgets"), dict):
        import json
        world_state["sponsor_budgets"] = json.loads(json.dumps(DEFAULT_SPONSOR_SEASONAL_BUDGETS))

    if "off_scenario_plots" not in world_state or not isinstance(world_state.get("off_scenario_plots"), list):
        import json
        world_state["off_scenario_plots"] = json.loads(json.dumps(DEFAULT_OFF_SCENARIO_PLOTS))

    if "off_scenario_intrigue_log" not in world_state or not isinstance(world_state.get("off_scenario_intrigue_log"), list):
        world_state["off_scenario_intrigue_log"] = [
            "🌌 [GALACTIC INTRIGUE]: Warlord Skarl acquired 51% of Sector-07882's East Coast Hazard Router while Executive Vex & @Baron_Krax_Vul bribed L2 orbital tug-captains.",
            "🌍 [EARTH INTRIGUE]: Marcus Vance & Officer Danbury levied a 20% ammo/fuel tithe on Route 57 convoys; Arthur Pendelton & Master Chen ran Sub-Basement Chitin-Ley Trial #4.",
        ]

    if "episodic_chronicle" not in world_state or not isinstance(world_state.get("episodic_chronicle"), str):
        world_state["episodic_chronicle"] = (
            "• Turn #1–#4: Jarl Banki (Lv.6) initialized in Sector-07882 (Washington, NJ), exploited the Syndicate "
            "clerical typo for an 85% PPV Royalty split & 50.00x Rating Cap, bonded Tier-2.5 Shadow-Wyrm Ormundr, "
            "fortified 100 Belvidere Ave Slag-Citadel with 41 rescued ShopRite civilians, and forged 'Weaver-Breaker', "
            "'Hel-Typer', and 'Fafnir's Tooth'."
        )

    return character, world_state


def evaluate_turn_achievements(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    kernel_telemetry: Dict[str, Any],
    combat_report: Dict[str, Any],
    sabotage_triggered: bool = False,
) -> List[Dict[str, Any]]:
    """
    Scans the current turn's telemetry, combat damage, enemy defeats, and Tri-System friction
    to award any newly earned [NEW ACHIEVEMENT!] badges and Tiered Sponsor Loot Boxes.
    """
    ensure_citadel_and_progression_state(character, world_state)
    unlocked_ids = {a.get("id") for a in character.get("achievements", [])}
    newly_unlocked: List[Dict[str, Any]] = []

    dmg = int(combat_report.get("damage_dealt", 0))
    defeated = combat_report.get("enemies_defeated", []) or []
    res = character.get("resources", {})
    hp_c = int(res.get("hp_current", 30))
    hp_m = max(1, int(res.get("hp_max", 62)))
    clash = kernel_telemetry.get("tri_system_clash", {}) or {}
    friction = int(clash.get("friction_index", 60))
    proto_key = str(kernel_telemetry.get("protocol_key", ""))
    tier_key = str(kernel_telemetry.get("tier_key", ""))

    triggers = {
        "ach_overkill_architect": dmg >= 100,
        "ach_grid_unplugged": len(defeated) > 0,
        "ach_blood_on_the_lens": (hp_c / hp_m) <= 0.55 and tier_key in ("CLEAN_SUCCESS", "CRITICAL_SUCCESS"),
        "ach_paradox_hacker": friction >= 80 or proto_key == "CROSS_SYSTEM_PARADOX_CLASH",
        "ach_saboteur_survivor": sabotage_triggered,
    }

    for ach in ACHIEVEMENTS_CATALOG:
        aid = ach["id"]
        if aid not in unlocked_ids and triggers.get(aid, False):
            entry = dict(ach)
            entry["unlocked_at"] = time.strftime("2026-10-26 %H:%M:%S EST")
            character.setdefault("achievements", []).append(entry)
            box_tier = entry.get("reward_box", "Silver")
            character["loot_boxes"][box_tier] = int(character["loot_boxes"].get(box_tier, 0)) + 1
            bc_b = int(entry.get("bc_bonus", 500))
            character.setdefault("broadcast", {})["bc_wallet"] = int(character.get("broadcast", {}).get("bc_wallet", 0)) + bc_b
            newly_unlocked.append(entry)
            unlocked_ids.add(aid)

    return newly_unlocked


def open_sponsor_loot_box(
    box_tier: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Tuple[bool, str]:
    """
    Opens 1x Sponsor Loot Box of `box_tier` ('Bronze', 'Silver', 'Gold', 'Mythic')
    and applies its rewards directly to `character`.
    """
    ensure_citadel_and_progression_state(character, world_state)
    boxes = character.get("loot_boxes", {})
    count = int(boxes.get(box_tier, 0))
    if count <= 0:
        return False, f"No {box_tier} Sponsor Boxes available to open."

    table = SPONSOR_LOOT_BOX_TABLES.get(box_tier, SPONSOR_LOOT_BOX_TABLES["Silver"])
    reward = random.choice(table)
    boxes[box_tier] = count - 1

    d = reward.get("deltas", {})
    res = character.setdefault("resources", {})
    bcast = character.setdefault("broadcast", {})
    cons = character.setdefault("consumables", {})
    ammo = character.setdefault("hel_typer_ammo", {"current_drum": 50, "max_drum": 50, "spare_drums": 10})

    if d.get("bc_delta"):
        bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + int(d["bc_delta"])
    if d.get("hp_delta"):
        res["hp_current"] = min(int(res.get("hp_max", 62)), int(res.get("hp_current", 30)) + int(d["hp_delta"]))
    if d.get("sta_delta"):
        res["sta_current"] = min(int(res.get("sta_max", 167)), int(res.get("sta_current", 150)) + int(d["sta_delta"]))
    if d.get("mp_delta"):
        res["mp_current"] = min(int(res.get("mp_max", 47)), int(res.get("mp_current", 10)) + int(d["mp_delta"]))
    if d.get("blood_mp_delta"):
        res["ormundr_blood_mp_current"] = min(
            int(res.get("ormundr_blood_mp_max", 22)),
            int(res.get("ormundr_blood_mp_current", 22)) + int(d["blood_mp_delta"]),
        )
    if d.get("strain_delta"):
        res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) + int(d["strain_delta"]))
    if d.get("salves"):
        cons["hemostatic_salves"] = int(cons.get("hemostatic_salves", 2)) + int(d["salves"])
    if d.get("salts"):
        cons["smelling_salts"] = int(cons.get("smelling_salts", 2)) + int(d["salts"])
    if d.get("panacea"):
        cons["panacea_injectors"] = int(cons.get("panacea_injectors", 1)) + int(d["panacea"])
    if d.get("aegis"):
        cons["aegis_injectors"] = int(cons.get("aegis_injectors", 1)) + int(d["aegis"])
    if d.get("breaching_charges"):
        cons["breaching_charges"] = int(cons.get("breaching_charges", 2)) + int(d["breaching_charges"])
    if d.get("spare_drums"):
        ammo["spare_drums"] = int(ammo.get("spare_drums", 10)) + int(d["spare_drums"])
    if d.get("attr_pts"):
        upg = character.setdefault("unspent_upgrades", {})
        upg["attribute_points"] = int(upg.get("attribute_points", 0)) + int(d["attr_pts"])
    if d.get("red_phone_delta"):
        bcast["red_phone_tokens"] = min(int(bcast.get("red_phone_max", 10)), int(bcast.get("red_phone_tokens", 9)) + int(d["red_phone_delta"]))
    if d.get("trophy"):
        character.setdefault("trophy_vault", []).append(str(d["trophy"]))

    return True, f"🎁 Opened [{box_tier} Sponsor Box] -> **{reward['name']}**: {reward['desc']}"


def auto_decrypt_pending_loot_boxes(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> List[str]:
    """
    Autonomous Background Logistics: Automatically opens pending Sponsor Loot Boxes
    earned from achievements or bounties, applying gear, supplies, and BC directly
    so the player never has to play a repetitive click-bait inventory minigame.
    """
    ensure_citadel_and_progression_state(character, world_state)
    boxes = character.setdefault("loot_boxes", {})
    logs: List[str] = []
    for tier in ("Mythic", "Gold", "Silver", "Bronze"):
        count = int(boxes.get(tier, 0))
        # Keep at most 1 in reserve for manual inspection; auto-decrypt the rest
        while count > 1:
            ok, msg = open_sponsor_loot_box(tier, character, world_state)
            if ok:
                logs.append(f"Auto-Decrypted [{tier} Box]: {msg}")
                count = int(boxes.get(tier, 0))
            else:
                break
    return logs


def upgrade_citadel_facility(
    facility_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    trade_discount_pct: int = 25,
) -> Tuple[bool, str]:
    """
    Upgrades one of the 4 facilities at the 100 Belvidere Ave Slag-Citadel using Broadcast Credits (BC).
    """
    ensure_citadel_and_progression_state(character, world_state)
    citadel = world_state["citadel_state"]
    facs = citadel.get("facilities", {})
    fac = facs.get(facility_id)
    if not fac:
        return False, f"Facility '{facility_id}' not found."

    cur_lvl = int(fac.get("level", 1))
    max_lvl = int(fac.get("max_level", 3))
    if cur_lvl >= max_lvl:
        return False, f"{fac['name']} is already at Maximum Level (Lv.{max_lvl})."

    base_cost = int(fac.get("upgrade_bc_cost", 2500)) * cur_lvl
    disc_mult = max(0.55, 1.0 - (int(trade_discount_pct) / 100.0))
    final_cost = round(base_cost * disc_mult)

    wallet = int(character.get("broadcast", {}).get("bc_wallet", 0))
    if wallet < final_cost:
        return False, f"Insufficient Broadcast Credits: Need {final_cost:,} BC (have {wallet:,} BC)."

    character["broadcast"]["bc_wallet"] = wallet - final_cost
    fac["level"] = cur_lvl + 1
    citadel["core_level"] = sum(int(f.get("level", 1)) for f in facs.values()) // 2
    citadel["defense_rating"] = int(citadel.get("defense_rating", 78)) + 8
    citadel["garrison_morale"] = min(100, int(citadel.get("garrison_morale", 94)) + 3)

    return True, f"🏰 Upgraded **{fac['name']}** to **Lv.{fac['level']}** for {final_cost:,} BC! (Citadel Defense: {citadel['defense_rating']})"


def execute_hostile_sabotage_option(
    chosen_sab: Union[Dict[str, Any], str],
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> str:
    """Executes a structured Hostile Viewer Sabotage tier from `HOSTILE_SABOTAGE_CATALOG`."""
    if isinstance(chosen_sab, str):
        chosen_sab = next((s for s in HOSTILE_SABOTAGE_CATALOG if s["id"] == chosen_sab), {"id": chosen_sab})
    ev_type = chosen_sab.get("event_type", "SPAWN_PAID_HUNTER")
    sp_key = chosen_sab.get("sponsor", "@Baron_Krax_Vul")
    cost_bc = int(chosen_sab.get("cost_bc", 4500))

    # Deduct from sponsor seasonal budget
    budgets = world_state.setdefault("sponsor_budgets", {})
    if sp_key in budgets:
        if isinstance(budgets[sp_key], dict):
            budgets[sp_key]["remaining_budget_bc"] = max(0, int(budgets[sp_key].get("remaining_budget_bc", 20000)) - cost_bc)
            budgets[sp_key]["total_spent_bc"] = int(budgets[sp_key].get("total_spent_bc", 0)) + cost_bc
            if budgets[sp_key]["remaining_budget_bc"] == 0:
                budgets[sp_key]["status"] = "Bankrupt / Audit Frozen"
        else:
            budgets[sp_key] = max(0, int(budgets[sp_key]) - cost_bc)

    res = character.setdefault("resources", {})
    if ev_type == "SPAWN_PAID_HUNTER":
        active_enms = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
        if len(active_enms) < 5:
            enm_copy = dict(chosen_sab.get("enemy", {}))
            enm_copy["id"] = f"enemy_viewer_paid_{int(time.time())}"
            enm_copy["location"] = world_state.get("current_location", "Sector-07882 Frontline")
            world_state.setdefault("enemy_subagents", []).append(enm_copy)
    elif ev_type == "JAMMING_FLARE":
        res["sta_current"] = max(0, int(res.get("sta_current", 150)) - 10)
        tri = world_state.setdefault("tri_system_state", {})
        tri["friction_index"] = min(100, int(tri.get("friction_index", 60)) + 4)
    else:  # PARADOX_HAZARD
        character.setdefault("broadcast", {})["bc_wallet"] = int(character.get("broadcast", {}).get("bc_wallet", 0)) + 300
        tri = world_state.setdefault("tri_system_state", {})
        tri["friction_index"] = min(100, int(tri.get("friction_index", 60)) + 3)

    # Check if Banki has the 'Hater-Proof Rating King' achievement (+300 BC refund)
    if any(a.get("id") == "ach_saboteur_survivor" for a in character.get("achievements", [])):
        character.setdefault("broadcast", {})["bc_wallet"] = int(character.get("broadcast", {}).get("bc_wallet", 0)) + 300

    world_state.setdefault("viewer_intervention_ledger", {})["last_sabotage_tier"] = chosen_sab.get("title", "Hostile Sabotage")
    return str(chosen_sab.get("alert", ""))


def execute_paid_assistance_option(
    chosen_ast: Union[Dict[str, Any], str],
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: Optional[List[Dict[str, Any]]] = None,
) -> str:
    """
    Executes a structured Paid Audience Assistance tier from `PAID_ASSISTANCE_CATALOG`
    (Tactical Resupply, Target Painting, Cryo-Coolant Canisters).
    """
    if isinstance(chosen_ast, str):
        chosen_ast = next((a for a in PAID_ASSISTANCE_CATALOG if a["id"] == chosen_ast), {"id": chosen_ast})
    ev_type = chosen_ast.get("event_type", "TACTICAL_RESUPPLY_POD")
    sp_key = chosen_ast.get("sponsor", "@Iron_Axle_Union_800K")
    cost_bc = int(chosen_ast.get("cost_bc", 4500))

    # Deduct from sponsor seasonal budget
    budgets = world_state.setdefault("sponsor_budgets", {})
    if sp_key in budgets:
        if isinstance(budgets[sp_key], dict):
            budgets[sp_key]["remaining_budget_bc"] = max(0, int(budgets[sp_key].get("remaining_budget_bc", 20000)) - cost_bc)
            budgets[sp_key]["total_spent_bc"] = int(budgets[sp_key].get("total_spent_bc", 0)) + cost_bc
            if budgets[sp_key]["remaining_budget_bc"] == 0:
                budgets[sp_key]["status"] = "Bankrupt / Audit Frozen"
        else:
            budgets[sp_key] = max(0, int(budgets[sp_key]) - cost_bc)

    res = character.setdefault("resources", {})
    bcast = character.setdefault("broadcast", {})
    cons = character.setdefault("consumables", {})
    ammo = character.setdefault("hel_typer_ammo", {"current_drum": 50, "max_drum": 50, "spare_drums": 10})
    ledger = world_state.setdefault("viewer_intervention_ledger", {})

    # 15% Atmospheric Scatter Risk
    is_scattered = random.random() < 0.15
    scatter_note = ""
    if is_scattered:
        scatter_note = " ⚠️ *(Atmospheric crosswinds scattered the capsule 45m into nearby rubble — secured under fire!)*"

    if ev_type == "TACTICAL_RESUPPLY_POD":
        cons["hemostatic_salves"] = int(cons.get("hemostatic_salves", 2)) + 1
        cons["panacea_injectors"] = int(cons.get("panacea_injectors", 1)) + 1
        ammo["spare_drums"] = int(ammo.get("spare_drums", 10)) + 2
        res["sta_current"] = min(int(res.get("sta_max", 167)), int(res.get("sta_current", 150)) + 15)
        world_state["active_tactical_smoke_turns"] = 2

    elif ev_type == "TARGET_PAINTER_PING":
        lead_enemy = next((e for e in world_state.get("enemy_subagents", []) if e.get("active", True)), None)
        if lead_enemy:
            lead_enemy["telegraph"] = f"🎯 [ORBITAL SATELLITE PAINTED]: Weak points illuminated! (-3 DT & Vulnerable for 1 turn!)"
        bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 400

    else:  # COOLANT_AND_SURGE
        res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) - 8)
        res["sta_current"] = min(int(res.get("sta_max", 167)), int(res.get("sta_current", 150)) + 20)
        res["ormundr_blood_mp_current"] = min(
            int(res.get("ormundr_blood_mp_max", 22)),
            int(res.get("ormundr_blood_mp_current", 22)) + 6,
        )
        world_state["granted_bonus_ap_next_turn"] = 1

    ledger["last_assistance_tier"] = chosen_ast.get("title", "Paid Assistance")
    return str(chosen_ast.get("alert", "")) + scatter_note


def trigger_specific_audience_intervention(
    mode: str,
    tier_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: Optional[List[Dict[str, Any]]] = None,
) -> Tuple[bool, str]:
    """
    Allows direct invocation of any specific tier from `PAID_ASSISTANCE_CATALOG` ('ASSISTANCE')
    or `HOSTILE_SABOTAGE_CATALOG` ('SABOTAGE').
    """
    ensure_citadel_and_progression_state(character, world_state)
    ledger = world_state["viewer_intervention_ledger"]
    if mode.upper() == "ASSISTANCE":
        chosen = next((a for a in PAID_ASSISTANCE_CATALOG if a["id"] == tier_id), PAID_ASSISTANCE_CATALOG[0])
        ledger["total_fan_drops_triggered"] = int(ledger.get("total_fan_drops_triggered", 1)) + 1
        ledger["friendly_fan_pool_pct"] = 0
        alert = execute_paid_assistance_option(chosen, character, world_state, squad=squad)
        ledger["last_viewer_ticker"] = alert
        return True, alert
    else:
        chosen = next((s for s in HOSTILE_SABOTAGE_CATALOG if s["id"] == tier_id), HOSTILE_SABOTAGE_CATALOG[0])
        ledger["total_sabotage_events_triggered"] = int(ledger.get("total_sabotage_events_triggered", 0)) + 1
        ledger["hostile_sabotage_pool_pct"] = 0
        alert = execute_hostile_sabotage_option(chosen, character, world_state)
        ledger["last_viewer_ticker"] = alert
        return True, alert


def buy_syndicate_countermeasure(
    cm_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Tuple[bool, str]:
    """
    Purchases a defensive countermeasure using Broadcast Credits (BC), providing high-stakes BC sinks
    and counterplay against Hostile Viewer Sabotage and Corporate Debt Audits.
    """
    ensure_citadel_and_progression_state(character, world_state)
    cm = next((c for c in SYNDICATE_DEFENSE_COUNTERMEASURES if c["id"] == cm_id), None)
    if not cm:
        return False, "❌ Countermeasure not found."

    cost = int(cm.get("cost_bc", 1000))
    bcast = character.setdefault("broadcast", {})
    wallet = int(bcast.get("bc_wallet", 0))
    if wallet < cost:
        return False, f"❌ Insufficient BC! Requires {cost:,} BC (Current: {wallet:,} BC)."

    bcast["bc_wallet"] = wallet - cost
    ledger = world_state.setdefault("viewer_intervention_ledger", {})

    if cm["id"] == "cm_ecm_jamming":
        ledger["hostile_sabotage_pool_pct"] = max(0, int(ledger.get("hostile_sabotage_pool_pct", 50)) - 50)
        msg = f"📡 **Activated Orbital ECM Jamming!** Deducted {cost:,} BC. Slashed Hostile Sabotage Pool by 50%!"
    elif cm["id"] == "cm_audit_defense":
        bcast["red_phone_tokens"] = int(bcast.get("red_phone_tokens", 3)) + 1
        # Delay any hostile off-scenario plot involving Executive Vex
        for plot in world_state.get("off_scenario_plots", []):
            if any("Vex" in c for c in plot.get("conspirators", [])):
                plot["segments_current"] = max(1, int(plot.get("segments_current", 2)) - 2)
        msg = f"📑 **Retained Syndicate Audit Clerk!** Deducted {cost:,} BC. Froze Executive Vex's audit and granted +1 Red-Phone Token!"
    elif cm["id"] == "cm_orbital_battery":
        hit_enemy = None
        for e in world_state.get("enemy_subagents", []):
            if e.get("active", True):
                m_hp = re.match(r"(\d+)\s*/\s*(\d+)", str(e.get("hp", "90/90")))
                if m_hp:
                    cur = max(0, int(m_hp.group(1)) - 40)
                    mx = int(m_hp.group(2))
                    e["hp"] = f"{cur}/{mx} (-40 Kinetic Artillery!)"
                    if cur == 0:
                        e["active"] = False
                    hit_enemy = e.get("name")
                break
        msg = f"💥 **Fired Valhalla-7 Heavy Orbital Artillery!** Deducted {cost:,} BC. Struck {hit_enemy or 'frontline'} for 40 True Damage!"
    else:
        msg = f"Activated {cm['title']} for {cost:,} BC."

    return True, msg


def run_off_scenario_grand_strategy_tick(
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Advances the Off-Scenario Grand Strategy Plotting Engine across BOTH the Galactic Theater
    and the Earth Theater. On each turn:
      - 1 Allied / Grey-Perspective Plot and 1 Hostile / Antagonist Plot advance by +1 segment.
      - If any plot reaches `segments_max` (6/6), it resolves its mechanical payoff across Earth/Galaxy
        and rolls over into its next Stage!
    """
    ensure_citadel_and_progression_state(character, world_state)
    plots = world_state.get("off_scenario_plots", [])
    if not plots:
        return {"intrigue_alert": "", "resolved_plots": []}

    allied_plots = [p for p in plots if "Allied" in p.get("perspective", "")]
    hostile_plots = [p for p in plots if "Hostile" in p.get("perspective", "")]

    turn_seed = int(world_state.get("viewer_intervention_ledger", {}).get("total_fan_drops_triggered", 1)) + int(time.time())
    chosen_allied = allied_plots[turn_seed % len(allied_plots)] if allied_plots else None
    chosen_hostile = hostile_plots[(turn_seed + 1) % len(hostile_plots)] if hostile_plots else None

    resolved_alerts: List[str] = []
    step_logs: List[str] = []

    for p_obj in [chosen_allied, chosen_hostile]:
        if not p_obj:
            continue
        p_obj["segments_current"] = int(p_obj.get("segments_current", 2)) + 1
        seg_c = p_obj["segments_current"]
        seg_m = int(p_obj.get("segments_max", 6))
        pid = p_obj.get("plot_id", "")
        consp = " & ".join(p_obj.get("conspirators", [])[:2])

        if seg_c >= seg_m:
            # Resolve plot payoff & advance Stage!
            p_obj["segments_current"] = 1
            p_obj["stage"] = int(p_obj.get("stage", 1)) + 1
            bcast = character.setdefault("broadcast", {})
            res = character.setdefault("resources", {})
            cit = world_state.setdefault("citadel_state", {})
            ledger = world_state.setdefault("viewer_intervention_ledger", {})

            if pid == "plot_galactic_skarl_bloodsport_monopoly":
                character.setdefault("loot_boxes", {})["Gold"] = int(character.get("loot_boxes", {}).get("Gold", 0)) + 1
                bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 1500
                r_msg = f"🌌 [GALACTIC PLOT RESOLVED — STAGE {p_obj['stage']-1}]: {consp} completed '{p_obj['title']}'! (+1 Gold Sponsor Box & +1,500 BC Royalties; Regional Boss Limiters loosened!)"
            elif pid == "plot_galactic_aethelgard_ley_annexation":
                res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) - 6)
                res["ormundr_blood_mp_current"] = min(int(res.get("ormundr_blood_mp_max", 22)), int(res.get("ormundr_blood_mp_current", 22)) + 8)
                bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 1200
                r_msg = f"🌌 [GALACTIC PLOT RESOLVED — STAGE {p_obj['stage']-1}]: {consp} locked the Svartalfaheimr Ley-Vein Claim! (-6% Strain, +8 Ormundr Blood-MP, & +1,200 BC Stipend!)"
            elif pid == "plot_earth_marcus_danbury_route57_tithe":
                cit["defense_rating"] = int(cit.get("defense_rating", 78)) + 10
                cit["protected_civilians"] = int(cit.get("protected_civilians", 43)) + 3
                bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 1000
                character.setdefault("hel_typer_ammo", {"spare_drums": 10})["spare_drums"] = int(character.get("hel_typer_ammo", {}).get("spare_drums", 10)) + 1
                r_msg = f"🌍 [EARTH PLOT RESOLVED — STAGE {p_obj['stage']-1}]: {consp} enforced the Route 57 Tithe! (+10 Citadel Defense, +1,000 BC, +1 .45 ACP Drum, & +3 Conscripted Survivors!)"
            elif pid == "plot_earth_pendelton_chen_black_lab":
                character.setdefault("consumables", {})["panacea_injectors"] = int(character.get("consumables", {}).get("panacea_injectors", 1)) + 1
                res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) - 6)
                ledger["hostile_sabotage_pool_pct"] = max(0, int(ledger.get("hostile_sabotage_pool_pct", 50)) - 25)
                r_msg = f"🌍 [EARTH PLOT RESOLVED — STAGE {p_obj['stage']-1}]: {consp} completed their Sub-Basement Chitin-Ley Siphon! (+1 Panacea Injector, -6% Strain, & -25% Hostile Sabotage Pool!)"
            elif pid == "plot_galactic_vex_krax_spore_tow":
                # Check if Citadel Broadcast Firewall intercepts it
                arr_lvl = int(cit.get("facilities", {}).get("broadcast_recon_array", {}).get("level", 1))
                if arr_lvl >= 2:
                    bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 1800
                    r_msg = f"🌌 [HOSTILE PLOT COUNTER-SQUEEZED!]: Belvidere Firewall Lv.{arr_lvl} & Lady Seraphina intercepted {consp}'s L2 Spore-Tow & seized +1,800 BC from their escrow!"
                else:
                    ledger["hostile_sabotage_pool_pct"] = min(100, int(ledger.get("hostile_sabotage_pool_pct", 50)) + 30)
                    r_msg = f"🌌 [HOSTILE GALACTIC SCHEME EXECUTED]: {consp} advanced their L2 Spore-Tow & Audit Injunction (+30% Hostile Sabotage Pool)!"
            else:
                # Hostile Earth / Hive Plot resolved -> defended by Slag-Wall & Bear Cubs / Maya
                cit_def = int(cit.get("defense_rating", 78))
                if cit_def >= 75:
                    bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 950
                    r_msg = f"🌍 [HOSTILE PLOT INTERCEPTED BY CITADEL]: Alarah, Maya Lin-Vance, & the Slag-Citadel Garrison (Def {cit_def}) crushed '{p_obj['title']}' and harvested +950 BC in bounty cores!"
                else:
                    cit["defense_rating"] = max(40, cit_def - 6)
                    r_msg = f"🌍 [HOSTILE EARTH SCHEME EXECUTED]: {consp} triggered '{p_obj['title']}' (-6 Citadel Defense Rating)!"

            p_obj["last_log"] = r_msg
            resolved_alerts.append(r_msg)
        else:
            step_logs.append(f"{consp} advanced *{p_obj['title']}* to `{seg_c}/{seg_m}`")

    intrigue_summary = (
        " | ".join(resolved_alerts)
        if resolved_alerts
        else f"🕵️ [OFF-SCENARIO SCHEMES]: {' ; '.join(step_logs)}"
    )
    log_list = world_state.setdefault("off_scenario_intrigue_log", [])
    log_list.insert(0, intrigue_summary)
    del log_list[8:]  # Keep latest 8 entries

    return {
        "intrigue_alert": intrigue_summary,
        "resolved_plots": resolved_alerts,
    }


def intervene_in_off_scenario_plot(
    plot_id: str,
    action_mode: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Tuple[bool, str]:
    """
    Allows Jarl Banki (or his Allied SubAgents) to spend 500 BC / Spy Telemetry to:
      - 'ACCELERATE' an Allied / Grey-Perspective Plot (+2 Segments, triggering payoff immediately if it hits 6/6)
      - 'SABOTAGE' a Hostile / Antagonist Plot (-2 Segments & +400 BC Counter-Espionage Bounty)
    """
    ensure_citadel_and_progression_state(character, world_state)
    plots = world_state.get("off_scenario_plots", [])
    target = next((p for p in plots if p.get("plot_id") == plot_id), None)
    if not target:
        return False, f"Plot '{plot_id}' not found."

    bcast = character.setdefault("broadcast", {})
    wallet = int(bcast.get("bc_wallet", 0))
    if wallet < 500:
        return False, f"Need 500 BC to fund off-scenario SubAgent directive (have {wallet} BC)."

    bcast["bc_wallet"] = wallet - 500
    consp = " & ".join(target.get("conspirators", [])[:2])
    if action_mode.upper() == "ACCELERATE":
        target["segments_current"] = min(int(target.get("segments_max", 6)), int(target.get("segments_current", 2)) + 2)
        msg = (
            f"⚡ Directed **{consp}** to accelerate **{target['title']}** (`{target['segments_current']}/{target['segments_max']}` Segments)!"
        )
        if target["segments_current"] >= int(target.get("segments_max", 6)):
            # Trigger immediate resolution via tick
            target["segments_current"] = int(target.get("segments_max", 6)) - 1
            res_tick = run_off_scenario_grand_strategy_tick(character, world_state)
            if res_tick.get("resolved_plots"):
                msg += f" -> {res_tick['resolved_plots'][0]}"
        target["last_log"] = msg
        return True, msg
    else:
        target["segments_current"] = max(0, int(target.get("segments_current", 2)) - 2)
        bcast["bc_wallet"] = int(bcast.get("bc_wallet", 0)) + 900  # Net +400 BC counter-espionage seizure
        msg = (
            f"🗡️ Maya Lin-Vance, Aethelgard, & Arthur Pendelton sabotaged **{consp}**'s plot **{target['title']}** "
            f"(rolled back to `{target['segments_current']}/{target['segments_max']}` & seized +400 Net BC from their black-budget)!"
        )
        target["last_log"] = msg
        return True, msg


def compile_off_scenario_plots_context_block(world_state: Dict[str, Any]) -> str:
    """
    Compiles a compact ~150-token `[OFF-SCENARIO EARTH & GALACTIC SUBAGENT PLOTS]` block
    for Layer L4 of the 5-Layer Context Token Compiler so the Narrator and Announcer
    naturally weave off-screen schemes (both Hostile and Grey-Allied) into the story.
    """
    plots = world_state.get("off_scenario_plots", [])
    if not plots:
        return ""
    lines = ["[OFF-SCENARIO EARTH & GALACTIC SUBAGENT SCHEMES (GOOD & BAD GUYS PLOTTING OUTSIDE THE SCENARIO)]"]
    for p in plots[:6]:
        consp = ", ".join(p.get("conspirators", [])[:2])
        lines.append(
            f"- [{p.get('theater', '').split(' ')[0]} | {p.get('perspective', '').split(' (')[0]}] "
            f"{p.get('title')} ({p.get('segments_current')}/{p.get('segments_max')}): {consp} -> {p.get('active_maneuver')[:115]}..."
        )
    return "\n".join(lines)


def generate_off_scenario_subagent_cutaway(
    plot_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    api_key: str = "",
    ai_cfg: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Uses the Webserver's Multi-AI Switch (preferring the Local L4 24GB GPU Uncensored
    `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated` on Port 5001, or Gemini 2.5 Flash / 3.1 Pro,
    with an instant deterministic fallback) to generate a vivid 'Meanwhile, outside the scenario...'
    cutaway scene showing the SubAgents plotting across Earth or the Galaxy.
    """
    import urllib.request
    import json

    ensure_citadel_and_progression_state(character, world_state)
    plots = world_state.get("off_scenario_plots", [])
    target = next((p for p in plots if p.get("plot_id") == plot_id), plots[0] if plots else {})
    consp = ", ".join(target.get("conspirators", []))
    title = target.get("title", "Off-Scenario Intrigue")
    theater = target.get("theater", "Galactic Theater")
    perspective = target.get("perspective", "Grey-Perspective Agenda")
    motive = target.get("motive_perspective", "")
    maneuver = target.get("active_maneuver", "")

    prompt_txt = (
        f"Write a gritty, atmospheric 2-paragraph LitRPG cutaway scene ('[MEANWHILE — {theater.upper()}]') "
        f"set in the universe of [Cardinal System War] while Jarl Banki is fighting at the Route 31/57 Crossroads.\n"
        f"Focus on the SubAgents: {consp}.\n"
        f"Plot Title: {title} ({target.get('segments_current')}/{target.get('segments_max')} Segments).\n"
        f"Moral Perspective ('It's all perspective'): {perspective} — {motive}\n"
        f"Current Maneuver: {maneuver}\n"
        f"Show their dialogue, their self-interested calculation, and how their scheme will impact Jarl Banki and Earth."
    )

    model_used = "Deterministic Intrigue Engine (0ms)"
    cutaway_text = ""

    # 1. Try Local L4 GPU KoboldCpp (Port 5001) first for 0-cost uncensored cutaway prose
    try:
        req_body = json.dumps(
            {
                " model": "local-l4",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are the Showrunner of [Cardinal System War], writing cynical, high-stakes cosmic & post-apocalyptic political/tactical intrigue.",
                    },
                    {"role": "user", "content": prompt_txt},
                ],
                "max_tokens": 320,
                "temperature": 0.78,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            "http://127.0.0.1:5001/v1/chat/completions",
            data=req_body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=8.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            txt = data.get("choices", [{}])[0].get("message", {}).get("content", "").strip()
            if len(txt) > 60:
                cutaway_text = txt
                model_used = "Local-L4:Huihui-Qwen3-30B-A3B-abliterated (Port 5001)"
    except Exception:
        pass

    # 2. Try Gemini 2.5 Flash via google-genai if Local L4 wasn't reached and api_key is present
    if not cutaway_text and api_key:
        try:
            from google import genai
            client = genai.Client(api_key=api_key)
            resp = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt_txt,
            )
            if resp and resp.text and len(resp.text.strip()) > 60:
                cutaway_text = resp.text.strip()
                model_used = "Cloud:gemini-2.5-flash"
        except Exception:
            pass

    # 3. Rich deterministic fallback if offline or in unit tests
    if not cutaway_text:
        cutaway_text = (
            f"**[MEANWHILE — {theater.upper()}]**\n\n"
            f"Far from the ozone-scorched asphalt of the Route 31 & Route 57 Crossroads, **{consp}** studied the live telemetry "
            f"streaming from Jarl Banki's neural link. *{motive}* To them, morality was a luxury for spectators who didn't have "
            f"billions of Broadcast Credits—or forty-three human lives—hanging on the ledger.\n\n"
            f"\"He's keeping the cameras glued to the Relay Spire,\" one of the conspirators murmured, advancing **{title}** "
            f"to `{target.get('segments_current')}/{target.get('segments_max')}` segments. *{maneuver}* By the time the dust settled "
            f"in Washington Borough, the board would already be tilted in their favor."
        )

    target["last_cutaway"] = cutaway_text
    target["last_cutaway_model"] = model_used
    return {
        "plot_id": target.get("plot_id"),
        "title": title,
        "model_used": model_used,
        "cutaway_text": cutaway_text,
    }


def run_offscreen_garrison_and_viewer_tick(
    action_text: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    kernel_telemetry: Dict[str, Any],
    squad: Optional[List[Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """
    Executes THREE autonomous background simulation loops on every combat turn:
      1. Off-Screen Citadel Garrison & Zone-2 ShopRite Simulation Tick (every 3 turns generates passive BC,
         Hemostatic Salves, and perimeter defense reports from Officer Danbury, Marcus Vance, & Master Chen).
      2. Symmetrical Paid Assistance Engine vs. Hostile Sabotage Engine:
         - Hostile Saboteurs (@Baron_Krax_Vul, @Matriarch_Xylar_Hive09, @Null_Pointer_99) pool BC into the
           Hostile Sabotage Pool to spawn Paid 'Kill-Switch' Hounds, mutate active enemies, or trigger Paradox Flares.
         - Friendly / Opportunistic Viewers & Sponsors (@Iron_Axle_Union_800K, @Lady_Seraphina_Vane, @Odds_Maker_Zee,
           Warlord Skarl, Aethelgard) pool BC into the Paid Assistance Pool to orbital-drop Allied Support Units
           (Valkyrie-7 'Aegis-09' Autoturret), fire Orbital Frost-Lance Smites (-30 Enemy HP + Blood-MP Overclock),
           or execute Hater Short-Squeezes (-35% Sabotage Pool + Silver Sponsor Box)!
      3. Off-Scenario Grand Strategy Plotting Engine (`run_off_scenario_grand_strategy_tick`):
         - Advances both Hostile and Grey-Perspective Allied SubAgent schemes across Earth and the Galaxy!
    """
    ensure_citadel_and_progression_state(character, world_state)
    citadel = world_state["citadel_state"]
    ledger = world_state["viewer_intervention_ledger"]
    facs = citadel.get("facilities", {})

    # --- PART A: OFF-SCREEN CITADEL GARRISON TICK ---
    ticks = int(citadel.get("turns_since_last_garrison_tick", 0)) + 1
    citadel["turns_since_last_garrison_tick"] = ticks
    garrison_event = ""

    if ticks >= 3:
        citadel["turns_since_last_garrison_tick"] = 0
        forge_lvl = int(facs.get("dvergr_forge", {}).get("level", 1))
        inf_lvl = int(facs.get("herbalist_infirmary", {}).get("level", 1))
        arr_lvl = int(facs.get("broadcast_recon_array", {}).get("level", 1))

        salvage_bc = (forge_lvl * 500) + (arr_lvl * 600)
        character.setdefault("broadcast", {})["bc_wallet"] = int(character.get("broadcast", {}).get("bc_wallet", 0)) + salvage_bc
        character.setdefault("consumables", {})["hemostatic_salves"] = (
            int(character.get("consumables", {}).get("hemostatic_salves", 2)) + inf_lvl
        )
        res = character.setdefault("resources", {})
        res["metabolic_strain_pct"] = max(0, int(res.get("metabolic_strain_pct", 0)) - (inf_lvl * 2))

        garrison_event = (
            f"🏰 [CITADEL GARRISON 3-TURN TICK]: Officer Danbury, Marcus Vance (ShopRite), & Bear Cubs (Bjorn/Ursa) "
            f"repelled a Shabbecong culvert probe! Master Chen brewed +{inf_lvl} Hemostatic Salve(s) (-{inf_lvl*2}% Strain), "
            f"and Chief Engineer Pendelton harvested +{salvage_bc:,} BC from the substation tap."
        )
        citadel["last_garrison_report"] = garrison_event

    # --- PART B: SYMMETRICAL PAID ASSISTANCE ENGINE VS. HOSTILE SABOTAGE ENGINE ---
    # (Tactical Grounding: Controlled 4-8% Growth, Viral Spectacle Spikes, Finite Budgets)
    arr_lvl = int(facs.get("broadcast_recon_array", {}).get("level", 1))
    firewall_dampening = arr_lvl * 2
    sabotage_growth = max(3, 7 - firewall_dampening)
    fan_growth = 6

    # Spectacle Spikes: Audience pools spike on genuine drama, not passive turns
    res = character.get("resources", {})
    hp_c = int(res.get("hp_current", 30))
    hp_m = max(1, int(res.get("hp_max", 62)))
    if (hp_c / hp_m) <= 0.35:
        fan_growth += 10  # Clutch near-death drama prompts audience support

    tri = world_state.get("tri_system_state", {})
    if int(tri.get("friction_index", 60)) >= 75:
        sabotage_growth += 6  # High systemic chaos emboldens hostile bidders

    sab_pct = int(ledger.get("hostile_sabotage_pool_pct", 10)) + sabotage_growth
    fan_pct = int(ledger.get("friendly_fan_pool_pct", 15)) + fan_growth

    sabotage_triggered = False
    assistance_triggered = False
    sabotage_alert = ""
    fan_drop_alert = ""

    # Ensure sponsor budgets
    budgets = world_state.setdefault("sponsor_budgets", {})
    if not budgets:
        import json
        world_state["sponsor_budgets"] = json.loads(json.dumps(DEFAULT_SPONSOR_SEASONAL_BUDGETS))
        budgets = world_state["sponsor_budgets"]

    if sab_pct >= 100:
        sab_pct -= 100
        chosen_sab = HOSTILE_SABOTAGE_CATALOG[int(ledger.get("total_sabotage_events_triggered", 0)) % len(HOSTILE_SABOTAGE_CATALOG)]
        sp_id = chosen_sab.get("sponsor", "@Baron_Krax_Vul")
        sp_budget = budgets.get(sp_id, {}).get("remaining_budget_bc", 20000)

        if sp_budget >= int(chosen_sab.get("cost_bc", 4500)):
            sabotage_triggered = True
            ledger["total_sabotage_events_triggered"] = int(ledger.get("total_sabotage_events_triggered", 0)) + 1
            sabotage_alert = execute_hostile_sabotage_option(chosen_sab, character, world_state)
        else:
            sabotage_alert = f"⚠️ [SABOTAGE BLOCKED]: {sp_id}'s seasonal credit line was frozen by Syndicate Auditors (0 BC remaining)!"

    if fan_pct >= 100:
        fan_pct -= 100
        chosen_ast = PAID_ASSISTANCE_CATALOG[int(ledger.get("total_fan_drops_triggered", 0)) % len(PAID_ASSISTANCE_CATALOG)]
        sp_id = chosen_ast.get("sponsor", "@Iron_Axle_Union_800K")
        sp_budget = budgets.get(sp_id, {}).get("remaining_budget_bc", 20000)

        if sp_budget >= int(chosen_ast.get("cost_bc", 4500)):
            assistance_triggered = True
            ledger["total_fan_drops_triggered"] = int(ledger.get("total_fan_drops_triggered", 0)) + 1
            fan_drop_alert = execute_paid_assistance_option(chosen_ast, character, world_state, squad=squad)
            sab_pct = min(sab_pct, int(ledger.get("hostile_sabotage_pool_pct", sab_pct)))
        else:
            fan_drop_alert = f"⚠️ [ASSISTANCE ON HOLD]: {sp_id}'s care-package queue reached its seasonal allocation cap."

    ledger["hostile_sabotage_pool_pct"] = sab_pct
    ledger["friendly_fan_pool_pct"] = fan_pct

    # --- PART C: OFF-SCENARIO GRAND STRATEGY PLOTTING ENGINE (EARTH & GALAXY) ---
    plot_tick = run_off_scenario_grand_strategy_tick(character, world_state)
    intrigue_alert = plot_tick.get("intrigue_alert", "")

    tickers = [
        "💬 [GALACTIC STREAM TICKER]: 💀 @Baron_Krax_Vul: '10,000 BC says the Relay Spire fries his wyrm next turn!' | 🔥 @Lady_Seraphina_Vane: 'Double-or-nothing on Paid Assistance! Drop the Orbital Frost-Lance!'",
        "💬 [GALACTIC STREAM TICKER]: 🚛 @Iron_Axle_Union_800K: 'DEPLOY VALKYRIE-7 AEGIS-09 DRONE FOR BIG MIKE & BANKI!' | 🦂 @Matriarch_Xylar: 'Overclock the Stalkers! Break the Syndicate collar!'",
        "💬 [GALACTIC STREAM TICKER]: 🎲 @Odds_Maker_Zee: 'SHORT-SQUEEZE THE HATERS! +280 Parlay on Banki!' | ⚡ @Null_Pointer_99: 'MOAR SYSTEM FRICTION! CRASH SECTOR-07882!'",
    ]
    ledger["last_viewer_ticker"] = random.choice(tickers)
    if sabotage_alert:
        ledger["last_viewer_ticker"] = sabotage_alert
    elif fan_drop_alert:
        ledger["last_viewer_ticker"] = fan_drop_alert

    return {
        "garrison_event": garrison_event,
        "sabotage_triggered": sabotage_triggered,
        "assistance_triggered": assistance_triggered,
        "sabotage_alert": sabotage_alert,
        "fan_drop_alert": fan_drop_alert,
        "intrigue_alert": intrigue_alert,
        "resolved_plots": plot_tick.get("resolved_plots", []),
        "hostile_sabotage_pool_pct": sab_pct,
        "friendly_fan_pool_pct": fan_pct,
        "last_viewer_ticker": ledger["last_viewer_ticker"],
    }


def compile_episodic_memory_chronicle(
    turns: List[Dict[str, Any]],
    sliding_window_size: int,
    world_state: Dict[str, Any],
) -> str:
    """
    Point 3 — Friends & Fables 'Memories V2' / SillyTavern 'CharMemory' Rolling Episodic Memory Compressor:
    Condenses all turns older than `turns[-sliding_window_size:]` into a compact, zero-drift
    `~220-token` [EPISODIC CAMPAIGN CHRONICLE] so early campaign milestones, forged gear, and
    defeated bosses never drop out of memory across 50+ turn campaigns.
    """
    base_chronicle = str(
        world_state.get(
            "episodic_chronicle",
            "• Turn #1–#4: Jarl Banki (Lv.6) initialized in Sector-07882 (Washington, NJ), locked in 85% PPV Royalty & 50.00x Rating, bonded Ormundr, and fortified 100 Belvidere Ave Slag-Citadel.",
        )
    )
    if len(turns) <= sliding_window_size:
        return f"[EPISODIC CAMPAIGN CHRONICLE — MEMORIES V2]\n{base_chronicle}"

    older_turns = turns[:-sliding_window_size]
    condensed_bullets: List[str] = [base_chronicle]
    for t in older_turns[-8:]:
        t_idx = t.get("turn_index", "?")
        act = str(t.get("player_action", "")).strip().replace("\n", " ")[:95]
        k_blk = str(t.get("kernel_block", ""))
        m_out = re.search(r"Outcome Tier:\s*(\[[A-Z\s/]+\])", k_blk)
        badge = m_out.group(1) if m_out else "[RESOLVED]"
        condensed_bullets.append(f"• Turn #{t_idx} {badge}: {act}...")

    chronicle_text = "\n".join(condensed_bullets)
    # Cap at ~950 chars (~240 tokens)
    if len(chronicle_text) > 950:
        chronicle_text = chronicle_text[:950] + "..."
    world_state["episodic_chronicle"] = chronicle_text
    return f"[EPISODIC CAMPAIGN CHRONICLE — MEMORIES V2 (COMPRESSED OLDER TURNS)]\n{chronicle_text}"
