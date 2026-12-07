"""
Slow-Drip Fractured Reality Compendium Bridge for [Cardinal System War] (Sector-07882).

Bridges the 3.2 MB Fractured Reality compendium (`/home/sline/antigravity-workspace/backend/`)
with [Cardinal System War] under a strict **Slow-Drip Pacing Gate**:
  - 0 Context Token footprint while dormant.
  - Gated by Campaign Turn & Level Progression (max 1 Compendium Unlock per 3 turns,
    capped at Tier 1 to Tier 2.5 for Jarl Banki's Lv.6 Washington, NJ progression).
  - Prevents item/monster bloat while allowing organic, earned expansion of:
      1. Bestiary Anomaly Sightings (Spawnable into active zone or inspected at 0 tokens)
      2. Dvergr Armory & Svartalfaheimr Schematics (Craftable using Monster Cores + BC)
      3. Sector-07882 Geospatial Sub-Nodes (Adds new tactical sub-zones + 0-token Worldbook lore)
"""

import os
import sys
import time
from typing import Any, Dict, List, Optional, Tuple


# Curated, level-gated (Tier 1 - Tier 2.5) Slow-Drip Compendium Vault
# Synchronized with Fractured Reality's Washington, NJ (Sector-07882) Gazetteer & Bestiary
SLOW_DRIP_COMPENDIUM_VAULT: List[Dict[str, Any]] = [
    # --- CATEGORY 1: DVERGR FORGE & SVARTALFAHEIMR SCHEMATICS ---
    {
        "drip_id": "drip_item_porcelain_capacitor_bracer",
        "category": "Schematic",
        "title": "Dvergr Porcelain-Bell Capacitor Vambrace (Tier-2 Masterwork)",
        "min_level": 5,
        "min_turn": 1,
        "bc_cost_base": 1800,
        "core_requirement": "1x Hound or Stalker Core",
        "slot": "Forearm / Secondary Exo-Bracer",
        "stats": "+1 Armor DT | Stores 15,000V Static Charge (+1d8 Lightning on next melee strike or grapple)",
        "lore": (
            "Adapted from the Fractured Reality Equipment Compendium: forged from salvaged JCP&L "
            "porcelain substation bells and etched with Thurisaz + Algiz copper bus-bars."
        ),
    },
    {
        "drip_id": "drip_item_flux_silk_snare_mine",
        "category": "Schematic",
        "title": "2x Runic Flux-Silk & C4 Trip-Snare Mines (Tier-2 Tactical)",
        "min_level": 5,
        "min_turn": 2,
        "bc_cost_base": 1400,
        "core_requirement": "Void-Static Shards",
        "slot": "Tactical Belt / Deployable Trap",
        "stats": "4d8 Piercing/Blast + Automatic 1-Turn Root/Pin (Ignores 4 DT on sprinting quadrupeds)",
        "lore": (
            "Extracted from the Fractured Reality Crafting Compendium: combines unbreakable weaver-silk "
            "tethers with Nauthiz-etched directional shrapnel."
        ),
    },
    {
        "drip_id": "drip_item_freon_halberd_kit",
        "category": "Schematic",
        "title": "Niflheim Cryo-Freon Phalanx Upgrade (Buffs Squad Raiders #1–#12)",
        "min_level": 6,
        "min_turn": 3,
        "bc_cost_base": 2600,
        "core_requirement": "1x Tier-2 Glitch or Lineman Core",
        "slot": "Faction Squad Upgrade (All 12 Veteran Raiders)",
        "stats": "Upgrades Veteran Raider Halberds/War-Picks to 2d6+4 (+1d6 Cryo-Brittle, -2 Enemy DT)",
        "lore": (
            "Drawn from the Fractured Reality Faction Armory: pressurizes ShopRite walk-in freezer "
            "freon lines into the shafts of the 12 Veteran Raider breaching halberds."
        ),
    },
    {
        "drip_id": "drip_item_valhalla7_overclock_stims",
        "category": "Schematic",
        "title": "2x Valhalla-7 'Berserker-Zero' Cryo-Adrenaline Injectors",
        "min_level": 6,
        "min_turn": 4,
        "bc_cost_base": 2000,
        "core_requirement": "None (Sponsor Trade Feed)",
        "slot": "Consumable Stim Cache (+2 Aegis Injectors)",
        "stats": "Restores +25 HP, +50 STA, +15 MP, and cools -8% Runic Metabolic Strain on use",
        "lore": (
            "Warlord Skarl's signature arena combat stimulant from the Fractured Reality Compendium, "
            "chilled with Isa-rune rime to purge metabolic graft heat."
        ),
    },
    # --- CATEGORY 2: BESTIARY ANOMALY SIGHTINGS (TIER 1.5 - TIER 2.5) ---
    {
        "drip_id": "drip_beast_shabbecong_skulker",
        "category": "Bestiary",
        "title": "[<Sy-ERR0R!> Shabbecong Culvert Silt-Skulker] (Tier-2 Ambush Predator)",
        "min_level": 5,
        "min_turn": 1,
        "tier": "Tier 2 Vanguard",
        "hp": "82/82",
        "dt": "Calcified Sewer-Slag Carapace DT: 5 (Weak to Sonic/Crushing)",
        "role": "Subterranean Culvert Grapple-Ambushers",
        "telegraph": "Lurks beneath storm-drain grates along Belvidere Ave, firing a 25-ft barbed siphon-tongue (DC 15 DEX or dragged 15 ft toward the storm drain)!",
        "harvestable_loot": "1x Tier-2 Silt-Filter Ley-Core, 2x Calcified Mandible Plates, Acid-Gland Sac",
        "lore": (
            "Cataloged in the Fractured Reality Bestiary: mutated snapping-turtle/arthropod chimera "
            "nesting in the Brick Arch Culverts where Shabbecong Creek runs beneath Washington Borough."
        ),
    },
    {
        "drip_id": "drip_beast_pohatcong_harpy",
        "category": "Bestiary",
        "title": "[Syndicate Orbital Relay Shrike-Drone] (Tier-2 Aerial Spotter)",
        "min_level": 6,
        "min_turn": 3,
        "tier": "Tier 2 Aerial",
        "hp": "68/68",
        "dt": "Chrome-Feather Chassis DT: 4 (Evasive +2 DC to Melee)",
        "role": "High-Altitude Broadcast Laser-Designator & Arc-Diver",
        "telegraph": "Circles 80 feet above Route 57 painting a red target-lock laser on Banki (+2 Enemy Hit next turn unless shot down or blinded)!",
        "harvestable_loot": "1x Syndicate Optical Gyro-Lens, 1x Tier-2 Aerial Capacitor Core (+600 BC Bounty)",
        "lore": (
            "From the Fractured Reality Aerial Bestiary: biomechanical red-tailed hawk hybridized with "
            "Syndicate camera-drone optics to force high-casualty ratings spikes."
        ),
    },
    # --- CATEGORY 3: SECTOR-07882 ATLAS SUB-NODES ---
    {
        "drip_id": "drip_atlas_1926_washington_theatre",
        "category": "Atlas",
        "title": "Sub-Node 3C: 1926 Washington Theatre Roof & Projection Vault (Belvidere Ave)",
        "min_level": 5,
        "min_turn": 1,
        "zone_id": "Zone 3C",
        "zone_name": "1926 Washington Theatre Marquee & Acoustic Projection Vault (Belvidere Ave)",
        "zone_status": "Reconnaissance Unlocked — High-Ground Sniper Overwatch & Acoustic Galdr Amplifier",
        "keywords": ["theatre", "marquee", "balcony", "projector", "stage", "acoustic"],
        "lore": (
            "[FRACTURED REALITY GAZETTEER — 1926 WASHINGTON THEATRE (BELVIDERE AVE)]\n"
            "• Historic red-brick cinema and vaudeville house 100 yards south of the Route 31/57 Crossroads.\n"
            "• Tactical Boon: The 2nd-story iron fire-escape and roof marquee grant +2 High-Ground Ranged Hit "
            "and amplify Seiðr & Galdr vocal invocations across the entire Belvidere Avenue corridor."
        ),
    },
    {
        "drip_id": "drip_atlas_petes_hardware_subvault",
        "category": "Atlas",
        "title": "Sub-Node 3D: Pete's Hardware Basement Forging & Cordite Cache (Belvidere Ave)",
        "min_level": 6,
        "min_turn": 3,
        "zone_id": "Zone 3D",
        "zone_name": "Pete's Hardware Reinforced Cellar & Industrial Fastener Depot",
        "zone_status": "Salvage Cache Identified — High-Tensile Chains, Carbide Drills & Black Powder",
        "keywords": ["pete", "hardware", "cellar", "cordite", "fastener", "chain", "anvil"],
        "lore": (
            "[FRACTURED REALITY GAZETTEER — PETE'S HARDWARE SUB-VAULT (BELVIDERE AVE)]\n"
            "• Reinforced concrete cellar beneath Pete's Hardware containing unlooted spools of 3/8-inch "
            "high-test steel chain, industrial Ramset powder-actuated charges, and copper grounding rods."
        ),
    },
]


def probe_external_fractured_reality_compendium() -> Dict[str, Any]:
    """
    Checks if the full 3.2 MB Fractured Reality backend is mounted on the Webserver
    (/home/sline/antigravity-workspace/backend) and returns its availability metadata
    without loading megabytes into prompt context.
    """
    ws_backend = "/home/sline/antigravity-workspace/backend"
    available_modules: List[str] = []
    if os.path.isdir(ws_backend):
        for fname in (
            "bestiary_compendium.py",
            "bestiary_expansion.py",
            "equipment_crafting_expansion.py",
            "world_atlas.py",
            "companions_and_factions_expansion.py",
            "progression_expansion.py",
        ):
            if os.path.exists(os.path.join(ws_backend, fname)):
                available_modules.append(fname)
    return {
        "mounted_on_host": len(available_modules) > 0,
        "path": ws_backend,
        "modules_detected": available_modules,
        "pacing_mode": "Slow-Drip Trickle Gate (Max 1 Unlock per 3 Turns | 0 Dormant Tokens)",
    }


def get_slow_drip_status(
    world_state: Dict[str, Any],
    character: Dict[str, Any],
    turns_count: int,
) -> Dict[str, Any]:
    """
    Computes how many Slow-Drip Compendium unlocks the player has earned based on
    turn progression (1 unlock per 3 turns, minimum 1 initial unlock) and which
    entries have already been unlocked.
    """
    drip_state = world_state.get("compendium_drip_state")
    if not isinstance(drip_state, dict):
        drip_state = {
            "unlocked_ids": [],
            "last_unlock_turn": 0,
            "total_unlocked": 0,
        }
        world_state["compendium_drip_state"] = drip_state

    unlocked_ids = list(drip_state.get("unlocked_ids", []))
    last_unlock_turn = int(drip_state.get("last_unlock_turn", 0))
    level = int(character.get("level", 6))

    # Strict Slow-Drip Pacing Gate: Max 1 unlock every 3 turns (no bulk catch-up dumping)
    if len(unlocked_ids) == 0:
        can_unlock_now = True
        turns_until_next = 0
    else:
        turns_since_last = int(turns_count) - last_unlock_turn
        can_unlock_now = turns_since_last >= 3
        turns_until_next = max(0, 3 - turns_since_last)

    max_allowed_unlocks = 1 + (max(0, int(turns_count) - 1) // 3)
    remaining_allowance = 1 if (can_unlock_now and len(unlocked_ids) < len(SLOW_DRIP_COMPENDIUM_VAULT)) else 0

    eligible_entries = [
        item
        for item in SLOW_DRIP_COMPENDIUM_VAULT
        if item["drip_id"] not in unlocked_ids
        and level >= int(item.get("min_level", 1))
        and int(turns_count) >= int(item.get("min_turn", 1))
    ]

    unlocked_entries = [
        item for item in SLOW_DRIP_COMPENDIUM_VAULT if item["drip_id"] in unlocked_ids
    ]

    return {
        "can_unlock_now": can_unlock_now and len(eligible_entries) > 0,
        "remaining_allowance": remaining_allowance,
        "max_allowed_unlocks": max_allowed_unlocks,
        "unlocked_count": len(unlocked_ids),
        "total_vault_size": len(SLOW_DRIP_COMPENDIUM_VAULT),
        "turns_until_next_drip": turns_until_next,
        "eligible_entries": eligible_entries,
        "unlocked_entries": unlocked_entries,
        "host_bridge": probe_external_fractured_reality_compendium(),
    }


def unlock_slow_drip_entry(
    drip_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
    worldbook: Dict[str, Any],
    turns_count: int,
    trade_discount_pct: int = 25,
) -> Tuple[bool, str]:
    """
    Slowly integrates ONE selected Fractured Reality Compendium entry into the active campaign:
      - Schematic: Deducts discounted BC cost and adds the item/upgrade to character equipment or squad.
      - Bestiary: Spawns the creature as a Spotlight Individual Enemy SubAgent in the active zone.
      - Atlas: Adds the sub-node to world_state['zones'] and registers a 0-token dormant Worldbook entry.
    """
    status = get_slow_drip_status(world_state, character, turns_count)
    if status["remaining_allowance"] <= 0:
        return (
            False,
            f"Slow-Drip Pacing Gate Active: 0 Unlocks remaining right now. Complete {status['turns_until_next_drip']} more turn(s) to earn the next Compendium Drip.",
        )

    entry = next((e for e in SLOW_DRIP_COMPENDIUM_VAULT if e["drip_id"] == drip_id), None)
    if not entry:
        return False, f"Compendium entry '{drip_id}' not found."

    drip_state = world_state.setdefault("compendium_drip_state", {"unlocked_ids": [], "last_unlock_turn": 0, "total_unlocked": 0})
    if drip_id in drip_state.get("unlocked_ids", []):
        return False, f"'{entry['title']}' has already been unlocked in this campaign."

    cat = entry["category"]
    if cat == "Schematic":
        # Apply Fourth-Wall Crowd-Worker (20%) + Viewer Rating Trade Discount (up to 25%) = up to 45% off
        total_disc = min(0.50, (20 + int(trade_discount_pct)) / 100.0)
        final_cost = round(int(entry.get("bc_cost_base", 1500)) * (1.0 - total_disc))
        wallet = int(character.get("broadcast", {}).get("bc_wallet", 0))
        if wallet < final_cost:
            return False, f"Insufficient Broadcast Credits: Need {final_cost:,} BC (have {wallet:,} BC)."

        character["broadcast"]["bc_wallet"] = wallet - final_cost
        if drip_id == "drip_item_valhalla7_overclock_stims":
            cons = character.setdefault("consumables", {"hemostatic_salves": 3, "aegis_injectors": 1, "breaching_charges": 2, "hel_typer_ammo": 80})
            cons["aegis_injectors"] = int(cons.get("aegis_injectors", 1)) + 2
        elif drip_id == "drip_item_flux_silk_snare_mine":
            cons = character.setdefault("consumables", {"hemostatic_salves": 3, "aegis_injectors": 1, "breaching_charges": 2, "hel_typer_ammo": 80})
            cons["breaching_charges"] = int(cons.get("breaching_charges", 2)) + 2
        elif drip_id == "drip_item_freon_halberd_kit":
            for s in squad:
                if "Veteran Raider" in s.get("name", ""):
                    s["loadout"] = s.get("loadout", "").replace("2d6+2", "2d6+4 Cryo-Freon")
        character.setdefault("equipment", []).append(
            {
                "name": entry["title"],
                "slot": entry["slot"],
                "stats": entry["stats"],
                "durability": "100/100",
            }
        )
        msg = f"Forged & Unlocked [{entry['title']}] for {final_cost:,} BC (Discounted from {entry['bc_cost_base']:,} BC)!"

    elif cat == "Bestiary":
        world_state.setdefault("enemy_subagents", []).append(
            {
                "id": f"enemy_{drip_id}_{int(time.time())}",
                "category": "Fractured Reality Compendium Sighting (Slow-Drip)",
                "tier": entry["tier"],
                "name": entry["title"],
                "role": entry["role"],
                "hp": entry["hp"],
                "dt": entry["dt"],
                "location": world_state.get("current_location", "Sector-07882"),
                "cooldowns": "Ready",
                "telegraph": entry["telegraph"],
                "harvestable_loot": entry["harvestable_loot"],
                "active": True,
            }
        )
        msg = f"Slow-Drip Bestiary Sighting Tracked: {entry['title']} added to active encounter radar!"

    else:  # Atlas
        world_state.setdefault("zones", []).append(
            {
                "id": entry["zone_id"],
                "name": entry["zone_name"],
                "status": entry["zone_status"],
            }
        )
        wb_entries = worldbook.setdefault("entries", [])
        if not any(w.get("uid") == drip_id for w in wb_entries):
            wb_entries.append(
                {
                    "uid": drip_id,
                    "title": entry["title"],
                    "keywords": entry.get("keywords", ["theatre", "belvidere"]),
                    "constant": False,
                    "enabled": True,
                    "priority": 84,
                    "content": entry["lore"],
                }
            )
        msg = f"Slow-Drip Atlas Sub-Node Unlocked: {entry['title']} (0-Token Dormant Worldbook Entry Added)!"

    drip_state.setdefault("unlocked_ids", []).append(drip_id)
    drip_state["last_unlock_turn"] = int(turns_count)
    drip_state["total_unlocked"] = len(drip_state["unlocked_ids"])
    return True, msg
