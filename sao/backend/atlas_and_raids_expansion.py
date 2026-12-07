"""
SAO TTRPG V2 Master Expansion — Requirement R4:
100-Mile 58-Zone Geospatial Atlas, Safe-Zone Hubs, Highway Data-Trenches,
Systemic Multi-Solution Dungeon Puzzles, and All 6 Planetary Spire Raids.

Epicenter: Washington Borough, Warren County, NJ (40.7584° N, 74.9793° W)
"""

from typing import Dict, List, Any, Optional
import copy


# ==============================================================================
# 1. ATLAS_58_ZONES — 100-MILE CONCENTRIC RADIAL RINGS & 3 VERTICAL LAYERS
# ==============================================================================
# Ring 1: 0–20 Miles (14 Zones) — Warren / Hunterdon / Morris Core
# Ring 2: 20–50 Miles (22 Zones) — Skylands, Poconos, Lehigh Valley, Bucks, Princeton
# Ring 3: 50–100 Miles (22 Zones) — Hudson Highlands, Catskills, Coal Region,
#                                   Susquehanna, Philadelphia, Pine Barrens, NYC/Long Island
# Total: 58 Canonical Zones

ATLAS_58_ZONES: Dict[str, Dict[str, Any]] = {
    # --------------------------------------------------------------------------
    # RING 1: 0–20 MILES (14 ZONES) — WARREN / HUNTERDON / MORRIS CORE
    # --------------------------------------------------------------------------
    "washington_borough_safe_zone": {
        "id": "washington_borough_safe_zone",
        "name": "Washington Borough Safe-Zone (The Sanctuary Hub)",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.7584° N, 74.9793° W",
        "distance_bearing": "0.0 mi (Epicenter)",
        "elevation_or_depth": "489 ft ASL",
        "level_range": [1, 10],
        "is_safe_zone": True,
        "controlling_faction": "The Vanguard Coalition",
        "system_merge_lore": (
            "The primary Cardinal Sanctuary of Warren County. The intersection of Route 57 and Route 31 "
            "at the old Borough Hall and clocktower was converted at 08:14:22 EST on Day Zero into a "
            "1.2-mile-diameter Translucent Hex-Shielded Safe-Zone anchored by a 60-foot Azure Teleport Gate Plaza."
        ),
        "environmental_hazard_mechanic": (
            "Cardinal Peace-Field: All unconsented hostile actions trigger the Immortal Object Seal "
            "and dispatch Level 90 Automated Sentinel Halberdiers."
        ),
        "sub_dungeon_floors": [
            "Shabbecong Creek Culvert Undercroft (Tutorial Sewer Floor, Lv 1-2)",
            "Morris Canal Basin Sunken Lock-Chamber (Lv 2-4)"
        ],
        "native_monsters": [
            "Rusted Scavenger Hound (Outside Perimeter, Lv 1)",
            "Culvert Slime-mite (Undercroft, Lv 1)"
        ],
        "signature_yields_and_grafts": [
            "Sanctuary Return Crystal",
            "Vanguard Iron Ration",
            "Shabbecong Filter-Mesh (Tier I)"
        ]
    },
    "pohatcong_mountain_ridge": {
        "id": "pohatcong_mountain_ridge",
        "name": "Pohatcong Mountain Ridge & Aethelgard Spire Base",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.7350° N, 74.9950° W",
        "distance_bearing": "1.8 mi SSW",
        "elevation_or_depth": "890–1,140 ft ASL",
        "level_range": [1, 10],
        "is_safe_zone": False,
        "controlling_faction": "Contested (Vanguard Patrols / The Iron Choir)",
        "system_merge_lore": (
            "The Precambrian granitic gneiss ridge immediately south of Washington Borough. "
            "At its highest crest, the System Merge erupted a 10-Floor obsidian-and-basalt megastructure: "
            "Floor 1 of the Pohatcong Spire (The Rusted Ironwatch)."
        ),
        "environmental_hazard_mechanic": (
            "Aether-Wind Gusts: Every 4 rounds on exposed ridgelines, DC 11 STR save or be pushed 10 ft "
            "toward granitic cliff ledges; metal weapons hum with +1 Lightning resonance."
        ),
        "sub_dungeon_floors": [
            "Pohatcong Spire Floor 1: Overgrown Granite Atrium",
            "Pohatcong Spire Floor 5: Harmonic Resonance Vault",
            "Pohatcong Spire Floor 10: Throne of the Bell-Warden"
        ],
        "native_monsters": [
            "Granite-Back Boar (Lv 2)",
            "Pine-Needle Razor Wolf (Lv 3)",
            "Iron-Tuft Screecher Owl (Lv 4)",
            "Kaelen the Bell-Warden (Floor 10 Boss, Lv 10)"
        ],
        "signature_yields_and_grafts": [
            "Granite-Boar Tusk Plating (Leather/Chest Graft)",
            "Resonant Gneiss Shard",
            "Chime-Signet of the First Bell [LA-Unique]"
        ]
    },
    "oxford_furnace_deep_mines": {
        "id": "oxford_furnace_deep_mines",
        "name": "Oxford Furnace & Deep Magnetite Mines",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.8037° N, 75.0110° W",
        "distance_bearing": "3.5 mi NNW",
        "elevation_or_depth": "510 ft ASL to -2,700 ft Subterranean",
        "level_range": [4, 14],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir",
        "system_merge_lore": (
            "Built around the historic 1741 colonial blast furnace, the System Merge tore open the "
            "sealed McKinley, Washington, and Slope No. 3 magnetite shafts into a 6-stratum subterranean "
            "forge-cathedral pulsing with molten slag rivers and magnetic anomalies."
        ),
        "environmental_hazard_mechanic": (
            "Magnetite Pull & Slag Fumes: Heavy metallic armor suffers -5 ft movement speed; "
            "unfiltered inhalation in Strata 3–6 requires DC 13 CON save per 10 min or 1 level of Slag-Choke."
        ),
        "sub_dungeon_floors": [
            "Stratum 1: 1741 Colonial Slag-Hearth (-100 ft)",
            "Stratum 3: McKinley Magnetite Drift (-1,200 ft)",
            "Stratum 6: The Molten Crucible Core (-2,700 ft)"
        ],
        "native_monsters": [
            "Magnetite Carapace Beetle (Lv 5)",
            "Slag-Vein Salamander (Lv 8)",
            "Cinder-Hulk Automaton (Lv 12)",
            "Ignis-741, The Colonial Hearth-Colossus (Stratum 6 Boss, Lv 14)"
        ],
        "signature_yields_and_grafts": [
            "Oxford Raw Magnetite Ingot",
            "Slag-Heart Core (Weapon Graft: +1d4 Fire Damage)",
            "1741 Crucible Tuyere"
        ]
    },
    "roaring_rock_boulder_field": {
        "id": "roaring_rock_boulder_field",
        "name": "Roaring Rock Glacial Boulder Field",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.7420° N, 74.9880° W",
        "distance_bearing": "1.8 mi SSW",
        "elevation_or_depth": "650–920 ft ASL",
        "level_range": [1, 6],
        "is_safe_zone": False,
        "controlling_faction": "The Vanguard Coalition (Training Grounds)",
        "system_merge_lore": (
            "A Wisconsin-glaciation gneiss boulder gorge where subterranean mountain streams roar beneath "
            "cyclopean rocks. The System amplified the acoustic roar into a natural sonic resonance chamber."
        ),
        "environmental_hazard_mechanic": (
            "Sub-Boulder Acoustic Roar: Perception checks relying on hearing are made at Disadvantage; "
            "Thunder/Sonic damage deals +2 bonus damage across the wet gneiss boulders."
        ),
        "sub_dungeon_floors": [
            "Echoing Gneiss Crevasse (Sub-Boulder Grotto, Lv 2-5)"
        ],
        "native_monsters": [
            "Moss-Shell Crag Crab (Lv 2)",
            "Roaring Brook Salamander (Lv 3)",
            "Echo-Stalker Lynx (Lv 5)"
        ],
        "signature_yields_and_grafts": [
            "Acoustic Gneiss Core",
            "Crag-Shell Buckler Plate",
            "Echo-Lynx Sinew Bowstring"
        ]
    },
    "merrill_creek_reservoir": {
        "id": "merrill_creek_reservoir",
        "name": "Merrill Creek Reservoir (225-ft Submerged Intake Tower)",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.7375° N, 75.0914° W",
        "distance_bearing": "6.0 mi WSW",
        "elevation_or_depth": "720 ft ASL (Surface) to -225 ft Bathymetric",
        "level_range": [8, 15],
        "is_safe_zone": False,
        "controlling_faction": "The Laughing Coffin Remnant / Blood Shroud Syndicate",
        "system_merge_lore": (
            "A 650-acre pumped-storage reservoir atop Scott's Mountain ringed by 2,100 acres of dark hemlock "
            "forest. Its 225-foot-deep concrete intake tower and 3.5-mile hydraulic tunnel to the Delaware River "
            "were converted into the inverted aquatic fortress of the Blood Shroud red-player syndicate."
        ),
        "environmental_hazard_mechanic": (
            "Hydraulic Vortex & Barometric Crush: Below -100 ft, swimming costs 2x Stamina unless equipped "
            "with a Bathymetric Gill-Graft; every 10 rounds the intake turbines cycle, pulling swimmers 20 ft "
            "toward the intake grates (DC 14 ATH save)."
        ),
        "sub_dungeon_floors": [
            "Drowned Hemlock Shelf (-40 ft)",
            "Intake Tower Inspection Shafts (-120 ft)",
            "The Abyssal Turbine Vault & Blood Shroud Safehouse (-225 ft)"
        ],
        "native_monsters": [
            "Abyssal Sturgeon-Drake (Lv 9)",
            "Intake Barnacle Golem (Lv 11)",
            "Blood Shroud Red-Cursor Executioner (Lv 13)",
            "Hydra of the Surge-Tunnel (Depths Boss, Lv 15)"
        ],
        "signature_yields_and_grafts": [
            "Sturgeon-Drake Gill Membrane (Breathing Graft: 30 min Underwater Respiration)",
            "Pressurized Turbine Alloy",
            "Blood-Shroud Cloaking Cipher"
        ]
    },
    "round_valley_reservoir": {
        "id": "round_valley_reservoir",
        "name": "Round Valley Reservoir (180-ft Drowned Cushetunk Crater)",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.6151° N, 74.8355° W",
        "distance_bearing": "12.5 mi SE",
        "elevation_or_depth": "385 ft ASL to -180 ft Bathymetric",
        "level_range": [12, 18],
        "is_safe_zone": False,
        "controlling_faction": "Wild / Unclaimed (Sunken Leviathan Territory)",
        "system_merge_lore": (
            "Formed inside the natural ring-dike horseshoe of Cushetunk Mountain, this 2,350-acre, 180-foot-deep "
            "sapphire basin hides the drowned 1950s town of Lebanon Valley at its floor, now transformed by the "
            "System into a bioluminescent sunken cathedral-ruin."
        ),
        "environmental_hazard_mechanic": (
            "Bermuda-Triangle Updrafts & Thermocline Freeze: Sudden surface microbursts capsize Tier I rafts "
            "(DC 13 Water Vehicles); below the -80 ft thermocline, creatures take 1d6 Cold damage per 5 min "
            "without thermal insulation."
        ),
        "sub_dungeon_floors": [
            "Cushetunk Diabase Reef (-60 ft)",
            "Drowned Lebanon Valley Steeple Plaza (-140 ft)",
            "The 180-Foot Abyssal Trench (-180 ft)"
        ],
        "native_monsters": [
            "Thermocline Glass-Eel (Lv 12)",
            "Drowned Bell-Ringer Specter (Lv 14)",
            "Cushetunk Plesiosaur-Construct (Lv 16)",
            "Thalassor, The Sapphire Leviathan (Trench Boss, Lv 18)"
        ],
        "signature_yields_and_grafts": [
            "Sapphire Thermocline Scale (Armor Graft: Cold Resistance)",
            "Drowned Steeple Bronze",
            "Abyssal Lantern Organ"
        ]
    },
    "spruce_run_reservoir": {
        "id": "spruce_run_reservoir",
        "name": "Spruce Run Reservoir & Clinton Red Mill Refinery",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.6368° N, 74.9102° W",
        "distance_bearing": "9.1 mi SSE",
        "elevation_or_depth": "273 ft ASL to -75 ft Bathymetric",
        "level_range": [7, 14],
        "is_safe_zone": True,
        "controlling_faction": "The Aethelgard Artisans Guild",
        "system_merge_lore": (
            "The historic 1810 Clinton Red Mill and its adjacent 200-foot limestone quarry cliffs along the "
            "South Branch Raritan River were merged into a massive hydro-kinetic Aether-Crushing Refinery "
            "protected by a localized Artisan Safe-Zone perimeter, while the shallow silt-flats of Spruce Run "
            "Reservoir teem with amphibious crystal-beasts."
        ),
        "environmental_hazard_mechanic": (
            "Limestone Silt-Fog (Reservoir Flats): Obscures vision beyond 30 ft at dawn/dusk; "
            "Red Mill Waterwheel Aura grants +2 bonus to Smithing and Alchemy checks inside the mill."
        ),
        "sub_dungeon_floors": [
            "Mulligan Limestone Quarry Caverns (Lv 7-10)",
            "Spruce Run Spillway Sluice-Gate (Lv 10-14)"
        ],
        "native_monsters": [
            "Limestone Shell-Snapper (Lv 8)",
            "Silt-Lurker Gar (Lv 10)",
            "Quarry Calc-Gargoyle (Lv 12)"
        ],
        "signature_yields_and_grafts": [
            "Refined Raritan Flux-Sand",
            "Calcified Snapper Scute",
            "Red Mill Hydro-Gear"
        ]
    },
    "musconetcong_gorge_tunnel": {
        "id": "musconetcong_gorge_tunnel",
        "name": "Musconetcong Gorge & Pattenburg Lehigh Valley Tunnel",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.6580° N, 75.0450° W",
        "distance_bearing": "7.8 mi SSW",
        "elevation_or_depth": "450 ft ASL to -480 ft Subterranean",
        "level_range": [6, 12],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Rail-Dredger Sect)",
        "system_merge_lore": (
            "Cutting nearly a mile straight through the Musconetcong Mountain gneiss, the twin bores of the "
            "1875 Pattenburg and 1928 Musconetcong Lehigh Valley Railroad Tunnels have become an underground "
            "dreadnought rail-dungeon haunted by piston-driven ghost locomotives."
        ),
        "environmental_hazard_mechanic": (
            "Phantom Express Surge: Every 6 rounds, a spectral coal-engine barrels down Track 1; creatures on "
            "the ballast must succeed on a DC 13 DEX save to leap into a wall alcove or take 3d8 Bludgeoning + "
            "2d6 Fire damage."
        ),
        "sub_dungeon_floors": [
            "1875 Brick-Arch West Portal",
            "Central Ventilation Shaft Sump (-480 ft)",
            "Derailment Roundhouse Vault"
        ],
        "native_monsters": [
            "Ballast-Spike Crawler (Lv 6)",
            "Soot-Wraith Brakeman (Lv 9)",
            "Boiler-Core Juggernaut No. 402 (Tunnel Boss, Lv 12)"
        ],
        "signature_yields_and_grafts": [
            "Lehigh Bessemer Rail-Spike",
            "Pressurized Steam-Piston (Arm Graft: +1d6 Shove/Bludgeon)",
            "Brakeman's Brass Lantern"
        ]
    },
    "jenny_jump_ghost_lake": {
        "id": "jenny_jump_ghost_lake",
        "name": "Jenny Jump State Forest & Ghost Lake (Shades of Death Road)",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.8920° N, 74.9180° W",
        "distance_bearing": "9.8 mi NNE",
        "elevation_or_depth": "1,112 ft ASL (Ridge) / 620 ft ASL (Ghost Lake)",
        "level_range": [8, 16],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch",
        "system_merge_lore": (
            "Rising sharply above the Great Meadows mucklands and the 7-mile ribbon of Shades of Death Road, "
            "Jenny Jump's 1.6-billion-year-old gneiss thrust fault and the limestone sinkhole cave inside "
            "Ghost Lake ('The Fairy Hole') merged into a dense necrotic-anomaly mist zone."
        ),
        "environmental_hazard_mechanic": (
            "Malaria-Miasma & Glitch-Fog: Along Shades of Death Road at night, creatures without Miasma Masks "
            "make a DC 13 WIS save against Phantom Hallucination; inside Fairy Hole Cave, healing potions "
            "restore 50% less HP unless purified."
        ),
        "sub_dungeon_floors": [
            "Fairy Hole Submerged Limestone Sink-Cave",
            "U.A.C.J. Observatory Star-Dome Ruins (1,112 ft Crest)",
            "Lenape Bone-Pit Chasm"
        ],
        "native_monsters": [
            "Muckland Bog-Stalker (Lv 8)",
            "Shades-Road Headless Highwayman (Lv 11)",
            "Fairy-Hole Calcified Banshee (Lv 14)",
            "Morcant the Glitch-Seer (Observatory Boss, Lv 16)"
        ],
        "signature_yields_and_grafts": [
            "Ghost-Lake Ectoplasmic Pearl",
            "Observatory Refractor Lens (Helm Graft: True-Sight 15 ft vs Illusions)",
            "Peat-Bog Preservative Resin"
        ]
    },
    "changewater_castners_cut": {
        "id": "changewater_castners_cut",
        "name": "Changewater Gorge & Castner's Cut",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.7380° N, 74.9350° W",
        "distance_bearing": "2.6 mi ESE",
        "elevation_or_depth": "390 ft ASL",
        "level_range": [3, 8],
        "is_safe_zone": False,
        "controlling_faction": "The Vanguard Coalition (Forward Checkpoint)",
        "system_merge_lore": (
            "Where the Lackawanna Old Road Viaduct and Castner's rock-cut slice above the Musconetcong River "
            "just east of Washington Borough. The blasted granite trench and drowned mill-race form a natural "
            "chokepoint guarding the eastern approach to the Sanctuary."
        ),
        "environmental_hazard_mechanic": (
            "Viaduct Crosswind & Rockfall: Ranged attacks from the 80-foot concrete viaduct arches gain +2 "
            "high-ground accuracy, while sonic explosions in the rock-cut trigger DC 11 DEX rockslides."
        ),
        "sub_dungeon_floors": [
            "Changewater Snuff-Mill Cellar Vaults (Lv 3-6)",
            "Castner's Dynamite Cache Magazine (Lv 5-8)"
        ],
        "native_monsters": [
            "River-Gorge Snapper (Lv 3)",
            "Cut-Stone Gargoyle Imp (Lv 5)",
            "Viaduct Iron-Spider (Lv 7)"
        ],
        "signature_yields_and_grafts": [
            "Lackawanna Concrete Core-Shard",
            "Iron-Spider Spinneret (Grapple-Line Component)",
            "Changewater Millstone Grit"
        ]
    },
    "phillipsburg_easton_confluence": {
        "id": "phillipsburg_easton_confluence",
        "name": "Phillipsburg-Easton Delaware Confluence ('The Forks of the Delaware')",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.6912° N, 75.1907° W",
        "distance_bearing": "12.5 mi WSW",
        "elevation_or_depth": "160–310 ft ASL / -65 ft Confluence Trench",
        "level_range": [10, 18],
        "is_safe_zone": True,
        "controlling_faction": "The Vanguard Coalition / Free Bridge Toll-Guard",
        "system_merge_lore": (
            "Where the Lehigh River pours into the Delaware across five historic steel and suspension bridges "
            "(Northampton Street 'Free Bridge', Roebling Canal Aqueduct, and cantilever rail spans). The bridge "
            "piers form a fortified twin-state Safe-Zone Citadel suspended above turbulent class-IV abyssal rapids."
        ),
        "environmental_hazard_mechanic": (
            "Confluence Undertow: Falling from the bridge decks into the Fork Rapids requires a DC 15 STR "
            "(Athletics) check each round to avoid being swept into the submerged Lehigh Dam hydraulic boil."
        ),
        "sub_dungeon_floors": [
            "Morris & Delaware Canal Lock No. 1 Sunken Chamber",
            "Northampton Bridge Pier Caisson Vault (-65 ft)",
            "Easton Centre Square Soldier-Monument Crypt"
        ],
        "native_monsters": [
            "Confluence Hellbender Drake (Lv 11)",
            "Roebling Cable-Scuttler (Lv 13)",
            "Lehigh Dam Hydraulic Kraken-Spawn (Lv 17)"
        ],
        "signature_yields_and_grafts": [
            "Roebling Spun Wire-Rope",
            "Hellbender Mucus Gland (Acid-Resist Graft)",
            "Forks Toll-Master Signet"
        ]
    },
    "belvidere_bastion": {
        "id": "belvidere_bastion",
        "name": "Belvidere Bastion & Pequest River Confluence",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.8287° N, 75.0777° W",
        "distance_bearing": "7.1 mi NW",
        "elevation_or_depth": "265 ft ASL",
        "level_range": [5, 10],
        "is_safe_zone": True,
        "controlling_faction": "The Vanguard Coalition (County Seat Garrison)",
        "system_merge_lore": (
            "The Victorian county seat of Warren County at the confluence of the Pequest and Delaware Rivers. "
            "Garrett Wall Park and the 1826 County Courthouse are ringed by a secondary Safe-Zone barrier, "
            "serving as the northern staging ground for expeditions toward the Delaware Water Gap."
        ),
        "environmental_hazard_mechanic": (
            "Pequest Mist-Veil: Morning river fog grants +2 Stealth along the rivermouth; Courthouse Bell "
            "tolls on the hour, clearing Charmed/Frightened conditions within 500 yards."
        ),
        "sub_dungeon_floors": [
            "1826 Courthouse Debtors' Gaol Sub-Basement (Lv 5-8)",
            "Riverton Warren Foundry Rivermouth Ruins (Lv 7-10)"
        ],
        "native_monsters": [
            "Pequest Trout-Lurker (Lv 5)",
            "Victorian Iron-Fence Mimic (Lv 7)",
            "Foundry Slag-Hound (Lv 9)"
        ],
        "signature_yields_and_grafts": [
            "Belvidere Cast-Iron Filigree",
            "Pequest Silver-Scale",
            "Courthouse Bailiff's Writ"
        ]
    },
    "hacklebarney_iron_bark_gorge": {
        "id": "hacklebarney_iron_bark_gorge",
        "name": "Hacklebarney Iron-Bark Gorge & Black River Mines",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.7458° N, 74.7269° W",
        "distance_bearing": "13.3 mi E",
        "elevation_or_depth": "480–690 ft ASL",
        "level_range": [8, 14],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild (Foraging Charter)",
        "system_merge_lore": (
            "A deep glacial hemlock ravine where Rhinehart and Trout Brooks plunge into the Black River past "
            "19th-century open-pit iron trenches. The ancient eastern hemlocks absorbed the dissolved magnetite "
            "in the soil during the Merge, mutating into metallic 'Iron-Bark' treants."
        ),
        "environmental_hazard_mechanic": (
            "Metallic Root-Snare: The gorge floor is laced with magnetic hemlock roots; creatures wearing "
            "metal boots treat the ravine floor as difficult terrain unless they pass a DC 12 STR check."
        ),
        "sub_dungeon_floors": [
            "Hacklebarney Open-Cut Magnetite Trench",
            "Black River Drowned Bloomery Forge",
            "Hollow of the Elder Iron-Hemlock"
        ],
        "native_monsters": [
            "Iron-Bark Sapling Treant (Lv 9)",
            "Black-River Brook Wyrm (Lv 11)",
            "Old Tsuga, The Magnetite Elder-Tree (Gorge Boss, Lv 14)"
        ],
        "signature_yields_and_grafts": [
            "Hacklebarney Iron-Bark Heartwood (Bow/Staff Core)",
            "Magnetic Sap-Resin",
            "Bloomery Sponge-Iron"
        ]
    },
    "edison_ogden_mine": {
        "id": "edison_ogden_mine",
        "name": "Edison's 480-Gauss Ogden Mine & Sparta Electromagnetic Rift",
        "ring": "Ring 1 (0-20 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "41.0450° N, 74.5910° W",
        "distance_bearing": "19.8 mi NE (Outer Ring 1 Boundary)",
        "elevation_or_depth": "1,180 ft ASL to -650 ft Open-Cut & Shafts",
        "level_range": [16, 22],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (High-Gauss Synod)",
        "system_merge_lore": (
            "On Sparta Mountain, where Thomas Edison built the world's largest electromagnetic ore-separation "
            "plant in the 1890s over a 480-Gauss magnetic anomaly, the System resurrected Edison's giant "
            "steam-crushers and dynamo towers as a crackling, levitating magnetic hellscape."
        ),
        "environmental_hazard_mechanic": (
            "480-Gauss Magnetic Inversion: Ferrous weapons and ammunition suffer a -2 attack penalty unless "
            "degaussed; unanchored metal objects under 10 lbs float toward the Dynamo Spire ceiling."
        ),
        "sub_dungeon_floors": [
            "Edison's Giant Roll-Crusher Ruin",
            "The 480-Gauss Magnetic Separator Hall",
            "Ogden Deep Magnetite Shaft (-650 ft)"
        ],
        "native_monsters": [
            "Gauss-Arc Construct (Lv 17)",
            "Briquette-Press Golem (Lv 19)",
            "Lodestone Wyvern (Lv 20)",
            "Arch-Dynamo Wizard of Menlo-Sparta (Boss, Lv 22)"
        ],
        "signature_yields_and_grafts": [
            "480-Gauss Lodestone Core (Weapon Graft: Magnetic Disarm DC 15)",
            "Edison Copper Coil-Winding",
            "Degaussed Titanium Ingot"
        ]
    },

    # --------------------------------------------------------------------------
    # RING 2: 20–50 MILES (22 ZONES) — SKYLANDS, POCONOS, LEHIGH, BUCKS, PRINCETON
    # --------------------------------------------------------------------------
    "mount_hope_new_leonard_shaft": {
        "id": "mount_hope_new_leonard_shaft",
        "name": "Mount Hope Mine (New Leonard 2,694-ft Abyssal Shaft)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.9285° N, 74.5442° W",
        "distance_bearing": "25.4 mi ENE",
        "elevation_or_depth": "880 ft ASL to -2,694 ft Subterranean",
        "level_range": [20, 30],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Cathedral Headquarters)",
        "system_merge_lore": (
            "One of the oldest continuously worked iron mines in America (1710–1978). Its 2,694-foot vertical "
            "New Leonard Shaft—plunging 1,800 feet below sea level—has been converted by the Iron Choir into "
            "their supreme subterranean Basilica of the Machine God."
        ),
        "environmental_hazard_mechanic": (
            "Abyssal Hoist Drop & Geothermal Pressure: Below -1,500 ft, ambient rock temperature reaches 115°F "
            "(DC 14 CON save per hour vs Exhaustion); hoist cable snaps are triggered by sonic skills."
        ),
        "sub_dungeon_floors": [
            "1710 Ford-Faesch Colonial Adit (-200 ft)",
            "Brown-Taylor Ore-Shoot (-1,400 ft)",
            "New Leonard 2,694-ft Sump Cathedral (-2,694 ft)"
        ],
        "native_monsters": [
            "Choir Forge-Acolyte Cyborg (Lv 22)",
            "Deep-Crust Magnetite Behemoth (Lv 26)",
            "Arch-Deacon Vulkanos, Voice of the Shaft (Boss, Lv 30)"
        ],
        "signature_yields_and_grafts": [
            "New Leonard Abyssal Steel",
            "Pneumatic Hoist-Tendon (Leg Graft: +15 ft Vertical Leap)",
            "Choir Binary Catechism Tablet"
        ]
    },
    "sterling_hill_rainbow_cavern": {
        "id": "sterling_hill_rainbow_cavern",
        "name": "Sterling Hill UV-Fluorescent Zinc Mine ('The Rainbow Cavern')",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "41.0834° N, 74.6054° W",
        "distance_bearing": "29.5 mi NE",
        "elevation_or_depth": "620 ft ASL to -2,550 ft Subterranean",
        "level_range": [22, 32],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild / Children of the Glitch",
        "system_merge_lore": (
            "Famed on Old Earth for the richest zinc ore body on the planet and over 350 mineral species. "
            "Under the System Merge, the shortwave UV lamps of the Rainbow Tunnel fused with the willemite "
            "and calcite veins, turning the 35 miles of tunnels into a blinding neon-green and crimson-orange "
            "ultraviolet crystal labyrinth."
        ),
        "environmental_hazard_mechanic": (
            "Shortwave UV Radiation Pulse: Exposed skin/eyes without UV-Polarized Visors or Willemite Salve "
            "suffer 1d8 Radiant damage per 10 min and Disadvantage on sight-based checks; stealth in dark "
            "gear glows neon violet unless coated in Franklinite dust."
        ),
        "sub_dungeon_floors": [
            "The Rainbow UV Adit (Surface Level)",
            "The Lamp Room & 1,850-ft Inclined Shaft",
            "The -2,550 ft Franklinite-Willemite Geode Core"
        ],
        "native_monsters": [
            "Willemite Neon-Scorpion (Lv 23)",
            "Calcite Prism-Stalker (Lv 27)",
            "Franklinite UV-Gargoyle (Lv 29)",
            "Lumina-358, The Fluorescent Sovereign (Boss, Lv 32)"
        ],
        "signature_yields_and_grafts": [
            "Fluorescent Willemite Crystal (Weapon Graft: +1d6 Radiant & Reveals Invisible)",
            "Franklinite Stealth-Powder",
            "Shortwave Prism Lens"
        ]
    },
    "hibernia_underground_railroad": {
        "id": "hibernia_underground_railroad",
        "name": "Hibernia Underground Electric Ore Railroad & Bat Sanctuary",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.9554° N, 74.4879° W",
        "distance_bearing": "28.8 mi ENE",
        "elevation_or_depth": "780 ft ASL to -1,600 ft Subterranean",
        "level_range": [18, 25],
        "is_safe_zone": False,
        "controlling_faction": "Wild (Sonar-Swarm Hive)",
        "system_merge_lore": (
            "A 1.5-mile-long magnetite vein worked since 1765, featuring an underground electric trolley "
            "railroad and New Jersey's largest hibernaculum of 30,000 bats. The Merge fused the overhead "
            "trolley wires with the bat colony into a terrifying arc-lightning sonar hive."
        ),
        "environmental_hazard_mechanic": (
            "30,000-Wing Ultrasonic Storm: Casting verbal spells or making loud metallic noises triggers "
            "a swarm-dive (DC 14 DEX save or 3d6 Piercing + 2d6 Lightning damage and Deafened for 1 minute)."
        ),
        "sub_dungeon_floors": [
            "1895 Hibernia Tunnel Portal",
            "Subterranean Electric Trolley Drift (-800 ft)",
            "The Great Roost Chasm (-1,600 ft)"
        ],
        "native_monsters": [
            "Volt-Wing Vesper Bat (Lv 18)",
            "Trolley-Wire Arc Crawler (Lv 21)",
            "Noctule-Prime, The Megavolt Chiroptera (Boss, Lv 25)"
        ],
        "signature_yields_and_grafts": [
            "Chiroptera Sonar-Membrane (Ear Graft: Blindsight 30 ft)",
            "Hibernia Trolley Copper-Busbar",
            "Guano Nitre-Charge"
        ]
    },
    "picatinny_arsenal_citadel": {
        "id": "picatinny_arsenal_citadel",
        "name": "Picatinny Arsenal 600-Bunker Munitions Citadel",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.9462° N, 74.5682° W",
        "distance_bearing": "24.8 mi ENE",
        "elevation_or_depth": "710–1,220 ft ASL (Green Pond Mountain Gorge)",
        "level_range": [25, 38],
        "is_safe_zone": False,
        "controlling_faction": "Automated U.S. Ordnance Defense Grid / The Iron Choir",
        "system_merge_lore": (
            "Spanning 6,400 acres in the Green Pond Mountain valley with over 600 earth-covered concrete "
            "ammunition igloos and experimental energetics labs. The System Merge converted the entire military "
            "installation into a live-fire Magi-Tech Siege Fortress patrolled by autonomous railgun walkers."
        ),
        "environmental_hazard_mechanic": (
            "1926 Lake Denmark Sympathetic Detonation Aura: Fire or Lightning damage dealt within 30 ft of "
            "an unsealed Munitions Igloo has a 25% chance to trigger a Chain-Blast (6d10 Force/Fire damage, "
            "30-ft radius, DC 16 DEX save)."
        ),
        "sub_dungeon_floors": [
            "Lake Denmark 1926 Blast-Crater Sector",
            "Bunker Row Igloos #001–#600",
            "ARDEC Experimental Railgun & Energetics Vault"
        ],
        "native_monsters": [
            "Automated CROWS-Turret Spider (Lv 26)",
            "CL-20 Hexanitro-Golem (Lv 31)",
            "Project Picatinny Siege-Titan M777-X (Boss, Lv 38)"
        ],
        "signature_yields_and_grafts": [
            "CL-20 Energetic Propellant Core",
            "Tungsten Sabot Flechette",
            "Mil-Spec Recoil Compensator (Arm Graft: Zero Heavy Weapon Recoil)"
        ]
    },
    "att_netcong_emp_bunker": {
        "id": "att_netcong_emp_bunker",
        "name": "AT&T Netcong Cold-War EMP Nuclear Bunker",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.9168° N, 74.6952° W",
        "distance_bearing": "18.5 mi NE (Ring 1/2 Transition Node)",
        "elevation_or_depth": "1,040 ft ASL to -120 ft Hardened Sub-Granite",
        "level_range": [20, 28],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch (Coaxial Cabal)",
        "system_merge_lore": (
            "Built in 1963 beneath 32-inch reinforced concrete slabs and solid copper Faraday shielding on "
            "Walkers Hill to survive a direct thermonuclear strike on the L-4 Coaxial transcontinental trunk. "
            "In Aethelgard, its shock-spring-mounted subterranean halls serve as a raw Cardinal Server Node."
        ),
        "environmental_hazard_mechanic": (
            "Copper Faraday Silence & Shock-Spring Sway: External teleportation crystals and Info-Broker "
            "comm-links are completely blocked inside the bunker unless routed through Coaxial Terminal #4."
        ),
        "sub_dungeon_floors": [
            "25-Ton Blast-Door Airlock",
            "Shock-Spring Coaxial Switching Hall (-60 ft)",
            "Diesel-Turbine & Cardinal Kernel Sub-Vault (-120 ft)"
        ],
        "native_monsters": [
            "Faraday Copper-Wraith (Lv 21)",
            "L-4 Coaxial Tentacle-Swarm (Lv 24)",
            "AUTOVON-Zero, The Cold-War Switchboard AI (Boss, Lv 28)"
        ],
        "signature_yields_and_grafts": [
            "Faraday Copper Weave (Cloak Graft: Immunity to Scrying/Tracking)",
            "Coaxial Signal-Tap Spike",
            "Hardened Vacuum-Tube Relay"
        ]
    },
    "lake_hopatcong_submerged_forge": {
        "id": "lake_hopatcong_submerged_forge",
        "name": "Lake Hopatcong & Submerged 1750 Brooklyn Forge Dam",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.9500° N, 74.6400° W",
        "distance_bearing": "21.2 mi NE",
        "elevation_or_depth": "924 ft ASL to -60 ft Bathymetric",
        "level_range": [16, 24],
        "is_safe_zone": False,
        "controlling_faction": "Contested (Corsair Flotillas & Artisans)",
        "system_merge_lore": (
            "New Jersey's largest freshwater lake (2,685 acres, 45 miles of shoreline), originally two separate "
            "ponds flooded by the 1750 Garrett Rapalje colonial forge dam and the 1831 Morris Canal dam. "
            "Beneath the waters, the drowned 1750 charcoal forge burns with unquenchable blue abyssal fire, "
            "while Hudson Maxim's torpedo workshops on Maxim Park spit phantom ordnance."
        ),
        "environmental_hazard_mechanic": (
            "Maximite Shockwave & Ice-House Chill: Underwater explosions deal 1.5x damage due to water "
            "incompressibility; sunken 19th-century ice-house ruins create localized freezing currents."
        ),
        "sub_dungeon_floors": [
            "Maxim Park Smokeless-Powder Lab Ruins (Surface Shoreline)",
            "Sunken Morris Canal Feeder Lock (-35 ft)",
            "1750 Submerged Brooklyn Charcoal Forge (-58 ft)"
        ],
        "native_monsters": [
            "Hopatcong Muskellunge-Serpent (Lv 17)",
            "Maxim Torpedo-Construct (Lv 20)",
            "Drowned Forge-Master Rapalje (Abyssal Boss, Lv 24)"
        ],
        "signature_yields_and_grafts": [
            "Hydro-Quenched Bog-Iron Ingot",
            "Maximite Shock-Capsule",
            "Submerged Bellows Lung-Valve"
        ]
    },
    "delaware_water_gap_sunfish_pond": {
        "id": "delaware_water_gap_sunfish_pond",
        "name": "Delaware Water Gap (Tammany/Minsi Gorge) & Sunfish Pond",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.9687° N, 75.1429° W",
        "distance_bearing": "16.8 mi NNW (Gorge extends 20-35 mi N)",
        "elevation_or_depth": "295 ft ASL (River) / 1,527 ft ASL (Mt. Tammany) / -190 ft Abyssal Trench",
        "level_range": [18, 30],
        "is_safe_zone": False,
        "controlling_faction": "Contested (The Vanguard Coalition vs. Abyssal Trench Cults)",
        "system_merge_lore": (
            "Where the Delaware River slices a 1,200-foot-deep S-curve through the Shawangunk conglomerate "
            "quartzite of Mount Tammany (NJ) and Mount Minsi (PA). Beneath the surface, the river scoured a "
            "16-stratum bathymetric abyss (The Delaware Water Gap Abyss Planetary Raid), while glacial "
            "Sunfish Pond atop the Kittatinny Ridge glows as a sacred high-altitude mana spring."
        ),
        "environmental_hazard_mechanic": (
            "Kittatinny Shear-Wind & Gorge Eddy: Flying mounts or gliders in the Gap face DC 15 DEX turbulence "
            "checks; Sunfish Pond waters cure 1 level of Anomaly Bleed when drunk directly at the glacial rim."
        ),
        "sub_dungeon_floors": [
            "Mount Tammany Red-Dot Quartzite Precipice (1,527 ft)",
            "Sunfish Pond Glacial Kettle Sanctuary (1,384 ft)",
            "Delaware Abyssal Trench Strata 1–16 (Bathymetric Raid Entry)"
        ],
        "native_monsters": [
            "Quartzite Crag-Raptor (Lv 19)",
            "Kittatinny Timber-Rattler Wyrm (Lv 22)",
            "Gorge Whirlpool Siren (Lv 26)",
            "Nereus-9, The Bathymetric Dredger (Abyssal Raid Overlord, Lv 30)"
        ],
        "signature_yields_and_grafts": [
            "Shawangunk Quartzite Whetstone",
            "Sunfish Glacial Vial (Purifies Anomaly Bleed)",
            "Trench-Crusher Hydro-Gauntlet [LA-Unique]"
        ]
    },
    "bushkill_falls_promised_land": {
        "id": "bushkill_falls_promised_land",
        "name": "Bushkill Falls (8-Cataract Gorge) & Promised Land Bog",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.1187° N, 75.0079° W",
        "distance_bearing": "25.0 mi N",
        "elevation_or_depth": "680–1,800 ft ASL",
        "level_range": [18, 26],
        "is_safe_zone": False,
        "controlling_faction": "Wild (Pocono Canopy Beast-Lords)",
        "system_merge_lore": (
            "Known as the 'Niagara of Pennsylvania,' where Little Bushkill Creek plunges over 100-foot Devonian "
            "shale cliffs across eight cascading waterfalls connected by suspended wooden bridges, rising up "
            "onto the spruce-bog plateau of Promised Land."
        ),
        "environmental_hazard_mechanic": (
            "Cataract Spray & Shale Slip: Wooden suspension bridges are slick with freezing mist (DC 12 ACR "
            "when moving faster than half speed); Fire damage is halved within 20 ft of the Main Falls."
        ),
        "sub_dungeon_floors": [
            "Main Falls Plunge-Pool Grotto",
            "Bridal Veil & Pennell Gorge Bridges",
            "Promised Land Cranberry-Spruce Quagmire"
        ],
        "native_monsters": [
            "Devonian Shale-Stalker (Lv 19)",
            "Cataract Mist-Nymph (Lv 22)",
            "Pocono Quill-Bear (Lv 25)"
        ],
        "signature_yields_and_grafts": [
            "Mist-Woven Spider Silk",
            "Devonian Brachiopod Fossil-Charm",
            "Quill-Bear Barb Pauldron"
        ]
    },
    "jim_thorpe_lausanne_tunnel": {
        "id": "jim_thorpe_lausanne_tunnel",
        "name": "Jim Thorpe (Mauch Chunk) & 7.5-Mile Lausanne Drainage Tunnel",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.8759° N, 75.7324° W",
        "distance_bearing": "40.2 mi WNW",
        "elevation_or_depth": "540–1,480 ft ASL / -600 ft Tunnel Network",
        "level_range": [24, 34],
        "is_safe_zone": True,
        "controlling_faction": "Switchback Gravity Guild (Safe-Zone Hub) / Acid-Mine Drifters",
        "system_merge_lore": (
            "The 'Switzerland of America' wedged into the razor-steep Lehigh Gorge. While the Asa Packer "
            "Mansion and Old Jail ('The Handprint Cell') sit inside a fortified mountain Safe-Zone, the "
            "7.5-mile-long Lausanne Mine Drainage Tunnel pours millions of gallons of orange iron-oxide "
            "acid water from five subterranean coal seams into the Lehigh River."
        ),
        "environmental_hazard_mechanic": (
            "Orange Yellow-Boy Acid Torrent: Wading in the Lausanne Tunnel flow without Acid-Proof Waders "
            "deals 2d6 Acid damage per round and degrades non-magical metal armor AC by -1 on a nat 1 save."
        ),
        "sub_dungeon_floors": [
            "The Switchback Gravity-Rail Incline (Mount Pisgah)",
            "Old Carbon County Jail Cell #17 ('The Indelible Handprint')",
            "7.5-Mile Lausanne Acid-Drainage Bore (Buck Mountain to Mammoth Veins)"
        ],
        "native_monsters": [
            "Yellow-Boy Acid Slime (Lv 25)",
            "Molly-Phantom Gallows Wraith (Lv 28)",
            "Switchback Runaway Ore-Chariot (Lv 31)",
            "Ochre-Leviathan of Lausanne Portal (Boss, Lv 34)"
        ],
        "signature_yields_and_grafts": [
            "Lausanne Acid-Etched Anthracite",
            "Gravity-Ratchet Sprocket",
            "Indelible Spectral Ash-Seal"
        ]
    },
    "nesquehoning_mammoth_tunnel": {
        "id": "nesquehoning_mammoth_tunnel",
        "name": "Nesquehoning Mammoth 50-ft Anthracite Vein & Hauto Tunnel",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.8584° N, 75.8163° W",
        "distance_bearing": "44.5 mi WNW",
        "elevation_or_depth": "620 ft ASL to -1,100 ft Subterranean",
        "level_range": [26, 35],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Anthracite Excavators)",
        "system_merge_lore": (
            "Site of the world-famous 50-foot-thick Mammoth Anthracite Coal Vein and the 1871 Hauto Railroad "
            "Tunnel through Nesquehoning Mountain. The black mirror-like anthracite walls act as natural "
            "mana-capacitors that store and discharge kinetic impacts."
        ),
        "environmental_hazard_mechanic": (
            "Firedamp Methane Pockets: Open flames, sparks, or Fire skills in unventilated breasts trigger "
            "a 20-ft Methane Flash-Explosion (4d8 Fire + 2d8 Thunder, DC 15 DEX save)."
        ),
        "sub_dungeon_floors": [
            "1871 Hauto Mountain Rail Bore",
            "The 50-Foot Mammoth Breast-Chamber (-600 ft)",
            "Black-Mirror Anthracite Cathedral (-1,100 ft)"
        ],
        "native_monsters": [
            "Firedamp Gas-Wisp (Lv 26)",
            "Anthracite Mirror-Golem (Lv 30)",
            "Culm-Bank Behemoth (Lv 34)"
        ],
        "signature_yields_and_grafts": [
            "Mirror-Cut Mammoth Anthracite (Battery Core)",
            "Davy Safety-Mesh Screen",
            "Black-Diamond Carapace Shard"
        ]
    },
    "lansford_no_9_colliery": {
        "id": "lansford_no_9_colliery",
        "name": "Lansford No. 9 Coal Mine & 800-ft Deep Shaft",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.8329° N, 75.8705° W",
        "distance_bearing": "47.2 mi W",
        "elevation_or_depth": "1,020 ft ASL to -800 ft Vertical Shaft",
        "level_range": [25, 34],
        "is_safe_zone": False,
        "controlling_faction": "The Deep-Delver Union (Neutral Miners / Contested)",
        "system_merge_lore": (
            "Opened in 1855 as the world's oldest continuously operated deep anthracite coal mine, featuring "
            "a 1,600-foot main haulageway cut into the mountain and an 800-foot vertical elevator shaft "
            "complete with an underground miner's hospital."
        ),
        "environmental_hazard_mechanic": (
            "Black-Damp Choke & Roof-Fall: Oxygen-depleted lower gangways extinguish non-magical torches "
            "and impose -2 to CON saves; missed heavy bludgeoning attacks against walls risk timber-prop collapse."
        ),
        "sub_dungeon_floors": [
            "1,600-Foot Main Haulageway Adit",
            "Underground Mule-Stable & Miner's Hospital",
            "The 800-Foot Deep-Sump Gangway"
        ],
        "native_monsters": [
            "Blind Sump-Mule Construct (Lv 26)",
            "Timber-Prop Mimic (Lv 29)",
            "The Foreman of Shaft Nine (Boss, Lv 34)"
        ],
        "signature_yields_and_grafts": [
            "No. 9 Carbide Headlamp Lens",
            "Anthracite Lung-Filter (Graft: Immunity to Poison Gas/Damp)",
            "1855 Pickaxe Head"
        ]
    },
    "beltzville_submerged_valley": {
        "id": "beltzville_submerged_valley",
        "name": "Beltzville Lake (130-ft Submerged Pohopoco Valley & Fossil Wall)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "40.8587° N, 75.6024° W",
        "distance_bearing": "33.5 mi WNW",
        "elevation_or_depth": "628 ft ASL to -130 ft Bathymetric",
        "level_range": [18, 25],
        "is_safe_zone": False,
        "controlling_faction": "Wild (Devonian Reef-Spawn)",
        "system_merge_lore": (
            "A 949-acre flood-control lake submerging the old village of Big Creek and its covered bridge. "
            "Along the emergency spillway, the world-renowned Middle Devonian Mahantango Formation fossil wall "
            "was reanimated by the System, birthing living armored placoderms and giant eurypterids into the lake."
        ),
        "environmental_hazard_mechanic": (
            "Devonian Time-Bleed: Within 100 yards of the Spillway Fossil Wall, ancient marine pressure "
            "causes aquatic monsters to regenerate 10 HP/round while submerged."
        ),
        "sub_dungeon_floors": [
            "Mahantango Devonian Fossil Spillway",
            "Drowned Big Creek Covered Bridge (-85 ft)",
            "130-Foot Earthen Dam Intake Trench"
        ],
        "native_monsters": [
            "Reanimated Trilobite Swarm (Lv 18)",
            "Pohopoco Sea-Scorpion Eurypterid (Lv 21)",
            "Dunkleosteus-Zero, The Armored Devonian Jaw (Boss, Lv 25)"
        ],
        "signature_yields_and_grafts": [
            "Devonian Placoderm Jaw-Plate (Shield/Greatsword Component)",
            "Eurypterid Chitin Greaves",
            "Fossilized Coral Matrix"
        ]
    },
    "hickory_run_boulder_field": {
        "id": "hickory_run_boulder_field",
        "name": "Hickory Run Glacial Boulder Field (16-Acre Quartzite Sea)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.0512° N, 75.6438° W",
        "distance_bearing": "39.8 mi NW",
        "elevation_or_depth": "1,650 ft ASL",
        "level_range": [20, 28],
        "is_safe_zone": False,
        "controlling_faction": "Wild (Lithic Colossi)",
        "system_merge_lore": (
            "A 16-acre, vegetation-free sea of pink-and-gray Catskill sandstone and quartz conglomerate boulders "
            "(400 by 1,800 feet) left flat at a 1-degree gradient by 20,000 years of periglacial freeze-thaw. "
            "In Aethelgard, the entire 16-acre stone sea shifts like a slow, grinding tectonic puzzle-board."
        ),
        "environmental_hazard_mechanic": (
            "Shifting Periglacial Talus: Moving faster than 15 ft/round across the boulder sea requires a "
            "DC 13 DEX (Acrobatics) check or an ankle-snapping pinch between grinding 4-ton quartzite blocks "
            "(2d8 Bludgeoning + Restrained until DC 14 STR check)."
        ),
        "sub_dungeon_floors": [
            "The 16-Acre Surface Quartzite Sea",
            "Sub-Talus Frost-Cavern Labyrinth (-40 ft beneath boulders)",
            "Hawk Falls Plunge-Chasm"
        ],
        "native_monsters": [
            "Pink-Quartzite Mimic-Boulder (Lv 21)",
            "Periglacial Frost-Wurm (Lv 24)",
            "Goliath of the 16 Acres (Colossus Boss, Lv 28)"
        ],
        "signature_yields_and_grafts": [
            "Catskill Conglomerate Core",
            "Periglacial Frost-Heart",
            "Lithic Knuckle-Duster"
        ]
    },
    "bethlehem_steel_blast_furnaces": {
        "id": "bethlehem_steel_blast_furnaces",
        "name": "Bethlehem Steel Blast Furnaces A–E ('The Five Titans of the Lehigh')",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.6143° N, 75.3677° W",
        "distance_bearing": "22.4 mi WSW",
        "elevation_or_depth": "240–472 ft ASL (232-ft Furnace Stacks)",
        "level_range": [24, 36],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Industrial Crusade Citadel)",
        "system_merge_lore": (
            "Stretching 4.5 miles along the south bank of the Lehigh River, the five 232-foot-tall blast furnaces "
            "(A, B, C, D, and E), twenty Cowper hot-blast stoves, and the 1,400-foot No. 2 Machine Shop were "
            "re-ignited by the System into a roaring, cathedral-scale dreadnought foundry."
        ),
        "environmental_hazard_mechanic": (
            "Cowper Stove Blast-Wave: Every 5 rounds along the Hoover-Mason Trestle, the hot-blast valves vent "
            "1,800°F superheated air (3d10 Fire damage in exposed catwalk zones unless behind a blast-baffle)."
        ),
        "sub_dungeon_floors": [
            "Hoover-Mason Elevated Ore Trestle",
            "The Seven-Engines Blowing House & Gas-Engine Hall",
            "No. 2 Machine Shop (16-Inch Battleship Gun Lathes)",
            "Blast Furnace E Molten Bosh-Throne (232 ft Summit)"
        ],
        "native_monsters": [
            "Bessemer Converter Hound (Lv 25)",
            "Hot-Blast Tuyere Elemental (Lv 29)",
            "Armor-Plate Lathe Automaton (Lv 32)",
            "Vulcan-Bethlehem, The Five-Stack Sovereign (Boss, Lv 36)"
        ],
        "signature_yields_and_grafts": [
            "Bethlehem Krupp-Cemented Armor Plate (Heavy Armor Graft: +2 AC vs Piercing/Ballistic)",
            "Wide-Flange Grey I-Beam Blank",
            "Cowper Stove Thermal Valve"
        ]
    },
    "friedensville_zinc_mine_president": {
        "id": "friedensville_zinc_mine_president",
        "name": "Friedensville Zinc Mine & 'The President' Cornish Engine",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.5534° N, 75.3941° W",
        "distance_bearing": "25.8 mi WSW",
        "elevation_or_depth": "390 ft ASL to -2,100 ft Drowned Dolomite Shafts",
        "level_range": [20, 29],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Hydraulic Cult)",
        "system_merge_lore": (
            "In the Saucon Valley, the 1872 stone engine house of 'The President'—the largest stationary "
            "Cornish steam pumping engine ever built (50-inch cylinder, 31-ton walking beam pumping 17,000 "
            "gallons per minute)—has been resurrected as a colossal biomechanical heart pumping pressurized "
            "aether-water out of the 2,100-foot drowned Ueberroth zinc pit."
        ),
        "environmental_hazard_mechanic": (
            "17,000-GPM Walking-Beam Stroke: Every round on initiative count 20, the 31-ton walking beams "
            "crash down, sending a seismic shockwave (DC 13 DEX save on the engine house catwalks or Prone) "
            "and cycling water levels in the lower zinc stopes by +/- 10 feet."
        ),
        "sub_dungeon_floors": [
            "1872 Limestone Engine House of 'The President'",
            "Ueberroth Drowned Open-Cut Zinc Pit (-300 ft)",
            "New Jersey Zinc Company -2,100 ft Deep Sphalerite Stope"
        ],
        "native_monsters": [
            "Sphalerite Resin-Golem (Lv 21)",
            "Walking-Beam Piston Lurker (Lv 25)",
            "The President, 3,000-Horsepower Cornish Behemoth (Boss, Lv 29)"
        ],
        "signature_yields_and_grafts": [
            "Saucon Sphalerite Brass-Flux",
            "Cornish Walking-Beam Valve-Rod",
            "Galvanized Zinc Skin-Weave (Graft: Rust & Acid Immunity)"
        ]
    },
    "lost_river_caverns": {
        "id": "lost_river_caverns",
        "name": "Lost River Caverns (5-Chamber Subterranean Crystal Stream)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.5754° N, 75.3282° W",
        "distance_bearing": "22.1 mi SW",
        "elevation_or_depth": "340 ft ASL to -140 ft Subterranean",
        "level_range": [15, 22],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild (Crystal Chapel)",
        "system_merge_lore": (
            "Five natural Cambrian limestone solution chambers in Hellertown through which a mysterious "
            "underground river with no known source or outlet flows at a constant 52°F. The System transformed "
            "the Crystal Chapel and Lost River into a dimensional rift-river that loops back on itself."
        ),
        "environmental_hazard_mechanic": (
            "Mobius Current Loop: Swimming or boating downstream past Chamber 5 without holding a calibrated "
            "440 Hz Tuning Fork or Polaroid Spatial Snapshot teleports the swimmer back to Chamber 1."
        ),
        "sub_dungeon_floors": [
            "Chamber 1: The Mayan Jungle Cenote Atrium",
            "Chamber 3: The Crystal Chapel Flowstone Hall",
            "Chamber 5: The Source-Less Abyssal Siphon"
        ],
        "native_monsters": [
            "Flowstone Stalactite Piercer (Lv 15)",
            "Blind Albino Cave-Crayfish Giant (Lv 18)",
            "Siphon-Wraith of the Lost Current (Boss, Lv 22)"
        ],
        "signature_yields_and_grafts": [
            "52-Degree Constant-Temp Phial",
            "Aragonite Flowstone Spire",
            "Siphon-Loop Compass Rose"
        ]
    },
    "ringing_rocks_park": {
        "id": "ringing_rocks_park",
        "name": "Ringing Rocks Park (7-Acre Piezoelectric Diabase Bell-Field)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.5604° N, 75.1285° W",
        "distance_bearing": "15.8 mi SSW (Bucks County Palisades Crest)",
        "elevation_or_depth": "490 ft ASL",
        "level_range": [16, 24],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch / Harmonic Monks",
        "system_merge_lore": (
            "A 7-acre Jurassic diabase boulder field in Upper Black Eddy where striking the high-iron olivine "
            "boulders with a hammer produces clear, hollow metallic bell tones across the harmonic spectrum. "
            "Under the System Merge, the entire 7-acre field acts as a titanic lithophone that amplifies "
            "sonic attacks and unlocks subterranean diabase vaults when struck in specific musical intervals."
        ),
        "environmental_hazard_mechanic": (
            "Piezoelectric Bell-Resonance: Every metallic melee strike against a boulder or armored target "
            "emits an audible harmonic ring (1d4 bonus Thunder damage); striking three resonant boulders in "
            "a dissonant tritone triggers a 20-ft Sonic Shatter wave (3d8 Thunder, DC 14 CON save)."
        ),
        "sub_dungeon_floors": [
            "The 7-Acre Diabase Lithophone Field",
            "High Falls Creek Cataract Gorge",
            "Sub-Diabase Olivine Resonance Crypt"
        ],
        "native_monsters": [
            "Diabase Chime-Gargoyle (Lv 17)",
            "Harmonic Cricket-Behemoth (Lv 20)",
            "Campanula, The Living Lithophone (Boss, Lv 24)"
        ],
        "signature_yields_and_grafts": [
            "Ringing Olivine Diabase Core (Weapon Graft: Converts 50% physical damage to Sonic/Thunder)",
            "Harmonic Striking Mallet",
            "Piezoelectric Quartz Vein"
        ]
    },
    "new_hope_lambertville_hub": {
        "id": "new_hope_lambertville_hub",
        "name": "New Hope & Lambertville Smuggler Freeport ('The Twin Canal Hub')",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.3643° N, 74.9513° W",
        "distance_bearing": "27.3 mi S",
        "elevation_or_depth": "75–220 ft ASL",
        "level_range": [14, 24],
        "is_safe_zone": True,
        "controlling_faction": "The Twin-River Free Traders Syndicate (Neutral Safe-Zone)",
        "system_merge_lore": (
            "Spanning the 1,053-foot six-span steel truss bridge between New Hope, PA (Delaware Canal Lock 11) "
            "and Lambertville, NJ (D&R Canal Feeder Lock), this bohemian river crossing became the premier "
            "neutral black-market bazaar, info-broker haven, and river-barge port of the Central Delaware."
        ),
        "environmental_hazard_mechanic": (
            "Wing-Dam Rapids & Neutrality Pact: Inside the town limits and bridge span, the Cardinal Peace-Field "
            "holds, but the subterranean Smuggler Tunnels beneath the 1727 Logan Inn and Goat Hill quarries "
            "are lawless PvP grey-zones."
        ),
        "sub_dungeon_floors": [
            "1727 Logan Inn & Bucks County Playhouse Undercroft",
            "Wells Falls Wing-Dam Hydraulic Trench",
            "Goat Hill Diabase Quarry Overlook (Lv 18-24)"
        ],
        "native_monsters": [
            "Canal-Lock Mud-Golem (Lv 15)",
            "Wing-Dam Whirlpool Eel (Lv 19)",
            "Goat-Hill Diabase Stalker (Lv 22)"
        ],
        "signature_yields_and_grafts": [
            "Smuggler's Ledger Cipher-Key",
            "D&R Canal Lock-Chain",
            "Bucks Playhouse Mask of Disguise"
        ]
    },
    "doylestown_mercer_castles": {
        "id": "doylestown_mercer_castles",
        "name": "Doylestown Mercer Concrete Castles (Fonthill & Mercer Museum)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.3204° N, 75.1196° W",
        "distance_bearing": "31.2 mi SSW",
        "elevation_or_depth": "380–510 ft ASL",
        "level_range": [22, 32],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild (Relic-Keepers) / Animated Construct Legion",
        "system_merge_lore": (
            "Built between 1908 and 1916 by eccentric archaeologist Henry Chapman Mercer out of hand-mixed "
            "poured-in-place reinforced concrete: the 44-room, 18-fireplace, 200-window labyrinth of Fonthill "
            "Castle, the Moravian Pottery & Tile Works, and the 6-story central-atrium Mercer Museum housing "
            "40,000 pre-industrial tools (from whaleboats and conestoga wagons to gallows and iron stoves)."
        ),
        "environmental_hazard_mechanic": (
            "40,000 Animated Tools & Escher Stairways: Inside the Mercer Museum atrium, suspended pre-industrial "
            "craft tools animate in swarms when relics are touched; inside Fonthill Castle, non-Euclidean "
            "concrete staircases require a DC 14 INT (Investigation) check to navigate between the 44 rooms."
        ),
        "sub_dungeon_floors": [
            "Fonthill Castle 44-Room Concrete Labyrinth & Columbus Tower",
            "Moravian Tile Works 5-Kiln Alchemical Foundry",
            "Mercer Museum 6-Story Hanging-Tool Atrium"
        ],
        "native_monsters": [
            "Moravian Brocade-Tile Golem (Lv 23)",
            "Whaleboat-Harpoon Poltergeist Swarm (Lv 26)",
            "Rollo's Concrete Hound-Gargoyle (Lv 29)",
            "The Arch-Curator of the 40,000 Tools (Boss, Lv 32)"
        ],
        "signature_yields_and_grafts": [
            "Moravian Encaustic Rune-Tile (Armor Socket: +2 Elemental Resistance)",
            "Pre-Industrial Master Artisan Chisel (+3 Smithing/Carpentry)",
            "Poured-Concrete Golem Core"
        ]
    },
    "sourland_mountain_devils_half_acre": {
        "id": "sourland_mountain_devils_half_acre",
        "name": "Sourland Mountain & Devil's Half-Acre ('Roaring Rocks' Diabase Maze)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.4658° N, 74.7382° W",
        "distance_bearing": "23.8 mi SSE",
        "elevation_or_depth": "568 ft ASL",
        "level_range": [17, 25],
        "is_safe_zone": False,
        "controlling_faction": "The Laughing Coffin Remnant (Outlaw Hideout)",
        "system_merge_lore": (
            "A 90-square-mile contiguous forest atop a Jurassic diabase sill where massive 20-foot split boulders "
            "form subterranean talus caves over rushing underground brooks ('Roaring Rocks' / 'Devil's Half-Acre'). "
            "Historically a refuge for Revolutionary spies and outlaws, it now shelters fugitive Orange and Red players."
        ),
        "environmental_hazard_mechanic": (
            "Diabase Compass-Spin & Talus Ambush: High magnetite content in the diabase sill scrambles minimap "
            "compasses within the Devil's Half-Acre; Red-Player ambushes from sub-boulder caves gain Surprise "
            "unless beaten by Passive Perception 16+."
        ),
        "sub_dungeon_floors": [
            "Devil's Half-Acre Split-Boulder Crevasse",
            "Roaring Rocks Subterranean Brook-Caves",
            "1780 Hart's Outlaw Cavern"
        ],
        "native_monsters": [
            "Sourland Diabase Panther (Lv 18)",
            "Copperhead Boulder-Wyrm (Lv 21)",
            "Red-Cursor Highwayman Captain (Boss, Lv 25)"
        ],
        "signature_yields_and_grafts": [
            "Sourland Black-Diabase Shard",
            "Outlaw's Minimap Scrambler",
            "Panther-Tendon Reflex Cord"
        ]
    },
    "princeton_pppl_fusion_tokamak": {
        "id": "princeton_pppl_fusion_tokamak",
        "name": "Princeton Plasma Physics Lab (PPPL NSTX-U Spherical Fusion Tokamak)",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.3486° N, 74.6039° W",
        "distance_bearing": "34.5 mi SE",
        "elevation_or_depth": "110 ft ASL",
        "level_range": [32, 44],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch / Plasma-Core Sentinels",
        "system_merge_lore": (
            "On the Forrestal Campus, the National Spherical Torus Experiment Upgrade (NSTX-U) and the historic "
            "TFTR tokamak chambers fused with the Cardinal Engine's physics kernel during the Merge, creating a "
            "captive 100-million-degree magnetic star-core wrapped in superconducting copper-and-niobium coils."
        ),
        "environmental_hazard_mechanic": (
            "Toroidal Magnetic Containment Breach: Every 4 rounds in the Test Cell, a plasma magnetic reconnection "
            "event floods unshielded corridors with 4d10 Radiant/Fire + 2d10 Lightning damage (DC 16 CON save) "
            "and pulls metal-armored characters 15 ft toward the vacuum vessel."
        ),
        "sub_dungeon_floors": [
            "Motor-Generator Flywheel Vault (4,000-Ton Spinning Rotors)",
            "TFTR Decommissioned Deuterium-Tritium Test Cell",
            "NSTX-U Spherical Tokamak Star-Core Chamber"
        ],
        "native_monsters": [
            "Plasma-Filament Elemental (Lv 33)",
            "Flywheel Kinetic Construct (Lv 37)",
            "Sol-Toroid, The Captive Stellar Core (Boss, Lv 44)"
        ],
        "signature_yields_and_grafts": [
            "Superconducting Niobium-Tin Coil (Weapon Graft: Plasma-Edge +2d6 Radiant/Fire)",
            "Deuterium Containment Cell",
            "4,000-Ton Flywheel Gyro-Core"
        ]
    },
    "princeton_nassau_firestone_vaults": {
        "id": "princeton_nassau_firestone_vaults",
        "name": "Princeton Nassau Citadel & Firestone 70-Mile Subterranean Book-Vaults",
        "ring": "Ring 2 (20-50 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.3487° N, 74.6593° W",
        "distance_bearing": "32.8 mi SE",
        "elevation_or_depth": "210 ft ASL to -90 ft Subterranean Stacks (A, B, C Levels)",
        "level_range": [20, 35],
        "is_safe_zone": True,
        "controlling_faction": "The Collegium of Nassau (Safe-Zone Hub & Lore-Keepers)",
        "system_merge_lore": (
            "Centered on 1756 Nassau Hall (marked by Revolutionary cannonball scars) and the Collegiate Gothic "
            "University Chapel, the surface campus forms a heavily warded Safe-Zone Hub. Directly beneath "
            "Firestone Library, however, the three subterranean A-B-C levels—containing 70 miles of shelving "
            "carved out of solid shale—warped into an infinite-seeming Paper-and-Rune Labyrinth where ancient "
            "incunabula and grimoires manifest living ink-constructs."
        ),
        "environmental_hazard_mechanic": (
            "Living Ink & Compact-Stack Crush: In the B and C Sub-Stacks, motorized compact bookshelves slam "
            "shut when loud noises occur (DC 14 DEX save or 3d8 Bludgeoning + Restrained); deciphering "
            "Forbidden Folios grants temporary System Lore buffs."
        ),
        "sub_dungeon_floors": [
            "Sub-Level A: The Illuminated Manuscript Scriptorium (-30 ft)",
            "Sub-Level B: The 70-Mile Compact-Stack Maze (-60 ft)",
            "Sub-Level C: The Scheide Gutenberg Vault & Deep Steam-Tunnels (-90 ft)"
        ],
        "native_monsters": [
            "Origami Vellum-Drake (Lv 21)",
            "Iron-Gall Ink Specter (Lv 26)",
            "Compact-Stack Crusher Automaton (Lv 30)",
            "Codex-Prime, The Gutenberg Seraph (Sub-Level C Boss, Lv 35)"
        ],
        "signature_yields_and_grafts": [
            "Illuminated Vellum Scroll-Matrix",
            "Gutenberg Lead-Type Sigil (Graft: Deciphers Any Cardinal Cipher at +5)",
            "Nassau Cannonball Iron"
        ]
    },

    # --------------------------------------------------------------------------
    # RING 3: 50–100 MILES (22 ZONES) — HIGHLANDS, CATSKILLS, COAL REGION,
    #                                   SUSQUEHANNA, PHILLY, PINE BARRENS, NYC
    # --------------------------------------------------------------------------
    "high_point_obelisk_ridge": {
        "id": "high_point_obelisk_ridge",
        "name": "High Point 220-ft Obelisk & Kittatinny Sky-Ridge",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.3209° N, 74.6615° W",
        "distance_bearing": "42.5 mi NNE (Tri-State Apex Sector)",
        "elevation_or_depth": "1,803 ft ASL (+220 ft Obelisk = 2,023 ft)",
        "level_range": [26, 36],
        "is_safe_zone": False,
        "controlling_faction": "The Vanguard Coalition (Northern Beacon Watch)",
        "system_merge_lore": (
            "At the highest natural peak in New Jersey overlooking the tri-state junction of NJ, NY, and PA, "
            "the 220-foot Shawangunk quartz-rock Kuser War Memorial Obelisk became a colossal Cardinal "
            "Lightning-Rod and Tri-State Radar Spire above the Atlantic white-cedar swamp of Dryden Kuser Bog."
        ),
        "environmental_hazard_mechanic": (
            "Tri-State Lightning Beacon: On the Obelisk steps and summit, metal-wielding combatants draw "
            "arc-bolts every 3 rounds (2d10 Lightning, DC 14 DEX save) but gain +1d6 Lightning on weapon strikes."
        ),
        "sub_dungeon_floors": [
            "Dryden Kuser Ancient White-Cedar Bog (1,500 ft)",
            "The 291-Step Quartzite Obelisk Interior",
            "2,023-Foot Observation Lantern Apex"
        ],
        "native_monsters": [
            "Kittatinny Storm-Roc (Lv 27)",
            "Cedar-Bog Will-o'-Wisp (Lv 30)",
            "Sentinel of the Tri-State Spire (Boss, Lv 36)"
        ],
        "signature_yields_and_grafts": [
            "Fulgarite-Fused Shawangunk Quartz",
            "Storm-Roc Primary Feather",
            "Apex Lightning-Rod Finial"
        ]
    },
    "wanaque_monksville_drowned_towns": {
        "id": "wanaque_monksville_drowned_towns",
        "name": "Wanaque & Monksville Reservoirs (Drowned Revolutionary Iron Towns)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "41.0950° N, 74.2950° W",
        "distance_bearing": "43.5 mi ENE (Ramapo Highlands Border)",
        "elevation_or_depth": "302–400 ft ASL to -110 ft Bathymetric",
        "level_range": [26, 36],
        "is_safe_zone": False,
        "controlling_faction": "Wild / Drowned Foundry Revenants",
        "system_merge_lore": (
            "Beneath the 2,310-acre Wanaque Reservoir and adjacent Monksville Reservoir lie six drowned "
            "communities and Robert Erskine's 1776 Long Pond Ironworks that cast cannonballs and the Great "
            "Chain for George Washington. The sunken stone blast furnaces and dead standing forest of Monksville "
            "now form a haunted underwater iron-foundry armada."
        ),
        "environmental_hazard_mechanic": (
            "Submerged Dead-Forest Snag: Navigating the drowned tree-trunks of Monksville at depth requires "
            "DC 14 DEX (Stealth/Swimming) or becoming entangled in petrified iron-wood branches."
        ),
        "sub_dungeon_floors": [
            "Monksville Petrified Submerged Forest (-50 ft)",
            "Long Pond 1776 Waterwheel Blast-Furnace Ruins",
            "Raymond Dam 1,500-ft Core-Wall Trench (-110 ft)"
        ],
        "native_monsters": [
            "Petrified Iron-Wood Kraken-Tree (Lv 27)",
            "Drowned Cannon-Founder Revenant (Lv 31)",
            "Erskine's Abyssal Forge-Leviathan (Boss, Lv 36)"
        ],
        "signature_yields_and_grafts": [
            "1776 Long-Pond Pig-Iron Ingot",
            "Submerged Iron-Wood Timber",
            "Drowned Surveyor's Theodolite"
        ]
    },
    "harriman_bear_mountain_wilds": {
        "id": "harriman_bear_mountain_wilds",
        "name": "Harriman & Bear Mountain Highlands (Doodletown & Ramapo Iron Mines)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.3129° N, 74.0068° W",
        "distance_bearing": "63.8 mi NE",
        "elevation_or_depth": "0 ft ASL (Hudson Fjord) to 1,305 ft ASL (Bear Mountain Perkins Tower)",
        "level_range": [28, 38],
        "is_safe_zone": False,
        "controlling_faction": "Wild / Hudson Highlanders",
        "system_merge_lore": (
            "Over 52,000 acres of rugged Hudson Highlands gneiss, containing the abandoned ghost town of "
            "Doodletown, the haunted shaft of the Pine Meadow and Hogencamp iron mines, Fort Montgomery's "
            "1777 cliff ramparts, and the 1,305-foot Perkins Memorial Stone Tower overlooking the Hudson Fjord."
        ),
        "environmental_hazard_mechanic": (
            "Doodletown Timber-Rattler Den & Highland Fog: Dense mountain laurels conceal Pit-Viper Wyrms; "
            "Perkins Tower wind-vortex deflects non-magical arrows."
        ),
        "sub_dungeon_floors": [
            "Doodletown Ghost-Village Foundations",
            "Hogencamp & Pine Meadow Flooded Mine Adits",
            "Perkins Memorial Stone Watchtower (1,305 ft)"
        ],
        "native_monsters": [
            "Doodletown Cinder-Serpent (Lv 29)",
            "Hogencamp Mine-Troll (Lv 33)",
            "Ursus-Prime, The Bear Mountain Colossus (Boss, Lv 38)"
        ],
        "signature_yields_and_grafts": [
            "Highland Gneiss Capstone",
            "Cinder-Serpent Venom Sac",
            "Ursine Titan-Pelt"
        ]
    },
    "west_point_usma_fortress": {
        "id": "west_point_usma_fortress",
        "name": "West Point USMA Adamantine Fortress & The Great Hudson Chain",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.3915° N, 73.9559° W",
        "distance_bearing": "69.2 mi NE",
        "elevation_or_depth": "0–650 ft ASL (Fort Putnam) / -216 ft World's End Fjord Trench",
        "level_range": [34, 46],
        "is_safe_zone": False,
        "controlling_faction": "The Long Gray Line (Automated Cadet-Construct Garrison)",
        "system_merge_lore": (
            "Built of massive grey granite where the Hudson River bends sharply through a 216-foot-deep abyssal "
            "trench ('World's End'). The System re-forged the 1778 65-ton Great Iron Chain across the river "
            "into a glowing 1,500-foot Adamantine Barrier Chain, while Fort Putnam and the Gothic Cadet Chapel "
            "are defended by immortal granite-and-brass Cadet Centurions."
        ),
        "environmental_hazard_mechanic": (
            "World's End 216-ft Undertow & Redoubt Crossfire: Any vessel or swimmer crossing the Hudson bend "
            "without lowering the Great Chain at Constitution Island takes 6d10 Slashing/Crushing damage and "
            "is drawn under by the 216-foot tidal maelstrom."
        ),
        "sub_dungeon_floors": [
            "Constitution Island Great-Chain Winch Redoubt",
            "World's End 216-Foot Hudson Abyssal Trench",
            "Fort Putnam Granite Citadel & USMA Ordnance Vaults"
        ],
        "native_monsters": [
            "Granite Cadet-Centurion (Lv 35)",
            "Great-Chain Forge-Golem (Lv 40)",
            "General Knox-78, Grand Commander of the Point (Boss, Lv 46)"
        ],
        "signature_yields_and_grafts": [
            "300-Pound Link of the Great Chain (2H Flail/Anchor Material)",
            "West Point Grey Granite Core",
            "Tactical Command Epaulet (Graft: Allies within 30 ft gain +2 Initiative)"
        ]
    },
    "bannermans_island_arsenal": {
        "id": "bannermans_island_arsenal",
        "name": "Bannerman's Island Scottish Arsenal Castle (Pollepel Island)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "41.4547° N, 73.9886° W",
        "distance_bearing": "71.5 mi NE",
        "elevation_or_depth": "0–120 ft ASL (Hudson River Island) / -95 ft Chevaux-de-Frise Bed",
        "level_range": [30, 40],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Ordnance Reliquary)",
        "system_merge_lore": (
            "On 6.5-acre Pollepel Island in the Hudson Highlands, Francis Bannerman VI built a turrets-and-moat "
            "Scottish castle in 1901 to store 30 million rounds of surplus military munitions, partially "
            "shattered by the 200-ton powder magazine explosion of 1920. The System reconstructed its "
            "half-ruined brickwork with glowing ballistic force-fields and sunken 1777 iron-tipped river spikes."
        ),
        "environmental_hazard_mechanic": (
            "1920 Powder-Magazine Echo & Sunken Chevaux-de-Frise: Approaching by boat without a chart strikes "
            "the 1777 iron-tipped log spikes (4d10 Piercing hull damage); Fire magic inside the Arsenal Tower "
            "triggers black-powder flash-fires."
        ),
        "sub_dungeon_floors": [
            "Submerged 1777 Chevaux-de-Frise Spike Barrier & Moat",
            "1920 Shattered Powder-Magazine Ruin",
            "Bannerman's 6-Story Turreted Munitions Keep"
        ],
        "native_monsters": [
            "Gatling-Turret Gargoyle (Lv 31)",
            "Black-Powder Phantom Zouave (Lv 35)",
            "Laird Bannerman's Dreadnought Armor (Boss, Lv 40)"
        ],
        "signature_yields_and_grafts": [
            "Bannerman Surplus Krupp Barrel",
            "1777 River-Spike Ironhead",
            "Scottish Arsenal Crest-Shield"
        ]
    },
    "shawangunk_sams_point_mohonk": {
        "id": "shawangunk_sams_point_mohonk",
        "name": "Shawangunk Quartz Cliffs, Sam's Point Ice Caves & Mohonk Sky-Citadel",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.7684° N, 74.1557° W",
        "distance_bearing": "82.4 mi NNE",
        "elevation_or_depth": "1,250–2,289 ft ASL (+Sub-Crevice Permafrost Caves)",
        "level_range": [30, 42],
        "is_safe_zone": True,
        "controlling_faction": "The Sky-Crag Concordat (Mohonk Safe-Zone Hub)",
        "system_merge_lore": (
            "A blinding white 300-foot wall of Silurian quartz conglomerate ('The Gunks'). At the northern "
            "end, the 1869 Victorian castle of Mohonk Mountain House and Sky Top Tower above glacial Mohonk Lake "
            "form an impregnable aerial Safe-Zone Hub; to the south at 2,289-foot Sam's Point, dwarf pitch-pine "
            "barrens hide deep tectonic fault crevices containing year-round subterranean glacier ice."
        ),
        "environmental_hazard_mechanic": (
            "Permafrost Fault-Chill & Vertical Exposure: Inside Sam's Point Ice Crevices, ambient temperature "
            "drops to 20°F with razor-sharp ice walls; climbing the Trapps quartz cliffs without pitons "
            "requires DC 16 Athletics."
        ),
        "sub_dungeon_floors": [
            "The Trapps 300-ft White Quartz Climbing Wall",
            "Sam's Point Tectonic Ice-Cave Fault Labyrinth",
            "Verkeerderkill Falls 187-ft Precipice"
        ],
        "native_monsters": [
            "Shawangunk Quartz-Wyvern (Lv 32)",
            "Fault-Crevice Rime-Stalker (Lv 36)",
            "Boreas of the Sam's Point Glacier (Boss, Lv 42)"
        ],
        "signature_yields_and_grafts": [
            "Gunks Pure Milky-Quartz Crystal",
            "Permafrost Crevice Ice-Core (Never Melts)",
            "Sky-Top Piton Hook"
        ]
    },
    "rosendale_widow_jane_mine": {
        "id": "rosendale_widow_jane_mine",
        "name": "Rosendale Widow Jane Dolostone Cement Mine ('The Pillar-and-Room Sea')",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "41.8445° N, 74.0932° W",
        "distance_bearing": "89.1 mi NNE",
        "elevation_or_depth": "220 ft ASL to -300 ft Flooded Room-and-Pillar Cavern",
        "level_range": [28, 38],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild / Subterranean Acousticians",
        "system_merge_lore": (
            "Where the natural hydraulic dolostone cement that built the Brooklyn Bridge, Statue of Liberty "
            "pedestal, and U.S. Capitol was mined out in vast, flat-ceilinged room-and-pillar caverns supported "
            "by thick stone columns over black, mirror-still subterranean lakes."
        ),
        "environmental_hazard_mechanic": (
            "Hydraulic Cement Petrification: Falling into the mineral-saturated black mine water requires a "
            "DC 15 CON save each round or a crust of fast-setting Rosendale cement reduces Speed by 10 ft "
            "(Petrified at 0 Speed)."
        ),
        "sub_dungeon_floors": [
            "Widow Jane Acoustic Amphitheater Room",
            "D&H Canal Locks & Lime-Kiln Battery",
            "The Black-Mirror Submerged Pillar Maze (-300 ft)"
        ],
        "native_monsters": [
            "Dolostone Pillar-Mimic (Lv 29)",
            "Hydraulic-Slurry Basilisk (Lv 34)",
            "The Widow of the Black Lake (Boss, Lv 38)"
        ],
        "signature_yields_and_grafts": [
            "Rosendale Hydraulic Cement Powder (Sets Underwater in 1 Round)",
            "Acoustic Dolostone Tuning Slab",
            "Basilisk Calcified Eye"
        ]
    },
    "catskill_high_peaks_overlook": {
        "id": "catskill_high_peaks_overlook",
        "name": "Catskill High Peaks, Kaaterskill Falls & Overlook Mountain Ruins",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "42.0856° N, 74.0912° W",
        "distance_bearing": "98.5 mi NNE (Northern 100-Mile Frontier)",
        "elevation_or_depth": "1,800–4,180 ft ASL (Slide Mountain / Overlook 3,140 ft)",
        "level_range": [35, 48],
        "is_safe_zone": False,
        "controlling_faction": "Wild / The Slumbering Bowling-Alley Giants",
        "system_merge_lore": (
            "At the northern edge of the 100-mile ring, the Catskill Escarpment rises in 3,000-to-4,000-foot "
            "balsam-fir peaks. The concrete-and-stone shell of the 1928 Overlook Mountain Hotel, the 260-foot "
            "two-tier amphitheater of Kaaterskill Falls, and Rip Van Winkle's thunder-clove have merged into "
            "an ancient storm-giant domain."
        ),
        "environmental_hazard_mechanic": (
            "Nine-Pin Thunder & 20-Year Torpor Mist: Rolling thunder through Kaaterskill Clove requires a "
            "DC 15 WIS save against Magical Drowsiness (Slowed for 1 min; Unconscious on failure by 5+)."
        ),
        "sub_dungeon_floors": [
            "Kaaterskill 260-ft Double-Tier Cataract Amphitheater",
            "1928 Overlook Mountain Concrete Hotel Ruins (3,140 ft)",
            "Slide Mountain 4,180-ft Balsam Fir Summit Shrine"
        ],
        "native_monsters": [
            "Bluestone Ledge Rattler-Drake (Lv 36)",
            "Overlook Concrete Phantom-Bellhop (Lv 40)",
            "Hendrick's Nine-Pin Thunder-Giant (Boss, Lv 48)"
        ],
        "signature_yields_and_grafts": [
            "Catskill Bluestone Monolith Slab",
            "Balsam-Resin Elixir of Wakefulness",
            "Thunder-Pin Ironwood Sphere"
        ]
    },
    "scranton_steamtown_lackawanna_190": {
        "id": "scranton_steamtown_lackawanna_190",
        "name": "Scranton Steamtown Roundhouse, Furnaces & Lackawanna #190 Slope",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "41.4089° N, 75.6624° W",
        "distance_bearing": "56.8 mi NW",
        "elevation_or_depth": "740 ft ASL to -300 ft Clark Vein Slope",
        "level_range": [26, 38],
        "is_safe_zone": True,
        "controlling_faction": "The Lackawanna Rail-Barons (Steamtown Safe-Zone Hub)",
        "system_merge_lore": (
            "In the 'Electric City,' the 1902/1937 brick DL&W Steamtown Roundhouse and its 90-foot turntable "
            "(housing Union Pacific 'Big Boy' #4012) form a colossal armored rail-bastion Safe-Zone Hub. "
            "Adjacent to the hub stand the four 1848 stone Scranton Iron Furnaces over Roaring Brook and "
            "the 300-foot subterranean slope of the Lackawanna #190 Coal Mine in McDade Park."
        ),
        "environmental_hazard_mechanic": (
            "Turntable Indexing & Clark-Vein Subsidence: Inside the #190 Mine Slope, heavy seismic impacts "
            "risk triggering a Knox-style river-breach flood if the rock-pillars take more than 100 siege damage."
        ),
        "sub_dungeon_floors": [
            "1848 Scranton Stone Blast-Furnace Gorge",
            "Lackawanna #190 Foot-Slope & Clark Vein Gangway (-300 ft)",
            "Nay Aug Gorge Treehouse & Brook Chasm"
        ],
        "native_monsters": [
            "Roaring-Brook Slag-Troll (Lv 28)",
            "Clark-Vein Pillar-Borer (Lv 33)",
            "Locomotive #4012 'Big Boy' Possessed Engine-Spirit (Raid Event Boss, Lv 38)"
        ],
        "signature_yields_and_grafts": [
            "Big-Boy High-Pressure Boiler Plate",
            "Scranton T-Rail Bessemer Bar",
            "Electric-City Arc-Capacitor"
        ]
    },
    "ricketts_glen_22_falls": {
        "id": "ricketts_glen_22_falls",
        "name": "Ricketts Glen 22-Falls Primeval Gorge (94-ft Ganoga Falls)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "41.3292° N, 76.2914° W",
        "distance_bearing": "78.4 mi WNW",
        "elevation_or_depth": "1,200–2,449 ft ASL (Red Rock Mountain Plateau)",
        "level_range": [30, 40],
        "is_safe_zone": False,
        "controlling_faction": "Wild (Glens Old-Growth Ancients)",
        "system_merge_lore": (
            "Where the Ganoga and Glen Leigh branches of Kitchen Creek plunge 1,000 vertical feet down the "
            "Allegheny Front through 22 named waterfalls—culminating in 94-foot Ganoga Falls—amidst 500-year-old "
            "virgin eastern hemlocks and colonial ghost-lumber towns."
        ),
        "environmental_hazard_mechanic": (
            "22-Step Hydro-Cascade & Black-Ice Ledges: Each waterfall ledge emits a stacking Hydro-Resonance "
            "field (+1 Cold/Water spell DC per cataract traversed); narrow shale ledges require DC 15 ACR."
        ),
        "sub_dungeon_floors": [
            "Glen Leigh 8-Waterfall Staircase",
            "94-Foot Ganoga Falls Plunge-Vault",
            "500-Year Virgin Hemlock Canopy-Sanctum"
        ],
        "native_monsters": [
            "Ganoga Ice-Spray Drake (Lv 31)",
            "500-Year Hemlock Ancient (Lv 36)",
            "Lord of the Twenty-Two Cataracts (Boss, Lv 40)"
        ],
        "signature_yields_and_grafts": [
            "Virgin Hemlock Heart-Bough",
            "Ganoga Hydro-Prism",
            "Allegheny Front Shale-Edge"
        ]
    },
    "centralia_burning_seam": {
        "id": "centralia_burning_seam",
        "name": "Centralia 1,000°F Burning Anthracite Seam & Graffiti Highway",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.8043° N, 76.3405° W",
        "distance_bearing": "71.2 mi W",
        "elevation_or_depth": "1,460 ft ASL to -400 ft Burning Buck Mountain Vein",
        "level_range": [38, 50],
        "is_safe_zone": False,
        "controlling_faction": "The Cinder-Lords / Laughing Coffin Remnant",
        "system_merge_lore": (
            "Burning continuously beneath Columbia County since May 1962 across 400 subterranean acres at "
            "temperatures exceeding 1,000°F. The buckled, steaming asphalt of abandoned Route 61 and the four "
            "remaining cemeteries above a hollow, white-hot labyrinth of burning coal seams have become "
            "Aethelgard's premier thermal-hellscape zone."
        ),
        "environmental_hazard_mechanic": (
            "1,000°F Subsidence Sinkhole & Carbon Monoxide Vents: Every 100 ft off the paved road, the ground "
            "has a 20% chance to collapse into a 1,000°F steam-sinkhole (DC 16 DEX save or 6d10 Fire damage); "
            "breathing unmasked imposes DC 15 CON save vs CO Asphyxiation each minute."
        ),
        "sub_dungeon_floors": [
            "Buckled Route 61 Steam-Fissure Corridor",
            "Odd Fellows Cemetery Ignition-Pit Portal",
            "The 1,000°F Buck Mountain Burning Seam Labyrinth (-400 ft)"
        ],
        "native_monsters": [
            "Carbon-Monoxide Ash-Stalker (Lv 39)",
            "Subsidence Magma-Worm (Lv 44)",
            "Ignis-62, The Undying Seam-Emperor (Boss, Lv 50)"
        ],
        "signature_yields_and_grafts": [
            "Ever-Burning Centralia Anthracite Core (Infinite Forge-Heat Source)",
            "Sulfur-Vented Slag Glass",
            "Thermal-Sinkhole Carapace (Graft: Fire Immunity for 1 Round / Short Rest)"
        ]
    },
    "cornwall_open_pit_furnace": {
        "id": "cornwall_open_pit_furnace",
        "name": "Cornwall 500-ft Open-Pit Magnetite Mine & 1742 Gothic Furnace",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.2584° N, 76.4063° W",
        "distance_bearing": "82.1 mi WSW",
        "elevation_or_depth": "580 ft ASL to -500 ft Flooded Pit & -1,225 ft Shafts",
        "level_range": [30, 42],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Western Diocese)",
        "system_merge_lore": (
            "Worked continuously from 1737 to 1972 (yielding 106 million tons of magnetite iron alongside "
            "copper, gold, silver, and cobalt). Its preserved 1742 Gothic red-sandstone blast furnace and "
            "24-foot cogged waterwheel overlook a 1-mile-long, 500-foot-deep flooded open-pit crater and "
            "1,225-foot deep subterranean shafts."
        ),
        "environmental_hazard_mechanic": (
            "Cobalt-Magnetite Whirl & Pit-Wall Slump: The flooded 500-foot pit generates a magnetic whirlpool "
            "that drags metal boats toward the drowned No. 4 inclined shaft."
        ),
        "sub_dungeon_floors": [
            "1742 Gothic Sandstone Blast-Furnace & Great Wheel",
            "The 500-Foot Flooded Open-Pit Crater Lake",
            "No. 4 Shaft Cobalt-Gold Skarn Drift (-1,225 ft)"
        ],
        "native_monsters": [
            "Cobalt-Skarn Golem (Lv 32)",
            "Pit-Crater Leviathan (Lv 37)",
            "Baron Grubb's Immortal Furnace-Titan (Boss, Lv 42)"
        ],
        "signature_yields_and_grafts": [
            "Cornwall Cobalt-Gold Magnetite Alloy",
            "24-Foot Great-Wheel Cog",
            "1742 Cannon-Mold Core"
        ]
    },
    "three_mile_island_glitch_reactor": {
        "id": "three_mile_island_glitch_reactor",
        "name": "Three Mile Island (TMI) 372-ft Hyperbolic Glitch-Reactor Citadel",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.1533° N, 76.7247° W",
        "distance_bearing": "98.2 mi WSW (Western 100-Mile Endgame Frontier)",
        "elevation_or_depth": "300 ft ASL (Susquehanna Island) + 372 ft Hyperbolic Cooling Towers",
        "level_range": [45, 60],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch (Supreme Citadel)",
        "system_merge_lore": (
            "On an 814-acre island in the Susquehanna River, the four 372-foot hyperbolic concrete cooling "
            "towers and the Unit-2 containment dome (site of the 1979 partial core meltdown) experienced a "
            "catastrophic Cardinal Code-Merge. The melted corium at the bottom of the Unit-2 vessel became a "
            "sentient Reality-Distortion Singularity that warps game physics across a 3-mile radius."
        ),
        "environmental_hazard_mechanic": (
            "Unit-2 Corium Glitch-Radiation: Inside the island perimeter, Anomaly Bleed accrues at +2% per "
            "10 minutes unless shielded by Borated Lead-Lined Gear; critical misses (Nat 1) trigger a "
            "random Spatial Glitch Teleport (1d6x5 ft in a random direction)."
        ),
        "sub_dungeon_floors": [
            "Cooling Tower #1–#4 Hyperbolic Updraft Chimneys (372 ft)",
            "1979 Unit-2 Frozen Control Room",
            "The Sub-Reactor Corium Elephant's-Foot Vault (-60 ft)"
        ],
        "native_monsters": [
            "Cherenkov-Blue Coolant Slime (Lv 46)",
            "Control-Rod Zirconium Construct (Lv 52)",
            "Corium-79, The Meltdown Singularity (Endgame World-Boss, Lv 60)"
        ],
        "signature_yields_and_grafts": [
            "Zircaloy-4 Cladding Ingot",
            "Cherenkov Core-Heart (Weapon/Armor Graft: +2d8 Radiant/Glitch Damage & Reality Anchor)",
            "Unit-2 Relief-Valve Key"
        ]
    },
    "hopewell_furnace_french_creek": {
        "id": "hopewell_furnace_french_creek",
        "name": "Hopewell 1771 Charcoal Iron Plantation & French Creek Pyrite Skarn",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.2062° N, 75.7688° W",
        "distance_bearing": "56.4 mi SW",
        "elevation_or_depth": "490–1,020 ft ASL (Big Woods of Pennsylvania)",
        "level_range": [24, 34],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild (Colonial Foundry Outpost)",
        "system_merge_lore": (
            "Within the 73,000-acre 'Big Woods' forest tract, the complete 1771 Hopewell charcoal iron "
            "plantation (blast furnace, 22-foot waterwheel, cast house, and charcoal hearths) and the nearby "
            "1,400-foot deep St. Peters/French Creek mines (famous for octahedral pyrite 'fool's gold' crystals) "
            "became an alchemical metallurgy sanctuary besieged by forest chimeras."
        ),
        "environmental_hazard_mechanic": (
            "Charcoal Collier Smoke & Pyrite Spark: Striking French Creek Pyrite walls with steel weapons "
            "creates a blinding shower of sparks (DC 13 CON save or Blinded until end of next turn)."
        ),
        "sub_dungeon_floors": [
            "1771 Hopewell Cast-House & 22-Foot Waterwheel Pit",
            "Big Woods Collier Charcoal-Hearth Ring",
            "French Creek Mine Octahedral Pyrite Shaft (-1,400 ft)"
        ],
        "native_monsters": [
            "Charcoal-Collier Ash Golem (Lv 25)",
            "Octahedral Pyrite Beetle (Lv 29)",
            "The Cast-House Molten Stag (Boss, Lv 34)"
        ],
        "signature_yields_and_grafts": [
            "French Creek Octahedral Pyrite ('Fool's Gold' Spark-Crystal)",
            "Hopewell Cold-Blast Pig Iron",
            "Collier's Birch-Tar Pitch"
        ]
    },
    "limerick_generating_station": {
        "id": "limerick_generating_station",
        "name": "Limerick Generating Station (507-ft Twin Schuylkill Cooling Towers)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.2242° N, 75.5875° W",
        "distance_bearing": "48.8 mi SW (Ring 2/3 Schuylkill Border)",
        "elevation_or_depth": "125–220 ft ASL (+507 ft Cooling Towers)",
        "level_range": [34, 45],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Steam-Cathedral Synod)",
        "system_merge_lore": (
            "Dominated by two colossal 507-foot-tall natural-draft hyperbolic cooling towers above the "
            "Schuylkill River, the Limerick boiling-water reactors were converted by the System into twin "
            "500-foot Steam-and-Lightning Megaliths that seed permanent thunderstorm clouds over Montgomery County."
        ),
        "environmental_hazard_mechanic": (
            "507-Foot Thermal Cumulus Plume: The 2-mile radius around the towers is under permanent torrential "
            "warm rain and static discharge; inside the Cooling Tower basins, 120°F deluges deal 2d6 Scalding "
            "Fire damage per round."
        ),
        "sub_dungeon_floors": [
            "Schuylkill River Pumphouse Intake",
            "507-Foot Cooling Tower #1 Rain-Basin Amphitheater",
            "Boiling-Water Turbine Deck & Containment Drywell"
        ],
        "native_monsters": [
            "Cumulus Plume Storm-Elemental (Lv 35)",
            "Drywell Suppression-Pool Hydra (Lv 40)",
            "Arch-Turbine Megawatt-2 (Boss, Lv 45)"
        ],
        "signature_yields_and_grafts": [
            "Boiling-Water Zirconium Rod",
            "Hyperbolic Updraft Cloak-Weave (Graft: Slow-Fall / Gliding in Thermal Currents)",
            "Condenser Titanium Tube"
        ]
    },
    "phoenixville_foundry_black_rock": {
        "id": "phoenixville_foundry_black_rock",
        "name": "Phoenixville Foundry, Griffen Gun Works & 1837 Black Rock Tunnel",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 1: Subterranean",
        "gps_coords": "40.1357° N, 75.5146° W",
        "distance_bearing": "51.5 mi SSW",
        "elevation_or_depth": "110 ft ASL to -180 ft Subterranean Rail Bore",
        "level_range": [26, 36],
        "is_safe_zone": False,
        "controlling_faction": "The Aethelgard Artisans Guild / Iron Choir Contested",
        "system_merge_lore": (
            "Along French Creek and the Schuylkill River, the 1882 Phoenix Iron Company Foundry (inventors of "
            "the octagonal wrought-iron 'Phoenix Column' and the Civil War 3-inch Ordnance Rifle) connects "
            "directly to the 1,932-foot-long 1837 Black Rock Railroad Tunnel hand-blasted through solid "
            "Triassic red shale with black powder."
        ),
        "environmental_hazard_mechanic": (
            "Phoenix Furnace Re-Ignition: Monsters slain inside the Foundry Hall revive once at 25% HP on "
            "their next turn ('Rising from the Slag') unless dealt Cold or Radiant damage on the killing blow."
        ),
        "sub_dungeon_floors": [
            "1882 Phoenix Column Rolling-Mill & Foundry Hall",
            "1,932-Foot Black Rock Triassic Shale Rail Tunnel",
            "Schuylkill Canal Lock 60 & French Creek Dam"
        ],
        "native_monsters": [
            "Phoenix-Slag Firebird Construct (Lv 27)",
            "3-Inch Griffen-Cannon Automaton (Lv 32)",
            "Pyrophor, The Immortal Foundry Phoenix (Boss, Lv 36)"
        ],
        "signature_yields_and_grafts": [
            "Octagonal Phoenix-Column Strut (Unbreakable Shield/Polearm Shaft)",
            "Rebirth Slag-Ember (Graft: Drop to 1 HP instead of 0 once per Long Rest)",
            "Triassic Black-Rock Shale"
        ]
    },
    "valley_forge_military_bastion": {
        "id": "valley_forge_military_bastion",
        "name": "Valley Forge Military Bastion (Mount Joy & Mount Misery Redoubts)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.0973° N, 75.4426° W",
        "distance_bearing": "52.1 mi SSW",
        "elevation_or_depth": "85–426 ft ASL (Mount Joy)",
        "level_range": [20, 35],
        "is_safe_zone": True,
        "controlling_faction": "The Vanguard Coalition (Southern Command Bastion)",
        "system_merge_lore": (
            "Spanning 3,500 acres at the confluence of Valley Creek and the Schuylkill River, the earthen "
            "redoubts of Mount Joy, the 1917 National Memorial Arch, and Washington's stone headquarters (Isaac "
            "Potts House) were consecrated by the System into the Vanguard Coalition's Southern Military Bastion "
            "and Safe-Zone Hub, while across Valley Creek Gorge, heavily forested Mount Misery and the drowned "
            "1742 Mount Joy Forge ruins remain a high-level tactical training dungeon."
        ),
        "environmental_hazard_mechanic": (
            "1777 Winter Endurance Aura: Inside the Muhlenberg Brigade and Memorial Arch perimeter, Vanguard "
            "allies gain +10 Max HP and Immunity to Cold; in the Mount Misery Gorge dungeon, freezing sleet "
            "imposes DC 13 CON saves against Frostbite."
        ),
        "sub_dungeon_floors": [
            "Valley Creek Gorge & 1742 Submerged Mount Joy Forge",
            "Mount Misery Redoubt & Quartzite Caves",
            "Cathedral of the Bell Tower Carillon Vault"
        ],
        "native_monsters": [
            "Valley-Creek Frost-Wolf (Lv 22)",
            "Hessian Iron-Bayonet Specter (Lv 28)",
            "Forge-Warden of Mount Misery (Boss, Lv 35)"
        ],
        "signature_yields_and_grafts": [
            "1777 Continental Flint-Spark",
            "Valley Forge Bastion Charter",
            "Steuben Drill-Manual (Skill Graft: +1 AC when within 5 ft of an Ally)"
        ]
    },
    "wissahickon_rosicrucian_gorge": {
        "id": "wissahickon_rosicrucian_gorge",
        "name": "Wissahickon Rosicrucian Gorge (Kelpius Cave & Devil's Pool)",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "40.0458° N, 75.2094° W",
        "distance_bearing": "50.8 mi SSW",
        "elevation_or_depth": "40–380 ft ASL (Wissahickon Garnet-Schist Ravine)",
        "level_range": [26, 38],
        "is_safe_zone": False,
        "controlling_faction": "The Hermetic Order of the Ridge (Rosicrucian Mystics)",
        "system_merge_lore": (
            "A 7-mile-long, 200-foot-deep primeval gorge carved through sparkling garnet-studded mica schist "
            "right inside Northwest Philadelphia. Centered on the 1694 stone Cave of Johannes Kelpius (where "
            "the 'Chapter of Perfection' apocalyptic mystics awaited the Millennium with alchemical instruments "
            "and the Lapis Philosophorum), Devil's Pool at Cresheim Creek, and the 181-foot Walnut Lane concrete "
            "arch, the gorge has become a dense Hermetic-Alchemical ley-sanctum."
        ),
        "environmental_hazard_mechanic": (
            "Garnet-Schist Ley Refraction & Philosopher's Stone Echo: Alchemical potions and scrolls used in "
            "the gorge have 1.5x duration; Devil's Pool plunge-basin acts as a scrying portal into the "
            "Bathymetric Layer."
        ),
        "sub_dungeon_floors": [
            "1694 Cave of Johannes Kelpius (Hermit Lane)",
            "Devil's Pool & Cresheim Creek Plunge-Cavern",
            "1745 Thomas Mill Covered Bridge & Fingerboard Garnets"
        ],
        "native_monsters": [
            "Garnet-Schist Golem (Lv 27)",
            "Rosicrucian Homunculus Sentinel (Lv 32)",
            "Magister Kelpius's Astral Projection (Boss, Lv 38)"
        ],
        "signature_yields_and_grafts": [
            "Wissahickon Almandine Garnet (Socket Gem: +1 Spell/Skill DC)",
            "Fragment of the Lapis Philosophorum",
            "1694 Hermetic Astrolabe"
        ]
    },
    "eastern_state_penitentiary_panopticon": {
        "id": "eastern_state_penitentiary_panopticon",
        "name": "Eastern State Penitentiary 7-Spoke Gothic Panopticon",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "39.9683° N, 75.1727° W",
        "distance_bearing": "55.6 mi SSW",
        "elevation_or_depth": "110 ft ASL (30-ft Granite Perimeter Walls)",
        "level_range": [32, 44],
        "is_safe_zone": False,
        "controlling_faction": "The Laughing Coffin Remnant / Panopticon Wardens",
        "system_merge_lore": (
            "Opened in 1829 on Cherry Hill as the world's first radial 'Panopticon' penitentiary: 30-foot-tall, "
            "12-foot-thick fortress walls enclosing a central Surveillance Hub from which seven vaulted stone "
            "cellblocks radiate like wheel-spokes, each cell lit by a single overhead 'Eye of God' skylight. "
            "Under the System Merge, the Central Rotunda manifested an omniscient Crimson Beholder-Core that "
            "locks down cellblocks with iron portcullises upon detecting movement."
        ),
        "environmental_hazard_mechanic": (
            "The Eye of the Rotunda & Solitary Silence: Every round a player ends their turn in a main cellblock "
            "corridor while the Rotunda Search-Beam is aligned with that spoke, they suffer a targeted "
            "Anti-Crystal Paralysis Gaze (DC 16 WIS save or Paralyzed + Teleport Blocked for 1 round)."
        ),
        "sub_dungeon_floors": [
            "30-Foot Gothic Gatehouse & Solitary Exercise Yards",
            "Central Surveillance Rotunda & Cellblocks 1–7",
            "Cellblock 15 ('Death Row') & Al Capone's Vaulted Suite",
            "1945 Escape Tunnel beneath the East Wall (-15 ft)"
        ],
        "native_monsters": [
            "Hooded Solitary Wraith (Lv 33)",
            "Iron-Grate Portcullis Mimic (Lv 38)",
            "Argus-1829, The Panopticon Beholder-Warden (Boss, Lv 44)"
        ],
        "signature_yields_and_grafts": [
            "Eye-of-God Skylight Prism (Helm Graft: 360-Degree Peripheral Vision, Cannot be Flanked)",
            "1829 Solitary Iron Shackle",
            "Clarence Klinedinst's Tunneling Trowel"
        ]
    },
    "philadelphia_navy_yard_fort_mifflin": {
        "id": "philadelphia_navy_yard_fort_mifflin",
        "name": "Philadelphia Navy Yard Ghost Armada & Fort Mifflin Casemates",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "39.8875° N, 75.1792° W",
        "distance_bearing": "61.0 mi SSW",
        "elevation_or_depth": "10 ft ASL to -55 ft Reserve Basin & Drydocks",
        "level_range": [36, 48],
        "is_safe_zone": False,
        "controlling_faction": "The Iron Choir (Naval Dreadnought Fleet)",
        "system_merge_lore": (
            "At the confluence of the Schuylkill and Delaware Rivers, the 1,200-acre Philadelphia Naval Shipyard "
            "(5 drydocks, the 350-ton Hammerhead Crane, and the 'Mothball Fleet' Reserve Basin of decommissioned "
            "cruisers and frigates) and adjacent 1771 star-fortress Fort Mifflin on Mud Island fused into an "
            "armored naval-industrial necropolis where rust-hulled warships fire spectral 8-inch salvos."
        ),
        "environmental_hazard_mechanic": (
            "1943 'Philadelphia Experiment' Eldridge Field: Around Drydock #1 and the Reserve Basin, electromagnetic "
            "degaussing coils periodically phase objects half-into the steel deckplates (DC 15 CON save every "
            "5 rounds or Restrained inside solid steel + 3d10 Force damage)."
        ),
        "sub_dungeon_floors": [
            "1771 Fort Mifflin Brick Casemates & Bombproofs (Mud Island)",
            "350-Ton Hammerhead Crane & Drydock #1 ('Eldridge Anomaly')",
            "Reserve Basin Mothball Cruiser Flagship Hull"
        ],
        "native_monsters": [
            "Mothball Hull Barnacle-Mecha (Lv 37)",
            "Phased Sailor of the Eldridge (Lv 42)",
            "Admiral-Class Dreadnought Construct 'USS Aethelgard' (Boss, Lv 48)"
        ],
        "signature_yields_and_grafts": [
            "Eldridge Phase-Coil (Graft: Walk Through Solid Walls up to 5 ft thick 1/Day)",
            "350-Ton Crane Cable-Link",
            "Fort Mifflin 32-Pounder Casemate Iron"
        ]
    },
    "ongs_hat_blue_hole_pine_barrens": {
        "id": "ongs_hat_blue_hole_pine_barrens",
        "name": "Ong's Hat Quantum-Egg Chaos-Rift & The Blue Hole of Winslow",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 2: Bathymetric",
        "gps_coords": "39.9082° N, 74.6025° W",
        "distance_bearing": "62.4 mi SSE",
        "elevation_or_depth": "110 ft ASL (Pine Barrens) to -infinite/Bottomless Kirkwood-Cohansey Aquifer Sink",
        "level_range": [38, 52],
        "is_safe_zone": False,
        "controlling_faction": "Children of the Glitch (Incunabula Dimensional Sect)",
        "system_merge_lore": (
            "Deep in the 1.1-million-acre New Jersey Pine Barrens atop the 17-trillion-gallon Kirkwood-Cohansey "
            "aquifer. At Ong's Hat—site of the infamous 'Chaos-Magick & Quantum-Egg' dimensional travel lore—the "
            "System opened a shimmering polychromatic dimensional tear, while nearby in the Winslow pitch-pines, "
            "the crystal-clear, freezing 58°F 'Blue Hole' drops down a bottomless artesian sand-funnel associated "
            "with the Jersey Devil."
        ),
        "environmental_hazard_mechanic": (
            "Quantum-Egg Phase Shift & Bottomless Artesian Suction: Within Ong's Hat, teleport skills have "
            "+50% range but trigger a d20 Wild Glitch Surge on a roll of 1–4; inside the Blue Hole, an "
            "upwelling-and-downdraft cycle pulls divers into the subterranean Kirkwood-Cohansey aquifer sea."
        ),
        "sub_dungeon_floors": [
            "Ong's Hat Institute Ashram Ruins & Quantum-Egg Rift",
            "The Blue Hole of Winslow Artesian Sand-Funnel (-120 ft)",
            "The 17-Trillion-Gallon Kirkwood-Cohansey Subterranean Aquifer Sea"
        ],
        "native_monsters": [
            "Incunabula Phase-Hound (Lv 39)",
            "Blue-Hole Whirlpool Siren (Lv 44)",
            "The Leeds Chimera ('13th Child of the Pines', World-Boss, Lv 52)"
        ],
        "signature_yields_and_grafts": [
            "Ong's Hat Quantum-Egg Shard (Relic Component: Dimensional Blink)",
            "Cohansey Pure Artesian Phial",
            "Cloven Hoof-Iron of the Leeds Chimera"
        ]
    },
    "batsto_oyster_creek_manhattan_frontier": {
        "id": "batsto_oyster_creek_manhattan_frontier",
        "name": "Batsto Iron Sanctuary, Oyster Creek / Lakehurst Airship Hangar & The Manhattan-Brookhaven Outer Wall",
        "ring": "Ring 3 (50-100 mi)",
        "layer": "Layer 3: Surface",
        "gps_coords": "39.6432° N, 74.6479° W (Batsto) / 40.7580° N, 73.9855° W (Manhattan Outer Wall)",
        "distance_bearing": "52.0–99.0 mi E to SSE (Eastern & Coastal 100-Mile Frontier Complex)",
        "elevation_or_depth": "0–1,776 ft ASL (One WTC Monolith) / -15 ft Brookhaven RHIC 2.4-Mile Collider Ring",
        "level_range": [30, 60],
        "is_safe_zone": True,
        "controlling_faction": "Batsto Artisans Sanctuary (Safe-Zone) / Eastern Frontier Overlords",
        "system_merge_lore": (
            "The great eastern and southern 50-to-100-mile arc encompassing: (1) Batsto 1766 Bog-Iron Village "
            "(Safe-Zone Hub in the Wharton State Forest) & Warren Grove Bombing Range; (2) Oyster Creek Mark-I "
            "Nuclear Reactor & Lakehurst Hangar No. 1 (the 804-foot Hindenburg airship cathedral); (3) Holmdel "
            "Bell Labs Cosmic Microwave Horn Antenna & Camp Evans Diana Radar Dish; and (4) the 52-mile Eastern "
            "Wall of the Manhattan Island Monolith (1,776-ft One WTC Spire) & Brookhaven Lab's 2.4-mile "
            "Relativistic Heavy Ion Collider (RHIC) tunnel at the 99-mile mark."
        ),
        "environmental_hazard_mechanic": (
            "Cedar-Water Tannin Ward (Batsto Safe-Zone): Restores +5 HP/hour while resting in Batsto; "
            "beyond the perimeter, Lakehurst Hydrogen-Arc Static, Holmdel 3-Kelvin Cosmic Chill, and "
            "Manhattan/Brookhaven Relativistic Particle Beams test endgame Level 40–60 raid squads."
        ),
        "sub_dungeon_floors": [
            "Batsto 1766 Bog-Iron Ore-Boat Basin & Glassworks (Safe-Zone Hub)",
            "Lakehurst Hangar No. 1 (804-ft Zepp-Dreadnought Berth) & Oyster Creek Reactor",
            "Holmdel 50-ft Horn Antenna & Camp Evans Project Diana Radar Bunker",
            "Manhattan 1,776-ft Spire Perimeter & Brookhaven 2.4-Mile RHIC Collider Ring"
        ],
        "native_monsters": [
            "Pine-Barrens Bog-Iron Golem (Lv 32)",
            "Lakehurst Hydrogen-Dirigible Leviathan (Lv 44)",
            "Holmdel 3-Kelvin Cosmic Wraith (Lv 48)",
            "Relativistic Quark-Gluon Behemoth of Brookhaven (Frontier Boss, Lv 60)"
        ],
        "signature_yields_and_grafts": [
            "Batsto Limonite Bog-Iron Ingot",
            "Duralumin Zeppelin Girder-Rib",
            "Holmdel 3K Microwave Horn-Waveguide",
            "Brookhaven Gold-Ion Collider Magnet"
        ]
    },
}


# ==============================================================================
# 2. SAFE_ZONE_HUBS_EXTENDED — 7 MAJOR REGIONAL SAFE-ZONE HUBS OUTSIDE WASHINGTON
# ==============================================================================

SAFE_ZONE_HUBS_EXTENDED: Dict[str, Dict[str, Any]] = {
    "princeton_nassau_citadel": {
        "id": "princeton_nassau_citadel",
        "name": "Princeton Nassau Citadel ('The Lore-Keepers' Bastion')",
        "zone_id": "princeton_nassau_firestone_vaults",
        "ring": "Ring 2 (20-50 mi)",
        "gps_coords": "40.3487° N, 74.6593° W",
        "distance_from_washington_mi": 32.8,
        "governing_faction": "The Collegium of Nassau & Aethelgard Artisans Guild",
        "cardinal_shield_rating": "Tier IV Collegiate Ward-Dome (FitzRandolph Gate Perimeter)",
        "facilities": [
            {
                "name": "Nassau Hall Scriptorium & Cipher Exchange",
                "npc_proprietor": "Provost Evelyn Vance (Lv 34 System Archivist)",
                "service_type": "Cipher Decryption, Sub-Dungeon Map Appraisal & Skill-Book Transcription",
                "mechanic_benefit": (
                    "Decodes encrypted Info-Broker Ciphers (`cipher_decoded = True`) for 250 Cor or 1 "
                    "Sub-Stack Folio; grants +2 INT (Investigation) for 24 hours via the Nassau Lecture Buff."
                )
            },
            {
                "name": "Palmer Square Alchemical & Optic Atelier",
                "npc_proprietor": "Master Optician Henrik Lindqvist (Lv 29 Artisan)",
                "service_type": "Precision Lens Grinding, Polaroid Film Sensitizing & Tokamak Shielding",
                "mechanic_benefit": (
                    "Crafts UV-Polarized Visors (for Sterling Hill) and recharges Vintage Polaroid Camera "
                    "Aether-Film Packs (3 shots per pack)."
                )
            },
            {
                "name": "The Tiger Inn & Whig-Clio Strategists' Hall",
                "npc_proprietor": "Quartermaster 'Cannonball' Briggs (Lv 31 Vanguard Liaison)",
                "service_type": "Safe-Zone Rest, Raid Briefing & Firestone Vault Escort Contracts",
                "mechanic_benefit": (
                    "Long Rests clear 15% Anomaly Bleed and grant 'Scholar's Resolve' (+1d4 to WIS/INT saves)."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_princeton_01",
                "title": "Purge the Sub-Level B Ink-Specters",
                "target": "3x Iron-Gall Ink Specters in Firestone Stacks",
                "reward": "450 Cor + 1x Illuminated Vellum Scroll-Matrix"
            },
            {
                "bounty_id": "bounty_princeton_02",
                "title": "Contain the Forrestal Plasma Leak",
                "target": "Harvest 2x Plasma-Filament Cores from PPPL Test Cell",
                "reward": "900 Cor + Superconducting Niobium Wire"
            }
        ]
    },
    "valley_forge_bastion": {
        "id": "valley_forge_bastion",
        "name": "Valley Forge Military Bastion ('Southern Command Citadel')",
        "zone_id": "valley_forge_military_bastion",
        "ring": "Ring 3 (50-100 mi)",
        "gps_coords": "40.0973° N, 75.4426° W",
        "distance_from_washington_mi": 52.1,
        "governing_faction": "The Vanguard Coalition (Southern Command)",
        "cardinal_shield_rating": "Tier V Continental Redoubt Barrier (Memorial Arch to Potts House)",
        "facilities": [
            {
                "name": "Isaac Potts Stone Headquarters Command Post",
                "npc_proprietor": "Marshal Helena Thorne (Lv 42 Vanguard Southern Commander)",
                "service_type": "Planetary Raid Strike-Squad Requisition & Frontier Commissions",
                "mechanic_benefit": (
                    "Allows parties to recruit Allied Strike Squads ('Vanguard Heavy Phalanx' or 'Schuylkill "
                    "Sharpshooters') for Ring 3 Bosses and Planetary Raids."
                )
            },
            {
                "name": "Knox Artillery Park & Mount Joy Forge-Armory",
                "npc_proprietor": "Master Founder Gideon Potts (Lv 36 Heavy Weaponsmith)",
                "service_type": "Heavy Armor Plating, Shield Reinforcement & Siege Weapon Forging",
                "mechanic_benefit": (
                    "Upgrades Heavy Armor and Tower Shields up to +3 Enhancement using Phoenixville or "
                    "Cornwall iron ingots; repairs broken durability at 50% discount."
                )
            },
            {
                "name": "Washington Memorial Chapel Carillon Sanctuary",
                "npc_proprietor": "Bell-Keeper Sister Clara (Lv 30 Acoustic Cleric)",
                "service_type": "Harmonic Tuning, Trauma Recovery & Curse/Glitch Cleansing",
                "mechanic_benefit": (
                    "The 58-Bell National Carillon chimes every noon, calibrating 440 Hz Tuning Forks and "
                    "purging up to 25% accumulated Anomaly Bleed."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_vf_01",
                "title": "Silence the Panopticon Searchlight",
                "target": "Shatter 1x Rotunda Search-Prism at Eastern State Penitentiary",
                "reward": "1,200 Cor + Eye-of-God Prism Shard"
            },
            {
                "bounty_id": "bounty_vf_02",
                "title": "Salvage the Black Rock Tunnel Rails",
                "target": "Recover 4x Octagonal Phoenix-Column Struts from Phoenixville Foundry",
                "reward": "800 Cor + Vanguard Southern Commendation"
            }
        ]
    },
    "batsto_village_sanctuary": {
        "id": "batsto_village_sanctuary",
        "name": "Batsto Bog-Iron Village Sanctuary ('Heart of the Pines')",
        "zone_id": "batsto_oyster_creek_manhattan_frontier",
        "ring": "Ring 3 (50-100 mi)",
        "gps_coords": "39.6432° N, 74.6479° W",
        "distance_from_washington_mi": 77.5,
        "governing_faction": "The Aethelgard Artisans Guild (Pine Barrens Charter)",
        "cardinal_shield_rating": "Tier IV Cedar-Water & Bog-Iron Ward (33-Building Historic Village)",
        "facilities": [
            {
                "name": "1766 Batsto Limonite Blast-Furnace & Glasshouse",
                "npc_proprietor": "Guildmaster Josiah Richards (Lv 38 Bog-Iron Metallurgist & Glassblower)",
                "service_type": "Bog-Iron Rustproof Smelting & Jersey-Green Alchemical Glassblowing",
                "mechanic_benefit": (
                    "Forges Rust-Immune Limonite Weapons and Jersey-Green Containment Phials capable of "
                    "holding Ong's Hat Quantum-Anomalies or Centralia Magma-Slag."
                )
            },
            {
                "name": "Wharton Mansion Tower & Pine-Hawk Roost",
                "npc_proprietor": "Ranger-Captain Maeve Leeds (Lv 35 Pine Barrens Pathfinder)",
                "service_type": "Aquifer Navigation Charts, Blue-Hole Diving Rigs & Monster Grafting",
                "mechanic_benefit": (
                    "Attaches Tier III–IV Biological Monster Grafts with +2 surgical stability bonus; sells "
                    "safe-route maps through the Ong's Hat chaos-fissures."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_batsto_01",
                "title": "Plumb the Winslow Blue Hole",
                "target": "Retrieve 1x Cohansey Pure Artesian Core from -120 ft in the Blue Hole",
                "reward": "1,100 Cor + Bathymetric Pressure-Seal"
            },
            {
                "bounty_id": "bounty_batsto_02",
                "title": "Hunt the 13th Child's Brood",
                "target": "Slay 2x Incunabula Phase-Hounds near Ong's Hat",
                "reward": "950 Cor + Jersey-Green Ward Lantern"
            }
        ]
    },
    "new_hope_lambertville_freeport": {
        "id": "new_hope_lambertville_freeport",
        "name": "New Hope & Lambertville Twin-River Freeport ('The Smuggler's Crossing')",
        "zone_id": "new_hope_lambertville_hub",
        "ring": "Ring 2 (20-50 mi)",
        "gps_coords": "40.3643° N, 74.9513° W",
        "distance_from_washington_mi": 27.3,
        "governing_faction": "The Twin-River Free Traders Syndicate",
        "cardinal_shield_rating": "Tier III Truss-Bridge & Canal-Lock Neutrality Pact",
        "facilities": [
            {
                "name": "1727 Logan Inn Underground Info-Broker Lounge",
                "npc_proprietor": "'The Ferryman' (Lv 33 Master Information Broker)",
                "service_type": "Boss Phase Intel, Puzzle Cipher Keys & Red-Player Bounty Tracking",
                "mechanic_benefit": (
                    "Sells verified `[3, 1, 4]` and regional vault cipher sequences (`cipher_decoded = True`), "
                    "plus real-time coordinates of Laughing Coffin ambushes along the Delaware."
                )
            },
            {
                "name": "Lambertville Station & D&R Canal Boatyard",
                "npc_proprietor": "Dockmaster Tessa Coryell (Lv 27 River-Wright)",
                "service_type": "Armored Durham-Boat Charter & Delaware River Fast-Transit",
                "mechanic_benefit": (
                    "Provides armored barge transit up and down the Delaware River Abyssal Transit Vein "
                    "between Easton, New Hope, and Philadelphia."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_nh_01",
                "title": "Tune the Ringing Rocks Lithophone",
                "target": "Record the 3-Boulder Harmonic Chord at Ringing Rocks Park",
                "reward": "550 Cor + Piezoelectric Tuning Mallet"
            },
            {
                "bounty_id": "bounty_nh_02",
                "title": "Clear the Sourland Highwaymen",
                "target": "Defeat the Red-Cursor Highwayman Captain at Devil's Half-Acre",
                "reward": "700 Cor + Outlaw's Minimap Scrambler"
            }
        ]
    },
    "jim_thorpe_mountain_bastion": {
        "id": "jim_thorpe_mountain_bastion",
        "name": "Jim Thorpe Mountain Bastion ('The Switchback Eyrie')",
        "zone_id": "jim_thorpe_lausanne_tunnel",
        "ring": "Ring 2 (20-50 mi)",
        "gps_coords": "40.8759° N, 75.7324° W",
        "distance_from_washington_mi": 40.2,
        "governing_faction": "The Switchback Gravity Guild & Deep-Delver Union",
        "cardinal_shield_rating": "Tier IV Lehigh Gorge Cliff-Wall Barrier",
        "facilities": [
            {
                "name": "Asa Packer Mansion Clockwork & Gravity Workshop",
                "npc_proprietor": "Chief Engineer Hiram Josiah (Lv 32 Mechanist)",
                "service_type": "Grapple-Winch Upgrades, Carbide Lamp Overclocking & Acid-Proof Coating",
                "mechanic_benefit": (
                    "Coats armor in Lausanne Yellow-Boy Acid-Proof Enamel (Immunity to Lausanne/Mine Acid "
                    "for 48 hours) and upgrades mechanical climbing gear."
                )
            },
            {
                "name": "Mauch Chunk Opera House & Delver's Infirmary",
                "npc_proprietor": "Doc Mary Dugan (Lv 29 Field Surgeon)",
                "service_type": "Black-Damp Lung Purge & Subterranean Expedition Prep",
                "mechanic_benefit": (
                    "Removes all Poisoned, Blinded, and Exhaustion conditions from deep-mine expeditions; "
                    "sells Davy Safety-Mesh lanterns that prevent Methane Flash-Explosions."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_jt_01",
                "title": "Dredge the Lausanne Portal",
                "target": "Slay the Ochre-Leviathan at the Lausanne Drainage Tunnel mouth",
                "reward": "850 Cor + Acid-Etched Anthracite Core"
            },
            {
                "bounty_id": "bounty_jt_02",
                "title": "Reclaim Shaft Nine's Hospital",
                "target": "Clear the Timber-Prop Mimics from Lansford No. 9 Colliery",
                "reward": "750 Cor + Anthracite Lung-Filter Graft"
            }
        ]
    },
    "scranton_steamtown_citadel": {
        "id": "scranton_steamtown_citadel",
        "name": "Scranton Steamtown Roundhouse Citadel ('The Electric City Bastion')",
        "zone_id": "scranton_steamtown_lackawanna_190",
        "ring": "Ring 3 (50-100 mi)",
        "gps_coords": "41.4089° N, 75.6624° W",
        "distance_from_washington_mi": 56.8,
        "governing_faction": "The Lackawanna Rail-Barons & Vanguard Northern Corps",
        "cardinal_shield_rating": "Tier V 90-Foot Turntable & Brick Roundhouse Fortress",
        "facilities": [
            {
                "name": "1902 DL&W Roundhouse Heavy Locomotive Forge",
                "npc_proprietor": "Master Boilermaker 'Big Boy' Kowalski (Lv 39 Steam-Artificer)",
                "service_type": "Steam-Piston Graft Installation & Bessemer Rail-Steel Forging",
                "mechanic_benefit": (
                    "Installs high-pressure pneumatic and steam-powered cyber-grafts; converts raw Scranton "
                    "and Bethlehem steel into Tier IV Great-Weapons."
                )
            },
            {
                "name": "Lackawanna Station Marble Concourse Exchange",
                "npc_proprietor": "Dispatcher Clara Phoebe-Snow (Lv 34 Transit Coordinator)",
                "service_type": "I-80 / Lackawanna Cutoff Armored Rail-Convoy Dispatch",
                "mechanic_benefit": (
                    "Books armored rail-car passage along the Lackawanna Cutoff and I-80 Northern Wall "
                    "back toward the Delaware Water Gap and Warren County."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_scranton_01",
                "title": "Shore Up the Clark Vein Pillars",
                "target": "Eliminate 4x Clark-Vein Pillar-Borers in Lackawanna #190 Slope",
                "reward": "1,000 Cor + Bessemer T-Rail Blank"
            },
            {
                "bounty_id": "bounty_scranton_02",
                "title": "Contain the Centralia Seam-Breach",
                "target": "Harvest 1x Ever-Burning Anthracite Core from Centralia",
                "reward": "1,600 Cor + Thermal-Sinkhole Carapace"
            }
        ]
    },
    "mohonk_sky_citadel": {
        "id": "mohonk_sky_citadel",
        "name": "Mohonk Sky-Citadel ('The Shawangunk Quartz Aerie')",
        "zone_id": "shawangunk_sams_point_mohonk",
        "ring": "Ring 3 (50-100 mi)",
        "gps_coords": "41.7684° N, 74.1557° W",
        "distance_from_washington_mi": 82.4,
        "governing_faction": "The Sky-Crag Concordat",
        "cardinal_shield_rating": "Tier V White-Quartz Glacial Lake & Sky-Top Tower Ward",
        "facilities": [
            {
                "name": "1869 Victorian Lake-Castle & GazeboSanctuary",
                "npc_proprietor": "Castellan Albert Smiley-IV (Lv 37 Concordat Warden)",
                "service_type": "High-Altitude Rest, Glider-Wing Calibration & Catskill Expedition Staging",
                "mechanic_benefit": (
                    "Resting in the Victorian Lake-Castle grants 'Gunks High-Air Clarity' (+10 ft movement "
                    "speed on vertical climbs and immunity to Catskill Magical Drowsiness for 24 hours)."
                )
            },
            {
                "name": "Sky Top Stone Tower Observatory & Quartz-Cutter's Guild",
                "npc_proprietor": "Lapidary Master Freya Van Der Berg (Lv 35 Crystal-Smith)",
                "service_type": "Piezoelectric Quartz Socket Cutting & Acoustic Tuning",
                "mechanic_benefit": (
                    "Cuts Shawangunk Milky-Quartz and Rosendale Acoustic Slabs into resonant weapon gems "
                    "that bypass Construct physical damage resistance."
                )
            }
        ],
        "regional_bounties": [
            {
                "bounty_id": "bounty_mohonk_01",
                "title": "Harvest Sam's Point Permafrost",
                "target": "Extract 2x Permafrost Ice-Cores from the Sam's Point Fault Crevices",
                "reward": "1,150 Cor + Rime-Stalker Cloak"
            },
            {
                "bounty_id": "bounty_mohonk_02",
                "title": "Dredge the Widow Jane Black Lake",
                "target": "Defeat the Hydraulic-Slurry Basilisk in Rosendale Cement Mine",
                "reward": "1,050 Cor + Rosendale Fast-Set Cement Kit"
            }
        ]
    }
}


# ==============================================================================
# 3. HIGHWAY_DATA_TRENCHES & SYSTEMIC_DUNGEON_PUZZLES
# ==============================================================================

HIGHWAY_DATA_TRENCHES: Dict[str, Dict[str, Any]] = {
    "i78_data_trench": {
        "id": "i78_data_trench",
        "name": "I-78 Data-Trench ('The East-West Obsidian Artery')",
        "route_corridor": "Allentown / Bethlehem / Phillipsburg / Jugtown Mountain Tunnel / Clinton / Newark",
        "connected_zones": [
            "bethlehem_steel_blast_furnaces",
            "phillipsburg_easton_confluence",
            "musconetcong_gorge_tunnel",
            "spruce_run_reservoir",
            "round_valley_reservoir"
        ],
        "system_merge_transformation": (
            "The six-lane interstate was fused by the Cardinal Engine into a 300-foot-wide sunken basalt "
            "Data-Trench lined with glowing cyan fiber-optic guardrails and shattered overpass bastions."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.5,
            "data_stream_tailwind": "Moving along the median fiber-stream grants +10 ft overland movement speed.",
            "encounter_table_dc": 14,
            "signature_hazards": [
                "Jugtown Mountain Cut Rockslide Ambush (Laughing Coffin Snipers)",
                "Runaway 18-Wheeler Construct Convoy ('The Chromium Juggernaut', Lv 20)"
            ]
        }
    },
    "i80_northern_wall": {
        "id": "i80_northern_wall",
        "name": "I-80 Northern Wall ('The Kittatinny Gorge Causeway')",
        "route_corridor": "Hickory Run / Delaware Water Gap / Jenny Jump / Netcong / Mount Hope / Paterson",
        "connected_zones": [
            "hickory_run_boulder_field",
            "delaware_water_gap_sunfish_pond",
            "jenny_jump_ghost_lake",
            "att_netcong_emp_bunker",
            "lake_hopatcong_submerged_forge",
            "picatinny_arsenal_citadel",
            "mount_hope_new_leonard_shaft"
        ],
        "system_merge_transformation": (
            "Elevated onto cyclopean granite viaducts through the Delaware Water Gap and across the terminal "
            "moraine of Warren and Morris Counties, acting as a fortified northern wall against Pocono and "
            "Skylands megafauna."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.4,
            "data_stream_tailwind": "Elevated viaduct vantage grants +2 Passive Perception against ground ambushes.",
            "encounter_table_dc": 15,
            "signature_hazards": [
                "S-Curve Gorge Shear-Gusts (DC 14 STR/Vehicle check)",
                "Netcong EMP Overpass Static Storm"
            ]
        }
    },
    "route_31_rift_corridor": {
        "id": "route_31_rift_corridor",
        "name": "Route 31 Rift-Corridor ('The North-South Spine of Warren')",
        "route_corridor": "Belvidere / Oxford Furnace / Washington Borough / Musconetcong Gorge / Spruce Run / Princeton",
        "connected_zones": [
            "belvidere_bastion",
            "oxford_furnace_deep_mines",
            "washington_borough_safe_zone",
            "pohatcong_mountain_ridge",
            "spruce_run_reservoir",
            "round_valley_reservoir",
            "princeton_nassau_firestone_vaults"
        ],
        "system_merge_transformation": (
            "Splitting directly through the heart of Washington Borough, Route 31 is cracked open by glowing "
            "azure-and-amber tectonic rift-lines that vent geothermal warmth from the Oxford magnetite belt "
            "all the way south to the Raritan and Princeton."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.3,
            "data_stream_tailwind": "Vanguard Patrol Milestones every 3 miles provide temporary 30-ft Safe-Rests.",
            "encounter_table_dc": 12,
            "signature_hazards": [
                "Oxford Hill Magnetite Compass-Drift",
                "Glen Gardner Gorge Chasm-Jump (Collapsed Bridge Span)"
            ]
        }
    },
    "route_57_ley_artery": {
        "id": "route_57_ley_artery",
        "name": "Route 57 Ley-Artery ('The Pohatcong-Musconetcong Valley Conduit')",
        "route_corridor": "Phillipsburg / Pohatcong Ridge / Washington Borough / Changewater / Hackettstown / Hacklebarney",
        "connected_zones": [
            "phillipsburg_easton_confluence",
            "roaring_rock_boulder_field",
            "washington_borough_safe_zone",
            "pohatcong_mountain_ridge",
            "changewater_castners_cut",
            "hacklebarney_iron_bark_gorge"
        ],
        "system_merge_transformation": (
            "Following the ancient Lenape trail and the limestone floor between Pohatcong and Scotts Mountains, "
            "Route 57 pulses with golden agricultural and ley-line energy connecting the Delaware Confluence "
            "directly to Washington Borough's East-West gate."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.5,
            "data_stream_tailwind": "Stamina regeneration is doubled while marching on the golden ley-pavement.",
            "encounter_table_dc": 11,
            "signature_hazards": [
                "Pohatcong Spire Harmonic Ground-Tremors",
                "Beattystown Iron-Bark Root Barricades"
            ]
        }
    },
    "morris_canal_arcane_aqueduct": {
        "id": "morris_canal_arcane_aqueduct",
        "name": "Morris Canal Decommissioned Arcane Aqueduct ('The 23-Plane Staircase')",
        "route_corridor": "Phillipsburg / Port Colden (Washington) / Saxton Falls / Lake Hopatcong / Rockaway / Newark",
        "connected_zones": [
            "phillipsburg_easton_confluence",
            "washington_borough_safe_zone",
            "lake_hopatcong_submerged_forge",
            "att_netcong_emp_bunker",
            "mount_hope_new_leonard_shaft"
        ],
        "system_merge_transformation": (
            "Though drained in 1924 on Old Earth, the System re-flooded the 102-mile canal bed and its 23 "
            "water-powered Scotch-turbine Inclined Planes with glowing, gravity-defying liquid Aether-Mercury "
            "that pulls cradle-boats uphill over 914 vertical feet."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.6,
            "data_stream_tailwind": (
                "Activating an Inclined Plane Scotch-Turbine (DC 12 Magi-Tech or Smithing) launches party "
                "cradle-barges up mountain ridges without climbing checks."
            ),
            "encounter_table_dc": 13,
            "signature_hazards": [
                "Plane 6 East (Port Colden) Runaway Wire-Rope Cradle",
                "Aether-Silt Lock-Chamber Mimics"
            ]
        }
    },
    "delaware_river_abyssal_vein": {
        "id": "delaware_river_abyssal_vein",
        "name": "Delaware River Abyssal Transit Vein ('The Great Western Boundary Torrent')",
        "route_corridor": "Port Jervis / Delaware Water Gap / Belvidere / Easton-Phillipsburg / Ringing Rocks / New Hope / Philly Navy Yard",
        "connected_zones": [
            "high_point_obelisk_ridge",
            "delaware_water_gap_sunfish_pond",
            "belvidere_bastion",
            "merrill_creek_reservoir",
            "phillipsburg_easton_confluence",
            "ringing_rocks_park",
            "new_hope_lambertville_hub",
            "philadelphia_navy_yard_fort_mifflin"
        ],
        "system_merge_transformation": (
            "The entire main stem of the Delaware River from High Point to the Philadelphia Navy Yard now "
            "links Surface Layer 3 and Bathymetric Layer 2, allowing Durham barges on the surface and "
            "Gill-Grafted divers in the deep thalweg trench to travel 100+ miles north-to-south."
        ),
        "transit_mechanics": {
            "speed_multiplier": 1.8,
            "data_stream_tailwind": "Downstream current doubles watercraft speed; upstream requires Towpath or Steam-Core.",
            "encounter_table_dc": 15,
            "signature_hazards": [
                "Foul Rift Class-V Basalt Rapids (South of Belvidere, DC 15 Water Vehicles)",
                "Wells Falls & Lehigh Confluence Hydraulic Boils"
            ]
        }
    }
}


# ------------------------------------------------------------------------------
# SYSTEMIC_DUNGEON_PUZZLES — 10 MULTI-SOLUTION SKILL & RELIC-GATED PUZZLES
# (Enforcing Cardinal Rules 25, 26, and 29: Anti-Spoiler Lock & Personal Relics)
# ------------------------------------------------------------------------------

SYSTEMIC_DUNGEON_PUZZLES: Dict[str, Dict[str, Any]] = {
    "pohatcong_harmonic_vault": {
        "id": "pohatcong_harmonic_vault",
        "name": "Pohatcong Spire Floor 5 — The Five-Pillar Harmonic Vault",
        "zone_id": "pohatcong_mountain_ridge",
        "location": "Pohatcong Spire Floor 5: Harmonic Resonance Vault",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": [3, 1, 4],
        "anti_spoiler_narrative_lock": (
            "RULE 26 ENFORCEMENT: While `cipher_decoded` is False, the GM/Engine MUST NEVER reveal or hint at "
            "the numerical sequence `[3, 1, 4]` in narrative descriptions. Describe only five weathered "
            "basalt pillars etched with eroded musical staves and silent bronze chimes."
        ),
        "unsolved_sensory_description": (
            "Five octagonal basalt pillars stand in a crescent before the sealed obsidian vault door. Each "
            "pillar holds a recessed bronze resonance chamber, but centuries of granitic dust and System "
            "corrosion hide which three pillars—and in what order—carry the true harmonic load."
        ),
        "solution_paths": {
            "relic_tuning_fork": {
                "method": "Personal Relic: 440 Hz Harmonic Steel Tuning Fork",
                "dc": 10,
                "skill_or_stat": "WIS (Perception) or Automatic with Relic",
                "mechanic": (
                    "Striking the 440 Hz Tuning Fork causes Pillars 3, 1, and 4 to hum back in a rising "
                    "perfect fifth, unison, and major third interval, setting `cipher_decoded = True` and "
                    "unlocking the `[3, 1, 4]` sequence without trap risk."
                )
            },
            "info_broker_cipher": {
                "method": "Info-Broker Encrypted Cipher Note (Rule 29)",
                "dc": 12,
                "skill_or_stat": "INT (Decryption / Info-Broker Key)",
                "mechanic": (
                    "Applying the purchased Info-Broker Acoustic Ledger flips `cipher_decoded = True`, "
                    "translating the eroded staves into the exact strike order."
                )
            },
            "aether_circuit_query": {
                "method": "Aether-Circuit Query / Structural Assessment",
                "dc": 15,
                "skill_or_stat": "INT (Investigation or Magi-Tech)",
                "mechanic": (
                    "Tracing the sub-floor mana conduits reveals the three live micro-fracture channels "
                    "leading to the door tumblers (`cipher_decoded = True`)."
                )
            },
            "brute_force_penalty": {
                "method": "Blind Trial-and-Error Strike",
                "mechanic": (
                    "Striking pillars in the wrong sequence triggers a 20-ft Sonic Backlash (2d8 Thunder "
                    "damage, DC 13 CON save) and spawns 1x Granite-Back Sentinel."
                )
            }
        },
        "reward_unlock": "Opens the Floor 5 Mid-Boss Shortcut & Harmonic Chest (1x Resonant Gneiss Shard + 300 Cor)."
    },
    "oxford_furnace_slag_gates": {
        "id": "oxford_furnace_slag_gates",
        "name": "Oxford Furnace Stratum 3 — The 1741 Twin-Tuyere Blast Sluice",
        "zone_id": "oxford_furnace_deep_mines",
        "location": "Stratum 3: McKinley Magnetite Drift (-1,200 ft)",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["bellows_west", "pilot_ignition", "slag_tap_east"],
        "anti_spoiler_narrative_lock": (
            "Do not reveal the valve order until the player inspects the thermal residue or uses a thermal/fire relic."
        ),
        "unsolved_sensory_description": (
            "A wall of solidified black magnetite slag blocks the drift toward the Molten Crucible. Three "
            "cast-iron colonial furnace levers (West Bellows, Center Tuyere Pilot, East Slag-Tap) are frozen "
            "in cold iron crust."
        ),
        "solution_paths": {
            "relic_zippo_lighter": {
                "method": "Personal Relic: Engraved Brass Zippo Lighter",
                "dc": 10,
                "skill_or_stat": "INT (Smithing) or Automatic with Relic",
                "mechanic": (
                    "The Old-Earth hydrocarbon flame of the Engraved Brass Zippo Lighter reacts with the "
                    "dormant 1741 pilot spirit-wick, illuminating the thermal flow arrows in blue fire and "
                    "melting the frozen slag lock."
                )
            },
            "structural_assessment": {
                "method": "Structural & Metallurgical Assessment",
                "dc": 14,
                "skill_or_stat": "INT (Smithing or Investigation)",
                "mechanic": (
                    "Analyzing the colonial cold-blast tuyere geometry identifies that the West Bellows must "
                    "pressurize before the Pilot Ignition and East Slag-Tap."
                )
            },
            "brute_force_penalty": {
                "method": "Forcing the Slag-Tap Cold",
                "mechanic": "Vents superheated furnace gas (3d6 Fire damage, 15-ft cone, DC 13 DEX save)."
            }
        },
        "reward_unlock": "Drains the molten slag moat, opening the direct hoist to Stratum 6 and yielding 1x Slag-Heart Core."
    },
    "sterling_hill_uv_prism_lock": {
        "id": "sterling_hill_uv_prism_lock",
        "name": "Sterling Hill — The Shortwave Willemite-Calcite Prism Seal",
        "zone_id": "sterling_hill_rainbow_cavern",
        "location": "The -2,550 ft Franklinite-Willemite Geode Core",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["green_willemite", "red_calcite", "black_franklinite"],
        "anti_spoiler_narrative_lock": (
            "Under normal torchlight, all five mineral dials appear identical dull grey-white limestone."
        ),
        "unsolved_sensory_description": (
            "Five rotating mineral discs set into the geode vault door look completely identical—dull, pitted "
            "grey rock—under standard torches or weapon glow."
        ),
        "solution_paths": {
            "relic_polaroid_or_phone": {
                "method": "Personal Relic: Vintage Polaroid Camera OR Dead Earth Smartphone",
                "dc": 11,
                "skill_or_stat": "WIS (Perception)",
                "mechanic": (
                    "Firing the Polaroid's xenon flash or angling the Dead Earth Smartphone's UV-reflective "
                    "Gorilla Glass screen under the ceiling arc excites the shortwave fluorescence, revealing "
                    "the glowing Neon-Green (Willemite), Crimson-Orange (Calcite), and Non-Fluorescent Black "
                    "(Franklinite) alignment glyphs."
                )
            },
            "aether_circuit_query": {
                "method": "Aether-Circuit Spectral Scan",
                "dc": 16,
                "skill_or_stat": "INT (Arcana / Alchemy)",
                "mechanic": "Tests the zinc-iron-manganese crystal lattice of each disc to sort their wavelengths."
            },
            "brute_force_penalty": {
                "method": "Random Disc Rotation",
                "mechanic": "Emits a blinding Shortwave UV Flash (3d8 Radiant damage + Blinded 1 min, DC 15 CON save)."
            }
        },
        "reward_unlock": "Unlocks the Geode Treasury containing 2x Fluorescent Willemite Crystals."
    },
    "picatinny_emp_faraday_airlock": {
        "id": "picatinny_emp_faraday_airlock",
        "name": "AT&T Netcong / Picatinny — The 25-Ton Faraday Blast-Door Handshake",
        "zone_id": "att_netcong_emp_bunker",
        "location": "25-Ton Blast-Door Airlock (-60 ft)",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["carrier_freq_l4", "copper_ground", "shock_spring_lock"],
        "anti_spoiler_narrative_lock": (
            "The coaxial patch-bay shows 64 unlabeled brass jacks until queried with pre-Merge hardware or hacking."
        ),
        "unsolved_sensory_description": (
            "A 25-ton steel-and-concrete Cold War blast door hums behind a solid copper Faraday mesh. A 1963 "
            "Bell System L-4 coaxial patch-panel awaits a three-point analog carrier handshake."
        ),
        "solution_paths": {
            "relic_dead_smartphone": {
                "method": "Personal Relic: Dead Earth Smartphone",
                "dc": 10,
                "skill_or_stat": "INT (Magi-Tech Hacking) or Automatic with Relic",
                "mechanic": (
                    "Holding the Dead Earth Smartphone against the copper inductance coil induces a tiny "
                    "residual 1963-to-2026 handshake spike in the phone's baseband chip, lighting up the exact "
                    "three L-4 coaxial ports on the analog meter."
                )
            },
            "magi_tech_hacking": {
                "method": "Magi-Tech Coaxial Splicing",
                "dc": 16,
                "skill_or_stat": "INT (Magi-Tech / Sleight of Hand)",
                "mechanic": "Manually bridges the L-4 carrier frequency and grounds the Faraday cage."
            },
            "brute_force_penalty": {
                "method": "Shorting the Patch-Bay",
                "mechanic": "Discharges a High-Voltage Capacitor Arc (4d8 Lightning damage, DC 15 DEX save)."
            }
        },
        "reward_unlock": "Disengages the 25-ton blast door and grants access to the Coaxial Switching Hall."
    },
    "lausanne_barometric_floodgate": {
        "id": "lausanne_barometric_floodgate",
        "name": "Lausanne Tunnel — The Five-Seam Hydro-Barometric Sluice",
        "zone_id": "jim_thorpe_lausanne_tunnel",
        "location": "7.5-Mile Lausanne Acid-Drainage Bore (Mile 3.2 Junction)",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["mammoth_seam", "wharton_seam", "buck_mountain_seam"],
        "anti_spoiler_narrative_lock": (
            "The brass pressure gauges are coated in opaque orange iron-oxide sludge until cleaned or acoustically pinged."
        ),
        "unsolved_sensory_description": (
            "A roaring wall of orange acidic mine-water presses against a triple-sluice iron bulkhead fed by "
            "five subterranean coal basins. Opening the wrong gate will flood the entire tunnel drift."
        ),
        "solution_paths": {
            "relic_tuning_fork_or_zippo": {
                "method": "Personal Relic: 440 Hz Tuning Fork OR Engraved Brass Zippo Lighter",
                "dc": 12,
                "skill_or_stat": "WIS (Perception) or INT (Investigation)",
                "mechanic": (
                    "Tapping the cast-iron pipes with the 440 Hz Tuning Fork reveals the water-column density "
                    "by pitch (hollow vs. flooded), while the Zippo flame tests for Firedamp methane behind each valve."
                )
            },
            "structural_assessment": {
                "method": "Hydro-Structural Pressure Assessment",
                "dc": 15,
                "skill_or_stat": "INT (Investigation / Survival)",
                "mechanic": "Calculates the hydrostatic head from the Mammoth, Wharton, and Buck Mountain synclines."
            },
            "brute_force_penalty": {
                "method": "Cranking Sluice-Wheel #1 Blindly",
                "mechanic": "Unleashes an Orange Acid-Water Flash Flood (3d8 Acid + 2d8 Bludgeoning, swept 30 ft)."
            }
        },
        "reward_unlock": "Lowers the water level by 8 feet, revealing the dry Buck Mountain treasure drift."
    },
    "ringing_rocks_lithophone_altar": {
        "id": "ringing_rocks_lithophone_altar",
        "name": "Ringing Rocks — The Olivine Diabase Octave Circle",
        "zone_id": "ringing_rocks_park",
        "location": "Center of the 7-Acre Diabase Boulder Field",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["boulder_a440", "boulder_e660", "boulder_a880"],
        "anti_spoiler_narrative_lock": (
            "Twelve massive diabase boulders surround a sunken stone slab; visual inspection cannot distinguish "
            "live ringing boulders from 'dead' non-ringing boulders."
        ),
        "unsolved_sensory_description": (
            "Twelve 10-ton reddish-grey diabase boulders ring a sunken polygonal altar. Some boulders ring "
            "like bronze cathedral bells when tapped, while others emit only a dull thud."
        ),
        "solution_paths": {
            "relic_tuning_fork": {
                "method": "Personal Relic: 440 Hz Harmonic Steel Tuning Fork",
                "dc": 10,
                "skill_or_stat": "Automatic with Relic",
                "mechanic": (
                    "Touching the vibrating 440 Hz Tuning Fork to the central slab causes the exact three "
                    "harmonic boulders (A4, E5, A5) to vibrate sympathetically, shaking off their lichen."
                )
            },
            "tumbler_decryption": {
                "method": "Acoustic Tumbler Decryption",
                "dc": 15,
                "skill_or_stat": "WIS (Perception / Performance)",
                "mechanic": "Tests the internal elastic stress and olivine density of the twelve boulders by ear."
            },
            "brute_force_penalty": {
                "method": "Striking a Dead Boulder with Full Force",
                "mechanic": "Sends a piezoelectric shockwave back up the striker's weapon (3d8 Thunder + Disarmed)."
            }
        },
        "reward_unlock": "Slides back the 10-ton central diabase slab to reveal the Sub-Diabase Olivine Crypt."
    },
    "firestone_codex_labyrinth_seal": {
        "id": "firestone_codex_labyrinth_seal",
        "name": "Firestone Sub-Level C — The Gutenberg Non-Euclidean Stack Lock",
        "zone_id": "princeton_nassau_firestone_vaults",
        "location": "Sub-Level C: The Scheide Vault Entrance (-90 ft)",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["folio_1455", "nassau_1756", "merge_2026"],
        "anti_spoiler_narrative_lock": (
            "The compact shelving corridors loop infinitely until a spatial snapshot or bibliographic cipher "
            "anchors the aisle geometry."
        ),
        "unsolved_sensory_description": (
            "Seventy miles of motorized steel book-stacks shift autonomously in the dim underground light. "
            "Every time the party walks past Call Number Z241, they emerge back at the same bronze lectern."
        ),
        "solution_paths": {
            "relic_polaroid_camera": {
                "method": "Personal Relic: Vintage Polaroid Camera",
                "dc": 10,
                "skill_or_stat": "INT (Investigation) or Automatic with Relic",
                "mechanic": (
                    "Taking an instant chemical Polaroid photograph of the shifting aisle freezes the "
                    "non-Euclidean spatial loop onto physical silver-halide paper, locking the real door "
                    "into existence so the party can step through."
                )
            },
            "info_broker_cipher": {
                "method": "Nassau Scriptorium Bibliographic Cipher",
                "dc": 14,
                "skill_or_stat": "INT (History / Arcana)",
                "mechanic": "Sets the three lectern dials to the three foundational dates (1455, 1756, 2026)."
            },
            "brute_force_penalty": {
                "method": "Prying the Motorized Stacks Apart",
                "mechanic": "The motorized carriages slam together (4d8 Bludgeoning, DC 15 STR save) and spawn 2x Ink Specters."
            }
        },
        "reward_unlock": "Breaks the infinite corridor loop and opens the Scheide Gutenberg Boss Vault."
    },
    "three_mile_island_scram_manifold": {
        "id": "three_mile_island_scram_manifold",
        "name": "Three Mile Island Unit-2 — The 1979 PORV Pressure-Relief Manifold",
        "zone_id": "three_mile_island_glitch_reactor",
        "location": "1979 Unit-2 Frozen Control Room",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["close_block_valve", "engage_high_pressure_injection", "vent_hydrogen_bubble"],
        "anti_spoiler_narrative_lock": (
            "The control panel indicator light falsely shows the Pilot-Operated Relief Valve (PORV) as 'CLOSED' "
            "(matching the historical 1979 instrument glitch) when the valve is actually stuck OPEN."
        ),
        "unsolved_sensory_description": (
            "Hundreds of 1970s analog dials and red/green indicator lamps flash wildly across the curved Unit-2 "
            "control board. A green lamp labeled 'PORV SOLENOID DE-ENERGIZED (CLOSED)' glows steadily while "
            "the core temperature needle climbs toward the red Singularity mark."
        ),
        "solution_paths": {
            "aether_circuit_query": {
                "method": "Aether-Circuit / Thermocouple Pipe Query",
                "dc": 17,
                "skill_or_stat": "INT (Magi-Tech / Investigation)",
                "mechanic": (
                    "Bypassing the lying dashboard indicator to read the tailpipe thermocouple (or using the "
                    "Dead Earth Smartphone's diagnostic induction) reveals the PORV is stuck OPEN and that "
                    "closing the backup Block Valve first prevents a core breach."
                )
            },
            "relic_polaroid_or_zippo": {
                "method": "Personal Relic: Vintage Polaroid Camera (Thermal Double-Exposure)",
                "dc": 13,
                "skill_or_stat": "WIS (Perception)",
                "mechanic": (
                    "A Polaroid shot of the steam header reveals the invisible Cherenkov heat-plume pouring "
                    "through the 'closed' relief line."
                )
            },
            "brute_force_penalty": {
                "method": "Throttling Down High-Pressure Injection (Following the False Indicator)",
                "mechanic": "Triggers a localized Corium Glitch-Burst (5d10 Radiant/Fire + +10% Anomaly Bleed)."
            }
        },
        "reward_unlock": "Stabilizes the Unit-2 containment pressure, cutting Corium-79's regeneration in half."
    },
    "eastern_state_panopticon_eye": {
        "id": "eastern_state_panopticon_eye",
        "name": "Eastern State Penitentiary — The Seven-Spoke Mirror Blindspot",
        "zone_id": "eastern_state_penitentiary_panopticon",
        "location": "Central Surveillance Rotunda Hub",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["spoke_4_mirror", "skylight_shutter", "rotunda_underfloor"],
        "anti_spoiler_narrative_lock": (
            "The Beholder-Core in the Central Rotunda tracks all seven corridors simultaneously unless its "
            "periscope reflection loop is inverted."
        ),
        "unsolved_sensory_description": (
            "From the iron cupola at the center of the seven radiating cellblocks, a revolving crimson ocular "
            "lens sweeps every corridor, instantly dropping 2-ton portcullises on any intruder."
        ),
        "solution_paths": {
            "relic_polaroid_camera": {
                "method": "Personal Relic: Vintage Polaroid Camera",
                "dc": 11,
                "skill_or_stat": "DEX (Sleight of Hand / Stealth)",
                "mechanic": (
                    "Snapping a Polaroid photo of the empty Cellblock 4 corridor and clipping the developed "
                    "print in front of the Spoke-4 periscope relay feeds the Panopticon Eye a static loop, "
                    "blinding its paralysis gaze along that entire wing."
                )
            },
            "tumbler_decryption": {
                "method": "1829 Mechanical Interlock Decryption",
                "dc": 16,
                "skill_or_stat": "DEX (Thieves' Tools / Tumbler Decryption)",
                "mechanic": "Jams the synchronized portcullis chain-drive beneath the Rotunda floorboards."
            },
            "brute_force_penalty": {
                "method": "Sprinting Down an Unmasked Cellblock Spoke",
                "mechanic": "Triggers the Anti-Crystal Paralysis Gaze (DC 16 WIS save) and drops the iron portcullis."
            }
        },
        "reward_unlock": "Disables the Rotunda's Paralysis Gaze during the Argus-1829 Boss Encounter."
    },
    "holmdel_cosmic_microwave_array": {
        "id": "holmdel_cosmic_microwave_array",
        "name": "Holmdel Horn Antenna — The 2.7-Kelvin Cosmic Background Calibration",
        "zone_id": "batsto_oyster_creek_manhattan_frontier",
        "location": "Holmdel Crawford Hill 50-ft Aluminum Horn Antenna",
        "is_solved": False,
        "cipher_decoded": False,
        "canonical_solution_sequence": ["zenith_azimuth", "purge_pigeon_dielectric", "lock_4080_mhz"],
        "anti_spoiler_narrative_lock": (
            "A persistent 3-Kelvin static hiss jams the horn waveguide until both the internal dielectric "
            "obstruction is cleared and the 4,080 MHz reference tone is locked."
        ),
        "unsolved_sensory_description": (
            "The 50-foot-long riveted aluminum microwave horn atop Crawford Hill rotates on a giant steel "
            "wheel-track, emitting an omnipresent 2.7-Kelvin cryogenic static hiss that freezes the air."
        ),
        "solution_paths": {
            "relic_smartphone_and_fork": {
                "method": "Personal Relics: Dead Earth Smartphone + 440 Hz Tuning Fork",
                "dc": 12,
                "skill_or_stat": "INT (Magi-Tech)",
                "mechanic": (
                    "Using the 440 Hz Tuning Fork as an acoustic harmonic reference while reading the microwave "
                    "cavity resonance off the Dead Earth Smartphone's antenna trace isolates the 4,080 MHz "
                    "Cosmic Microwave Background signal and vents the cryogenic buildup."
                )
            },
            "aether_circuit_query": {
                "method": "Liquid-Helium Maser Calibration",
                "dc": 17,
                "skill_or_stat": "INT (Arcana / Magi-Tech)",
                "mechanic": "Purges the waveguide dielectric noise and aligns the horn to the celestial zenith."
            },
            "brute_force_penalty": {
                "method": "Entering the Horn Cab Uncalibrated",
                "mechanic": "Flash-freezes the intruder in 3-Kelvin Cryogenic Static (4d10 Cold damage, DC 16 CON save)."
            }
        },
        "reward_unlock": "Unlocks the Crawford Hill Waveguide Cache (1x Holmdel 3K Microwave Horn-Waveguide)."
    }
}


# ==============================================================================
# 4. EXTENDED_PLANETARY_RAIDS — ALL 6 MAJOR PLANETARY SPIRE RAIDS (RULES 27-30)
# ==============================================================================
# 1. pohatcong_spire (10 Floors — Washington Borough / Pohatcong Ridge, NJ)
# 2. delaware_abyss (16 Strata — Delaware Water Gap Trench, NJ/PA)
# 3. black_forest_citadel (24 Floors — Schwarzwald Tectonic Patchwork Fragment)
# 4. tokyo_override (30 Floors — Akihabara-Shinjuku Cyber-Tectonic Fragment)
# 5. vatican_catacombs (36 Strata — Sub-Basilica Reliquary Tectonic Fragment)
# 6. grand_canyon_monolith (50 Floors — Colorado Abyssal Gorge Tectonic Fragment)

EXTENDED_PLANETARY_RAIDS: Dict[str, Dict[str, Any]] = {
    # --------------------------------------------------------------------------
    # RAID 1: POHATCONG SPIRE (10 FLOORS) — THE RUSTED IRONWATCH
    # --------------------------------------------------------------------------
    "pohatcong_spire": {
        "id": "pohatcong_spire",
        "name": "The Pohatcong Spire (The Rusted Ironwatch)",
        "total_floors": 10,
        "recommended_level_range": [1, 10],
        "anchor_zone_id": "pohatcong_mountain_ridge",
        "gps_coords": "40.7350° N, 74.9950° W (1.8 mi SSW of Washington Borough)",
        "planetary_patchwork_lore": (
            "Erupted directly out of the Precambrian granitic gneiss of Pohatcong Mountain overlooking "
            "Washington Borough. Serves as the 10-Floor Regional Anchor Spire for Warren County."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "5% (Locked at 0% once Floor 5 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Overgrown Granite Atrium", "theme": "Shattered gneiss pillars and pine-root snares", "hazard": "Falling Granite Talus (DC 11 DEX)"},
            {"floor": 2, "name": "Colonial Charcoal Kiln Gallery", "theme": "Smoldering 18th-century stone hearths", "hazard": "Carbon-Smoke Haze (-2 Perception)"},
            {"floor": 3, "name": "Morris Canal Lock-Gear Hall", "theme": "Flooded sluice-channels and rusted Scotch turbines", "hazard": "Whirling Turbine Blades (2d6 Slashing)"},
            {"floor": 4, "name": "Crimson Anti-Crystal Trap Vault", "theme": "Quartz-lined chamber pulsing with crimson jamming runes", "hazard": "Anti-Crystal Field (Blocks Teleport/Potions until Jamming Obelisk is destroyed)"},
            {"floor": 5, "name": "Harmonic Resonance Vault & Stabilizer Core (Mid-Boss Floor)", "theme": "Five octagonal basalt bell-pillars and the Rival Squad SOS breach", "hazard": "Harmonic Shockwaves (1d8 Thunder)"},
            {"floor": 6, "name": "Magnetite Lodestone Catwalks", "theme": "Suspended iron bridges over a magnetic chasm", "hazard": "Ferrous Pull (-5 ft speed in heavy armor)"},
            {"floor": 7, "name": "Lehigh Rail-Trestle Gauntlet", "theme": "Phantom coal-tenders hurtling down dual tracks", "hazard": "Runaway Ore-Cart (3d6 Bludgeoning, DC 12 DEX)"},
            {"floor": 8, "name": "Belfry Clockwork Ascent", "theme": "Interlocking 20-foot bronze escapement gears", "hazard": "Gear-Pinch (DC 13 ACR)"},
            {"floor": 9, "name": "Gorge-Wind Campanile", "theme": "Open-air basalt arches lashed by mountain gales", "hazard": "Ridge Gale Gusts (DC 13 STR)"},
            {"floor": 10, "name": "Throne of the Bell-Warden (Apex Floor)", "theme": "Colossal cracked bronze liberty-bell dome", "hazard": "110-Decibel Resonance Ring"}
        ],
        "anti_crystal_trap_room": {
            "floor": 4,
            "jamming_obelisk_name": "Crimson Quartz Jamming Obelisk",
            "obelisk_hp": 45,
            "obelisk_ac": 13,
            "effect_while_active": (
                "Rule 28: All Return Crystals, Teleport Gates, and Healing Potions are jammed while the "
                "Crimson Obelisk stands. Shaking or smashing the Obelisk (45 HP, AC 13, Vulnerable to "
                "Bludgeoning/Thunder) restores normal item functionality."
            )
        },
        "mid_boss_encounter": {
            "floor": 5,
            "name": "gorgon_iron_slag_5f",
            "title": "Ferrum-5, The Magnetite Slag-Gorgon",
            "level": 6,
            "hp": 140,
            "ac": 15,
            "rival_squad_sos": {
                "squad_name": "The Scarlet Vanguards (3 Trapped NPC Clearers)",
                "distress_state": "Pinned inside a collapsing basalt alcove at 20% HP as Ferrum-5 charges its Slag-Breath.",
                "rescue_reward": (
                    "Saving all 3 Scarlet Vanguards grants their 'Scarlet Phalanx' Allied Assist during the "
                    "Floor 10 Boss Fight (+2 AC to party frontline)."
                )
            },
            "stabilizer_brake_mechanic": (
                "Rule 30: Defeating Ferrum-5 and pulling the Floor 5 Stabilizer Brake flips `is_stabilized = True`, "
                "permanently locking Pohatcong Spire's Anomaly Bleed at 0% and opening a permanent Waypoint."
            )
        },
        "apex_overlord": {
            "floor": 10,
            "name": "Kaelen the Bell-Warden",
            "level": 10,
            "hp": 320,
            "ac": 16,
            "break_gauge_max": 100,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 65%",
                    "pattern": "Bronze Halberd Sweeps & Single-Chime Shockwaves (2d8 Slashing + 1d6 Thunder)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "64% - 25%",
                    "pattern": "Summons 2x Resonant Bell-Pillars; casts 'Peal of the Ironwatch' (20-ft AoE, DC 13 CON save or Stunned until end of next turn)."
                },
                {
                    "phase": 3,
                    "hp_threshold": "24% - 0% (Overdrive)",
                    "pattern": "Shatters his bronze armor into a Dual-Clapper Greatsword frenzy (3 attacks/round, +1d8 Lightning/Thunder)."
                }
            ],
            "strategy_briefing_options": [
                "Assign 'The Scarlet Vanguards' (if rescued on 5F) to hold the western Bell-Pillar.",
                "Use the 440 Hz Harmonic Tuning Fork during Phase 2 to shatter Kaelen's Break Gauge by 50 points.",
                "Deploy Artisan Rubberized Ear-Baffles to grant Advantage on saves against 'Peal of the Ironwatch'."
            ],
            "la_unique_relic_drop": {
                "name": "Chime-Signet of the First Bell [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+2 All Saves, Weapon strikes deal +1d6 Thunder damage; 1/Day unleash 'First Bell Tolling' (30-ft AoE 4d8 Thunder + Shatters Construct Break Gauges)."
            }
        }
    },

    # --------------------------------------------------------------------------
    # RAID 2: DELAWARE WATER GAP ABYSS (16 STRATA) — BATHYMETRIC TRENCH
    # --------------------------------------------------------------------------
    "delaware_abyss": {
        "id": "delaware_abyss",
        "name": "The Delaware Water Gap Abyss (The Bathymetric Trench)",
        "total_floors": 16,
        "recommended_level_range": [16, 26],
        "anchor_zone_id": "delaware_water_gap_sunfish_pond",
        "gps_coords": "40.9687° N, 75.1429° W (Mount Tammany / Mount Minsi Gorge Trench)",
        "planetary_patchwork_lore": (
            "Beneath the 1,200-foot quartzite cliffs of the Delaware Water Gap, the System split the river "
            "bed open into a 16-stratum inverted bathymetric trench combining drowned Lenape petroglyph "
            "caverns, sunken 19th-century Durham iron-boats, and a spliced oceanic Mariana pressure-fault."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "8% (Locked at 0% once Stratum 8 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Stratum 1: Tammany Rapids Spillway (-20 ft)", "theme": "Turbulent whitewater whirlpools", "hazard": "Gorge Undertow (DC 13 ATH)"},
            {"floor": 2, "name": "Stratum 2: Drowned Durham-Boat Graveyard (-40 ft)", "theme": "Sunken colonial pig-iron barges", "hazard": "Rusted Anchor Snags"},
            {"floor": 3, "name": "Stratum 3: Silurian Quartzite Reef (-65 ft)", "theme": "Bioluminescent freshwater sponge-caverns", "hazard": "Razor-Mussel Shoals (2d6 Slashing)"},
            {"floor": 4, "name": "Stratum 4: Lackawanna Viaduct Caisson (-90 ft)", "theme": "Flooded concrete bridge piers", "hazard": "Hydrostatic Cavitation"},
            {"floor": 5, "name": "Stratum 5: Thermocline Halocline Shelf (-115 ft)", "theme": "Freezing 38°F water layer boundary", "hazard": "Thermocline Chill (1d8 Cold/10 min)"},
            {"floor": 6, "name": "Stratum 6: Crimson Coral Anti-Crystal Grotto (-140 ft)", "theme": "Blood-red deep-sea coral encrusting a Jamming Obelisk", "hazard": "Crimson Anti-Crystal Field"},
            {"floor": 7, "name": "Stratum 7: Arrow Island Petroglyph Siphon (-165 ft)", "theme": "Submerged stone carvings channeling whirlpool currents", "hazard": "Siphon Vortex (DC 14 STR)"},
            {"floor": 8, "name": "Stratum 8: The Bathysphere Airlock & Stabilizer Core (-190 ft, Mid-Boss)", "theme": "Pressurized brass diving-bell station under siege", "hazard": "Barometric Leak"},
            {"floor": 9, "name": "Stratum 9: Sunken Slate-Quarry Terraces (-230 ft)", "theme": "Stepped black Bangor slate cliffs", "hazard": "Falling Slate Slabs (3d8 Bludgeoning)"},
            {"floor": 10, "name": "Stratum 10: Bioluminescent Angler Trench (-275 ft)", "theme": "Pitch-black abyssal canyon", "hazard": "Total Darkness & Lure Hypnosis (DC 14 WIS)"},
            {"floor": 11, "name": "Stratum 11: Hydrothermal Magnetite Vents (-320 ft)", "theme": "Black-smoker chimneys boiling the trench floor", "hazard": "Superheated Plumes (3d8 Fire)"},
            {"floor": 12, "name": "Stratum 12: Drowned Kittatinny Tunnel Bore (-370 ft)", "theme": "19th-century flooded rail project", "hazard": "Silt Collapse"},
            {"floor": 13, "name": "Stratum 13: Devonian Eurypterid Hive (-420 ft)", "theme": "Honeycombed fossilized coral walls", "hazard": "Swarm Ambush"},
            {"floor": 14, "name": "Stratum 14: Crushing Hadal Fault-Line (-480 ft)", "theme": "Spliced oceanic trench wall", "hazard": "Hadal Pressure (Requires Gill-Graft or Pressure Seal)"},
            {"floor": 15, "name": "Stratum 15: Maelstrom Intake Gate (-540 ft)", "theme": "Cyclopean bronze turbine blades", "hazard": "Turbine Suction (DC 15 ATH)"},
            {"floor": 16, "name": "Stratum 16: The Abyssal Dredger's Sanctum (-600 ft, Apex)", "theme": "Submerged amphitheater of bone and riveted bathysphere steel", "hazard": "Maelstrom Surge"}
        ],
        "anti_crystal_trap_room": {
            "floor": 6,
            "jamming_obelisk_name": "Crimson Bathymetric Coral-Obelisk",
            "obelisk_hp": 85,
            "obelisk_ac": 14,
            "effect_while_active": (
                "Jams all Return Crystals, Healing Potions, and Surface Air-Tethers in Stratum 6 until "
                "the 85-HP Coral-Obelisk is shattered."
            )
        },
        "mid_boss_encounter": {
            "floor": 8,
            "name": "charybdis_siphon_8f",
            "title": "Vorlag the Siphon-Kraken",
            "level": 21,
            "hp": 310,
            "ac": 16,
            "rival_squad_sos": {
                "squad_name": "The Raritan Deep-Divers (4 Artisan & Vanguard Delvers)",
                "distress_state": "Trapped inside the cracking Stratum 8 Brass Bathysphere with 3 rounds of oxygen remaining.",
                "rescue_reward": (
                    "Severing Vorlag's crushing tentacles before Round 4 saves the Deep-Divers, unlocking "
                    "their 'Pressurized Harpoon Battery' support on Stratum 16."
                )
            },
            "stabilizer_brake_mechanic": (
                "Engaging the Stratum 8 Bathysphere Stabilizer Brake sets `is_stabilized = True`, halting "
                "Anomaly Bleed and pressurizing an air-filled forward staging dock."
            )
        },
        "apex_overlord": {
            "floor": 16,
            "name": "Nereus-9, The Bathymetric Dredger",
            "level": 26,
            "hp": 640,
            "ac": 18,
            "break_gauge_max": 150,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 60%",
                    "pattern": "Hydraulic Clamshell Jaws & Harpoon Chain-Reel (pulls ranged attackers 30 ft into melee, 3d10 Piercing)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "59% - 25%",
                    "pattern": "Opens his furnace-belly to boil the surrounding water: 'Hadal Cavitation Bubble' (30-ft AoE 4d8 Fire + 3d8 Thunder, DC 15 CON save)."
                },
                {
                    "phase": 3,
                    "hp_threshold": "24% - 0% (Overdrive)",
                    "pattern": "Floods the arena with a Category-5 Whirlpool; gains 60-ft swim-charge and fires twin Pressurized Water-Lances (5d10 Force/Slashing)."
                }
            ],
            "strategy_briefing_options": [
                "Signal 'The Raritan Deep-Divers' (if rescued on Stratum 8) to anchor Nereus-9's treads with harpoon cables (-20 ft Boss speed).",
                "Drop Rosendale Fast-Set Hydraulic Cement into his intake vents during Phase 2 to deal 75 Break Gauge damage.",
                "Equip Sturgeon-Drake Gill Membranes and Bathymetric Pressure Seals to ignore Whirlpool stamina drain."
            ],
            "la_unique_relic_drop": {
                "name": "Trench-Crusher Hydro-Gauntlet [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+3 Unarmed/Grapple & Heavy Weapon Attack/Damage, Permanent Underwater Breathing & 50-ft Swim Speed; 1/Day fire 'Hadal Water-Lance' (60-ft line, 8d10 Force/Slashing, ignores underwater penalties)."
            }
        }
    },

    # --------------------------------------------------------------------------
    # RAID 3: BLACK FOREST CITADEL (24 FLOORS) — EUROPEAN TECTONIC SPLICE
    # --------------------------------------------------------------------------
    "black_forest_citadel": {
        "id": "black_forest_citadel",
        "name": "The Black Forest Clockwork Citadel (Schwarzwald Splice)",
        "total_floors": 24,
        "recommended_level_range": [24, 36],
        "anchor_zone_id": "jenny_jump_ghost_lake",
        "gps_coords": "40.8920° N, 74.9180° W (Anchored via the Jenny Jump / Kittatinny Spatial Rift)",
        "planetary_patchwork_lore": (
            "Rule 27 Planetary Patchwork: During the Day-Zero System Merge, a 4-mile tectonic wedge of "
            "Germany's Schwarzwald (Black Forest) and the Hohenzollern-style cuckoo-clockwork fortress of "
            "Triberg was spatially spliced onto the northern crest of Jenny Jump Mountain above Ghost Lake."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "12% (Locked at 0% once Floor 12 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Floor 1–4: The Silver-Fir Root-Labyrinth", "theme": "Towering 200-foot black-needled conifers and mechanical wolves", "hazard": "Clockwork Bear-Traps (DC 15 PER/DEX)"},
            {"floor": 5, "name": "Floor 5–8: Triberg Cataract Waterwheel Halls", "theme": "Seven-step granite waterfalls driving 60-foot brass mainsprings", "hazard": "Mainspring Snap-Back (4d8 Slashing)"},
            {"floor": 9, "name": "Floor 9–10: The Glassblower's Mirror-Gallery", "theme": "Forest-green Waldglas prisms and optical doppelgangers", "hazard": "Laser-Refraction Hall"},
            {"floor": 11, "name": "Floor 11: Crimson Amber Anti-Crystal Vault", "theme": "Fossilized Baltic-red amber obelisk jamming the central pendulum", "hazard": "Crimson Anti-Crystal Field"},
            {"floor": 12, "name": "Floor 12: The Great Pendulum Bridge & Stabilizer Core (Mid-Boss)", "theme": "100-foot swinging razor-pendulum over the central shaft", "hazard": "Pendulum Sweep on Initiative 10 & 20"},
            {"floor": 13, "name": "Floor 13–16: The Cuckoo-Automaton Foundry", "theme": "Carved linden-wood and brass valkyrie assembly lines", "hazard": "Molten Brass Sprayers"},
            {"floor": 17, "name": "Floor 17–20: Hohenzollern Cloud-Battlements", "theme": "Neo-Gothic limestone turrets piercing the alpine mist", "hazard": "Alpine Gale & Ballista Turrets"},
            {"floor": 21, "name": "Floor 21–23: The Escapement Chronometer Core", "theme": "Time-dilated gear halls where initiative order reverses every 3 rounds", "hazard": "Temporal Stutter (DC 15 WIS)"},
            {"floor": 24, "name": "Floor 24: The Sovereign Horologist's Belfry (Apex Floor)", "theme": "Astronomical clock-face arena beneath twin gothic spires", "hazard": "Stroke of Midnight AoE"}
        ],
        "anti_crystal_trap_room": {
            "floor": 11,
            "jamming_obelisk_name": "Crimson Schwarzwald Amber-Obelisk",
            "obelisk_hp": 130,
            "obelisk_ac": 15,
            "effect_while_active": (
                "Jams all Return Crystals, Consumables, and Time-Buffs on Floor 11 until the 130-HP "
                "Amber-Obelisk is shattered."
            )
        },
        "mid_boss_encounter": {
            "floor": 12,
            "name": "der_grossuhrmacher_12f",
            "title": "Eisen-Hahn, The Brass Cuckoo-Juggernaut",
            "level": 30,
            "hp": 480,
            "ac": 18,
            "rival_squad_sos": {
                "squad_name": "Freikorps Schwarzwald (European Server Transfer Survivors)",
                "distress_state": "Chained to the 100-foot Counterweight Chain descending toward the molten brass pit.",
                "rescue_reward": (
                    "Jaming the Counterweight Ratchet (DC 15 Smithing/ATH or destroying the chain-lock, 60 HP) "
                    "frees Freikorps Schwarzwald, who disable the Temporal Reversal hazard on Floor 24."
                )
            },
            "stabilizer_brake_mechanic": (
                "Locking the Floor 12 Great Pendulum Stabilizer Brake sets `is_stabilized = True`, halting "
                "tectonic drift between Jenny Jump and the Schwarzwald fragment."
            )
        },
        "apex_overlord": {
            "floor": 24,
            "name": "Chronos-Valkyrie Ortrud, Sovereign of the Twelve Strikes",
            "level": 36,
            "hp": 920,
            "ac": 19,
            "break_gauge_max": 200,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 65%",
                    "pattern": "Minute-Hand Rapier Flurry & Hour-Hand Greatshield Bash (3d10 Piercing + Knockback 15 ft)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "64% - 30%",
                    "pattern": "Winds the Astronomical Dial: 'Mainspring Acceleration' (Ortrud gains Haste + 2 Legendary Actions per round until her Break Gauge is broken)."
                },
                {
                    "phase": 3,
                    "hp_threshold": "29% - 0% (Overdrive)",
                    "pattern": "'The Twelfth Strike of Midnight': Summons 12 Spectral Clock-Chimes around the perimeter; each chime that tolls deals 2d10 Sonic/Force damage to the entire raid unless silenced."
                }
            ],
            "strategy_briefing_options": [
                "Deploy 'Freikorps Schwarzwald' (if rescued on 12F) to smash 4 of the 12 Midnight Chimes automatically in Phase 3.",
                "Strike the Astronomical Dial with the 440 Hz Tuning Fork or Ringing Rocks Mallet to desynchronize Ortrud's Haste buff.",
                "Wedge an Octagonal Phoenix-Column Strut into the central escapement gear to reduce her AC by -2."
            ],
            "la_unique_relic_drop": {
                "name": "Chronometer Blade 'Zeitenwende' [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+3 Finesse Longsword/Rapier (+1d8 Force damage); 1/Day activate 'Escapement Overdrive' (Take two full turns in a row on your initiative count without Exhaustion)."
            }
        }
    },

    # --------------------------------------------------------------------------
    # RAID 4: TOKYO OVERRIDE SPIRE (30 FLOORS) — CYBER-TECTONIC SPLICE
    # --------------------------------------------------------------------------
    "tokyo_override": {
        "id": "tokyo_override",
        "name": "The Tokyo Override Spire (Akihabara-Shinjuku Neon Megalith)",
        "total_floors": 30,
        "recommended_level_range": [32, 44],
        "anchor_zone_id": "princeton_pppl_fusion_tokamak",
        "gps_coords": "40.3486° N, 74.6039° W (Spliced above the Princeton Plasma Tokamak & Route 1 Corridor)",
        "planetary_patchwork_lore": (
            "Rule 27 Planetary Patchwork: When the Princeton PPPL Spherical Tokamak surged at 08:14:22 EST, "
            "it bridged a trans-Pacific quantum wormhole to the Japanese Server Cluster, dropping a 30-Floor "
            "inverted skyscraper fusion of Akihabara's neon electronics arcades, Shinjuku Station's 200-exit "
            "underground rail maze, and the Tokyo Metropolitan Government Twin Towers directly over Central NJ."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "15% (Locked at 0% once Floor 15 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Floor 1–5: Shinjuku 200-Exit Sub-Concourse Maze", "theme": "Flooded commuter turnstiles and Yamanote Line ghost-trains", "hazard": "Rush-Hour Stampede Phantoms"},
            {"floor": 6, "name": "Floor 6–10: Akihabara Radio-Kaikan Capacitor Towers", "theme": "Towering neon holograms and live PCB circuit-floors", "hazard": "PCB Trace Arc (3d10 Lightning)"},
            {"floor": 11, "name": "Floor 11–13: Kabukicho Holographic Mirage Alley", "theme": "Hard-light neon dragons and yakuza cyber-samurai", "hazard": "Optical Camouflage Ambush"},
            {"floor": 14, "name": "Floor 14: Crimson Firewall Anti-Crystal Server Room", "theme": "Liquid-nitrogen server racks surrounding a Crimson Data-Obelisk", "hazard": "Crimson Anti-Crystal Field"},
            {"floor": 15, "name": "Floor 15: Yamanote Loop Sky-Crossing & Stabilizer Core (Mid-Boss)", "theme": "Intersecting elevated maglev tracks 400 feet in the air", "hazard": "300-MPH Maglev Sweep"},
            {"floor": 16, "name": "Floor 16–20: Shibuya Scramble Rain-Dome", "theme": "Perpetual acid-neon downpour and giant video-screen eyes", "hazard": "Static Acid Rain"},
            {"floor": 21, "name": "Floor 21–25: Odaiba Mecha-Hangar Bay", "theme": "60-foot bipedal frame assembly gantries", "hazard": "Plasma Torch Gantries"},
            {"floor": 26, "name": "Floor 26–29: Tochō Twin-Spire Fiber Bridge", "theme": "Translucent fiber-optic skybridges at 800 feet altitude", "hazard": "Packet-Loss Gravity Drop"},
            {"floor": 30, "name": "Floor 30: The Shogun-Mainframe Throne (Apex Floor)", "theme": "Torii gates made of glowing red fiber-optics and superconducting coils", "hazard": "System Override Pulse"}
        ],
        "anti_crystal_trap_room": {
            "floor": 14,
            "jamming_obelisk_name": "Crimson Firewall Server-Obelisk",
            "obelisk_hp": 175,
            "obelisk_ac": 16,
            "effect_while_active": (
                "Locks all party UI menus, Return Crystals, and Consumable slots behind an 'ERR_403_FORBIDDEN' "
                "barrier until the 175-HP Server-Obelisk is destroyed or hacked (DC 18 Magi-Tech deals 80 damage)."
            )
        },
        "mid_boss_encounter": {
            "floor": 15,
            "name": "shinkansen_oni_15f",
            "title": "Nozomi-Zero, The Maglev Rail-Oni",
            "level": 38,
            "hp": 680,
            "ac": 19,
            "rival_squad_sos": {
                "squad_name": "The Akiba Frontline Guild (5 Japanese Server Clearers)",
                "distress_state": "Pinned inside a derailed Yamanote commuter car hanging half-off the Floor 15 viaduct.",
                "rescue_reward": (
                    "Anchoring the commuter car with Roebling Wire-Rope or magnetic clamps before Round 5 "
                    "saves the Akiba Frontline, who provide 'Overclocked Magi-Tech Hacking' support on Floor 30."
                )
            },
            "stabilizer_brake_mechanic": (
                "Throwing the Floor 15 Tokamak-Shinjuku Breaker sets `is_stabilized = True`, halting "
                "trans-Pacific Anomaly Bleed and linking the Akiba Exchange bazaar."
            )
        },
        "apex_overlord": {
            "floor": 30,
            "name": "Takemikazuchi-IX, The Cyber-Shogun of the Override",
            "level": 44,
            "hp": 1250,
            "ac": 20,
            "break_gauge_max": 250,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 65%",
                    "pattern": "High-Frequency Plasma Odachi ('Raikiri-Slash', 20-ft cone, 4d10 Slashing + 2d10 Lightning)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "64% - 30%",
                    "pattern": "Activates 'Eight-Fold Torii Firewall': Summons 4 orbiting Drone-Drums that project a reflective barrier (reflects ranged attacks until at least 2 Drones are destroyed)."
                },
                {
                    "phase": 3,
                    "hp_threshold": "29% - 0% (Overdrive)",
                    "pattern": "'Kernel Panic: Iaijutsu Dimension Slash': Teleports behind the highest-aggro target and executes a 4-hit Sword Skill combo (6d10 Slashing/Lightning, DC 17 DEX save for half)."
                }
            ],
            "strategy_briefing_options": [
                "Task 'The Akiba Frontline Guild' (if rescued on 15F) to hack 2 of the 4 Torii Drone-Drums offline in Phase 2.",
                "Use the Dead Earth Smartphone + AT&T Coaxial Tap tospoof Takemikazuchi's targeting telemetry (imposing Disadvantage on his Phase 3 Iaijutsu combo).",
                "Socket Superconducting Niobium Coils from PPPL to absorb 50% of his Lightning damage."
            ],
            "la_unique_relic_drop": {
                "name": "High-Frequency Odachi 'Amatsu-Mikaboshi' [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+3 Katana/Greatsword (+2d6 Lightning damage, crits on 19-20); 1/Day execute 'Override Iaijutsu' (Teleport 40 ft and strike all enemies along the line for 8d10 Slashing + 4d10 Lightning)."
            }
        }
    },

    # --------------------------------------------------------------------------
    # RAID 5: VATICAN CATACOMBS (36 STRATA) — SUB-BASILICA RELIQUARY SPLICE
    # --------------------------------------------------------------------------
    "vatican_catacombs": {
        "id": "vatican_catacombs",
        "name": "The Vatican Sub-Basilica Catacombs (The Necropolis of St. Peter's Fault)",
        "total_floors": 36,
        "recommended_level_range": [38, 50],
        "anchor_zone_id": "bethlehem_steel_blast_furnaces",
        "gps_coords": "40.6143° N, 75.3677° W (Spliced beneath the Moravian Crypts & Bethlehem Steel Foundations)",
        "planetary_patchwork_lore": (
            "Rule 27 Planetary Patchwork: Beneath the 1741 Moravian settlements of Bethlehem and the deep "
            "slag-foundations of the Blast Furnaces, a 36-stratum subterranean splice tore open into the "
            "Roman Scavi, the Vatican Secret Archives, Bernini's twisted bronze Baldacchino, and the "
            "ossifrage-haunted Tufa Catacombs of Rome."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "18% (Locked at 0% once Stratum 18 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Strata 1–6: The Constantine Scavi Necropolis", "theme": "2nd-century Roman brick mausoleums and mosaic vaults", "hazard": "Incense Censer Hallucination Gas"},
            {"floor": 7, "name": "Strata 7–12: The 53-Mile Secret Archive Vaults", "theme": "Endless papal bulls, lead-sealed codices, and inquisitorial automata", "hazard": "Anathema Glyph Traps (4d8 Radiant)"},
            {"floor": 13, "name": "Strata 13–16: Bernini's Inverted Bronze Baldacchino", "theme": "100-foot spiraled bronze columns descending into darkness", "hazard": "Barberini Bee Swarm-Constructs"},
            {"floor": 17, "name": "Stratum 17: Crimson Reliquary Anti-Crystal Chapel", "theme": "Bone-chandeliered ossuary housing a pulsing Crimson Porphyry Obelisk", "hazard": "Crimson Anti-Crystal Field"},
            {"floor": 18, "name": "Stratum 18: The Swiss Guard Bastion & Stabilizer Core (Mid-Boss)", "theme": "Renaissance travertine courtyard buried 1,500 ft underground", "hazard": "Halberd Phalanx Crossfire"},
            {"floor": 19, "name": "Strata 19–24: The Capuchin Bone-Crypt Galleries", "theme": "Walls and arches composed of 4,000 articulated skeletal guardians", "hazard": "Bone-Shard Shrapnel"},
            {"floor": 25, "name": "Strata 25–30: The Sistine Fresco Firmament", "theme": "Living Michelangelo frescoes peeling off the vault ceiling as titans", "hazard": "Judgment-Ray Beams (5d8 Radiant)"},
            {"floor": 31, "name": "Strata 31–35: The Nero Circus Porphyry Abyss", "theme": "Ancient Roman chariot track and red Egyptian porphyry obelisks", "hazard": "Spectral Quadriga Chariots"},
            {"floor": 36, "name": "Stratum 36: Sanctum of the Six-Winged Reliquary (Apex Stratum)", "theme": "Alabaster-and-gold subterranean basilica dome", "hazard": "Sanctus Choir Resonance"}
        ],
        "anti_crystal_trap_room": {
            "floor": 17,
            "jamming_obelisk_name": "Crimson Porphyry Reliquary-Obelisk",
            "obelisk_hp": 220,
            "obelisk_ac": 17,
            "effect_while_active": (
                "Nullifies all Return Crystals, Potions, and Divine/Radiant healing spells in Stratum 17 "
                "until the 220-HP Red Porphyry Obelisk is cleaved."
            )
        },
        "mid_boss_encounter": {
            "floor": 18,
            "name": "swiss_colossus_18f",
            "title": "Commandant Kaspar-1527, The Immortal Halberdier",
            "level": 44,
            "hp": 890,
            "ac": 20,
            "rival_squad_sos": {
                "squad_name": "The Order of the Aureolin Shield (Mediterranean Transfer Paladins)",
                "distress_state": "Besieged inside the Castel Sant'Angelo Passetto corridor as Kaspar's automata batter the bronze gate.",
                "rescue_reward": (
                    "Breaking Kaspar's siege before the Bronze Gate drops to 0 HP (200 HP) allies the "
                    "Aureolin Paladins, who project 'Aegis of the Passetto' on Stratum 36 (blocks 50% of Phase 3 Raid-Wide Radiant damage)."
                )
            },
            "stabilizer_brake_mechanic": (
                "Turning the Stratum 18 Fisherman's Ring Capstan sets `is_stabilized = True`, sealing the "
                "Necropolis Anomaly Bleed at 0%."
            )
        },
        "apex_overlord": {
            "floor": 36,
            "name": "Seraph-Metatron, The Six-Winged Reliquary Archon",
            "level": 50,
            "hp": 1650,
            "ac": 21,
            "break_gauge_max": 300,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 65%",
                    "pattern": "Six Golden Wing-Blades & 'Papal Bull of Binding' (Chains two targets together; moving more than 15 ft apart deals 4d10 Radiant/Fire damage)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "64% - 30%",
                    "pattern": "Unseals the Four Bronze Reliquaries (Summons 4 Cenotaph Pillars that heal Metatron for 30 HP/round until destroyed or sealed with Lead-Type Sigils)."
                },
                {
                    "phase": 3,
                    "hp_threshold": "29% - 0% (Overdrive)",
                    "pattern": "'Dies Irae: Last Judgment': Rises to the basilica dome and unleashes a 100-ft Pillar of Solar Flame (10d10 Radiant + 6d10 Fire, DC 18 DEX/CON save)."
                }
            ],
            "strategy_briefing_options": [
                "Station 'The Order of the Aureolin Shield' (if rescued on Stratum 18) at the center altar to halve 'Dies Irae' damage.",
                "Use the Engraved Brass Zippo Lighter to ignite the Sanctum Thuribles early, masking the party in consecrated smoke (+2 AC).",
                "Stamp the 4 Cenotaph Pillars with the Gutenberg Lead-Type Sigil from Princeton to instantly shut down Metatron's Phase 2 healing."
            ],
            "la_unique_relic_drop": {
                "name": "Halberd of the Six-Winged Seraph [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+3 Reach Polearm (+2d8 Radiant damage, +2 AC while wielded); 1/Day manifest 'Six Wings of the Archon' (60-ft Fly speed for 10 minutes and cast a 30-ft Sanctuary Dome that absorbs 150 damage for allies)."
            }
        }
    },

    # --------------------------------------------------------------------------
    # RAID 6: GRAND CANYON MONOLITH (50 FLOORS) — ULTIMATE ENDGAME SPIRE
    # --------------------------------------------------------------------------
    "grand_canyon_monolith": {
        "id": "grand_canyon_monolith",
        "name": "The Grand Canyon Monolith (The 50-Stratum Vishnuschist Spire)",
        "total_floors": 50,
        "recommended_level_range": [45, 60],
        "anchor_zone_id": "three_mile_island_glitch_reactor",
        "gps_coords": "40.1533° N, 76.7247° W (Spliced through the Susquehanna / Three Mile Island Continental Rift)",
        "planetary_patchwork_lore": (
            "Rule 27 Planetary Patchwork: The supreme 50-Floor Planetary Endgame Raid of the North American "
            "East-West Merge. Through the Three Mile Island Singularity Rift, a 1-mile-high inverted monolith "
            "of Arizona's Grand Canyon—spanning two billion years of geological strata from the Kaibab "
            "Limestone rim and Redwall cliffs down to the 1.7-billion-year-old black Vishnu Schist and "
            "Zoroaster Granite of the Inner Gorge—stands suspended inside a roaring tempest."
        ),
        "is_stabilized": False,
        "anomaly_bleed_rate_per_hour": "25% (Locked at 0% once Floor 25 Mid-Boss Stabilizer Brake is engaged)",
        "floors_architecture": [
            {"floor": 1, "name": "Floors 1–8: The Kaibab Limestone Rim & Condor Crags", "theme": "Sun-bleached Permian limestone mesas and thunderbird nests", "hazard": "Canyon Thermal Updrafts"},
            {"floor": 9, "name": "Floors 9–16: Coconino Sandstone Wind-Labyrinth", "theme": "350-foot golden cross-bedded desert dunes turned to razor stone", "hazard": "Silica Sandstorm (3d8 Slashing)"},
            {"floor": 17, "name": "Floors 17–23: The 500-Foot Redwall Limestone Amphitheater", "theme": "Sheer crimson marine cliffs stained with iron oxide and mammoth caves", "hazard": "Redwall Freefall Chasms"},
            {"floor": 24, "name": "Floor 24: Crimson Uranium-Breccia Anti-Crystal Pipe", "theme": "Radioactive Orphan-Mine breccia pipe housing a colossal Crimson Obelisk", "hazard": "Crimson Anti-Crystal Field"},
            {"floor": 25, "name": "Floor 25: The Tonto Plateau Suspension Bridge & Stabilizer Core (Mid-Boss)", "theme": "Black Kaibab suspension bridge spanning the roaring Colorado-Susquehanna torrent", "hazard": "Flash-Flood Bore Wave"},
            {"floor": 26, "name": "Floors 26–33: Tapeats Sandstone & The Great Unconformity", "theme": "Where 1.2 billion years of missing time create a temporal-gravity shear", "hazard": "1.2-Billion-Year Time-Shear (DC 17 WIS)"},
            {"floor": 34, "name": "Floors 34–41: Shinumo Quartzite & Lava Falls Rapids", "theme": "Basalt volcanic plugs damming a boiling whitewater abyss", "hazard": "Vulcan's Throne Basalt Bombs"},
            {"floor": 42, "name": "Floors 42–49: The Black Vishnu Schist & Zoroaster Granite Inner Gorge", "theme": "1.7-billion-year-old vertically foliated black metamorphic mountain roots", "hazard": "Tectonic Crush Field"},
            {"floor": 50, "name": "Floor 50: The Throne of the Two-Billion-Year Unconformity (Apex Floor)", "theme": "Floating continent-shard of pink Zoroaster granite and black Vishnu schist", "hazard": "Continental Subduction Wave"}
        ],
        "anti_crystal_trap_room": {
            "floor": 24,
            "jamming_obelisk_name": "Crimson Uranium-Breccia Monolith-Obelisk",
            "obelisk_hp": 280,
            "obelisk_ac": 18,
            "effect_while_active": (
                "Completely blocks all Return Crystals, Consumables, Revive Items, and External Comm-Links "
                "on Floor 24 while emitting 2d8 Necrotic/Radiant breccia radiation per round until the "
                "280-HP Obelisk is shattered."
            )
        },
        "mid_boss_encounter": {
            "floor": 25,
            "name": "grand_canyon_behemoth_25f",
            "title": "Yavapai-25, The Redwall Gargoyle-Titan",
            "level": 52,
            "hp": 1150,
            "ac": 20,
            "rival_squad_sos": {
                "squad_name": "The Colorado River Runners & Vanguard First Division",
                "distress_state": "Stranded on the snapping Black Suspension Bridge as Yavapai-25 tears the main anchor cables from the Tonto rock-wall.",
                "rescue_reward": (
                    "Splicing the snapped bridge cables with a 300-Pound Link of the West Point Great Chain "
                    "(or passing a DC 18 Smithing/ATH check before Round 5) saves the First Division, who "
                    "anchor the floating platforms on Floor 50."
                )
            },
            "stabilizer_brake_mechanic": (
                "Driving the Floor 25 Unconformity Tectonic Pin into the Tonto Plateau sets `is_stabilized = True`, "
                "permanently locking the 50-Floor Monolith's 25%/hr Anomaly Bleed at 0%."
            )
        },
        "apex_overlord": {
            "floor": 50,
            "name": "Aethelgard-Vishnu, The Continental Core Titan",
            "level": 60,
            "hp": 2500,
            "ac": 22,
            "break_gauge_max": 400,
            "phases": [
                {
                    "phase": 1,
                    "hp_threshold": "100% - 65%",
                    "pattern": "Zoroaster Granite Fists & 'Orogeny Quake' (60-ft seismic shockwave, 6d10 Bludgeoning + DC 18 DEX save or Prone)."
                },
                {
                    "phase": 2,
                    "hp_threshold": "64% - 30%",
                    "pattern": "'The Great Unconformity': Tears open a 1.2-billion-year temporal rift across the arena, summoning 3 Geological Epoch Pillars (Permian, Cambrian, Precambrian) that grant him Immunity to all damage until shattered in chronological order."
                },
                {
                    "phase": 3,
                    "hp_threshold": "29% - 0% (Overdrive)",
                    "pattern": "'Continental Subduction Protocol': Sinks the outer arena into molten mantle magma and charges the 'Cardinal World-Reset Beam' (12d10 Force + 8d10 Fire across the entire center line; requires breaking his 400-pt Break Gauge or taking cover behind a stabilized Zoroaster Granite Monolith)."
                }
            ],
            "strategy_briefing_options": [
                "Order 'The Vanguard First Division & River Runners' (if rescued on 25F) to chain the outer Zoroaster Granite platforms so they do not sink into the magma in Phase 3.",
                "Use the Vintage Polaroid Camera + Gutenberg Lead-Type Sigil to identify and lock the exact chronological order of the 3 Epoch Pillars in Phase 2.",
                "Overload the Titan's Break Gauge by 150 points using a Cherenkov Core-Heart from Three Mile Island."
            ],
            "la_unique_relic_drop": {
                "name": "World-Cleaver of the Great Unconformity [LA-Unique]",
                "tag": "1-of-1 Server-Unique Last Attack Relic",
                "stats": "+4 Colossal Greatsword/Greataxe (Deals +2d10 Force & +1d10 Fire damage, ignores all damage resistances and immunities of Constructs/Titans); 1/Day unleash 'Tectonic Unconformity' (Shatter the ground in a 60-ft cone for 12d10 Force/Bludgeoning damage and stun all targets for 1 round)."
            }
        }
    }
}


# ==============================================================================
# 5. HELPER & RESOLVER FUNCTIONS FOR MECHANICS.PY INTEGRATION
# ==============================================================================

def get_atlas_zone(zone_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve a single canonical zone from the 58-zone atlas by ID."""
    return copy.deepcopy(ATLAS_58_ZONES.get(zone_id))


def get_zones_by_ring(ring_query: str) -> List[Dict[str, Any]]:
    """Return all zones matching a ring substring (e.g., 'Ring 1', 'Ring 2', 'Ring 3')."""
    q = ring_query.lower().strip()
    return [
        copy.deepcopy(zone)
        for zone in ATLAS_58_ZONES.values()
        if q in zone["ring"].lower()
    ]


def get_zones_by_layer(layer_query: str) -> List[Dict[str, Any]]:
    """Return all zones matching a vertical layer ('Layer 1', 'Subterranean', 'Layer 2', 'Bathymetric', 'Layer 3', 'Surface')."""
    q = layer_query.lower().strip()
    return [
        copy.deepcopy(zone)
        for zone in ATLAS_58_ZONES.values()
        if q in zone["layer"].lower()
    ]


def get_safe_zone_hub(hub_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve one of the 7 extended regional Safe-Zone Hubs."""
    return copy.deepcopy(SAFE_ZONE_HUBS_EXTENDED.get(hub_id))


def get_puzzle_sensory_state(puzzle_id: str) -> Dict[str, Any]:
    """
    Enforces Cardinal Rule 26 (Anti-Spoiler Narrative Lock):
    Returns the puzzle's sensory description while masking `canonical_solution_sequence`
    if `cipher_decoded` is False.
    """
    puzzle = copy.deepcopy(SYSTEMIC_DUNGEON_PUZZLES.get(puzzle_id))
    if not puzzle:
        return {"error": f"Unknown puzzle_id: {puzzle_id}"}

    if not puzzle.get("cipher_decoded", False) and not puzzle.get("is_solved", False):
        puzzle["visible_sequence"] = "[LOCKED — REQUIRES RELIC, CIPHER, OR SKILL DECRYPTION]"
        puzzle.pop("canonical_solution_sequence", None)
    else:
        puzzle["visible_sequence"] = puzzle["canonical_solution_sequence"]

    return puzzle


def decode_puzzle_cipher(puzzle_id: str, method_used: str = "relic_or_cipher") -> Dict[str, Any]:
    """Flips `cipher_decoded = True` on a systemic dungeon puzzle once a Relic, Cipher, or Skill check succeeds."""
    if puzzle_id not in SYSTEMIC_DUNGEON_PUZZLES:
        return {"success": False, "error": f"Unknown puzzle_id: {puzzle_id}"}

    SYSTEMIC_DUNGEON_PUZZLES[puzzle_id]["cipher_decoded"] = True
    return {
        "success": True,
        "puzzle_id": puzzle_id,
        "method_used": method_used,
        "cipher_decoded": True,
        "revealed_sequence": SYSTEMIC_DUNGEON_PUZZLES[puzzle_id]["canonical_solution_sequence"],
        "reward_preview": SYSTEMIC_DUNGEON_PUZZLES[puzzle_id]["reward_unlock"]
    }


def stabilize_planetary_raid(raid_id: str, rescued_rival_squad: bool = True) -> Dict[str, Any]:
    """
    Enforces Cardinal Rule 30 (Planetary Spire Mid-Boss Stabilizer Brake):
    Flips `is_stabilized = True` at Floor floor(N/2) and locks Anomaly Bleed at 0%.
    """
    if raid_id not in EXTENDED_PLANETARY_RAIDS:
        return {"success": False, "error": f"Unknown raid_id: {raid_id}"}

    raid = EXTENDED_PLANETARY_RAIDS[raid_id]
    raid["is_stabilized"] = True
    mid_boss = raid["mid_boss_encounter"]
    return {
        "success": True,
        "raid_id": raid_id,
        "raid_name": raid["name"],
        "stabilized_at_floor": mid_boss["floor"],
        "is_stabilized": True,
        "anomaly_bleed_locked": "0%",
        "rival_squad_rescued": rescued_rival_squad,
        "allied_squad_unlocked": mid_boss["rival_squad_sos"]["squad_name"] if rescued_rival_squad else None,
        "message": mid_boss["stabilizer_brake_mechanic"]
    }
