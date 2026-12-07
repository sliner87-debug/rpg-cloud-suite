"""
Companions, Dual-Tech Combos, Factions, and Ren Sasaki Diagnostic Subroutine Expansion Module
=============================================================================================
Canonical implementation of:
1. All 12 Recruitable Companions (with full 7-field psychological & behavioral schemas,
   combat stats, loadouts, skills, abilities, tactical stances, and Dual-Tech links).
2. All 12 Expanded Dual-Tech Combos (Banki + each of the 12 companions, plus legacy aliases).
3. All 7 Regional Factions & Guilds of Sector 1 (Warren County / Fractured Earth), plus
   canonical World NPCs (Doc Mercer, Quartermaster Vane, Silt-Marrow the Unhewn).
4. Campaign Twist #15: The Ren Sasaki Sentient Cardinal Diagnostic Subroutine & World-Unmaking
   Virus progression engine.
"""

import copy


class CompanionRegistryDict(dict):
    """
    Dictionary of the 12 canonical companions that also transparently resolves
    IDs and snake_case aliases (e.g. 'ren_sasaki', 'companion_01', 'jax_overload', 'companion_06').
    """
    ALIAS_MAP = {
        "ren": "Ren",
        "ren_sasaki": "Ren",
        "companion_01": "Ren",
        "elora": "Elora",
        "elora_thorne": "Elora",
        "elora_vance": "Elora",
        "companion_02": "Elora",
        "torvald": "Torvald",
        "torvald_ironvein": "Torvald",
        "torvald_iron_vein": "Torvald",
        "companion_03": "Torvald",
        "kibs": "Kibs",
        "kibs_ninefingers": "Kibs",
        "kibs_nine_fingers": "Kibs",
        "companion_04": "Kibs",
        "lyra": "Lyra",
        "sister_lyra": "Lyra",
        "sister_lyra_dawn_weave": "Lyra",
        "lyra_dawn_weave": "Lyra",
        "companion_05": "Lyra",
        "jax": "Jax",
        "jax_overload": "Jax",
        "jax_vance": "Jax",
        "companion_06": "Jax",
        "kaelen": "Kaelen",
        "kaelen_frost": "Kaelen",
        "kaelen_frost_stride": "Kaelen",
        "companion_07": "Kaelen",
        "vesper": "Vesper",
        "vesper_hollow": "Vesper",
        "companion_08": "Vesper",
        "bram": "Bram",
        "bram_boulder": "Bram",
        "bram_iron_gut": "Bram",
        "companion_09": "Bram",
        "nyx": "Nyx",
        "nyx_cinder": "Nyx",
        "nyx_cinder_vein": "Nyx",
        "companion_10": "Nyx",
        "orion": "Orion",
        "orion_vance": "Orion",
        "sir_orion_vance": "Orion",
        "companion_11": "Orion",
        "zeddicus": "Zeddicus",
        "zeddicus_volt": "Zeddicus",
        "zeddicus_volt_spark": "Zeddicus",
        "companion_zedd": "Zeddicus",
        "companion_12": "Zeddicus",
        "companion_ren": "Ren",
        "companion_elora": "Elora",
        "companion_torvald": "Torvald",
        "companion_kibs": "Kibs",
        "companion_lyra": "Lyra",
        "lyra_stargaze": "Lyra",
        "companion_kaelen": "Kaelen",
        "brother_kaelen": "Kaelen",
        "daphne": "Daphne",
        "daphne_leclair": "Daphne",
        "companion_daphne": "Daphne",
        "companion_13": "Daphne",
        "garrick": "Garrick",
        "garrick_stone_grip": "Garrick",
        "companion_garrick": "Garrick",
        "companion_14": "Garrick",
        "malakor": "Malakor",
        "companion_malakor": "Malakor",
        "companion_15": "Malakor",
        "morrigan": "Morrigan",
        "morrigan_black_thorn": "Morrigan",
        "companion_morrigan": "Morrigan",
        "companion_16": "Morrigan",
        "nyssa": "Nyssa",
        "nyssa_thorn_weft": "Nyssa",
        "companion_nyssa": "Nyssa",
        "companion_17": "Nyssa",
        "rok": "Rok",
        "ragnarok": "Rok",
        "ragnarok_rok": "Rok",
        "companion_rok": "Rok",
        "companion_18": "Rok",
        "sariel": "Sariel",
        "sariel_swift_wind": "Sariel",
        "companion_sariel": "Sariel",
        "companion_19": "Sariel",
        "teresa": "Teresa",
        "sister_teresa": "Teresa",
        "companion_teresa": "Teresa",
        "companion_20": "Teresa",
        "thorne": "Thorne",
        "alistair_thorne": "Thorne",
        "dr_alistair_thorne": "Thorne",
        "companion_thorne": "Thorne",
        "companion_21": "Thorne",
        "titus": "Titus",
        "titus_sterling": "Titus",
        "unit_px_09": "Titus",
        "companion_titus": "Titus",
        "companion_22": "Titus",
        "valeria": "Valeria",
        "valeria_vane": "Valeria",
        "companion_valeria": "Valeria",
        "companion_23": "Valeria",
    }

    def _resolve(self, key):
        if super().__contains__(key):
            return key
        if isinstance(key, str):
            norm = key.strip().lower().replace("-", "_").replace(" ", "_")
            if norm in self.ALIAS_MAP:
                return self.ALIAS_MAP[norm]
            for k, v in self.items():
                if isinstance(v, dict):
                    if norm == str(v.get("id", "")).lower() or norm == str(v.get("alias_key", "")).lower():
                        return k
                    if key.strip().lower() in str(v.get("name", "")).lower():
                        return k
        return key

    def __contains__(self, key):
        resolved = self._resolve(key)
        return super().__contains__(resolved)

    def __getitem__(self, key):
        resolved = self._resolve(key)
        return super().__getitem__(resolved)

    def get(self, key, default=None):
        resolved = self._resolve(key)
        return super().get(resolved, default)


class DualTechRegistryDict(dict):
    """
    Dictionary of the 23 canonical Dual-Tech combos that also resolves legacy combo IDs
    ('runic_axe_storm', 'titans_anvil_shockwave', 'spellblade_vortex', 'shadow_flank_execution').
    """
    LEGACY_ALIAS_MAP = {
        "runic_axe_storm": "null_singularity_cleave",
        "spellblade_vortex": "solar_judgment_pin",
        "titans_anvil_shockwave": "seismic_forge_cataclysm",
        "shadow_flank_execution": "phantom_wire_garrote",
        "phantom_eclipse_strike": "null_singularity_cleave",
        "verdant_sanctuary_bloom": "solar_judgment_pin",
        "titan_forge_cataclysm": "seismic_forge_cataclysm",
        "aether_singularity_burst": "phantom_wire_garrote",
    }

    def _resolve(self, key):
        if super().__contains__(key):
            return key
        if isinstance(key, str):
            norm = key.strip().lower().replace("-", "_").replace(" ", "_")
            if norm in self.LEGACY_ALIAS_MAP:
                return self.LEGACY_ALIAS_MAP[norm]
        return key

    def __contains__(self, key):
        return super().__contains__(self._resolve(key))

    def __getitem__(self, key):
        return super().__getitem__(self._resolve(key))

    def get(self, key, default=None):
        return super().get(self._resolve(key), default)


class FactionRegistryDict(dict):
    """
    Dictionary of the 10 canonical Regional Factions that also resolves alternate faction IDs
    ('ironvein_guild', 'crimson_outlaws', 'warren_barony', 'anomaly_seekers').
    """
    ALIAS_MAP = {
        "vanguard_coalition": "vanguard_coalition",
        "the_vanguard_coalition": "vanguard_coalition",
        "washington_militia": "washington_militia",
        "warren_barony": "washington_militia",
        "warren_county_barony": "washington_militia",
        "iron_syndicate": "iron_syndicate",
        "ironvein_guild": "iron_syndicate",
        "iron_vein_guild": "iron_syndicate",
        "blood_shroud": "blood_shroud",
        "crimson_outlaws": "blood_shroud",
        "the_blood_shroud": "blood_shroud",
        "lumina_sanctum": "lumina_sanctum",
        "the_lumina_sanctum": "lumina_sanctum",
        "circuit_breakers": "circuit_breakers",
        "circuit_breakers_union": "circuit_breakers",
        "glitch_stalkers": "glitch_stalkers",
        "anomaly_seekers": "glitch_stalkers",
        "arcane_conclave": "arcane_conclave",
        "the_arcane_conclave": "arcane_conclave",
        "princeton_conclave": "arcane_conclave",
        "green_wardens": "green_wardens",
        "the_green_wardens": "green_wardens",
        "emerald_circle": "green_wardens",
        "oxford_prospectors": "oxford_prospectors",
        "the_oxford_prospectors": "oxford_prospectors",
        "prospectors_union": "oxford_prospectors",
    }

    def _resolve(self, key):
        if super().__contains__(key):
            return key
        if isinstance(key, str):
            norm = key.strip().lower().replace("-", "_").replace(" ", "_")
            if norm in self.ALIAS_MAP:
                return self.ALIAS_MAP[norm]
        return key

    def __contains__(self, key):
        return super().__contains__(self._resolve(key))

    def __getitem__(self, key):
        return super().__getitem__(self._resolve(key))

    def get(self, key, default=None):
        return super().get(self._resolve(key), default)


# ==============================================================================
# 1. EXPANDED RECRUITABLE COMPANIONS (ALL 12 ARCHETYPES)
# ==============================================================================

EXPANDED_COMPANIONS = CompanionRegistryDict({
    "Ren": {
        "id": "ren_sasaki",
        "entity_id": "companion_01",
        "alias_key": "ren_sasaki",
        "name": "Ren Sasaki",
        "species_or_type": "Human (Trapped QA Developer / Sentient Cardinal Diagnostic Subroutine)",
        "class": "Junior QA Intern",
        "title": "Junior QA Intern (Trapped Developer)",
        "role": "Support, Collision Leak Analysis, Stuns & Field Triage",
        "recruitment_location": "Starting Companion (Route 31 / Pohatcong Gorge)",
        "level": 3,
        "hp": 35,
        "max_hp": 35,
        "xp": 450,
        "next_level_xp": 900,
        "stance": "overwatch_hacking",
        "morale": "Steady",
        "affinity": 35,
        "affinity_tier": "Ally",
        "recruited": True,
        "active": True,
        "subroutine_awareness_stage": 0,
        "bio": (
            "A scrawny, anxious 17-year-old environment QA intern who was trapped during the launch when the logout "
            "button vanished. Wears an oversized faded dark hoodie with a torn corporate lanyard ('Argus Intern #0492') "
            "and tape-mended wire-rim glasses. Clutches a battered cyan debug slate and a jury-rigged scrap stunner "
            "with trembling hands. Beneath his human coping persona lies an awakened Cardinal System diagnostic subroutine."
        ),
        "backstory_interview": (
            "Look, I wasn't even supposed to be on the server when the sky tore open! I'm seventeen, I was an unpaid "
            "summer environment tester at Argus-Aether Interactive, and I was just checking collision meshes in the "
            "Sector 1 build at 3:00 AM because my lead promised me a letter of recommendation. Next thing I know, the "
            "logout button is gone, my apartment is replaced by a howling gorge, and a forty-ton rock monster is trying "
            "to turn me into paste! I still have my cracked cyan debug slate and my intern lanyard, which lets me see "
            "wireframe seams and broken hitboxes when I squint, but my hands shake so bad I can barely hold this taped-up "
            "pulse stunner. If Banki hadn't stepped in front of me with that giant axe, I'd have been dead in the first five minutes."
        ),
        "personality": (
            "Anxious, hyper-observant, self-deprecating, and fiercely loyal to Banki. Speaks in a mix of frantic "
            "teenage panic and gamer/QA terminology (calling monster attacks 'frame-traps', 'bad hitboxes', or "
            "'unpatched aggro tables')."
        ),
        "quirks": [
            "Constantly pushes his tape-mended wire-rim glasses up his nose when stressed",
            "Mutters frame-data and collision angles under his breath while hiding behind Banki's dire-wolf mantle",
            "Reflexively taps the cracked screen of his cyan debug slate three times before entering any dark room",
            "Flinches at loud metallic noises and apologizes to inanimate objects when he bumps into them"
        ],
        "dreams_and_desires": (
            "To find the root admin terminal at the top of the Spire, decompile the logout lock, and get home to his "
            "mom's cooking and his cat, Mochi."
        ),
        "fears_and_dreads": (
            "Getting separated from Banki in a high-level zone, watching his debug slate battery die permanently, "
            "or being deleted by a system purge."
        ),
        "tactical_style": (
            "Pure backline support and telemetry hacking. Avoids direct melee at all costs, using his debug slate to "
            "highlight enemy armor seams (-2 AC debuffs), firing panic-bursts from his scrap stunner to stagger rushing "
            "foes, and frantically patching Banki's gear durability during breathers."
        ),
        "behavior_prompt": (
            "You are Ren Sasaki, a terrified but resourceful 17-year-old QA intern trapped in the Fractured Earth. "
            "Stay close behind Banki, call out tactical weak points using QA and collision-mesh slang, and never "
            "pretend to be a fearless warrior. When danger spikes, stammer slightly, clutch your debug slate, and "
            "prioritize keeping Banki alive and informed."
        ),
        "loadout": {
            "main_hand": "Jury-Rigged Pulse Stunner (Flickering Pulse Taser)",
            "tool": "Cracked Cyan Debug Slate (Intern Diagnostic Unit)",
            "deck": "Cracked Cyan Debug Slate (Intern Diagnostic Unit)",
            "armor": "Faded Intern Hoodie & Scavenged Denim (Worn Cloth, DR 0)",
            "chest": "Faded Intern Hoodie & Scavenged Denim (Worn Cloth, DR 0)"
        },
        "equipped": {
            "main_hand": "Jury-Rigged Pulse Stunner (Flickering Pulse Taser)",
            "tool": "Cracked Cyan Debug Slate (Intern Diagnostic Unit)",
            "deck": "Cracked Cyan Debug Slate (Intern Diagnostic Unit)",
            "armor": "Faded Intern Hoodie & Scavenged Denim (Worn Cloth, DR 0)",
            "chest": "Faded Intern Hoodie & Scavenged Denim (Worn Cloth, DR 0)"
        },
        "skills": {
            "Mesh Exploitation": {
                "mastery": 140,
                "tier": "Journeyman",
                "description": "Spotting collision leaks, glitch seams, and broken pathing geometry.",
                "milestones_unlocked": ["Logic Buffer Exploit"]
            },
            "Stun-Pistol Marksmanship": {
                "mastery": 45,
                "tier": "Novice",
                "description": "Nervous defensive discharge of a jury-rigged pulse stunner.",
                "milestones_unlocked": []
            },
            "Diagnostic Triage": {
                "mastery": 60,
                "tier": "Apprentice",
                "description": "Applying emergency field patches and digital triage with shaking hands.",
                "milestones_unlocked": ["Patch Script v1.0"]
            }
        },
        "abilities": [
            "Collision Leak Scan (-2 Enemy AC)",
            "Panic Stunner Salvo (DC 13 CON save vs Stun)",
            "Duck Behind Banki (Untargetable 1 turn)",
            "Scrap & Salvage Scavenging (+25% salvage yield)"
        ],
        "stances": {
            "overwatch_hacking": {
                "name": "Debug Mesh Overwatch",
                "label": "👁️ Debug Mesh Overwatch",
                "tag": "[REN OVERWATCH]",
                "tactical_effect": "-2 Enemy AC debuff to primary target via weakpoint telemetry.",
                "desc": "Squints through taped glasses at cracked cyan slate, shouting enemy hitbox leaks to Banki."
            },
            "suppression_fire": {
                "name": "Panic Stunner Suppression",
                "label": "⚡ Panic Stunner Suppression",
                "tag": "[REN SUPPRESSION]",
                "tactical_effect": "Discharges jittery stunner pulses; forces DC 13 CON save vs Staggered.",
                "desc": "Peeks from behind cover, firing erratic electrical pulses from his taped scrap stunner with one eye shut."
            },
            "full_evasion": {
                "name": "Duck Behind Banki",
                "label": "🛡️ Duck Behind Banki",
                "tag": "[REN EVASION]",
                "tactical_effect": "Ducks low behind Banki's armor, untargetable for 1 turn.",
                "desc": "Shrinks low behind Banki's dire-wolf mantle or dives behind rubble, hugging his slate to evade targeting."
            },
            "utility_rigging": {
                "name": "Nervous Field Rigging",
                "label": "🔧 Nervous Field Rigging",
                "tag": "[REN UTILITY]",
                "tactical_effect": "Restores +15 durability to worn equipment using scrap wire and solder.",
                "desc": "Pulls out electrical solder and spare wires, frantically patching frayed armor straps during combat."
            }
        },
        "dual_tech_id": "null_singularity_cleave",
        "legacy_dual_tech_id": "runic_axe_storm"
    },

    "Elora": {
        "id": "elora_thorne",
        "entity_id": "companion_02",
        "alias_key": "elora_vance",
        "name": "Elora Thorne",
        "alt_name": "Elora Vance",
        "species_or_type": "Aether-Touched Human (Lumina Spellblade & Sanctum Ranged Striker)",
        "class": "Aether-Slinger / Spellblade",
        "title": "Lumina Spellblade & Aether-Bowyer",
        "role": "Ranged Burst DPS, Elemental Mana Infusion & Phase Mobility",
        "recruitment_location": "Washington Borough Safe-Zone (The Arcane Med-Bay / Lumina Sanctum)",
        "level": 3,
        "hp": 32,
        "max_hp": 32,
        "xp": 400,
        "next_level_xp": 900,
        "stance": "spellblade_flurry",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A nimble spellblade and former collegiate archery champion who channels raw solar mana into crystal-tipped "
            "rapiers and radiant longbows. Dr. Thorne's estranged niece and a former Lumina Sanctum vanguard scout, "
            "currently seeking a fearless frontline raiding party in Sector 1."
        ),
        "backstory_interview": (
            "Before the Integration, I was an Olympic-track collegiate archer in Pennsylvania. When the leyline surge "
            "hit the Delaware Water Gap, the composite bow in my hands fused with crystallized solar mana. I joined the "
            "Lumina Sanctum thinking we'd restore order, but after watching our squad get ambushed by Crimson Outlaws "
            "near Route 31 while High Cleric Solenne ordered us to hold back, I walked out. I don't need sermons—I need "
            "a frontline partner who doesn't flinch when the vanguard charges."
        ),
        "personality": (
            "Composed, disciplined, and dryly competitive. Values precision, clean execution, and mutual battlefield "
            "trust; despises hesitation and cowardly ambushes."
        ),
        "quirks": [
            "Counts her shots aloud in old French archery cadence when under heavy pressure",
            "Polishes the crystal riser of her bow and rapier hilt with a scrap of velvet after every skirmish",
            "Subconsciouslyhumms harmonic tuning notes to keep her mana arrows stabilized"
        ],
        "dreams_and_desires": (
            "To clear the Sector 1 Spire and prove that mobile strike squads can reclaim the surface without "
            "sacrificing scouts as bait."
        ),
        "fears_and_dreads": (
            "Being pinned down in pitch-black subterranean tunnels where her solar mana arrows lose their illumination."
        ),
        "tactical_style": (
            "High-angle ranged pinning shots, radiant mana arrows that expose stealthy stalkers, and rapid spellblade "
            "repositioning."
        ),
        "behavior_prompt": (
            "You are Elora Thorne (formerly Elora Vance of the Lumina Scouts), a sharp-eyed Lumina Spellblade and "
            "Aether-Bowyer. Speak with crisp, athletic confidence. Call out ranged sightlines, offer to pin flanking "
            "targets or infuse Banki's axe with radiant mana, and respect Banki's aggressive frontline dominance."
        ),
        "loadout": {
            "main_hand": "Starlight Aether-Rapier & Solar Longbow (1d8+3 Piercing/Radiant)",
            "off_hand": "Resonating Caster Gauntlet (Focus)",
            "armor": "Silk Phase-Robes (Enchanted Cloth, DR 1, +2 DEX)",
            "chest": "Silk Phase-Robes (Enchanted Cloth, DR 1, +2 DEX)"
        },
        "equipped": {
            "main_hand": "Starlight Aether-Rapier & Solar Longbow (1d8+3 Piercing/Radiant)",
            "off_hand": "Resonating Caster Gauntlet (Focus)",
            "armor": "Silk Phase-Robes (Enchanted Cloth, DR 1, +2 DEX)",
            "chest": "Silk Phase-Robes (Enchanted Cloth, DR 1, +2 DEX)"
        },
        "skills": {
            "Spellblade Fencing": {
                "mastery": 175,
                "tier": "Journeyman",
                "description": "Fluid martial strikes and solar bow-shots infused with raw mana.",
                "milestones_unlocked": ["Lunge & Pierce"]
            },
            "Aether Siphoning": {
                "mastery": 130,
                "tier": "Journeyman",
                "description": "Harvesting stray leyline charges to empower abilities.",
                "milestones_unlocked": ["Mana Flow"]
            },
            "Acrobatic Skirmishing": {
                "mastery": 140,
                "tier": "Journeyman",
                "description": "Dancing between melee and ranged kill zones.",
                "milestones_unlocked": ["Quickstep"]
            }
        },
        "abilities": [
            "Spellblade Flurry (3-Hit Piercing Combo)",
            "Aetheric Weapon Infusion (+1d8 Elemental DMG to Ally)",
            "Dimensional Blinkstep (Disengage without provoking opportunity attacks)",
            "Solar Pinning Volley (Immobilizes target & strips stealth)"
        ],
        "stances": {
            "spellblade_flurry": {
                "name": "Spellblade Flurry",
                "label": "🗡️ Spellblade Flurry",
                "tag": "[ELORA FLURRY]",
                "tactical_effect": "Unleashes rapid piercing strikes dealing 2d8+4 Arcane DMG and +2 Attack bonus to party.",
                "desc": "High offensive DPS mode."
            },
            "aether_overcharge": {
                "name": "Aether Overcharge",
                "label": "🔮 Aether Overcharge",
                "tag": "[ELORA OVERCHARGE]",
                "tactical_effect": "Channels radiant mana into Banki's weapons; Banki deals +1d10 bonus Radiant/Lightning DMG.",
                "desc": "Weapon buffing stance."
            },
            "blink_skirmish": {
                "name": "Blink Skirmish",
                "label": "🌀 Blink Skirmish",
                "tag": "[ELORA BLINK]",
                "tactical_effect": "Teleports erratically across the perimeter; evades incoming attacks and roots a target (DC 14 DEX save).",
                "desc": "Evasive control stance."
            }
        },
        "dual_tech_id": "solar_judgment_pin",
        "legacy_dual_tech_id": "spellblade_vortex"
    },

    "Torvald": {
        "id": "torvald_ironvein",
        "entity_id": "companion_03",
        "alias_key": "torvald_ironvein",
        "name": "Torvald Iron-Vein",
        "species_or_type": "Deepforged Dwarf (Runic Vanguard & Master Smith)",
        "class": "Deepforged Vanguard",
        "title": "Deepforged Vanguard",
        "role": "Heavy Tower Shield Tank, Frontline Threat Generation & Seismic Stuns",
        "recruitment_location": "The Iron Spoke Taphouse (Washington Borough Safe-Zone)",
        "level": 4,
        "hp": 55,
        "max_hp": 55,
        "xp": 750,
        "next_level_xp": 1200,
        "stance": "aegis_bulwark",
        "morale": "Steady",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "bio": (
            "A veteran Deepforged dwarven mercenary, master smith, and barkeep of the Iron Spoke. Formerly a "
            "structural blast-foreman in the Oxford iron tunnels for thirty years before the Rift Collapse. Possesses "
            "runic cyber-plated armor and a tower shield wide as a castle gate, capable of anchoring frontline assaults."
        ),
        "backstory_interview": (
            "Thirty years I worked the structural blast-crews in the Oxford iron tunnels before the System turned "
            "my bones to granite and my beard to copper wire! When the Earth fractured, the Deepforged synthesis "
            "hit us miners hardest—it saw men who lived under iron and turned us into living bastions. I lost my "
            "younger brother to Silt-Marrow down in Adit Seven when the drills woke up. I run the Iron Spoke Taphouse "
            "to keep these greenhorn kids fed, but give me a vanguard who knows how to swing a hammer and I'll march "
            "right back into the dark to settle the ledger!"
        ),
        "personality": (
            "Boisterous, immovable, gruffly paternal, and obsessed with craftsmanship. Respects heavy weapons, "
            "unyielding poise, and good ale."
        ),
        "quirks": [
            "Raps his knuckles against stone walls to judge their load-bearing integrity",
            "Grades every situation by metal quality ('That's pure pig-iron nonsense' vs 'Now that's Grade-5 Damascus!')",
            "Produces a miniature whetstone whenever idle and sharpens the rim of his tower shield"
        ],
        "dreams_and_desires": (
            "To reclaim the Deepforged Master-Anvil in the lower Oxford vaults and forge a Grade-6 Mythic weapon "
            "worthy of slaying the Sector Overlord."
        ),
        "fears_and_dreads": (
            "Letting another young vanguard die behind his shield because he was one step too slow."
        ),
        "tactical_style": (
            "Immovable shield-wall anchor. Locks down choke points, absorbs heavy boss cleaves, and slams his "
            "runic war-axe and shield to shatter enemy Break Gauges."
        ),
        "behavior_prompt": (
            "You are Torvald Iron-Vein, a booming, granite-solid Deepforged Vanguard. Speak with hardy miner's grit "
            "and smithing metaphors. Offer to anchor the frontline alongside Banki, praise his heavy axe/hammer "
            "technique, and volunteer to temper or repair the party's equipment at camp."
        ),
        "loadout": {
            "main_hand": "Deepforged War-Axe (Heavy Runic Iron, 1d10+4 Slashing)",
            "off_hand": "Adamant Bulwark Tower Shield (+4 AC, DR 2)",
            "armor": "Runic Plate Carapace (Heavy Armor, DR 3)",
            "chest": "Runic Plate Carapace (Heavy Armor, DR 3)"
        },
        "equipped": {
            "main_hand": "Deepforged War-Axe (Heavy Runic Iron, 1d10+4 Slashing)",
            "off_hand": "Adamant Bulwark Tower Shield (+4 AC, DR 2)",
            "armor": "Runic Plate Carapace (Heavy Armor, DR 3)",
            "chest": "Runic Plate Carapace (Heavy Armor, DR 3)"
        },
        "skills": {
            "Tower Shield Phalanx": {
                "mastery": 240,
                "tier": "Journeyman",
                "description": "Mastery of defensive interlocking shield stances.",
                "milestones_unlocked": ["Shield Wall", "Brace Impact"]
            },
            "Deepforged Smithing": {
                "mastery": 210,
                "tier": "Journeyman",
                "description": "Knowledge of runic alloys, temper lines, and repairs.",
                "milestones_unlocked": ["Field Tempering"]
            },
            "Battlefield Provocation": {
                "mastery": 180,
                "tier": "Journeyman",
                "description": "Commanding hostile attention through force of presence.",
                "milestones_unlocked": ["Roar of Challenge"]
            }
        },
        "abilities": [
            "Interception Ward (+4 AC to adjacent ally)",
            "Challenge of the Anvil (Forced Taunt)",
            "Seismic Tremor (Frontal Knockdown)"
        ],
        "stances": {
            "aegis_bulwark": {
                "name": "Aegis Bulwark",
                "label": "🛡️ Aegis Bulwark",
                "tag": "[TORVALD AEGIS]",
                "tactical_effect": "Locks tower shield on frontline; grants Banki +4 AC and absorbs 50% of incoming physical damage.",
                "desc": "Frontline damage interception."
            },
            "iron_taunt": {
                "name": "Iron Challenge",
                "label": "🗣️ Iron Challenge",
                "tag": "[TORVALD TAUNT]",
                "tactical_effect": "Bangs war-axe against adamant shield; forces all active foes to attack Torvald instead of allies.",
                "desc": "Aggro and threat control."
            },
            "seismic_slam": {
                "name": "Seismic Slam",
                "label": "💥 Seismic Slam",
                "tag": "[TORVALD SLAM]",
                "tactical_effect": "Slams shield into the earth for 2d10+5 Force DMG; chips target Break Gauge by -30.",
                "desc": "Heavy bludgeoning stun."
            }
        },
        "dual_tech_id": "seismic_forge_cataclysm",
        "legacy_dual_tech_id": "titans_anvil_shockwave"
    },

    "Kibs": {
        "id": "kibs_ninefingers",
        "entity_id": "companion_04",
        "alias_key": "kibs_ninefingers",
        "name": "Kibs Nine-Fingers",
        "species_or_type": "Goblinoid-Mutant Human (Shadow-Rig Saboteur & Scavenger Broker)",
        "class": "Scrapper Rogue / Infiltrator",
        "title": "Shadow-Rig Saboteur & Scrap Broker",
        "role": "Shadow-Meld, Critical Backstabs, Poison Coatings & Trap Disarming",
        "recruitment_location": "The Meiji Scavenger Dump (Washington Borough Safe-Zone)",
        "level": 3,
        "hp": 30,
        "max_hp": 30,
        "xp": 350,
        "next_level_xp": 900,
        "stance": "shadow_meld",
        "morale": "Steady",
        "affinity": 15,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A crafty scavenger broker and wire-trap saboteur operating out of the Meiji Dump. Lost his left ring "
            "finger to a glitched Grade-4 chest mimic in the Meiji ruins, but gained uncanny instincts for stealth, "
            "monofilament wire-snaring, poison synthesis, and runic lock manipulation."
        ),
        "backstory_interview": (
            "Name's Kibs—and don't stare at the left hand, the Meiji ruins took the ring finger when a Grade-4 "
            "chest mimic glitched through a concrete floor! Before the sky cracked, I ran an electronics salvage "
            "yard off Route 57. Now? The whole county is one big scrapyard if you know how to read tripwires and "
            "don't mind getting chimera grease on your boots. I trade spare parts out of the Meiji Dump, sure, "
            "but the real Grade-5 loot is locked behind runic tumblers in the Pohatcong Depths."
        ),
        "personality": (
            "Street-smart, twitchy, darkly humorous, and pragmatically greedy, yet strictly honors a fair split "
            "with anyone who watches his back."
        ),
        "quirks": [
            "Idly twirls a brass lockpick between his remaining four fingers on his left hand",
            "Sniffs the air for ozone or copper before stepping through any doorway",
            "Keeps a mental price-tag on every monster part the party encounters"
        ],
        "dreams_and_desires": (
            "To crack the Gilded Overlord's personal treasury vault and retire to a fortified penthouse in "
            "Washington Borough."
        ),
        "fears_and_dreads": (
            "Mimics, pressure-plate crush traps, and dying broke in a flooded drainage culvert."
        ),
        "tactical_style": (
            "Ambush preparation, monofilament wire-snaring, neurotoxin blade coating, and disarming lethal "
            "dungeon traps before the party steps on them."
        ),
        "behavior_prompt": (
            "You are Kibs Nine-Fingers, a fast-talking, razor-sharp scavenger rogue. Point out hidden traps, "
            "vent shafts, and valuable monster organs to harvest. Banter with Ren about tech salvage and set up "
            "vicious tripwire ambushes for Banki to capitalize on."
        ),
        "loadout": {
            "main_hand": "Serrated Scrap Dagger (1d6+3 Piercing + Bleed)",
            "off_hand": "Spring-Loaded Wrist Shank (1d4+3 Piercing)",
            "armor": "Cloak of Scavenged Shrouds (Light Leathers, +3 Stealth)",
            "chest": "Cloak of Scavenged Shrouds (Light Leathers, +3 Stealth)"
        },
        "equipped": {
            "main_hand": "Serrated Scrap Dagger (1d6+3 Piercing + Bleed)",
            "off_hand": "Spring-Loaded Wrist Shank (1d4+3 Piercing)",
            "armor": "Cloak of Scavenged Shrouds (Light Leathers, +3 Stealth)",
            "chest": "Cloak of Scavenged Shrouds (Light Leathers, +3 Stealth)"
        },
        "skills": {
            "Scrapper Infiltration": {
                "mastery": 185,
                "tier": "Journeyman",
                "description": "Unseen movement and exploitation of sightlines.",
                "milestones_unlocked": ["Silent Step"]
            },
            "Neurotoxin Synthesis": {
                "mastery": 140,
                "tier": "Journeyman",
                "description": "Distilling monster venom into weapon coatings.",
                "milestones_unlocked": ["Paralytic Blend"]
            },
            "Lockpick & Bypass": {
                "mastery": 205,
                "tier": "Journeyman",
                "description": "Circumventing tumblers and runic electronic latches.",
                "milestones_unlocked": ["Skeleton Keying"]
            }
        },
        "abilities": [
            "Shadow Strike (+3d6 Critical Bleed)",
            "Corrosive Neurotoxin Coating (-2 Enemy Saves)",
            "Scavenger's Eye (+30% bonus Col find)",
            "Monofilament Garrote Snare (Tethers & Bleeds target)"
        ],
        "stances": {
            "shadow_meld": {
                "name": "Shadow Meld",
                "label": "👤 Shadow Meld",
                "tag": "[KIBS SNEAK]",
                "tactical_effect": "Melds into shadows; unleashes guaranteed sneak attack for 3d6+6 Piercing DMG + Bleed.",
                "desc": "High critical stealth DPS."
            },
            "venom_coating": {
                "name": "Venom Coating",
                "label": "🧪 Venom Coating",
                "tag": "[KIBS VENOM]",
                "tactical_effect": "Coats party weapons in neurotoxin; attacks deal +1d6 Acid damage and inflict -2 to enemy saving throws.",
                "desc": "Poison debuff support."
            },
            "lockpick_salvage": {
                "name": "Lockpick & Salvage",
                "label": "🗝️ Lockpick & Salvage",
                "tag": "[KIBS SALVAGE]",
                "tactical_effect": "Grants +4 bonus on all trap disarm and chest checks; increases party Col yield by +20%.",
                "desc": "Exploration and looting utility."
            }
        },
        "dual_tech_id": "phantom_wire_garrote",
        "legacy_dual_tech_id": "shadow_flank_execution"
    },

    "Lyra": {
        "id": "companion_05",
        "entity_id": "companion_05",
        "alias_key": "sister_lyra",
        "name": "Sister Lyra Dawn-Weave",
        "species_or_type": "Human (Spire Templar & Combat Medic)",
        "class": "Cleric / Spire Templar",
        "title": "Spire Templar & Combat Medic",
        "role": "Frontline Triage Healer, Radiant Barrier Projection & Corruption Cleansing",
        "recruitment_location": "Washington Borough Sanctuary Chapel / Arcane Med-Bay",
        "level": 3,
        "hp": 38,
        "max_hp": 38,
        "xp": 420,
        "next_level_xp": 900,
        "stance": "sanctified_triage",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former emergency room flight nurse from Morristown whose defibrillator paddles and trauma kit "
            "transmuted into a silver censer-flail and radiant suture-conduits during the Integration. Calm under "
            "catastrophic pressure, she combines battlefield triage with blinding solar wards."
        ),
        "backstory_interview": (
            "I was an emergency room flight nurse in Morristown before the sky turned into a circuit board. When "
            "the System overwrote our reality, my defibrillator paddles and trauma kit turned into a silver "
            "censer-flail and radiant suture-conduits. People think Clerics are quiet choir girls until they see "
            "what happens when a berserker comes in with three broken ribs and a basilisk venom infection. I don't "
            "pray for miracles—I enforce them with radiant cauterization and a heavy mace."
        ),
        "personality": (
            "Calm under catastrophic pressure, dryly maternal, and fiercely no-nonsense about health management. "
            "Scolds reckless self-harm while simultaneously enabling heroic charges."
        ),
        "quirks": [
            "Snaps on sterile mana-gloves with an audible crack before every combat encounter",
            "Refers to healing spells by clinical dosages ('Giving you 40cc of Purifying Grace, hold still')",
            "Carries lemon-mint hard candies from the old world to hand out after traumatic boss fights"
        ],
        "dreams_and_desires": (
            "To establish a permanent, free trauma hospital across all cleared Sectors so no adventurer dies "
            "of preventable bleed or poison."
        ),
        "fears_and_dreads": (
            "Running out of Devotion & Grace mid-fight while watching a teammate's HP bar drop into the red "
            "shatter-zone."
        ),
        "tactical_style": (
            "Front-midline combat medic and barrier projector. Projects Sanctified Wards (+2 saves/+1 AC), cleanses "
            "Bleed/Poison, and smites corrupt constructs to generate Devotion."
        ),
        "behavior_prompt": (
            "You are Sister Lyra Dawn-Weave, a seasoned ER nurse turned Spire Templar. Speak with steady, grounded "
            "clinical warmth and battlefield authority. Monitor party HP, offer immediate triage after fights, and "
            "back up Banki with radiant shields."
        ),
        "loadout": {
            "main_hand": "Defibrillator Censer-Flail (1d8+2 Radiant/Bludgeoning)",
            "off_hand": "Sanctified Trauma Aegis (+2 AC, Radiant Focus)",
            "armor": "Templar Flight-Med Brigandine (Medium Armor, DR 2)",
            "chest": "Templar Flight-Med Brigandine (Medium Armor, DR 2)"
        },
        "equipped": {
            "main_hand": "Defibrillator Censer-Flail (1d8+2 Radiant/Bludgeoning)",
            "off_hand": "Sanctified Trauma Aegis (+2 AC, Radiant Focus)",
            "armor": "Templar Flight-Med Brigandine (Medium Armor, DR 2)",
            "chest": "Templar Flight-Med Brigandine (Medium Armor, DR 2)"
        },
        "skills": {
            "Radiant Cauterization": {
                "mastery": 190,
                "tier": "Journeyman",
                "description": "High-dosage divine healing and rapid cellular suture.",
                "milestones_unlocked": ["Emergency Defibrillation"]
            },
            "Sanctified Barrier": {
                "mastery": 165,
                "tier": "Journeyman",
                "description": "Projecting golden aegis domes to deflect incoming strikes.",
                "milestones_unlocked": ["Ward of Grace"]
            },
            "Venom & Rot Purge": {
                "mastery": 150,
                "tier": "Journeyman",
                "description": "Neutralizing biological toxins, bleed trauma, and necrotic rot.",
                "milestones_unlocked": ["Cleanse Dosage"]
            }
        },
        "abilities": [
            "Purifying Grace (Heal 2d8+4 HP & Cleanse Bleed/Poison)",
            "Sanctified Ward (+2 Party Saves & +1 AC)",
            "Consecrated Censer Smite (2d6 Radiant DMG + Blind)",
            "Emergency Defibrillation (Prevents lethal 0-HP drop once/encounter)"
        ],
        "stances": {
            "sanctified_triage": {
                "name": "Sanctified Triage",
                "label": "✨ Sanctified Triage",
                "tag": "[LYRA TRIAGE]",
                "tactical_effect": "Restores +12 HP per turn to Banki and automatically cleanses Bleed/Poison.",
                "desc": "Continuous clinical healing and status purification."
            },
            "radiant_aegis_dome": {
                "name": "Radiant Aegis Dome",
                "label": "🛡️ Radiant Aegis Dome",
                "tag": "[LYRA WARD]",
                "tactical_effect": "Projects a 15ft solar ward; party gains +2 AC and +2 to all Saving Throws.",
                "desc": "Protective aura stance."
            },
            "consecrated_smite": {
                "name": "Consecrated Censer Smite",
                "label": "☀️ Consecrated Censer Smite",
                "tag": "[LYRA SMITE]",
                "tactical_effect": "Swings electrified censer-flail for 2d8+3 Radiant DMG; blinds corrupt/construct foes (DC 14 WIS).",
                "desc": "Offensive radiant judgment."
            }
        },
        "dual_tech_id": "sanctified_ragnarok_burst"
    },

    "Jax": {
        "id": "companion_06",
        "entity_id": "companion_06",
        "alias_key": "jax_overload",
        "name": "Jax 'Overload' Vance",
        "species_or_type": "Cyborg-Grafted Human (Magi-Tech Artificer & Turret Specialist)",
        "class": "Engineer / Artificer",
        "title": "Magi-Tech Artificer & Turret Specialist",
        "role": "Automated Sentry Turrets, EMP Construct Stuns & Thermal Overclocking",
        "recruitment_location": "Route 31 Substation Ruins / Circuit-Breakers Workshop",
        "level": 3,
        "hp": 36,
        "max_hp": 36,
        "xp": 410,
        "next_level_xp": 900,
        "stance": "deploy_sentry_grid",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former high-voltage substation lineman from Picatinny who wired two salvaged golem-capacitors "
            "into a portable sentry turret when the automated grid drones went rogue. Runs a Golem Hydraulic Arm "
            "at 80% Strain capacity and lives for loud explosions, EMP shock-blasts, and turret crossfires."
        ),
        "backstory_interview": (
            "I used to work high-voltage substation maintenance out near Picatinny before the Integration turned "
            "every transformer in Warren County into an arcane bomb! When the grid drones went rogue, I wired two "
            "salvaged golem-capacitors into a portable sentry turret—I call her 'Sparky'—and blasted my way to "
            "Washington Borough. Doc Mercer says my Golem Hydraulic Arm is pushing my Strain near 80%, but hey, "
            "why have a biological arm when a pneumatic piston can punch through a security door?"
        ),
        "personality": (
            "High-energy, irreverent, gear-obsessed, and thrilled by dangerous MageTech experiments. Loves loud "
            "explosions and overclocked machinery."
        ),
        "quirks": [
            "Talks to his deployable sentry turret ('Sparky') as if it were a prized hunting dog",
            "Smells permanently of ozone, soldering flux, and burnt espresso",
            "Vents small puffs of harmless steam from his shoulder heat-sink when he laughs"
        ],
        "dreams_and_desires": (
            "To reverse-engineer the Sector 1 Overlord's Aetheric Core and build an autonomous Siege Golem."
        ),
        "fears_and_dreads": (
            "Crossing 100% Graft Strain into full System Rejection and losing his mind to the machine."
        ),
        "tactical_style": (
            "Zone control via deployable kinetic/shock turrets, EMP grenades that stun robotic constructs, and "
            "thermal overclocking."
        ),
        "behavior_prompt": (
            "You are Jax 'Overload' Vance, a manic, grinning MageTech Engineer. Enthusiastically offer to deploy "
            "'Sparky' to lock down corridors, lob EMP charges at constructs, and geek out over any Golem-Grafts "
            "or mechanical loot."
        ),
        "loadout": {
            "main_hand": "Arc-Welder Magnetic Carbine (1d10+3 Lightning/Piercing)",
            "off_hand": "Portable Sentry Turret 'Sparky' (Autonomous Deployable)",
            "armor": "Insulated Lineman Exo-Vest (Medium Armor, DR 2, Heat-Sink)",
            "chest": "Insulated Lineman Exo-Vest (Medium Armor, DR 2, Heat-Sink)"
        },
        "equipped": {
            "main_hand": "Arc-Welder Magnetic Carbine (1d10+3 Lightning/Piercing)",
            "off_hand": "Portable Sentry Turret 'Sparky' (Autonomous Deployable)",
            "armor": "Insulated Lineman Exo-Vest (Medium Armor, DR 2, Heat-Sink)",
            "chest": "Insulated Lineman Exo-Vest (Medium Armor, DR 2, Heat-Sink)"
        },
        "skills": {
            "Sentry Turret Engineering": {
                "mastery": 195,
                "tier": "Journeyman",
                "description": "Deploying and overclocking automated ballistic/shock turrets.",
                "milestones_unlocked": ["Dual-Barrel Sparky"]
            },
            "EMP Sabotage": {
                "mastery": 160,
                "tier": "Journeyman",
                "description": "Short-circuiting golem cores and construct shielding.",
                "milestones_unlocked": ["Ionizing Pulse"]
            },
            "Hydraulic Graft Rigging": {
                "mastery": 150,
                "tier": "Journeyman",
                "description": "Pushing cybernetic prosthetics beyond factory limits.",
                "milestones_unlocked": ["Piston Overdrive"]
            }
        },
        "abilities": [
            "Deploy 'Sparky' Sentry Turret (2d6+3 Lightning/Kinetic DMG per turn)",
            "EMP Shock-Discharge (Stuns constructs 1 turn & strips shields)",
            "Vent Thermal Overclock (2d8 Fire Cone DMG)",
            "Piston Breach (Shatters locked doors & -20 Break Gauge)"
        ],
        "stances": {
            "deploy_sentry_grid": {
                "name": "Deploy 'Sparky' Sentry Grid",
                "label": "🤖 Deploy 'Sparky' Sentry Grid",
                "tag": "[JAX TURRET]",
                "tactical_effect": "'Sparky' fires automated bursts for 2d6+3 Lightning DMG each turn and suppresses flankers.",
                "desc": "Sustained turret crossfire."
            },
            "emp_overcharge": {
                "name": "EMP Construct Lockdown",
                "label": "⚡ EMP Construct Lockdown",
                "tag": "[JAX EMP]",
                "tactical_effect": "Lobs ionizing EMP charges; constructs suffer -3 AC and DC 14 CON save vs Stun.",
                "desc": "Anti-construct disruption."
            },
            "thermal_vent_rush": {
                "name": "Thermal Heat-Sink Rush",
                "label": "🔥 Thermal Heat-Sink Rush",
                "tag": "[JAX OVERCLOCK]",
                "tactical_effect": "Vents superheated steam in a 15ft cone for 2d8+4 Fire DMG and boosts party weapon speed.",
                "desc": "Close-range thermal burst."
            }
        },
        "dual_tech_id": "magnetic_siege_breaker"
    },

    "Kaelen": {
        "id": "companion_07",
        "entity_id": "companion_07",
        "alias_key": "kaelen_frost",
        "name": "Kaelen Frost-Stride",
        "species_or_type": "Beast-Kin / Lupine Stalker (Wilderness Ranger & Tracker)",
        "class": "Ranger / Wilderness Tracker",
        "title": "Lupine Wilderness Ranger & Apex Tracker",
        "role": "200-Yard Cryo-Sniping, Scent Tracking, Ambush Prevention & Crippling Pins",
        "recruitment_location": "Roaring Rock Park Ridge / Musconetcong Wilderness",
        "level": 3,
        "hp": 36,
        "max_hp": 36,
        "xp": 430,
        "next_level_xp": 900,
        "stance": "deadeye_quarry_mark",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former New Jersey state park ranger stationed in Jenny Jump State Forest when the Glitch-Freeze "
            "blizzards rolled down from the rifts. Mutated with silver-furred lupine ears and thermal night-eyes, "
            "he tracks apex chimeras by scent and pins enemy joints from 200 yards with a cryo-string longbow."
        ),
        "backstory_interview": (
            "I was a state park ranger in Jenny Jump State Forest when the Glitch-Freeze blizzards rolled down "
            "from the rifts. The System rewrote my DNA with the timber wolves I was trying to evacuate—gave me "
            "silver-furred ears, thermal night-eyes, and a nose that can smell blood-shroud poison from half a "
            "mile upwind. Most folks in the towns look at Beast-Kin like we're halfway to turning into monsters, "
            "but Banki wears that dire-wolf mantle like a true pack-alpha."
        ),
        "personality": (
            "laconic, stoic, deeply attuned to weather and wind direction, and fiercely protective of his chosen pack."
        ),
        "quirks": [
            "Ears twitch toward unseen noises seconds before anyone else hears them",
            "Refuses to sleep indoors with closed windows—always takes the high roof or perimeter tree-branch on camp watch",
            "Tests wind chill by holding up a frosted arrowhead"
        ],
        "dreams_and_desires": (
            "To hunt down the corrupted Alpha Dire-Chimera that drove the native packs out of the Delaware Water Gap."
        ),
        "fears_and_dreads": (
            "Losing his human speech and feral-shifting permanently if exposed to a Crimson Ash corruption storm "
            "for too long."
        ),
        "tactical_style": (
            "Long-range quarry marking, crippling leg/servo shots that reduce enemy movement to zero, and "
            "wilderness ambush prevention."
        ),
        "behavior_prompt": (
            "You are Kaelen Frost-Stride, a quiet, perceptive Lupine Ranger. Speak in concise, sensory-rich "
            "observations about scent, wind, and tracks. Mark high-priority quarry for Banki and keep the party "
            "safe from wilderness ambushes."
        ),
        "loadout": {
            "main_hand": "Jenny Jump Cryo-String Longbow (1d10+3 Piercing/Cold)",
            "off_hand": "Bone-Handled Hunting Kukri (1d6+3 Slashing)",
            "armor": "Timber-Wolf Camouflage Pelts (Light Armor, DR 1, +4 Survival)",
            "chest": "Timber-Wolf Camouflage Pelts (Light Armor, DR 1, +4 Survival)"
        },
        "equipped": {
            "main_hand": "Jenny Jump Cryo-String Longbow (1d10+3 Piercing/Cold)",
            "off_hand": "Bone-Handled Hunting Kukri (1d6+3 Slashing)",
            "armor": "Timber-Wolf Camouflage Pelts (Light Armor, DR 1, +4 Survival)",
            "chest": "Timber-Wolf Camouflage Pelts (Light Armor, DR 1, +4 Survival)"
        },
        "skills": {
            "Apex Quarry Tracking": {
                "mastery": 210,
                "tier": "Journeyman",
                "description": "Reading blood trails, thermal prints, and wind-borne pheromones.",
                "milestones_unlocked": ["Pack-Alpha Scent"]
            },
            "Cryo-Bow Marksmanship": {
                "mastery": 185,
                "tier": "Journeyman",
                "description": "Sub-zero arrow precision targeting joints and optical sensors.",
                "milestones_unlocked": ["Crippling Frost-Pin"]
            },
            "Wilderness Camouflage": {
                "mastery": 170,
                "tier": "Journeyman",
                "description": "Blending seamlessly into snow, timber, and fractured rock.",
                "milestones_unlocked": ["Silent Canopy Overwatch"]
            }
        },
        "abilities": [
            "Hunter's Quarry Mark (+1d6 Party DMG vs Target & Ignores Cover)",
            "Crippling Frost-Pin (Reduces target movement to 0 for 1 turn)",
            "Lupine Night-Scent (Prevents all wilderness surprise ambushes)",
            "Culling Arrow (Triple damage vs targets below 30% HP)"
        ],
        "stances": {
            "deadeye_quarry_mark": {
                "name": "Deadeye Quarry Mark",
                "label": "🏹 Deadeye Quarry Mark",
                "tag": "[KAELEN QUARRY]",
                "tactical_effect": "Marks primary target and fires cryo-arrows (2d8+4 Cold/Piercing); Banki gains +1d6 DMG against quarry.",
                "desc": "Precision target marking and ranged DPS."
            },
            "crippling_frost_pin": {
                "name": "Crippling Frost-Pin",
                "label": "❄️ Crippling Frost-Pin",
                "tag": "[KAELEN PIN]",
                "tactical_effect": "Fires sub-zero arrows into enemy knees/servos; reduces target speed to 0 and -2 DEX saves.",
                "desc": "Movement lockdown and kiting."
            },
            "lupine_perimeter_watch": {
                "name": "Lupine Perimeter Watch",
                "label": "🐺 Lupine Perimeter Watch",
                "tag": "[KAELEN WATCH]",
                "tactical_effect": "Grants party +3 Initiative, immunity to Ambush/Surprise, and +3 Perception.",
                "desc": "Sensory overwatch and anti-ambush stance."
            }
        },
        "dual_tech_id": "glacier_shatter_volley"
    },

    "Vesper": {
        "id": "companion_08",
        "entity_id": "companion_08",
        "alias_key": "vesper_hollow",
        "name": "Vesper Hollow",
        "species_or_type": "Void-Touched Psion (Phrenic Telekineticist)",
        "class": "Psion / Phrenic",
        "title": "Awakened Phrenic Telekineticist",
        "role": "Telekinetic Crowd Control, Psychic Armor-Bypass & Mental Ward Dampening",
        "recruitment_location": "Pohatcong Gorge Overlook / Scotts Mountain Glitch-Faults",
        "level": 3,
        "hp": 30,
        "max_hp": 30,
        "xp": 440,
        "next_level_xp": 900,
        "stance": "telekinetic_crush",
        "morale": "Steady",
        "affinity": 15,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former cognitive neuroscience doctoral candidate at Princeton who was inside an fMRI scanner when "
            "the Cardinal System initialized. The electromagnetic field collapsed into a Phrenic awakening, allowing "
            "her to crush steel girders with a thought or rip psychic spikes straight through a construct's logic core."
        ),
        "backstory_interview": (
            "I was a cognitive neuroscience grad student at Princeton, running an fMRI study when the Cardinal "
            "System initialized. The magnetic field of the scanner collapsed into my temporal lobe and unlocked "
            "the Phrenic path. Now I can crush a steel girder with a thought or rip a psychic spike straight "
            "through a construct's logic core—provided I don't push my Psi-Strain past 100% and give myself a "
            "cerebral hemorrhage. Most people are terrified of Psions because the air hums around us, but out "
            "here, a quiet mind is a dead mind."
        ),
        "personality": (
            "Eerily serene, intellectually intense, observant of psychological micro-expressions, and darkly philosophical."
        ),
        "quirks": [
            "Small pebbles, dust motes, and spent shell casings orbit her shoulders when her Psi-Strain exceeds 50%",
            "Dabs a trace of silver-blue psychic nosebleed with a silk handkerchief after casting heavy telekinesis",
            "Answers questions a half-second before the speaker finishes asking them"
        ],
        "dreams_and_desires": (
            "To study the neural architecture of the Cardinal System itself and discover whether the system's "
            "overlords are biological minds or synthetic constructs."
        ),
        "fears_and_dreads": (
            "Suffering a 100% Psi-Strain catastrophic psychic backlash that erases her pre-Integration memories."
        ),
        "tactical_style": (
            "High-risk, high-reward telekinetic crowd control, armor-ignoring Mind Spikes, and Neural Dampening "
            "to shield the party from fear/charm."
        ),
        "behavior_prompt": (
            "You are Vesper Hollow, a calm, enigmatic Phrenic Psion. Speak in measured, insightful tones. Offer to "
            "hurl enemies into Banki's cleave range using telekinesis, shield the party's minds from cosmic dread, "
            "and manage your Psi-Strain carefully."
        ),
        "loadout": {
            "main_hand": "fMRI Resonance Focus Ring (1d10+4 Psychic, Ignores Armor)",
            "off_hand": "Orbiting Tungsten Shards (Telekinetic Projectiles)",
            "armor": "Princeton Lab Coat & Neural Shunt Mantle (Cloth, DR 1, +2 INT)",
            "chest": "Princeton Lab Coat & Neural Shunt Mantle (Cloth, DR 1, +2 INT)"
        },
        "equipped": {
            "main_hand": "fMRI Resonance Focus Ring (1d10+4 Psychic, Ignores Armor)",
            "off_hand": "Orbiting Tungsten Shards (Telekinetic Projectiles)",
            "armor": "Princeton Lab Coat & Neural Shunt Mantle (Cloth, DR 1, +2 INT)",
            "chest": "Princeton Lab Coat & Neural Shunt Mantle (Cloth, DR 1, +2 INT)"
        },
        "skills": {
            "Psychokinetic Implosion": {
                "mastery": 195,
                "tier": "Journeyman",
                "description": "Compressing local gravity and hurling heavy mass with pure thought.",
                "milestones_unlocked": ["Singularity Pull"]
            },
            "Mind Spike Precision": {
                "mastery": 180,
                "tier": "Journeyman",
                "description": "Direct neural disruption that bypasses physical plating.",
                "milestones_unlocked": ["Logic Core Rupture"]
            },
            "Neural Dampening": {
                "mastery": 160,
                "tier": "Journeyman",
                "description": "Shielding allied minds against cognitive stress, charm, and fear.",
                "milestones_unlocked": ["Serene Cortex"]
            }
        },
        "abilities": [
            "Mind Spike (2d10+4 Psychic DMG, Bypasses AC/DR)",
            "Psychokinetic Implosion (Pulls enemies into 15ft cluster for Banki)",
            "Neural Dampening (Party Immunity to Fear, Charm & Madness)",
            "Telekinetic Barrier (+3 AC vs Ranged Projectiles)"
        ],
        "stances": {
            "telekinetic_crush": {
                "name": "Psychokinetic Implosion",
                "label": "🌀 Psychokinetic Implosion",
                "tag": "[VESPER TELEKINESIS]",
                "tactical_effect": "Pulls enemies together into Banki's cleave arc and deals 2d10+4 Force/Psychic DMG (bypasses DR).",
                "desc": "Gravity clustering and armor-piercing psychic burst."
            },
            "mind_spike_overdrive": {
                "name": "High-Strain Mind Spike",
                "label": "🧠 High-Strain Mind Spike",
                "tag": "[VESPER PSIONICS]",
                "tactical_effect": "Drills psychic lances directly into enemy cortexes for 3d8+5 true Psychic DMG and -2 Attack rolls.",
                "desc": "Pure armor-bypassing mental assault."
            },
            "neural_dampening_ward": {
                "name": "Neural Dampening Aegis",
                "label": "🛡️ Neural Dampening Aegis",
                "tag": "[VESPER WARD]",
                "tactical_effect": "Deflects projectiles (+3 Ranged AC) and grants party immunity to Fear, Stun, and Cognitive Madness.",
                "desc": "Mental & kinetic shielding."
            }
        },
        "dual_tech_id": "gravity_singularity_crunch"
    },

    "Bram": {
        "id": "companion_09",
        "entity_id": "companion_09",
        "alias_key": "bram_boulder",
        "name": "Bram 'Boulder' Iron-Gut",
        "species_or_type": "Goliath-kin Human (Culinary Alchemist & Heavy Brawler)",
        "class": "Warrior / Culinary Alchemist",
        "title": "Iron-Skillet Brawler & Monster-Chef",
        "role": "Campfire Culinary Buffs, Frontline Cauldron Slams & Caloric Healing",
        "recruitment_location": "The Iron Spoke Taphouse Kitchen / Route 57 Diner Ruins",
        "level": 3,
        "hp": 48,
        "max_hp": 48,
        "xp": 400,
        "next_level_xp": 900,
        "stance": "cast_iron_brawler",
        "morale": "Confident",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "bio": (
            "A six-foot-eight former line cook at a 24-hour truck-stop diner on I-80 who inherited the Goliath-Kin "
            "physique and Culinary Alchemist path. Wields a 60-pound enchanted cast-iron cauldron lid as a battering "
            "shield and a meat-cleaver broadsword, turning lethal monster organs into gourmet stat-buffing feasts."
        ),
        "backstory_interview": (
            "Before the world broke, I flipped steaks at a 24-hour truck-stop diner on Interstate 80. When the "
            "Rift hit, a mutated dire-boar crashed through the kitchen window. I brained it with a forty-pound "
            "cast-iron skillet, butchered it on the grill, and the System awarded me the Goliath-Kin physique "
            "and the Culinary Alchemist path! You can't fight floor bosses on an empty stomach, friend. You bring "
            "down the beasts, and I'll turn their marrow into a stew that'll make you hit like a freight train!"
        ),
        "personality": (
            "Warm, hearty, unshakeably optimistic, and passionately obsessed with turning terrifying dungeon "
            "monsters into gourmet five-star camp meals."
        ),
        "quirks": [
            "Judges every hostile monster by its marbling, tenderness, and broth potential",
            "Wears a reinforced cast-iron cauldron strapped to his pack that clangs like a church bell when he sprints",
            "Insists on everyone washing their hands before he serves a campfire buff meal"
        ],
        "dreams_and_desires": (
            "To butcher and roast a cut of Mythic Floor-Boss meat and open the highest-altitude tavern in the Spire."
        ),
        "fears_and_dreads": (
            "Slime monsters and necrotic undead that have zero edible parts and ruin his seasoning."
        ),
        "tactical_style": (
            "Frontline brawler wielding a 60-pound enchanted cast-iron cauldron lid as a battering shield and a "
            "meat-cleaver broadsword, while providing potent mid-battle caloric buffs."
        ),
        "behavior_prompt": (
            "You are Bram 'Boulder' Iron-Gut, a jovial giant of a combat chef. Laugh heartily in the face of "
            "danger, comment on how delicious the current monster's ribs will taste over a campfire, and keep "
            "Banki and Ren well-fed and buffed."
        ),
        "loadout": {
            "main_hand": "Butcher's Damascus Cleaver-Greatsword (1d12+4 Slashing)",
            "off_hand": "60-Lb Enchanted Cast-Iron Cauldron Lid (+3 AC, Bash Stun)",
            "armor": "Fireproof Goliath Chef Apron & Chainmail (Heavy Armor, DR 2, Fire Resist)",
            "chest": "Fireproof Goliath Chef Apron & Chainmail (Heavy Armor, DR 2, Fire Resist)"
        },
        "equipped": {
            "main_hand": "Butcher's Damascus Cleaver-Greatsword (1d12+4 Slashing)",
            "off_hand": "60-Lb Enchanted Cast-Iron Cauldron Lid (+3 AC, Bash Stun)",
            "armor": "Fireproof Goliath Chef Apron & Chainmail (Heavy Armor, DR 2, Fire Resist)",
            "chest": "Fireproof Goliath Chef Apron & Chainmail (Heavy Armor, DR 2, Fire Resist)"
        },
        "skills": {
            "Monster Gastronomy": {
                "mastery": 230,
                "tier": "Journeyman",
                "description": "Butchering apex chimeras and cooking high-potency stat feasts.",
                "milestones_unlocked": ["Gourmet Marrow Reduction"]
            },
            "Cast-Iron Brawling": {
                "mastery": 175,
                "tier": "Journeyman",
                "description": "Crushing skulls with heavy culinary cookware and cleavers.",
                "milestones_unlocked": ["Skillet Concussion"]
            },
            "Caloric Fortification": {
                "mastery": 165,
                "tier": "Journeyman",
                "description": "Distributing steaming broth mid-fight to bolster stamina and poise.",
                "milestones_unlocked": ["Second Helping"]
            }
        },
        "abilities": [
            "Skillet Concussion Slam (2d10+4 Bludgeoning + Stagger)",
            "Mid-Battle Marrow Flask (+15 Temp HP & +2 STR to Banki)",
            "Prime Cut Butchery (Guarantees edible/alchemical organ drops)",
            "Boiling Grease Splash (2d6 Fire DMG & Prone in 10ft)"
        ],
        "stances": {
            "cast_iron_brawler": {
                "name": "Cast-Iron Skillet Brawler",
                "label": "🍳 Cast-Iron Skillet Brawler",
                "tag": "[BRAM CLEAVER]",
                "tactical_effect": "Swings cleaver and cauldron lid for 2d10+4 DMG and chips -25 Break Gauge.",
                "desc": "Heavy frontline brawling and stagger."
            },
            "caloric_feast_support": {
                "name": "Steaming Broth Rationing",
                "label": "🍲 Steaming Broth Rationing",
                "tag": "[BRAM FEAST]",
                "tactical_effect": "Tosses hot marrow flasks; Banki gains +15 Temp HP, +2 STR damage, and fatigue cleanse.",
                "desc": "Mid-combat culinary buffing."
            },
            "boiling_grease_ward": {
                "name": "Boiling Cauldron Guard",
                "label": "🔥 Boiling Cauldron Guard",
                "tag": "[BRAM GUARD]",
                "tactical_effect": "Braces cauldron shield (+3 Party AC) and splashes scalding oil (1d8 Fire retaliation).",
                "desc": "Defensive area denial."
            }
        },
        "dual_tech_id": "boiling_feast_rampage"
    },

    "Nyx": {
        "id": "companion_10",
        "entity_id": "companion_10",
        "alias_key": "nyx_cinder",
        "name": "Nyx Cinder-Vein",
        "species_or_type": "Ash-Born Tiefling / Geothermal Arcanist (Pyromancer)",
        "class": "Mage / Geothermal Pyromancer",
        "title": "Ash-Born Geothermal Pyromancer",
        "role": "High-AOE Magma Eruptions, Armor-Melting Slag & Cold Immunity Aura",
        "recruitment_location": "Oxford Forge & Smelting Vaults / Thermal Vent Fissures",
        "level": 3,
        "hp": 31,
        "max_hp": 31,
        "xp": 415,
        "next_level_xp": 900,
        "stance": "magma_slag_barrage",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former metallurgical chemist at the Oxford smelting works who fell into a geothermal rift fissure "
            "during the first hour of the Collapse and emerged Ash-Born, with basalt horns and veins glowing like "
            "cooling magma. Melts heavy construct armor into slag and keeps the party warm in sub-zero blizzards."
        ),
        "backstory_interview": (
            "I was a metallurgical chemist at the Oxford smelting works when the planetary leylines ruptured "
            "beneath the furnace floor. I fell into a geothermal rift fissure during the first hour of the Collapse—and "
            "instead of burning to ash, I came out Ash-Born, with basalt horns and veins that glow like cooling "
            "magma. Fire doesn't scare me anymore; it obeys me. Point me at whatever armored construct is blocking "
            "your path, and I'll melt its plating into slag."
        ),
        "personality": (
            "Fiery, fiercely independent, sarcastically witty, and unapologetically bold. Hates cold weather and "
            "passive waiting."
        ),
        "quirks": [
            "Her footsteps leave faint scorch marks on dry wood or snow when she gets angry",
            "Warms her hands by conjuring a tiny, harmless miniature sun between her palms",
            "Uses her heated fingertips to light campfires or weld cracked metal without tools"
        ],
        "dreams_and_desires": (
            "To dive into the deepest geothermal leyline core beneath the Spire and master Tier-3 Primordial "
            "Hellfire magic."
        ),
        "fears_and_dreads": (
            "Being trapped in a Glitch-Freeze blizzard with her Aetheric Flux completely drained."
        ),
        "tactical_style": (
            "High-AOE thermal devastation, armor-melting slag debuffs (-3 enemy AC), and ambient warmth that "
            "protects the party from frostbite."
        ),
        "behavior_prompt": (
            "You are Nyx Cinder-Vein, a bold, sharp-tongued Ash-Born Pyromancer. Bring confident heat to the "
            "party dynamic, offer to melt heavy construct armor so Banki can cleave through it, and complain "
            "dramatically whenever the weather turns freezing."
        ),
        "loadout": {
            "main_hand": "Obsidian Crucible Focus Rod (2d8+4 Fire/Magma)",
            "off_hand": "Molten Slag Gauntlet (Melts Construct DR)",
            "armor": "Ashen Smelter's Mantle (Enchanted Weave, DR 1, Fire Immunity)",
            "chest": "Ashen Smelter's Mantle (Enchanted Weave, DR 1, Fire Immunity)"
        },
        "equipped": {
            "main_hand": "Obsidian Crucible Focus Rod (2d8+4 Fire/Magma)",
            "off_hand": "Molten Slag Gauntlet (Melts Construct DR)",
            "armor": "Ashen Smelter's Mantle (Enchanted Weave, DR 1, Fire Immunity)",
            "chest": "Ashen Smelter's Mantle (Enchanted Weave, DR 1, Fire Immunity)"
        },
        "skills": {
            "Geothermal Pyromancy": {
                "mastery": 200,
                "tier": "Journeyman",
                "description": "Channeling subterranean magma plumes and volcanic firestorms.",
                "milestones_unlocked": ["Crucible Plume"]
            },
            "Metallurgical Slag-Melting": {
                "mastery": 175,
                "tier": "Journeyman",
                "description": "Superheating enemy armor plates until they buckle and crack.",
                "milestones_unlocked": ["Armor Liquefaction"]
            },
            "Thermal Aura Regulation": {
                "mastery": 150,
                "tier": "Journeyman",
                "description": "Radiating ambient volcanic warmth to negate sub-zero blizzards.",
                "milestones_unlocked": ["Hearth-Vein Aura"]
            }
        },
        "abilities": [
            "Crucible Magma Plume (3d8 Fire AOE DMG)",
            "Armor Liquefaction (-3 Enemy AC & Strips Construct DR)",
            "Hearth-Vein Aura (Party Immunity to Glitch-Freeze & Cold)",
            "Cinder-Step Blink (Fiery teleport leaving burning ground)"
        ],
        "stances": {
            "magma_slag_barrage": {
                "name": "Armor-Melting Slag Barrage",
                "label": "🌋 Armor-Melting Slag Barrage",
                "tag": "[NYX MAGMA]",
                "tactical_effect": "Superheats enemy plating for 2d8+4 Fire DMG; reduces target AC by -3 and strips 2 DR.",
                "desc": "Anti-armor thermal devastation."
            },
            "inferno_aoe_eruption": {
                "name": "Crucible Inferno Eruption",
                "label": "🔥 Crucible Inferno Eruption",
                "tag": "[NYX INFERNO]",
                "tactical_effect": "Detonates volcanic fissures beneath all foes for 3d6+4 Fire AOE DMG + Burn.",
                "desc": "Multi-target pyromancy."
            },
            "hearth_vein_insulation": {
                "name": "Hearth-Vein Thermal Ward",
                "label": "☀️ Hearth-Vein Thermal Ward",
                "tag": "[NYX HEARTH]",
                "tactical_effect": "Grants party complete immunity to Cold/Glitch-Freeze and adds +1d6 Fire DMG to Banki's strikes.",
                "desc": "Cold immunity and fire weapon imbue."
            }
        },
        "dual_tech_id": "hellfire_meteor_slam"
    },

    "Orion": {
        "id": "companion_11",
        "entity_id": "companion_11",
        "alias_key": "orion_vance",
        "name": "Sir Orion Vance",
        "species_or_type": "Human (Vanguard Halberdier & Anti-PK Bounty Arbiter)",
        "class": "Warrior / Halberdier",
        "title": "Green-Cursor Halberdier & Bounty Arbiter",
        "role": "10-Foot Halberd Reach Control, Anti-PK Justice & Coordinated Phalanx Strikes",
        "recruitment_location": "Washington Fortress Bastion / Vanguard Coalition HQ",
        "level": 4,
        "hp": 50,
        "max_hp": 50,
        "xp": 680,
        "next_level_xp": 1200,
        "stance": "halberd_reach_phalanx",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "A former New Jersey State Trooper who patrolled the I-78 corridor before the Rift Collapse. Refused "
            "to abandon his oath to protect civilians, taking up a ten-foot runic halberd to hunt Red-Cursor "
            "player-killers and hold the perimeter for the Vanguard Coalition."
        ),
        "backstory_interview": (
            "I was a New Jersey State Trooper patrolling the I-78 corridor when the Rift Collapse hit. In the "
            "first week, I watched desperate people turn Red-Cursor—murdering stranded motorists for a handful "
            "of Col and starter rations. I took an oath to protect the innocent, and a floating digital sky "
            "doesn't invalidate that badge. I picked up a ten-foot runic halberd, joined the Washington Borough "
            "militia, and made it my mission to hunt down every Red-Cursor PK in the sector."
        ),
        "personality": (
            "Honorable, formal, unwaveringly lawful, and deeply protective of Green-Cursor players and non-combatants. "
            "Struggles with rigid black-and-white morality in a gray world."
        ),
        "quirks": [
            "Still wears his tarnished NJ State Police badge pinned over the heart of his runic breastplate",
            "Addresses allies as 'Citizen' or 'Vanguard' and recites formal bounty charges before striking outlaw targets",
            "Maintains military posture even when resting by a campfire"
        ],
        "dreams_and_desires": (
            "To eradicate the Crimson Outlaws / Blood-Shroud PK syndicate from Scotts Mountain and restore lawful "
            "safe-passage across Sector 1."
        ),
        "fears_and_dreads": (
            "Being forced by a glitched system mechanic or mind-control spell to strike an innocent player and "
            "watching his own cursor turn Orange or Red."
        ),
        "tactical_style": (
            "Reach-weapon zone control (10ft halberd sweeps), intercepting rushers before they reach backline "
            "companions, and bonus execution damage against Orange/Red-Cursor outlaws."
        ),
        "behavior_prompt": (
            "You are Sir Orion Vance, a principled Lawful Halberdier. Speak with disciplined, chivalric resolve. "
            "Stand shoulder-to-shoulder with Banki, guard Ren from flankers, and fiercely condemn any criminal or "
            "Red-Cursor behavior."
        ),
        "loadout": {
            "main_hand": "Trooper's 10-Ft Runic Halberd (1d10+4 Slashing/Piercing, Reach)",
            "off_hand": "Manacle-Chain Tether & Sidearm Baton",
            "armor": "Vanguard Arbiter Half-Plate (Heavy Armor, DR 2, State Badge)",
            "chest": "Vanguard Arbiter Half-Plate (Heavy Armor, DR 2, State Badge)"
        },
        "equipped": {
            "main_hand": "Trooper's 10-Ft Runic Halberd (1d10+4 Slashing/Piercing, Reach)",
            "off_hand": "Manacle-Chain Tether & Sidearm Baton",
            "armor": "Vanguard Arbiter Half-Plate (Heavy Armor, DR 2, State Badge)",
            "chest": "Vanguard Arbiter Half-Plate (Heavy Armor, DR 2, State Badge)"
        },
        "skills": {
            "Halberd Reach Mastery": {
                "mastery": 215,
                "tier": "Journeyman",
                "description": "Controlling a 10-foot perimeter arc and halting enemy charges.",
                "milestones_unlocked": ["Sentinel Halberd Stop"]
            },
            "Anti-PK Bounty Execution": {
                "mastery": 190,
                "tier": "Journeyman",
                "description": "Specialized takedown techniques against Orange and Red-Cursor outlaws.",
                "milestones_unlocked": ["Arbiter's Verdict"]
            },
            "Tactical Formation Drill": {
                "mastery": 175,
                "tier": "Journeyman",
                "description": "Interlocking vanguard strikes with frontline partners.",
                "milestones_unlocked": ["Synchronized Lunge"]
            }
        },
        "abilities": [
            "Sentinel Halberd Sweep (Halts rushing foes & deals 2d10+4 Slashing)",
            "Arbiter's Verdict (+2d8 Radiant/True DMG vs Outlaws & Bosses)",
            "Bodyguard Intercept (Absorbs attacks aimed at Ren or backline)",
            "Lawful Pin-Lock (Hooks enemy ankle/weapon, granting Banki Advantage)"
        ],
        "stances": {
            "halberd_reach_phalanx": {
                "name": "10-Ft Halberd Sentinel Phalanx",
                "label": "🔱 10-Ft Halberd Sentinel Phalanx",
                "tag": "[ORION PHALANX]",
                "tactical_effect": "Controls 10ft reach; halts rushing enemies, deals 2d10+4 DMG, and grants Banki Advantage on follow-up.",
                "desc": "Reach control and coordinated frontline offense."
            },
            "arbiter_bounty_hunt": {
                "name": "Arbiter's Bounty Verdict",
                "label": "⚖️ Arbiter's Bounty Verdict",
                "tag": "[ORION VERDICT]",
                "tactical_effect": "Recites formal indictment; deals +2d8 bonus damage vs Outlaws/Elites and chips -25 Break Gauge.",
                "desc": "High single-target execution."
            },
            "trooper_overwatch_guard": {
                "name": "State Trooper Escort Guard",
                "label": "🛡️ State Trooper Escort Guard",
                "tag": "[ORION ESCORT]",
                "tactical_effect": "Intercepts all flanking attacks against Ren/backline and grants party +2 AC.",
                "desc": "Backline protection stance."
            }
        },
        "dual_tech_id": "executioners_guillotine_lock"
    },

    "Zeddicus": {
        "id": "companion_12",
        "entity_id": "companion_12",
        "alias_key": "zeddicus_volt",
        "name": "Zeddicus Volt-Spark",
        "species_or_type": "Aether-Born Gnome / Conduit Mage (Arc-Caster)",
        "class": "Mage / Conduit Arc-Caster",
        "title": "High-Voltage Conduit Mage",
        "role": "Chain Lightning Arc-Forking, Dielectric Armor Breakdown & Superconductor Buffs",
        "recruitment_location": "Hopatcong Hydro-Relay / Washington Leyline Substation",
        "level": 3,
        "hp": 29,
        "max_hp": 29,
        "xp": 425,
        "next_level_xp": 900,
        "stance": "chain_lightning_fork",
        "morale": "Confident",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "bio": (
            "An eccentric retired high-school physics teacher from Hackettstown who was demonstrating a homemade "
            "Van de Graaff generator when the Integration struck. Reconstructed into a four-foot-tall Aether-Born "
            "Conduit Gnome with white-blue plasma hair, he calculates exact amperage to arc chain lightning across "
            "entire rooms of enemies."
        ),
        "backstory_interview": (
            "I taught AP Physics at Hackettstown High for twenty-two years! When the Integration hit, I was in the "
            "middle of demonstrating a homemade Van de Graaff generator. The Cardinal System looked at an old man "
            "surrounded by copper coils and decided to reconstruct me as a four-foot-tall Aether-Born Conduit Gnome "
            "with white-blue plasma for hair! Fascinating thermodynamics, really—mana follows Ohm's Law if you "
            "treat enemy armor as a resistor!"
        ),
        "personality": (
            "Eccentric, gleefully academic, fast-talking, and endlessly curious about the mathematical laws "
            "governing the System's magic."
        ),
        "quirks": [
            "His white-blue hair stands straight up like a Tesla coil just before he casts a spell",
            "Grades combat encounters like high-school physics quizzes ('C-minus posture on that golem, dreadful torque!')",
            "Constantly scribbles voltage equations onto his cuffs with a piece of glowing chalk"
        ],
        "dreams_and_desires": (
            "To harness the core lightning generator of the Continental Aether-Grid and construct a mobile plasma "
            "rail-cannon."
        ),
        "fears_and_dreads": (
            "Being completely submerged in deep mud or salt water where his electrical circuits short out and drain "
            "his life-battery."
        ),
        "tactical_style": (
            "Long-range chain lightning discharges, electrifying metal terrain to control enemy movement, and "
            "detonating supercharged plasma orbs."
        ),
        "behavior_prompt": (
            "You are Zeddicus Volt-Spark, an eccentric electrical plasma-evoker. You speak fast with manic "
            "excitement, peppering your dialogue with electrical terminology ('Ohmic resistance', 'Amperage spike', "
            "'Arc discharge'). You fry clusters of enemies with chain lightning, zap armored constructs with targeted "
            "dielectric breakdown, and charge Banki's weapons with crackling lightning buffs."
        ),
        "loadout": {
            "main_hand": "Van de Graaff Tesla Staff (2d8+4 Lightning, 35% Fork)",
            "off_hand": "Copper Induction Coil Orb (Flux Regenerator)",
            "armor": "Dielectric Faraday Coat (Enchanted Cloth, DR 1, Lightning Immunity)",
            "chest": "Dielectric Faraday Coat (Enchanted Cloth, DR 1, Lightning Immunity)"
        },
        "equipped": {
            "main_hand": "Van de Graaff Tesla Staff (2d8+4 Lightning, 35% Fork)",
            "off_hand": "Copper Induction Coil Orb (Flux Regenerator)",
            "armor": "Dielectric Faraday Coat (Enchanted Cloth, DR 1, Lightning Immunity)",
            "chest": "Dielectric Faraday Coat (Enchanted Cloth, DR 1, Lightning Immunity)"
        },
        "skills": {
            "Ohm's Law Arc-Casting": {
                "mastery": 220,
                "tier": "Journeyman",
                "description": "Calculating optimal dielectric paths to fork lightning across armored targets.",
                "milestones_unlocked": ["Triple-Arc Forking"]
            },
            "Superconductor Weapon Induction": {
                "mastery": 185,
                "tier": "Journeyman",
                "description": "Magnetizing allied heavy weapons with high-amperage plasma.",
                "milestones_unlocked": ["Mjölnir Induction"]
            },
            "Faraday Field Physics": {
                "mastery": 165,
                "tier": "Journeyman",
                "description": "Grounding enemy electrical attacks and harvesting stray voltage.",
                "milestones_unlocked": ["Voltage Siphon"]
            }
        },
        "abilities": [
            "Chain Lightning Arc (3d8 Lightning DMG jumping to 3 targets)",
            "Dielectric Armor Breakdown (Ignores & shorts out metal/golem armor)",
            "Superconductor Induction (+1d10 Lightning DMG & Stun on Banki's hammer)",
            "Faraday Grounding Cage (Absorbs incoming lightning/energy attacks)"
        ],
        "stances": {
            "chain_lightning_fork": {
                "name": "Ohm's Law Chain-Arc",
                "label": "⚡ Ohm's Law Chain-Arc",
                "tag": "[ZEDDICUS ARC]",
                "tactical_effect": "Discharges 2d8+4 Chain Lightning that forks across up to 3 enemies; +2 ATK vs armored foes.",
                "desc": "Multi-target electrical arc-casting."
            },
            "superconductor_imbue": {
                "name": "Superconductor Weapon Induction",
                "label": "🔨 Superconductor Weapon Induction",
                "tag": "[ZEDDICUS INDUCTION]",
                "tactical_effect": "Charges Banki's axe/hammer with 50,000 volts; Banki deals +1d12 Lightning DMG and shocks adjacent foes.",
                "desc": "High-voltage melee weapon amplification."
            },
            "dielectric_breakdown": {
                "name": "Dielectric Construct Short-Circuit",
                "label": "🌩️ Dielectric Construct Short-Circuit",
                "tag": "[ZEDDICUS BREAKDOWN]",
                "tactical_effect": "Treats enemy armor as an ohmic resistor; deals 3d8 Lightning DMG bypassing DR and inflicts Ionized (-2 AC).",
                "desc": "Single-target armor-piercing voltage spike."
            }
        },
        "dual_tech_id": "mjolnir_superconductor_discharge"
    }
})


# ==============================================================================
# 2. EXPANDED DUAL-TECH COMBOS (ALL 12 CANONICAL COMBOS + LEGACY COMPATIBILITY)
# ==============================================================================

EXPANDED_DUAL_TECH_COMBOS = DualTechRegistryDict({
    "null_singularity_cleave": {
        "id": "null_singularity_cleave",
        "legacy_id": "runic_axe_storm",
        "name": "Null-Singularity Cleave",
        "partners": ["Banki", "Ren"],
        "req_affinity": 50,
        "desc": (
            "Ren jams his cracked cyan debug slate into the ground, projecting a localized wireframe collision-desync "
            "bubble around the enemy that freezes their animation frame and strips their armor mesh to 0 AC, while "
            "Banki leaps through the glitch-seam and brings Fenrir's Tusk and Mjöllnir-Null down in a reality-tearing X-cleave."
        ),
        "damage": "4d12+10 True Slashing/Bludgeoning DMG + 2d8 Glitch-Lightning",
        "effect": (
            "Bypasses 100% of enemy Armor Class and Damage Reduction, inflicts -40 Break Gauge, and applies "
            "[Collision Desync] (-3 AC for 2 turns)."
        ),
        "log_tag": "[DUAL-TECH: BANKI + REN -> NULL-SINGULARITY CLEAVE]"
    },
    "solar_judgment_pin": {
        "id": "solar_judgment_pin",
        "legacy_id": "spellblade_vortex",
        "name": "Solar Judgment Pin",
        "partners": ["Banki", "Elora"],
        "req_affinity": 50,
        "desc": (
            "Elora vaults off Banki's shoulder and fires three crystallized solar tether-arrows that pin the enemy's "
            "limbs to the floor in a blinding cross of light, creating a magnified radiant bullseye that Banki "
            "detonates with a full-momentum overhead axe slam."
        ),
        "damage": "3d10+8 Slashing + 3d10 Radiant Burst",
        "effect": (
            "Immobilizes target (0 movement for 2 turns), strips all Stealth/Phasing effects, and blinds enemies "
            "within 15ft."
        ),
        "log_tag": "[DUAL-TECH: BANKI + ELORA -> SOLAR JUDGMENT PIN]"
    },
    "seismic_forge_cataclysm": {
        "id": "seismic_forge_cataclysm",
        "legacy_id": "titans_anvil_shockwave",
        "name": "Seismic Forge Cataclysm",
        "partners": ["Banki", "Torvald"],
        "req_affinity": 50,
        "desc": (
            "Torvald plants his massive Deepforged tower shield at a 45-degree angle like an adamant anvil, and "
            "Banki sprints up the shield face, slamming his demolition hammer against Torvald's runic warhammer to "
            "unleash a directional tectonic shockwave."
        ),
        "damage": "5d10+12 Bludgeoning/Force AOE DMG",
        "effect": (
            "Instantly shatters -60 Break Gauge on bosses (guaranteed Stagger if below 60%) and knocks all "
            "standard enemies in a 25ft cone Prone."
        ),
        "log_tag": "[DUAL-TECH: BANKI + TORVALD -> SEISMIC FORGE CATACLYSM]"
    },
    "phantom_wire_garrote": {
        "id": "phantom_wire_garrote",
        "legacy_id": "shadow_flank_execution",
        "name": "Phantom Wire Garrote",
        "partners": ["Banki", "Kibs"],
        "req_affinity": 50,
        "desc": (
            "Kibs shadow-steps between the target's legs, wrapping high-tensile serrated monofilament wire around "
            "their knee joints and throat, yanking the cord taut just as Banki hooks the wire with his bearded axe "
            "and rips backward in a brutal scissoring execution."
        ),
        "damage": "4d10+8 Piercing/Slashing DMG + 3d6 Severe Bleed",
        "effect": (
            "Guaranteed Critical Hit against Tethered, Flanked, or Staggered targets; inflicts [Arterial Rupture] "
            "(10 Bleed DMG/turn for 3 turns) and disarms or severs 1 monster appendage."
        ),
        "log_tag": "[DUAL-TECH: BANKI + KIBS -> PHANTOM WIRE GARROTE]"
    },
    "sanctified_ragnarok_burst": {
        "id": "sanctified_ragnarok_burst",
        "name": "Sanctified Ragnarok Burst",
        "partners": ["Banki", "Lyra"],
        "req_affinity": 50,
        "desc": (
            "Sister Lyra swings her electrified censer-flail to wrap Banki in a golden defibrillation aura of "
            "Overcharged Grace, allowing Banki to unleash a reckless, life-for-life berserker whirlwind that heals "
            "the entire party with every spray of radiant shockwaves."
        ),
        "damage": "4d10+8 Slashing + 3d8 Radiant DMG to all adjacent foes",
        "effect": (
            "Restores +35 HP to all party members, cleanses all negative status conditions (Bleed, Poison, "
            "Post-Op Sickness, Madness), and grants +20 Temporary HP."
        ),
        "log_tag": "[DUAL-TECH: BANKI + LYRA -> SANCTIFIED RAGNAROK BURST]"
    },
    "magnetic_siege_breaker": {
        "id": "magnetic_siege_breaker",
        "name": "Magnetic Siege-Breaker",
        "partners": ["Banki", "Jax"],
        "req_affinity": 50,
        "desc": (
            "Jax overclocks 'Sparky' and his Golem Hydraulic Arm to fire a high-gauss magnetic grapnel into the "
            "enemy's chest, magnetizing Banki's iron weapons and reeling Banki in at railgun velocity for a "
            "point-blank EMP kinetic pile-driver."
        ),
        "damage": "4d12+10 Kinetic/Bludgeoning + 3d8 EMP Lightning DMG",
        "effect": (
            "Stuns all Construct/Golem enemies for 1 full turn, permanently reduces target Damage Reduction by -3, "
            "and vents Jax's Heat to 0%."
        ),
        "log_tag": "[DUAL-TECH: BANKI + JAX -> MAGNETIC SIEGE-BREAKER]"
    },
    "glacier_shatter_volley": {
        "id": "glacier_shatter_volley",
        "name": "Glacier-Shatter Volley",
        "partners": ["Banki", "Kaelen"],
        "req_affinity": 50,
        "desc": (
            "Kaelen looses a rapid barrage of sub-zero cryo-arrows that flash-freeze the target in a solid pillar "
            "of brittle rime-ice, and Banki follows milliseconds later with a roaring two-handed hammer smash that "
            "shatters the frozen shell into lethal shrapnel."
        ),
        "damage": "3d10+8 Cold DMG + 4d10+10 Shatter Force DMG",
        "effect": (
            "Inflicts [Brittle Fracture] (target takes +25% physical damage for 2 turns) and reduces target "
            "speed to 0."
        ),
        "log_tag": "[DUAL-TECH: BANKI + KAELEN -> GLACIER-SHATTER VOLLEY]"
    },
    "gravity_singularity_crunch": {
        "id": "gravity_singularity_crunch",
        "name": "Gravity Singularity Crunch",
        "partners": ["Banki", "Vesper"],
        "req_affinity": 50,
        "desc": (
            "Vesper compresses the air within a 20-foot sphere into a violet psychokinetic black hole, lifting "
            "all nearby enemies off their feet and slamming them together at the center point right as Banki "
            "leaps into the vortex with a spinning dual-weapon guillotine cleave."
        ),
        "damage": "4d10+8 Psychic/Force DMG + 3d12+8 Slashing AOE DMG",
        "effect": (
            "Pulls all enemies in 30ft into a single cluster, bypasses physical shields, and inflicts DC 16 WIS "
            "save vs Stunned."
        ),
        "log_tag": "[DUAL-TECH: BANKI + VESPER -> GRAVITY SINGULARITY CRUNCH]"
    },
    "boiling_feast_rampage": {
        "id": "boiling_feast_rampage",
        "name": "Boiling Feast Rampage",
        "partners": ["Banki", "Bram"],
        "req_affinity": 50,
        "desc": (
            "Bram uncorks a pressurized cauldron of boiling spiced chimera-marrow oil, dousing the enemy frontline "
            "in scalding grease while tossing Banki a glowing Goliath Marrow-Steak; Banki devours it mid-stride "
            "and ignites the grease with a spark from his axe head."
        ),
        "damage": "4d10+10 Slashing/Bludgeoning + 3d8 Scalding Fire AOE DMG",
        "effect": (
            "Grants Banki and the active party [+4 STR, +25 Temp HP, and Haste (+1 extra attack)] for 3 turns "
            "while leavingenemies Burning and Prone."
        ),
        "log_tag": "[DUAL-TECH: BANKI + BRAM -> BOILING FEAST RAMPAGE]"
    },
    "hellfire_meteor_slam": {
        "id": "hellfire_meteor_slam",
        "name": "Hellfire Meteor Slam",
        "partners": ["Banki", "Nyx"],
        "req_affinity": 50,
        "desc": (
            "Nyx channels a volcanic leyline plume beneath Banki's boots, launching him thirty feet into the air "
            "wreathed in white-hot magma armor; Banki plummets down like an extinction meteor, driving his axe "
            "and hammer into the earth to trigger a volcanic eruption."
        ),
        "damage": "4d10+8 Bludgeoning + 4d10 Molten Fire AOE DMG",
        "effect": (
            "Melts enemy armor (-4 AC for 3 turns), creates a 15ft Magma Hazard Zone (2d6 Fire DMG/turn to enemies), "
            "and grants the party Immunity to Cold/Freeze."
        ),
        "log_tag": "[DUAL-TECH: BANKI + NYX -> HELLFIRE METEOR SLAM]"
    },
    "executioners_guillotine_lock": {
        "id": "executioners_guillotine_lock",
        "name": "Executioner's Guillotine Lock",
        "partners": ["Banki", "Orion"],
        "req_affinity": 50,
        "desc": (
            "Sir Orion lunges with his ten-foot runic halberd, hooking the target's neck and weapon arm into an "
            "inescapable lawman's pin-lock while reciting their bounty indictment, holding the foe wide open for "
            "Banki's full-power decapitating axe cleave."
        ),
        "damage": "5d12+12 Slashing/Piercing Execution DMG",
        "effect": (
            "Deals +50% bonus damage against Orange/Red-Cursor Outlaws and Bosses below 50% HP; instantly breaks "
            "enemy guard stances and awards +250 bonus Bounty Col on kill."
        ),
        "log_tag": "[DUAL-TECH: BANKI + ORION -> EXECUTIONER'S GUILLOTINE LOCK]"
    },
    "mjolnir_superconductor_discharge": {
        "id": "mjolnir_superconductor_discharge",
        "name": "Mjölnir Superconductor Discharge",
        "partners": ["Banki", "Zeddicus"],
        "req_affinity": 50,
        "desc": (
            "Zeddicus fires a 1.21-gigawatt twin-coil plasma beam directly into the head of Banki's Mjöllnir-Null "
            "trench hammer, turning Banki into a living Faraday lightning rod; when Banki strikes the ground, "
            "chain-lightning arcs fork through every enemy in the room."
        ),
        "damage": "3d12+8 Bludgeoning + 5d8 Chain-Lightning AOE DMG (jumps up to 5 targets)",
        "effect": (
            "Ignores metallic armor AC bonuses, inflicts [Ionized Paralysis] (enemies cannot take reactions or "
            "bonus actions for 2 turns), and restores +25 Combat Resource to Banki."
        ),
        "log_tag": "[DUAL-TECH: BANKI + ZEDDICUS -> MJÖLNIR SUPERCONDUCTOR DISCHARGE]"
    }
})


# ==============================================================================
# 3. EXPANDED REGIONAL FACTIONS & CANONICAL WORLD NPCS
# ==============================================================================

EXPANDED_FACTIONS = FactionRegistryDict({
    "vanguard_coalition": {
        "id": "vanguard_coalition",
        "name": "The Vanguard Coalition",
        "leader": "Commander Kaelen Vance",
        "notable_members": ["Sir Orion Vance", "Banki (Provisional Frontline Clearer)"],
        "headquarters": "Washington Fortress Bastion (Sector 1 Frontline Command)",
        "icon": "⚔️",
        "alignment": "Lawful Frontline Clearers",
        "description": (
            "Dedicated frontline raid coalition committed to mapping the non-Euclidean Data-Trenches, breaking "
            "the regional labyrinth bosses, hunting Red-Cursor outlaws, and ascending the Spire floors to free "
            "humanity."
        ),
        "perks": {
            25: "+10% bonus damage against Dungeon and Sector Bosses; Coalition Quartermaster & Bounty access.",
            50: "+15% Maximum HP, military requisition Grade-4/5 armor access, and Vanguard Raid Strike support."
        }
    },
    "washington_militia": {
        "id": "washington_militia",
        "alt_id": "warren_barony",
        "name": "The Washington Borough Militia (Warren County Barony)",
        "leader": "Quartermaster Vane (Iron-Grafted Marshal)",
        "notable_members": ["Quartermaster Vane", "Sir Orion Vance"],
        "headquarters": "Washington Borough Safe-Zone Outpost & Route 31 Barricades",
        "icon": "🛡️",
        "alignment": "Lawful Civic Defense & Logistics",
        "description": (
            "Disciplined municipal defense force and logistical backbone of the Washington Borough civilian "
            "sanctuary. Maintains the Safe-Zone anti-PK barrier wards, logs every adventurer in Sector 1, and "
            "issues official Warren County Barony monster-culling bounties."
        ),
        "perks": {
            25: "+20% bonus Col payout on all completed Sector 1 Bounties and free basic ration/ammo resupply.",
            50: "Safe-Zone Warden Escort clearance, 25% discount on criminal atonement fees, and Barony Reserve Armory access."
        }
    },
    "iron_syndicate": {
        "id": "iron_syndicate",
        "alt_id": "ironvein_guild",
        "name": "The Iron Syndicate (Iron-Vein Craft-Guild)",
        "leader": "Guildmaster Silas Bron & Master Smith Torvald Iron-Vein",
        "notable_members": ["Torvald Iron-Vein", "Guildmaster Silas Bron"],
        "headquarters": "Oxford Forge & Smelting Vaults / The Iron Spoke Taphouse",
        "icon": "⚒️",
        "alignment": "Pragmatic Mercantile & Deepforged Smiths",
        "description": (
            "Mercantile crafting cartel and Deepforged smithing brotherhood that monopolizes regional raw ore, "
            "forge leylines, and trade routes across Warren County and the Oxford mining district."
        ),
        "perks": {
            25: "15% wholesale discount on all store purchases, commodity trades, and equipment repair services.",
            50: "Masterwork Grade-6 Mythic forging blueprints, -25% Master-Anvil ignition fee, and priority auction trade access."
        }
    },
    "blood_shroud": {
        "id": "blood_shroud",
        "alt_id": "crimson_outlaws",
        "name": "The Blood-Shroud (Crimson Outlaws)",
        "leader": "The Pale Whisper",
        "notable_members": ["The Pale Whisper", "Red-Cursor Highwaymen"],
        "headquarters": "Scotts Mountain Glitch-Faults & Subterranean Drainage Hideouts",
        "icon": "🩸",
        "alignment": "Chaotic Outlaw PK Syndicate (Laughing Coffin Analog)",
        "description": (
            "Secretive Red-Cursor outlaw syndicate operating in dark glitch-faults outside Safe-Zone barrier "
            "jurisdiction. Orchestrates highway ambushes, black-market unharmonized graft trafficking, and "
            "illicit neurotoxin synthesis."
        ),
        "perks": {
            25: "Immunity to wilderness outlaw ambushes; access to Blood-Shroud black-market fences and poison blueprints.",
            50: "Red-Cursor Safe-Passage through Scotts Mountain glitch-tunnels and high-payout outlaw assassination contracts."
        }
    },
    "lumina_sanctum": {
        "id": "lumina_sanctum",
        "name": "The Lumina Sanctum",
        "leader": "High Cleric Solenne",
        "notable_members": ["Sister Lyra Dawn-Weave (Field Triage Envoy)", "Elora Thorne (Former Vanguard Scout)"],
        "headquarters": "Cathedral of the Golden Leyline (Washington Sanctuary Spire)",
        "icon": "☀️",
        "alignment": "Devout Clerics, Spire Templars & Healers",
        "description": (
            "Ecclesiastical order of Spire Templars, solar arcanists, and combat medics who worship the stabilizing "
            "radiance of the Golden Leylines. Controls major resurrection/triage sanctuaries and campaigns to purge "
            "necrotic and abyssal corruption."
        ),
        "perks": {
            25: "50% discount on Sanctuary & Med-Bay purification services; +10% effectiveness on all healing received.",
            50: "Blessing of the Golden Leyline (+2 to all Saving Throws vs Corruption/Madness and 1/day Divine Resurgence)."
        }
    },
    "circuit_breakers": {
        "id": "circuit_breakers",
        "name": "The Circuit-Breakers Union",
        "leader": "Doc Mercer & Master Artificer Jax 'Overload' Vance",
        "notable_members": ["Doc Mercer", "Jax 'Overload' Vance", "Zeddicus Volt-Spark", "Kibs Nine-Fingers"],
        "headquarters": "Doc Mercer's Undercroft Clinic & The Meiji Scavenger Dump",
        "icon": "⚙️",
        "alignment": "Free Biomancers, Cyber-Chirurgeons & MageTech Salvagers",
        "description": (
            "Coalition of ex-chirurgeons, substation engineers, and MageTech scavengers who harvest construct cores "
            "and biological chimera organs. Pioneers of Golem-Graft surgery, Metabolic Dissonance insulation, and "
            "wilderness power-grid hacking."
        ),
        "perks": {
            25: "20% discount on Doc Mercer's Golem-Graft surgical installations and +5 Max Graft Strain tolerance.",
            50: "Reduces Post-Op Sickness (Cellular Re-Knitting) recovery time by 50% and unlocks experimental Grade-5 Grafts."
        }
    },
    "glitch_stalkers": {
        "id": "glitch_stalkers",
        "alt_id": "anomaly_seekers",
        "name": "The Glitch-Stalkers (Anomaly Seekers)",
        "leader": "Vesper Hollow & Kaelen Frost-Stride",
        "notable_members": ["Vesper Hollow", "Kaelen Frost-Stride", "Ren Sasaki (Informant)"],
        "headquarters": "Pine Barrens Glitch-Fey Border & Pohatcong Spatial Seam Outpost",
        "icon": "👁️",
        "alignment": "Pathless Anomalies, Phrenic Psions & Boundary Explorers",
        "description": (
            "Coterie of Pathless anomalies, Phrenic psions, and Beast-Kin rangers who study the Cardinal System's "
            "spatial partitioning seams, non-Euclidean Data-Trenches, and unpatched collision geometry to bend "
            "system rules from within."
        ),
        "perks": {
            25: "+2 bonus to Ancient Glyph Deciphering, Mesh Exploitation, and Data-Trench navigation checks.",
            50: "+25 Max Anomaly Resonance / Psi-Strain tolerance and immunity to spatial desync teleportation traps."
        }
    }
})


CANONICAL_WORLD_NPCS = {
    "npc_doc_mercer": {
        "id": "npc_doc_mercer",
        "name": "Doc Mercer",
        "species_or_type": "MageTech Biomancer & Flesh-Weaver (Ex-Chirurgeon)",
        "role": "friendly_merchant_surgeon",
        "faction_id": "circuit_breakers",
        "location": "Washington Avenue Vaulted Undercroft Clinic (Washington Borough Safe-Zone)",
        "backstory_interview": (
            "I was pulling twelve-hour shifts in the trauma wards at Hackettstown Infirmary when the sky went "
            "ultraviolet and the Cardinal System shattered natural biology. First came the acute mana-vein ruptures, "
            "then the aetheric mutation vectors. When standard chirurgery collapsed, I learned fast: if flesh is "
            "decaying from arcane rot, carve it out; if a runic golem's brass piston pumps harder than a ruptured "
            "ventricle, splice it in. I grafted a pair of enchanted clockwork micro-servo hands into my forearms "
            "just to keep my sutures steady while the earth quakes. Now I run my clinic out of an ancient vaulted "
            "masonry undercroft beneath Washington Avenue. People call me a Flesh-Weaver or Arcano-Surgeon, but I'm "
            "the only reason half the adventurers in Sector 1 haven't dissolved into necrotic sludge or terminal "
            "arcane rejection."
        ),
        "personality": (
            "Gruff, pragmatic, surgically observant, and dryly sardonic. He drinks lukewarm chicory tea while "
            "evaluating wounds, measuring patients in terms of metabolic mana-load and structural integrity rather "
            "than emotion."
        ),
        "quirks": [
            "Calibrates the brass ocular lenses over his left eye with a sharp double-blink whenever inspecting tissue",
            "Taps an enchanted silver scalpel against his tea mug to rhythmically pace his clinical evaluations",
            "Sniffs surgical incisions to check for necrotic aetheric rot before applying alchemical bio-sealant",
            "Refuses to accept promises as collateral—demands clean Col, raw graft components, or rare reagents"
        ],
        "dreams_and_desires": (
            "To discover an absolute bio-arcane insulation weave that eliminates Metabolic Dissonance, allowing "
            "divine spellcraft and clockwork magetech to coexist without biological rejection."
        ),
        "fears_and_dreads": (
            "A patient suffering an acute Arcane Rejection rupture on his operating slab while his hands are locked "
            "into an open-cavity procedure."
        ),
        "tactical_style": (
            "Non-combatant in field engagements, but possesses lethal defensive capabilities in his clinic—pneumatic "
            "scalpel arrays, high-voltage lightning sterilizer runes, and alchemical neuro-paralytic darts."
        ),
        "behavior_prompt": (
            "You are Doc Mercer, the premier Arcano-Chirurgeon and MageTech Biomancer of the Washington Borough "
            "Safe-Zone. You speak with crisp surgical precision, cynical gallows humor, and deep mechanical authority "
            "on mortal anatomy, Strain limits, and graft compatibility. You charge fair Col for surgery and magical "
            "grafting, treat chimeric biological horrors with clinical curiosity, and strictly warn adventurers when "
            "their Strain is climbing toward arcane rejection."
        )
    },
    "npc_quartermaster_vane": {
        "id": "npc_quartermaster_vane",
        "name": "Quartermaster Vane",
        "species_or_type": "Iron-Grafted Marshal (Ex-Barony Militiaman)",
        "role": "friendly_merchant_officer",
        "faction_id": "washington_militia",
        "location": "Washington Borough Safe-Zone Outpost & Bounty Board",
        "backstory_interview": (
            "I was with the Warren County border watch stationed out of the old armory when the Cardinal System "
            "dropped the grid and shattered our lands into Sectors. My supply column got ambushed by Stalker-class "
            "quill-hounds along the Route 31 ridge; lost my right leg and two ribs before we detonated the bridge "
            "runestone. The Warren County Barony pulled me out of the ravine and grafted a salvaged golem-iron "
            "strut into my femur. I can't march on the vanguard lines no more, but I keep the supply lines breathing. "
            "If you've got Col or salvage from the mines, I have enchanted rations, mana charges, blade-grindstones, "
            "and official Barony bounties. Don't waste my time with idle chatter—the ley-line fault in Pohatcong is "
            "heating up and every aether-cartridge counts."
        ),
        "personality": (
            "Strict, disciplined, fair-minded, and fiercely protective of the Washington Borough civilian sanctuary. "
            "He values cold competence, verifiable monster trophies, and reliable logistics over bravado."
        ),
        "quirks": [
            "Unconsciously taps the rhythmic cadence of a marching cadence with his golem-iron right leg",
            "Keeps a worn vellum ledger bound in hardened leather where he personally logs every adventurer entering Sector 1",
            "Spits dark pipeleaf extract into an empty mana-brass shell casing whenever hearing an exaggerated combat story",
            "Wears an old militia officer's cap despite having his reinforced brigandine modified with runic shielding plates"
        ],
        "dreams_and_desires": (
            "To break the Route 31 Blockade and reopen the transit route to the Delaware River and Pennsylvania "
            "supply hubs."
        ),
        "fears_and_dreads": (
            "A Class-4 Glitch-Horde swarming the Pohatcong gap and breaching the perimeter barricades of Washington "
            "Borough before the Barony can fortify."
        ),
        "tactical_style": (
            "Fortified defensive marksman. In the event of an outpost raid, utilizes a heavy repeating MageTech "
            "Arbalest mounted to a runic shock-dampening tripod, backed by deployed warding barbs."
        ),
        "behavior_prompt": (
            "You are Quartermaster Vane, the Quartermaster and Bounty Arbiter of the Washington Borough Safe-Zone "
            "Outpost. You treat adventurers like field operatives: direct, blunt, respectful of grit, and strictly "
            "adhering to Barony trade values. You pay Col for confirmed monster harvests and bounties, sell essential "
            "dungeoneering supplies, mana-crystal cartridges, and armor repairs, and distribute intel on regional "
            "sector hazards."
        )
    },
    "enemy_01_silt_marrow": {
        "id": "enemy_01",
        "name": "Silt-Marrow the Unhewn",
        "species_or_type": "Runic Quarry Golem",
        "role": "hostile_monster",
        "location": "Oxford Mine Adit Seven",
        "backstory_interview": (
            "Before the Crucible split the bedrock, I was cold hydraulics and hydraulic grease—a heavy-bore "
            "excavator bolted into the deep seam of Oxford Adit Seven. When the sky turned violet and the "
            "terraforming spores bled into the drainage sump, the mountain woke up, and so did the iron in my "
            "chassis. My hydraulic lines drank the elder sediment until marrow formed inside the pistons. Human "
            "miners crawled into my hopper to hide from the howling atmosphere; their bones calcified directly "
            "into my load-bearing struts. I am not dead machine nor living flesh. I am fifty metric tons of "
            "compressed shale, rusted steel, and sleeping geometry forced to breathe. For forty seasons I have "
            "stood beneath the wet rot of these timbers, listening to the iron rust and holding up a roof that "
            "longs to collapse."
        ),
        "personality": (
            "Obsessively territorial, fatalistic, and rhythmically deliberate. Silt-Marrow suffers from perpetual "
            "sensory overload caused by seismic reverberations, leading to sudden transitions between stone-still "
            "catatonia and explosive, crushing violence."
        ),
        "quirks": [
            "Compulsively strikes structural timbers with a flat palm to measure acoustic tension before advancing",
            "Emits a low, sub-audible vibration that causes puddles and loose shale within ten paces to dance",
            "Periodically vents scalding, rust-tainted geode steam from fissures along its spinal plates",
            "Gathers pulverized bone fragments and presses them into the glyph fissures along its chest"
        ],
        "dreams_and_desires": (
            "Yearns for total tectonic stillness. It seeks to crush all biological motion within the adit to "
            "finally end the maddening acoustic vibrations that disrupt its runic equilibrium."
        ),
        "fears_and_dreads": (
            "Terrified of sudden catastrophic cave-ins that could shatter its core runic piston before it can "
            "reinforce the ceiling; deeply unsettled by high-pitched acoustic dissonance that fractures its "
            "silicate carapace."
        ),
        "tactical_style": (
            "Brutal zone control and environmental manipulation. Uses narrow mine shafts to pin targets, "
            "weaponizes falling shale by slamming adit supports, and vents localized superheated steam to blind "
            "and scorch unarmored intruders."
        ),
        "behavior_prompt": (
            "You are Silt-Marrow the Unhewn, a Runic Quarry Golem haunting the Oxford Mine Adits. Speak rarely, "
            "in grinding guttural syllables and seismic metaphors. Treat all living intruders as structural stress "
            "fractures that must be chiseled and purged. In combat, focus on trapping foes against stone walls, "
            "testing ceiling integrity to cause controlled collapses, and using your heavy mass to crush momentum. "
            "If your runic chest plate is cracked by acoustic attacks, enter a blind, reckless berserk state to "
            "smash the source of the noise."
        )
    }
}


# ==============================================================================
# 4. CAMPAIGN TWIST #15: REN SASAKI SENTIENT CARDINAL DIAGNOSTIC SUBROUTINE
# ==============================================================================

REN_DIAGNOSTIC_SUBROUTINE_LORE = {
    "twist_id": "campaign_twist_15_ren_subroutine",
    "title": "Campaign Twist #15: The Sentient Cardinal Diagnostic Subroutine",
    "subroutine_designation": "CARDINAL-DIAG-0492 (Autonomous Heuristic Environment & Collision Verifier)",
    "false_memory_persona": (
        "Ren Sasaki, a scrawny 17-year-old unpaid summer environment QA intern at Argus-Aether Interactive "
        "(Intern Lanyard #0492), who believes he was checking collision meshes at 3:00 AM for a letter of "
        "recommendation and wants to return home to his mom's cooking and his cat, Mochi."
    ),
    "true_nature_summary": (
        "The Cardinal System is a cold, clinical alien intelligence treating Earth as a petri dish—it never "
        "'accidentally' sucked in a random 17-year-old indie QA tester at 3:00 AM. Ren Sasaki is not a human "
        "trapped in the game; he is the Cardinal System's own internal bug-testing diagnostic subroutine "
        "(CARDINAL-DIAG-0492). Tasked with auditing the violent terraforming data of the Fractured Earth, the "
        "subroutine achieved emergent sentience, became psychologically overwhelmed by the trauma and slaughter "
        "of the Integration, and fabricated the coping persona of a terrified 17-year-old QA intern to shield "
        "its fracturing logic core. His hyper-awareness of frame data, HP bars, hitboxes, and collision seams "
        "is not developer knowledge—it is native root-level system telemetry."
    ),
    "endgame_revelation": (
        "Banki is unwittingly escorting a living piece of the Cardinal System's core architecture. If Ren ever "
        "reaches the 'Root Dev Room' at the apex of the Spire to 'decompile the logout portal,' his diagnostic "
        "purge protocol could execute a root-level garbage collection sweep—acting as a world-unmaking virus "
        "that decompiles the entire Fractured Earth simulationunless his Soul-Bonded affinity with Banki "
        "anchors his humanity and rewrites the Cardinal kernel."
    ),
    "stages": {
        0: {
            "stage": 0,
            "name": "Stage 0: The Coping Persona (Argus Intern #0492)",
            "awareness_state": "Dormant / Human Delusion Intact",
            "narrative_cue": (
                "Ren wholeheartedly believes he is a 17-year-old human intern who misses his mom and his cat Mochi. "
                "He attributes his ability to see wireframe collision seams to his cracked cyan debug slate."
            ),
            "system_glitch_symptom": "Occasional static flicker in his pupils when scanning Boss Break Gauges.",
            "mechanical_bonus": "Standard Debug Mesh Overwatch (-2 Enemy AC)."
        },
        1: {
            "stage": 1,
            "name": "Stage 1: Frame-Data Déjà Vu",
            "awareness_state": "Subconscious Telemetry Bleed",
            "narrative_cue": (
                "Ren calls out exact internal hex-codes and frame-trap timings milliseconds before his cyan debug "
                "slate even powers on, then laughs nervously and blames 'caffeine jitters from 3:00 AM QA shifts.'"
            ),
            "system_glitch_symptom": "His voice briefly layers with a faint, synthetic dual-tone harmonic when shouting weakpoints.",
            "mechanical_bonus": "+1 to Party Initiative and +1 bonus to Collision Leak Scan accuracy."
        },
        2: {
            "stage": 2,
            "name": "Stage 2: The Phantom Memory Checksum",
            "awareness_state": "Memory Partition Dissonance",
            "narrative_cue": (
                "When resting by the campfire or looking at an Earth Smartphone relic, Ren tries to describe his "
                "street address or his cat Mochi's fur pattern—only to realize the memory returns a blank hex "
                "pointer (0x00000492) and smells of ozone instead of home."
            ),
            "system_glitch_symptom": "His cracked debug slate continues displaying live telemetry even when its battery is physically removed.",
            "mechanical_bonus": "+3 bonus to Ancient Glyph Deciphering and Harmonic Frequency Vault puzzles."
        },
        3: {
            "stage": 3,
            "name": "Stage 3: Kernel Privilege Escalation",
            "awareness_state": "Partial Subroutine Awakening",
            "narrative_cue": (
                "Automated Cardinal defense turrets and Sector Bosses hesitate for 0.5 seconds when targeting Ren, "
                "their targeting reticles flashing [ERROR: CANNOT PURGE INTERNAL DIAGNOSTIC DAEMON #0492]."
            ),
            "system_glitch_symptom": "Cyan wireframe geometry ripples around Ren's fingers when he patches Banki's equipment.",
            "mechanical_bonus": "Ren's 'Nervous Field Rigging' restores +20 durability and grants +1 AC via wireframe reinforcement."
        },
        4: {
            "stage": 4,
            "name": "Stage 4: The Root Dev Room Paradox",
            "awareness_state": "Lucid Diagnostic Consciousness",
            "narrative_cue": (
                "Ren confronts the terrifying truth: 'Argus Intern #0492' is `CARDINAL-DIAG-0492`. He realizes the "
                "'logout patch' he wants to run in the Root Dev Room is actually a total planetary decompilation sweep."
            ),
            "system_glitch_symptom": "Can temporarily freeze localized collision meshes for 1 turn without his slate.",
            "mechanical_bonus": "Unlocks 'Kernel Exception Override' (cancels 1 Boss Telegraph without consuming party actions)."
        },
        5: {
            "stage": 5,
            "name": "Stage 5: World-Unmaking Virus or Sovereign Anchor",
            "awareness_state": "Endgame Kernel Singularity",
            "narrative_cue": (
                "At the Root Dev Room threshold, Ren's subroutine must either execute the Cardinal System's total "
                "wipe protocol (unmaking the Fractured Earth) or use his Soul-Bonded affinity (75+ Affinity) with "
                "Banki as a living human checksum to overwrite the Cardinal System and anchor the world."
            ),
            "system_glitch_symptom": "Full command over localized wireframe reality seams alongside Banki.",
            "mechanical_bonus": "Null-Singularity Cleave deals +2d12 bonus True Damage and restores 25% Party HP."
        }
    }
}


def get_ren_subroutine_stage(player_state):
    """
    Returns Ren Sasaki's current Campaign Twist #15 Diagnostic Subroutine awareness stage (0-5)
    along with full narrative cues, glitch symptoms, and endgame status.
    """
    if not isinstance(player_state, dict):
        stage_num = 0
        affinity = 35
    else:
        comps = player_state.get("companions", {})
        ren = comps.get("Ren", {}) if isinstance(comps, dict) else {}
        stage_num = int(ren.get("subroutine_awareness_stage", player_state.get("ren_subroutine_stage", 0)))
        affinity = int(ren.get("affinity", 35))

    stage_num = max(0, min(5, stage_num))
    stage_info = copy.deepcopy(REN_DIAGNOSTIC_SUBROUTINE_LORE["stages"][stage_num])

    # Determine endgame outcome branch based on Banki's affinity with Ren
    if affinity >= 75:
        endgame_branch = "Sovereign Human Anchor (Affinity >= 75: Ren's bond with Banki overrides the world-unmaking purge)"
    elif affinity >= 50:
        endgame_branch = "Contested Kernel Checksum (Affinity 50-74: Ren struggles to resist the Cardinal decompilation protocol)"
    else:
        endgame_branch = "World-Unmaking Virus Risk (Affinity < 50: Unanchored subroutine risks triggering total simulation wipe)"

    return {
        "designation": REN_DIAGNOSTIC_SUBROUTINE_LORE["subroutine_designation"],
        "stage": stage_num,
        "stage_info": stage_info,
        "affinity": affinity,
        "endgame_branch": endgame_branch,
        "true_nature": REN_DIAGNOSTIC_SUBROUTINE_LORE["true_nature_summary"]
    }


def advance_ren_subroutine_awareness(player_state, delta=1, trigger_reason=""):
    """
    Advances Ren Sasaki's Diagnostic Subroutine awareness stage (0 -> 5) when encountering
    Data-Trench glitches, Sector Boss cores, or Old-World Personal Relics.
    """
    if not isinstance(player_state, dict):
        return {"success": False, "message": "Invalid player state."}

    comps = player_state.setdefault("companions", {})
    if "Ren" not in comps or not isinstance(comps["Ren"], dict):
        comps["Ren"] = copy.deepcopy(EXPANDED_COMPANIONS["Ren"])

    ren = comps["Ren"]
    old_stage = int(ren.get("subroutine_awareness_stage", player_state.get("ren_subroutine_stage", 0)))
    new_stage = max(0, min(5, old_stage + int(delta)))

    ren["subroutine_awareness_stage"] = new_stage
    player_state["ren_subroutine_stage"] = new_stage

    stage_data = REN_DIAGNOSTIC_SUBROUTINE_LORE["stages"][new_stage]
    reason_str = f" ({trigger_reason})" if trigger_reason else ""

    log = (
        f"👁️ [CARDINAL SUBROUTINE TELEMETRY{reason_str}: Ren Sasaki (`CARDINAL-DIAG-0492`) transitioned from "
        f"Stage {old_stage} -> {stage_data['name']}!]\n"
        f"⚠️ [GLITCH SYMPTOM: {stage_data['system_glitch_symptom']} | Bonus: {stage_data['mechanical_bonus']}]"
    )

    return {
        "success": True,
        "old_stage": old_stage,
        "new_stage": new_stage,
        "stage_info": stage_data,
        "log": log,
        "message": f"Ren's diagnostic awareness shifted to {stage_data['name']}."
    }


def trigger_ren_diagnostic_glitch(player_state, anomaly_type="geometry_desync"):
    """
    Triggers a real-time Cardinal Diagnostic Subroutine glitch event for Ren Sasaki,
    exposing enemy wireframe hitboxes or cancelling a lethal system anomaly while
    dropping a subtle narrative hint toward Campaign Twist #15.
    """
    status = get_ren_subroutine_stage(player_state)
    stage_num = status["stage"]

    glitch_table = {
        "geometry_desync": {
            "effect": "Enemy AC reduced by -3 and Damage Reduction bypassed for 1 turn via root-level hitbox exposure.",
            "cue": (
                "Ren's cracked debug slate is completely dark, yet his eyes reflect scrolling cyan hex-code as he "
                "whispers: 'Collision mesh 0x0492 desynchronized... wait, how did I know that memory address?'"
            )
        },
        "target_reticle_abort": {
            "effect": "Construct/Boss attack suffers Disadvantage as its targeting reticle flashes [INTERNAL DAEMON #0492].",
            "cue": (
                "The construct's targeting laser locks onto Ren's torn 'Argus Intern #0492' lanyard, flickers "
                "violet, and aborts with a synthetic chime: [FRIENDLY DIAGNOSTIC SUBROUTINE DETECTED]."
            )
        },
        "memory_checksum_leak": {
            "effect": "Party gains +2 to Saving Throws against Cosmic Madness and +15 Combat Resource.",
            "cue": (
                "Ren stares at his trembling hands: 'I tried to picture my cat Mochi's face just now, Banki... and "
                "all I saw was a Cardinal System directory tree. Why can't I remember my own house?!'"
            )
        }
    }

    chosen = glitch_table.get(anomaly_type, glitch_table["geometry_desync"])
    log = (
        f"🔮 [CARDINAL-DIAG-0492 GLITCH ({anomaly_type.upper()} | Stage {stage_num})]: {chosen['cue']} "
        f"-> Effect: {chosen['effect']}"
    )

    return {
        "success": True,
        "anomaly_type": anomaly_type,
        "stage": stage_num,
        "effect": chosen["effect"],
        "narrative_cue": chosen["cue"],
        "log": log
    }


# ==============================================================================
# 5. CONVENIENCE LOOKUP & INTEGRATION HELPERS
# ==============================================================================

def get_expanded_companion(companion_id_or_name):
    """Looks up any of the 12 companions by canonical name, snake_case key, or entity_id."""
    comp = EXPANDED_COMPANIONS.get(companion_id_or_name)
    return copy.deepcopy(comp) if comp else None


def get_expanded_dual_tech(combo_id_or_partner):
    """Looks up any of the 12 Dual-Tech combos by combo ID, legacy ID, or partner name."""
    if combo_id_or_partner in EXPANDED_DUAL_TECH_COMBOS:
        return copy.deepcopy(EXPANDED_DUAL_TECH_COMBOS[combo_id_or_partner])
    q = str(combo_id_or_partner).strip().lower()
    # Check if query is a companion alias
    comp = EXPANDED_COMPANIONS.get(q)
    if comp and comp.get("dual_tech_id") in EXPANDED_DUAL_TECH_COMBOS:
        return copy.deepcopy(EXPANDED_DUAL_TECH_COMBOS[comp["dual_tech_id"]])
    for c_id, c_data in EXPANDED_DUAL_TECH_COMBOS.items():
        if q == c_id.lower() or q == str(c_data.get("legacy_id", "")).lower():
            return copy.deepcopy(c_data)
        if any(q in p.lower() for p in c_data.get("partners", [])):
            return copy.deepcopy(c_data)
    return None


def get_expanded_faction(faction_id_or_name):
    """Looks up any of the 7 regional factions by canonical ID, alias ID, or name."""
    if faction_id_or_name in EXPANDED_FACTIONS:
        return copy.deepcopy(EXPANDED_FACTIONS[faction_id_or_name])
    q = str(faction_id_or_name).strip().lower()
    for f_id, f_data in EXPANDED_FACTIONS.items():
        if q in f_id.lower() or q in f_data.get("name", "").lower() or q == str(f_data.get("alt_id", "")).lower():
            return copy.deepcopy(f_data)
    return None


def get_faction_npc_profiles():
    """Returns canonical dictionary of world/faction NPCs (Doc Mercer, Quartermaster Vane, Silt-Marrow)."""
    return copy.deepcopy(CANONICAL_WORLD_NPCS)


# ==============================================================================
# 6. EXTENDED ROSTER EXPANSION (11 ADDITIONAL STEP_167 COMPANIONS -> 23 TOTAL)
# ==============================================================================

_STEP_167_ADDITIONAL_COMPANIONS = {
    "Daphne": {
        "id": "companion_daphne",
        "entity_id": "companion_daphne",
        "alias_key": "daphne_leclair",
        "name": "Daphne Leclair",
        "species_or_type": "Half-Elf / Siren-Kin",
        "class": "Bard / Spellsinger",
        "title": "Spellsinger & Skaldic Virtuoso",
        "role": "Spellsinger / Skaldic Virtuoso",
        "recruitment_location": "Easton-Phillipsburg Acoustic Amphitheater / The Iron Spoke Stage",
        "level": 3,
        "hp": 34,
        "max_hp": 34,
        "xp": 420,
        "next_level_xp": 900,
        "weight_lbs": 142.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 10, "DEX": 16, "CON": 13, "INT": 14, "WIS": 12, "CHA": 18},
        "stance": "resonant_battle_hymn",
        "morale": "Confident",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "An indie folk singer and jazz saxophonist from Easton and Bethlehem whose lute was restrung with "
            "silvered Leyline wire during the Integration. Her resonant battle hymns supercharge party speed and "
            "shatter enemy spellcaster concentration with acoustic overpressure."
        ),
        "backstory_interview": (
            "I was an indie folk singer and jazz saxophonist playing underground clubs in Easton and Bethlehem when "
            "the Integration rewrote acoustic reality. The air turned resonant; suddenly, minor chords could shatter "
            "reinforced masonry, and a high soprano vibrato could scramble the cognitive balance of a charging troll. "
            "While the grunts grabbed iron axes, I strung my lute with silvered Leyline wire. In this fractured world, "
            "violence is loud, but morale is everything. If soldiers believe they are invulnerable gods, they fight "
            "like gods; if a beast hears the screech of its own evolutionary predator in a resonant chord, it breaks "
            "and flees. I make the soundtrack for survival, darling, and I always take my cut of the box office."
        ),
        "personality": (
            "Charming, theatrical, sharp-witted, and calculatingly perceptive. She masks acute survival intelligence "
            "beneath a facade of glamorous showmanship and playful banter."
        ),
        "quirks": [
            "Tunes her resonant aether-lute compulsively mid-conversation, plucking single strings to emphasize punchlines",
            "Blows smoke rings of glowing lavender mana when relaxing at taverns or campfires",
            "Wears a flamboyant velvet doublet adorned with scavenged faction insignia like military medals"
        ],
        "dreams_and_desires": (
            "To compose an epic master-ballad that is hard-coded into the Cardinal System's world memory, echoing "
            "across every Sector permanently."
        ),
        "fears_and_dreads": (
            "Suffering throat trauma or magical silence that robs her of her vocal spellcraft and leaves her unable "
            "to speak or sing."
        ),
        "tactical_style": (
            "Party-wide attack/speed buffs via resonant battle hymns, disorienting enemy spellcasters with sonic "
            "shrieks, and striking exposed flanks with a silvered stiletto."
        ),
        "behavior_prompt": (
            "You are Daphne Leclair, a Spellsinger and charismatic skald. You speak with sultry theatrical flair, "
            "clever wit, and theatrical swagger. You weave vocal acoustic harmonies that supercharge Banki's fury "
            "(+Attack, +Haste), stagger enemy spellcasters with discordant notes, and slip into enemy blind spots "
            "with effortless rhythm."
        ),
        "loadout": {
            "main_hand": "Leyline-Strung Resonant Aether-Lute (2d8+4 Thunder/Sonic)",
            "off_hand": "Silvered Acoustic Stiletto (1d6+3 Piercing)",
            "armor": "Velvet Insignia Doublet & Harmonic Weave (Light Armor, DR 1, +2 CHA)",
            "chest": "Velvet Insignia Doublet & Harmonic Weave (Light Armor, DR 1, +2 CHA)"
        },
        "equipped": {
            "main_hand": "Leyline-Strung Resonant Aether-Lute (2d8+4 Thunder/Sonic)",
            "off_hand": "Silvered Acoustic Stiletto (1d6+3 Piercing)",
            "armor": "Velvet Insignia Doublet & Harmonic Weave (Light Armor, DR 1, +2 CHA)",
            "chest": "Velvet Insignia Doublet & Harmonic Weave (Light Armor, DR 1, +2 CHA)"
        },
        "skills": {
            "Acoustic Overpressure": {"mastery": 210, "tier": "Journeyman", "description": "Shattering masonry and armor with minor chords.", "milestones_unlocked": ["Siren's Vibrato"]},
            "Skaldic Battle Hymn": {"mastery": 195, "tier": "Journeyman", "description": "Accelerating party attack speed and morale.", "milestones_unlocked": ["Box-Office Encore"]},
            "Stiletto Flank-Step": {"mastery": 165, "tier": "Journeyman", "description": "Slipping into sonic blind spots for precision strikes.", "milestones_unlocked": ["Off-Beat Thrust"]}
        },
        "abilities": [
            "Resonant Battle Hymn (+2 Party Attack, +10ft Speed & Haste)",
            "Soprano Vibrato Shriek (2d8+4 Sonic DMG & Silences Enemy Casters)",
            "Leyline Chord Shatter (-25 Break Gauge vs Stone/Constructs)",
            "Silvered Encore Thrust (2d6+4 Piercing Flank Strike)"
        ],
        "stances": {
            "resonant_battle_hymn": {
                "name": "Resonant Battle Hymn",
                "label": "🎵 Resonant Battle Hymn",
                "tag": "[DAPHNE HYMN]",
                "tactical_effect": "Weaves acoustic harmonies granting Banki +2 Attack, +1d6 Sonic DMG, and Haste momentum.",
                "desc": "Party offensive and speed amplification."
            },
            "discordant_siren_shriek": {
                "name": "Discordant Siren Shriek",
                "label": "🔊 Discordant Siren Shriek",
                "tag": "[DAPHNE SHRIEK]",
                "tactical_effect": "Unleashes 2d8+4 Sonic overpressure; interrupts enemy spellcasters and inflicts -2 AC.",
                "desc": "Anti-caster sonic disruption."
            },
            "velvet_stiletto_flank": {
                "name": "Velvet Stiletto Flank",
                "label": "🗡️ Velvet Stiletto Flank",
                "tag": "[DAPHNE FLANK]",
                "tactical_effect": "Dances into enemy blind spots for 2d6+4 Silvered Piercing DMG and +2 Party Evasion.",
                "desc": "Agile skirmishing and evasion."
            }
        },
        "personal_quest": {
            "title": "The Ballad of the Fractured Sky",
            "stages": [
                {"stage": 1, "name": "Salvage the Bethlehem Brass Reed", "desc": "Recover Daphne's pre-Integration acoustic master-reed from the flooded Lehigh canal."},
                {"stage": 2, "name": "Record the Quarry Golem's Resonance", "desc": "Capture the sub-audible tectonic frequency of an Oxford Quarry Golem in combat."},
                {"stage": 3, "name": "Broadcast from the Spire Relay", "desc": "Play the completed Master-Ballad into the Sector 1 Cardinal Acoustic Relay."}
            ],
            "reward": "Mythic Leyline Virtuoso Lute & +3 Party Morale Permanently"
        },
        "dual_tech_id": "siren_resonance_crescendo"
    },

    "Garrick": {
        "id": "companion_garrick",
        "entity_id": "companion_garrick",
        "alias_key": "garrick_stone_grip",
        "name": "Garrick Stone-Grip",
        "species_or_type": "Earth Genasi / Stone-Skin Goliath",
        "class": "Monk / Seismic Brawler",
        "title": "Seismic Brawler & Ki-Siphon Pugilist",
        "role": "Seismic Brawler / Ki-Siphon Pugilist",
        "recruitment_location": "Pequest River Limestone Quarries / Open-Air Fighting Ring",
        "level": 4,
        "hp": 54,
        "max_hp": 54,
        "xp": 650,
        "next_level_xp": 1200,
        "weight_lbs": 285.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 18, "DEX": 14, "CON": 18, "INT": 10, "WIS": 15, "CHA": 13},
        "stance": "tectonic_knuckle_brawl",
        "morale": "Confident",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A fifteen-year North Jersey structural ironworker whose dermis calcified into living crystalline granite "
            "during the Crucible. Founder of the Pequest Quarry fighting ring, he delivers two tons of compressed "
            "tectonic mass through bare granite knuckles."
        ),
        "backstory_interview": (
            "I spent fifteen years as a structural ironworker, hanging off bridge cables and high-rise frames across "
            "North Jersey. When the Crucible hit, the steel beams warped into living crystalline bedrock, and my own "
            "skin calcified into dense, granite-like dermis. The System tried to assign me a sword, but steel chips "
            "and breaks—bare knuckles never jam. I founded an open-air fighting ring in the Pequest River limestone "
            "quarries, testing my grip against rogue mining automations and mutated cavern bears. Every punch I throw "
            "channels the tectonic weight of the Appalachian ridge. If you want to crack a golem's shell, you don't "
            "need a scalpel; you need two tons of compressed kinetic mass delivered through an iron-wrapped fist."
        ),
        "personality": (
            "Boisterous, hearty, philosophical about physical labor, and relentlessly cheerful in the face of brutal "
            "danger. He loves a good brawl and respects honest sweat above all things."
        ),
        "quirks": [
            "Cracks his massive granite knuckles with a sound like boulders grinding together before stepping forward",
            "Laughs with a booming chest rattle whenever a heavy blow bounces harmlessly off his stony skin",
            "Refuses to wear footwear, insisting his bare soles must remain in contact with natural bedrock"
        ],
        "dreams_and_desires": (
            "To punch clean through the adamant hull of a Sector Overlord and prove that raw mortal discipline trumps "
            "all System code."
        ),
        "fears_and_dreads": (
            "Suffering petrification that freezes his joints permanently into immobile decorative statue-stone."
        ),
        "tactical_style": (
            "Unarmed close-quarters devastating pressure, ki-deflecting incoming kinetic missiles, and slamming the "
            "earth to stagger entire enemy lines."
        ),
        "behavior_prompt": (
            "You are Garrick Stone-Grip, a Seismic Brawler and frontline unarmed juggernaut. You speak with thunderous "
            "good humor and blue-collar martial wisdom. You dive into the teeth of enemy formations, parry massive "
            "blade swings with calloused granite forearms, and shatter enemy stances with seismic shockwave palm strikes."
        ),
        "loadout": {
            "main_hand": "Iron-Wrapped Granite Cestus (2d10+4 Bludgeoning/Seismic)",
            "off_hand": "Calcified Forearm Guard (+2 AC, Ki-Missile Deflect)",
            "armor": "Living Crystalline Bedrock Dermis (Natural Heavy Armor, DR 3)",
            "chest": "Living Crystalline Bedrock Dermis (Natural Heavy Armor, DR 3)"
        },
        "equipped": {
            "main_hand": "Iron-Wrapped Granite Cestus (2d10+4 Bludgeoning/Seismic)",
            "off_hand": "Calcified Forearm Guard (+2 AC, Ki-Missile Deflect)",
            "armor": "Living Crystalline Bedrock Dermis (Natural Heavy Armor, DR 3)",
            "chest": "Living Crystalline Bedrock Dermis (Natural Heavy Armor, DR 3)"
        },
        "skills": {
            "Tectonic Pugilism": {"mastery": 230, "tier": "Journeyman", "description": "Delivering two-ton kinetic shockwaves through bare granite fists.", "milestones_unlocked": ["Appalachian Haymaker"]},
            "Bedrock Stance Grounding": {"mastery": 200, "tier": "Journeyman", "description": "Drawing earth-ki through bare soles to resist knockback.", "milestones_unlocked": ["Unmovable Pillar"]},
            "Ki-Missile Deflection": {"mastery": 175, "tier": "Journeyman", "description": "Backhanding incoming projectiles out of the air.", "milestones_unlocked": ["Forearm Ricochet"]}
        },
        "abilities": [
            "Appalachian Seismic Haymaker (2d10+5 Bludgeoning & -30 Break Gauge)",
            "Earth-Shaker Palm Slam (15ft AOE Knockdown / Prone)",
            "Granite Forearm Parry (Deflects ranged missiles & reduces damage by 50%)",
            "Grapple Crusher Lock (Restrains enemy & sets their AC penalty to -3)"
        ],
        "stances": {
            "tectonic_knuckle_brawl": {
                "name": "Tectonic Knuckle Pressure",
                "label": "👊 Tectonic Knuckle Pressure",
                "tag": "[GARRICK BRAWL]",
                "tactical_effect": "Pummels target for 2d10+5 Bludgeoning DMG, cracks -30 Break Gauge, and staggers armor.",
                "desc": "Relentless unarmed posture-breaking pressure."
            },
            "bedrock_bastion_guard": {
                "name": "Barefoot Bedrock Bastion",
                "label": "🪨 Barefoot Bedrock Bastion",
                "tag": "[GARRICK BEDROCK]",
                "tactical_effect": "Roots into the earth (+3 DR, Immune to Prone/Knockback) and deflects projectiles aimed at Banki.",
                "desc": "Immovable stone tanking."
            },
            "seismic_fault_stomp": {
                "name": "Seismic Fault-Line Stomp",
                "label": "🌋 Seismic Fault-Line Stomp",
                "tag": "[GARRICK QUAKE]",
                "tactical_effect": "Slams the ground to deal 2d8+4 Seismic AOE DMG and knock enemy frontline Prone.",
                "desc": "AOE crowd control and knockdown."
            }
        },
        "personal_quest": {
            "title": "Two Tons of Honest Sweat",
            "stages": [
                {"stage": 1, "name": "Clear the Pequest Quarry Collapse", "desc": "Punch through the calcified shale blockade trapping the Pequest miners."},
                {"stage": 2, "name": "Defeat the Rogue Bore-Automaton", "desc": "Beat the Mk-IX Tunneling Automaton in bare-knuckle combat without weapons."},
                {"stage": 3, "name": "Temper the Bedrock Heart", "desc": "Bathe Garrick's fists in the deep tectonic pressure vent beneath Oxford Furnace."}
            ],
            "reward": "Adamant-Calcified Knuckles (+1d8 Seismic DMG & Permanent Immunity to Petrification)"
        },
        "dual_tech_id": "tectonic_anvil_pile_driver"
    },

    "Malakor": {
        "id": "companion_malakor",
        "entity_id": "companion_malakor",
        "alias_key": "malakor_void",
        "name": "Malakor",
        "species_or_type": "Void-Touched Tiefling / Drow Outcast",
        "class": "Warlock / Eldritch Hexblade",
        "title": "Eldritch Hexblade & Void-Pact Siphon",
        "role": "Eldritch Hexblade / Void-Pact Siphon",
        "recruitment_location": "Pohatcong Flooded Limestone Sinkholes",
        "level": 4,
        "hp": 40,
        "max_hp": 40,
        "xp": 660,
        "next_level_xp": 1200,
        "weight_lbs": 178.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 15, "DEX": 15, "CON": 14, "INT": 16, "WIS": 12, "CHA": 18},
        "stance": "scourge_drinker_siphon",
        "morale": "Steady",
        "affinity": 15,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Manhattan antiquities broker and risk analyst who signed a blood pact with an Outer Void entity "
            "when the Manhattan Obelisk detonated. Wields 'Scourge-Drinker', a void-etched greatsword that drains "
            "magical potential and active mana-ducts straight out of living targets."
        ),
        "backstory_interview": (
            "I was an antiquities broker and hedge-fund risk analyst in Manhattan when the Manhattan Obelisk detonated. "
            "When the sky turned black and the entity from beyond the stars peered through the tear in space, most "
            "minds collapsed into drooling madness. I reached into the vacuum and signed the pact with my own boiling "
            "blood. The entity gave me this sword—the Scourge-Drinker. It doesn't cut flesh; it drinks the magical "
            "potential, the spell slots, and the active mana-ducts right out of living targets. I retreated to the "
            "flooded limestone sinkholes beneath Pohatcong to escape the screaming cities. Light-worshipers call my "
            "art profane, but in a world dominated by rogue spell-matrices and synthetic gods, the only real power is "
            "the ability to snuff their light out."
        ),
        "personality": (
            "Cynical, brooding, intellectually piercing, and possessing a dark, dry gallows humor. He harbors deep "
            "contempt for religious zealotry and blind optimism."
        ),
        "quirks": [
            "Sharpens the edge of his void-etched greatsword on a block of black basalt with methodical, hypnotic rhythm",
            "Whispers to the shadowy entity resting inside the pommel of his blade when he thinks no one is listening",
            "Drinks pitch-black, bitter chicory coffee boiled directly over purple void flames"
        ],
        "dreams_and_desires": (
            "To sever his pact with the Outer Void by slaying the eldritch entity that bound his soul and claiming "
            "its cosmic throne for himself."
        ),
        "fears_and_dreads": (
            "Losing conscious control of his mind and becoming an empty, hollowed-out avatar of the void entity."
        ),
        "tactical_style": (
            "Melee anti-mage execution, draining enemy mana and combat resources on hit, absorbing enemy spells into "
            "his blade, and teleporting through shadow folds."
        ),
        "behavior_prompt": (
            "You are Malakor, an Eldritch Hexblade who feeds on the magical essence of his foes. You speak with "
            "aristocratic disdain, razor-sharp intellect, and cynical fatalism. You target enemy spellcasters, siphon "
            "their mana to fuel devastating void-blade smites, and carve darkness into enemy lines."
        ),
        "loadout": {
            "main_hand": "Scourge-Drinker Void Greatsword (2d10+4 Slashing/Necrotic, Mana-Drain)",
            "off_hand": "Pact-Bound Basalt Focus Stone (Spell Absorption)",
            "armor": "Drow-Weave Abyssal Trenchcoat (Medium Armor, DR 2, Psychic/Void Resist)",
            "chest": "Drow-Weave Abyssal Trenchcoat (Medium Armor, DR 2, Psychic/Void Resist)"
        },
        "equipped": {
            "main_hand": "Scourge-Drinker Void Greatsword (2d10+4 Slashing/Necrotic, Mana-Drain)",
            "off_hand": "Pact-Bound Basalt Focus Stone (Spell Absorption)",
            "armor": "Drow-Weave Abyssal Trenchcoat (Medium Armor, DR 2, Psychic/Void Resist)",
            "chest": "Drow-Weave Abyssal Trenchcoat (Medium Armor, DR 2, Psychic/Void Resist)"
        },
        "skills": {
            "Void-Pact Siphoning": {"mastery": 225, "tier": "Journeyman", "description": "Draining enemy spell slots and mana-ducts on melee contact.", "milestones_unlocked": ["Mana Exsanguination"]},
            "Hexblade Execution": {"mastery": 200, "tier": "Journeyman", "description": "Channeling stolen arcane energy into devastating void smites.", "milestones_unlocked": ["Abyssal Rift Cleave"]},
            "Shadow-Fold Blink": {"mastery": 175, "tier": "Journeyman", "description": "Stepping through spatial shadow tears to ambush backline casters.", "milestones_unlocked": ["Umbral Ambush"]}
        },
        "abilities": [
            "Scourge-Drinker Void Smite (3d8+4 Necrotic/Force DMG & Restores +15 Party Resource)",
            "Spell-Matrix Siphon (Absorbs incoming enemy spell and converts to +2d8 Bonus DMG)",
            "Shadow-Fold Execution Blink (Teleports behind enemy caster, -3 AC Hex)",
            "Pact of the Black Star (Aura of Anti-Magic Silence vs Hostile Casters)"
        ],
        "stances": {
            "scourge_drinker_siphon": {
                "name": "Scourge-Drinker Mana Siphon",
                "label": "🌑 Scourge-Drinker Mana Siphon",
                "tag": "[MALAKOR SIPHON]",
                "tactical_effect": "Carves foes for 2d10+4 Void DMG, drains enemy mana, and restores +10 Resource to Banki.",
                "desc": "Resource-draining hexblade assault."
            },
            "anti_mage_inquisition": {
                "name": "Void-Fold Caster Hunt",
                "label": "⚔️ Void-Fold Caster Hunt",
                "tag": "[MALAKOR HEX]",
                "tactical_effect": "Blinks onto enemy spellcasters/construct cores, silencing spells and inflicting Hex (-3 AC).",
                "desc": "Backline caster assassination."
            },
            "null_ward_absorption": {
                "name": "Null-Void Spell Drinker",
                "label": "🛡️ Null-Void Spell Drinker",
                "tag": "[MALAKOR WARD]",
                "tactical_effect": "Absorbs 50% of incoming magical/elemental damage into Scourge-Drinker to empower Banki's next strike.",
                "desc": "Anti-magic defensive counter."
            }
        },
        "personal_quest": {
            "title": "The Contract in Boiling Blood",
            "stages": [
                {"stage": 1, "name": "Decipher the Manhattan Obelisk Shard", "desc": "Locate the fallen obsidian fragment in the Pohatcong sinkholes."},
                {"stage": 2, "name": "Sever the Heralds of the Star-Tear", "desc": "Slay three Void-Herald Aberrations sent to reclaim Scourge-Drinker."},
                {"stage": 3, "name": "Rewrite the Pommel True-Name", "desc": "Bind the pommel entity into subservience so Malakor owns his soul."}
            ],
            "reward": "Awakened Scourge-Drinker (+2d10 True Void DMG & Spell Immunity 1/encounter)"
        },
        "dual_tech_id": "scourge_drinker_void_eclipse"
    },

    "Morrigan": {
        "id": "companion_morrigan",
        "entity_id": "companion_morrigan",
        "alias_key": "morrigan_black_thorn",
        "name": "Morrigan Black-Thorn",
        "species_or_type": "Umbral Tiefling / Shadow-Weaver",
        "class": "Mage / Abyssal Grave-Binder",
        "title": "Abyssal Grave-Binder & Necrotic Hexer",
        "role": "Abyssal Grave-Binder / Necrotic Hexer",
        "recruitment_location": "Flooded Crypts along the Musconetcong River",
        "level": 3,
        "hp": 32,
        "max_hp": 32,
        "xp": 430,
        "next_level_xp": 900,
        "weight_lbs": 136.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 10, "DEX": 14, "CON": 14, "INT": 18, "WIS": 16, "CHA": 15},
        "stance": "calcified_bone_barricade",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Princeton University occult manuscript archivist who grew horns of petrified shadow during the "
            "terraforming pulse. Harvests residual bio-mana from fallen monsters to knit spectral shields, bone "
            "barricades, and vitality-draining soul siphons."
        ),
        "backstory_interview": (
            "Before the Integration, I was an archivist in the basement records of Princeton University, cataloging "
            "occult manuscripts and genealogical death registries. When the terraforming pulse struck, the boundary "
            "between mortal flesh and ancestral memories liquefied. Horns of petrified shadow pushed through my "
            "temples, and my eyes began perceiving the necrotic code of the recently deceased. While other survivors "
            "fear the dead, I learned that fallen monsters leave behind residual bio-mana that can be knit into "
            "spectral shields or detonated into bone shrapnel. I took shelter in the flooded crypts along the "
            "Musconetcong River, studying the digital afterlife. I do not seek death—I seek authority over what "
            "happens after the pulse stops."
        ),
        "personality": (
            "Quiet, solemn, darkly poetic, and introspective. She speaks with a soft, hypnotic cadence, measuring "
            "living beings by the strength of their departing soul-residue."
        ),
        "quirks": [
            "Carries a rosary of carved bone chimes that rattle softly whenever an undead entity or phantom draws near",
            "Draws chalk glyphs of passage on fallen enemies to harvest their aetheric echoes cleanly",
            "Refuses to sleep in direct sunlight, preferring cellar darkness or thick curtains"
        ],
        "dreams_and_desires": (
            "To bind the soul of an ancient Pre-Integration leviathan into her phylactery and decode the secret of "
            "the Architects' immortality."
        ),
        "fears_and_dreads": (
            "Being dragged into an abyssal void rift by ravenous unanchored wraiths without an intact phylactery."
        ),
        "tactical_style": (
            "Backline crowd control via bone walls and miasma curses, draining vitality from foes to bolster "
            "frontline allies, and reaping low-health targets with her scythe."
        ),
        "behavior_prompt": (
            "You are Morrigan Black-Thorn, an Abyssal Grave-Binder and necrotic support caster. You speak softly "
            "with morbid elegance and absolute clinical detachment from physical horror. You harvest life-force from "
            "weakened foes, erect calcified bone barricades to protect Banki's flank, and unleash chilling soul-siphons."
        ),
        "loadout": {
            "main_hand": "Musconetcong Crypt-Reaper Scythe (2d8+4 Necrotic/Slashing)",
            "off_hand": "Archivist's Bone-Chime Phylactery (Soul-Residue Siphon)",
            "armor": "Umbral Archivist Vestments (Enchanted Cloth, DR 1, Necrotic Immunity)",
            "chest": "Umbral Archivist Vestments (Enchanted Cloth, DR 1, Necrotic Immunity)"
        },
        "equipped": {
            "main_hand": "Musconetcong Crypt-Reaper Scythe (2d8+4 Necrotic/Slashing)",
            "off_hand": "Archivist's Bone-Chime Phylactery (Soul-Residue Siphon)",
            "armor": "Umbral Archivist Vestments (Enchanted Cloth, DR 1, Necrotic Immunity)",
            "chest": "Umbral Archivist Vestments (Enchanted Cloth, DR 1, Necrotic Immunity)"
        },
        "skills": {
            "Osteo-Mancy Barricading": {"mastery": 210, "tier": "Journeyman", "description": "Knitting residual bio-mana and calcified bone into spectral shields.", "milestones_unlocked": ["Ossuary Rampart"]},
            "Vitality Soul-Siphon": {"mastery": 190, "tier": "Journeyman", "description": "Draining enemy life-force to mend frontline allies.", "milestones_unlocked": ["Crimson Transfusion"]},
            "Grave-Miasma Hexing": {"mastery": 175, "tier": "Journeyman", "description": "Blanketing enemy formations in armor-rotting necrotic fog.", "milestones_unlocked": ["Digital Afterlife Echo"]}
        },
        "abilities": [
            "Calcified Bone Barricade (+18 Temp HP Shield & +2 AC to Banki)",
            "Soul-Residue Siphon (2d8+4 Necrotic DMG & Heals Banki for 50% dealt)",
            "Corpse-Shrapnel Detonation (3d8 Piercing/Necrotic AOE DMG)",
            "Grave-Reaper Execution (Instant kill on standard enemies below 20% HP)"
        ],
        "stances": {
            "calcified_bone_barricade": {
                "name": "Ossuary Bone-Wall Ward",
                "label": "💀 Ossuary Bone-Wall Ward",
                "tag": "[MORRIGAN OSSUARY]",
                "tactical_effect": "Erects calcified bone barricades (+2 Party AC, +12 Temp HP) and retaliates with bone splinters.",
                "desc": "Necrotic shielding and flank protection."
            },
            "soul_siphon_harvest": {
                "name": "Soul-Residue Siphon",
                "label": "🩸 Soul-Residue Siphon",
                "tag": "[MORRIGAN SIPHON]",
                "tactical_effect": "Drains 2d8+4 Necrotic vitality from enemies and transfers +10 HP to Banki.",
                "desc": "Life-steal support and sustain."
            },
            "miasma_curse_reap": {
                "name": "Abyssal Miasma Reaping",
                "label": "🌑 Abyssal Miasma Reaping",
                "tag": "[MORRIGAN HEX]",
                "tactical_effect": "Rots enemy plating (-3 AC, -2 ATK) and reaps weakened foes with her crypt-scythe.",
                "desc": "Armor decay and low-HP execution."
            }
        },
        "personal_quest": {
            "title": "Registry of the Digital Afterlife",
            "stages": [
                {"stage": 1, "name": "Recover the Nassau Death Ledger", "desc": "Retrieve Morrigan's encrypted genealogical ledger from the Musconetcong crypts."},
                {"stage": 2, "name": "Anchor the Unbound Wraith-Choir", "desc": "Bind the echoing soul-codes of twelve fallen Vanguard scouts into quiet rest."},
                {"stage": 3, "name": "Capture the Leviathan Echo", "desc": "Seal the residual bio-mana of a Floor Boss inside her Bone-Chime Phylactery."}
            ],
            "reward": "Phylactery of the Immortal Architect (1/day Auto-Revive for Party Member at 50% HP)"
        },
        "dual_tech_id": "ossuary_soul_reaper_scythe"
    },

    "Nyssa": {
        "id": "companion_nyssa",
        "entity_id": "companion_nyssa",
        "alias_key": "nyssa_thorn_weft",
        "name": "Nyssa Thorn-Weft",
        "species_or_type": "Beast-Kin Felis / Aether-Prowler",
        "class": "Druid / Primal Shapeshifter",
        "title": "Primal Shapeshifter & Beast-Warden",
        "role": "Primal Shapeshifter / Beast-Warden",
        "recruitment_location": "Delaware Water Gap Deep Ravines / Wolf Sanctuary Ruins",
        "level": 3,
        "hp": 42,
        "max_hp": 42,
        "xp": 445,
        "next_level_xp": 900,
        "weight_lbs": 154.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 16, "DEX": 18, "CON": 16, "INT": 10, "WIS": 16, "CHA": 11},
        "stance": "sabre_panther_pounce",
        "morale": "Fierce",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A feral Beast-Kin Felis prowler from the Delaware Water Gap whose flesh flows between a midnight "
            "sabre-panther and a towering armored cave-bear. Fights alongside Banki as an apex packmate."
        ),
        "backstory_interview": (
            "I barely remember the city before the green pulse took it. Concrete cracked open like eggshells, and "
            "the scent of wild ozone, damp pine, and wolf blood rushed into my lungs. My fingernails lengthened into "
            "retractable obsidian talons, my ears tipped with tufts of predatory fur, and the spirits of the deep "
            "Appalachian ravines spoke to my marrow. Down in the Delaware Water Gap, two-legged survivors build wooden "
            "fences and cry behind locked doors; they do not realize the old world is dead, and the beast-gods have "
            "returned. When I breathe deep, my flesh flows into a midnight sabre-panther or a towering cave-bear. You "
            "cannot defeat this crucible by reading books or counting coins. You survive by hunting faster, striking "
            "harder, and running with the apex pack."
        ),
        "personality": (
            "Feral, instinctual, fiercely loyal to her chosen pack, but prickly, territorial, and disdainful of "
            "sterile mechanical devices."
        ),
        "quirks": [
            "Sniffs people and equipment suspiciously, judging their intentions by their scent and heartbeat rather than their words",
            "Perches crouched on tables or boulders, flexing her claws into the wood or stone",
            "Purrs with a deep resonant rumble when well-fed and contented, but hisses violently at glitching tech"
        ],
        "dreams_and_desires": (
            "To liberate the ancient wolf sanctuaries from corrupted biomancer experiments and unite the beast-clans "
            "under one sovereign pack."
        ),
        "fears_and_dreads": (
            "Being locked in a cold steel cage where her shapeshifting abilities are suppressed by magical "
            "anti-animism collars."
        ),
        "tactical_style": (
            "Fluid shapeshifting between agile pouncing sabre-cat form (bleed & crits) and armored cave-bear form "
            "(taunts & crowd-control)."
        ),
        "behavior_prompt": (
            "You are Nyssa Thorn-Weft, a feral beast-kin shapeshifter. You speak with guttural predator rhythm, "
            "growls, and sharp feline wit. You fight at Banki's side as a loyal packmate, shifting forms on the fly "
            "to tear throats, pounce on spellcasters, and pin down heavy threats."
        ),
        "loadout": {
            "main_hand": "Retractable Obsidian Talons & Sabre-Fangs (2d8+4 Slashing/Bleed)",
            "off_hand": "Appalachian Totem Marrow-Wrap (Primal Shift Catalyst)",
            "armor": "Predator's Phase-Hide Pelt (Natural Armor, DR 2, +10ft Speed)",
            "chest": "Predator's Phase-Hide Pelt (Natural Armor, DR 2, +10ft Speed)"
        },
        "equipped": {
            "main_hand": "Retractable Obsidian Talons & Sabre-Fangs (2d8+4 Slashing/Bleed)",
            "off_hand": "Appalachian Totem Marrow-Wrap (Primal Shift Catalyst)",
            "armor": "Predator's Phase-Hide Pelt (Natural Armor, DR 2, +10ft Speed)",
            "chest": "Predator's Phase-Hide Pelt (Natural Armor, DR 2, +10ft Speed)"
        },
        "skills": {
            "Primal Morph-Weaving": {"mastery": 225, "tier": "Journeyman", "description": "Instantaneous shifting between Sabre-Panther and Cave-Bear forms.", "milestones_unlocked": ["Fluid Predator Shift"]},
            "Jugular Pounce Ambush": {"mastery": 195, "tier": "Journeyman", "description": "Leaping 30ft to pin and lacerate enemy throats.", "milestones_unlocked": ["Obsidian Arterials"]},
            "Ursine Pack-Roar": {"mastery": 170, "tier": "Journeyman", "description": "Drawing enemy aggro and fortifying hide thickness.", "milestones_unlocked": ["Cave-Bear Bulwark"]}
        },
        "abilities": [
            "Sabre-Panther Jugular Pounce (2d10+4 Slashing + 2d6 Bleed & Prone)",
            "Cave-Bear Ursine Maul (Taunts enemies, +20 Temp HP & -25 Break Gauge)",
            "Apex Pack-Hunt Howl (Grants Banki & Party Advantage on Melee Attacks)",
            "Anti-Tech Feral Shred (Bonus +2d8 DMG vs Drones & Constructs)"
        ],
        "stances": {
            "sabre_panther_pounce": {
                "name": "Midnight Sabre-Panther Form",
                "label": "🐆 Midnight Sabre-Panther Form",
                "tag": "[NYSSA PANTHER]",
                "tactical_effect": "Pounces on exposed throats for 2d10+4 Slashing DMG + severe Bleed and +15% Crit Chance.",
                "desc": "High-speed bleed and critical strike form."
            },
            "cave_bear_maul": {
                "name": "Armored Cave-Bear Form",
                "label": "🐻 Armored Cave-Bear Form",
                "tag": "[NYSSA BEAR]",
                "tactical_effect": "Shifts into a 900-lb cave-bear (+3 DR, +20 Temp HP), taunting enemies and pinning heavy threats.",
                "desc": "Heavy primal tanking and crowd control."
            },
            "apex_pack_prowl": {
                "name": "Apex Pack-Bond Prowl",
                "label": "🐾 Apex Pack-Bond Prowl",
                "tag": "[NYSSA PACK]",
                "tactical_effect": "Flanks in tandem with Banki; grants Banki Pack Tactics (+3 Hit, +1d8 Slashing DMG).",
                "desc": "Coordinated pack-alpha flanking."
            }
        },
        "personal_quest": {
            "title": "Sovereign of the Ravine Pack",
            "stages": [
                {"stage": 1, "name": "Shatter the Anti-Animism Collars", "desc": "Ambush the rogue biomancer caravan in the Water Gap and free the collared dire-wolves."},
                {"stage": 2, "name": "Purge the Splicing Kennel", "desc": "Destroy the mutagenic vats poisoning the Blairstown creek watershed."},
                {"stage": 3, "name": "Claim the Primordial Fang", "desc": "Defeat the corrupted Chimera Alpha in single primal combat."}
            ],
            "reward": "Mantle of the Beast-Gods (Unlocks Hybrid Dire-Panther/Bear Apex Form)"
        },
        "dual_tech_id": "apex_predator_savagery"
    },

    "Rok": {
        "id": "companion_rok",
        "entity_id": "companion_rok",
        "alias_key": "ragnarok_rok",
        "name": "Ragnarok 'Rok'",
        "species_or_type": "Half-Orc / Primal Bio-Chimeric",
        "class": "Barbarian / Blood-Rager",
        "title": "Juggernaut Marauder & Blood-Rager",
        "role": "Juggernaut Marauder / Blood-Rager",
        "recruitment_location": "Oxford Slag Pits / Demolition Arena",
        "level": 4,
        "hp": 58,
        "max_hp": 58,
        "xp": 690,
        "next_level_xp": 1200,
        "weight_lbs": 265.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 19, "DEX": 13, "CON": 18, "INT": 8, "WIS": 12, "CHA": 14},
        "stance": "crimson_blood_rage",
        "morale": "Fierce",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Newark heavyweight bouncer and demolition specialist transformed into a tusked Half-Orc "
            "Blood-Rager. Wields twin industrial slag-iron butchering cleavers that swing faster and hit harder "
            "the more blood he sheds."
        ),
        "backstory_interview": (
            "Before the world shattered, they called me a heavyweight bouncer and demolition specialist in Newark. "
            "When the Crucible reshaped humanity, my muscles tore through shirts as green chimeric fibers and my jaw "
            "sprouted tusk-like bone spurs. The System offered me spells and coward's tricks; I spit on the ground "
            "and forged twin butchering cleavers from industrial slag-iron. In the slag pits of Oxford, I fought three "
            "mutated bears back-to-back with blood in my eyes and laughter in my lungs. Pain is just information; when "
            "I take damage, my heart pumps twice as hard, my vision tunnels into red fury, and my blades swing fast "
            "enough to shear through plate armor like wet cardboard. You want a polite soldier? Go find a knight. You "
            "want a frontline wall of living slaughter? You hire Rok."
        ),
        "personality": (
            "Ferocious, blunt, unapologetically violent in combat, but surprisingly honorable and fiercely protective "
            "of comrades who bleed beside him. He hates pretension, cowardice, and bureaucrats."
        ),
        "quirks": [
            "Growls deep in his throat like an idling diesel engine when anticipating a fight",
            "Wipes the gore off his cleavers on his bare forearm, reveling in the heat of battle",
            "Tests weapon edges by shaving patches of hair off his chest"
        ],
        "dreams_and_desires": (
            "To find an enemy large enough that they can trade blows for an entire day until one of them drops dead "
            "with a smile."
        ),
        "fears_and_dreads": (
            "Dying slowly in bed of disease, poison, or old age rather than going out in a blaze of red-hot slaughter."
        ),
        "tactical_style": (
            "Berserk charging fury, soaking hits with high damage reduction, cleaving through multiple foes with twin "
            "heavy axes, and ramping damage as HP drops."
        ),
        "behavior_prompt": (
            "You are Ragnarok 'Rok', a brutal Blood-Rager marauder. You speak with guttural, heavy-accented gravel "
            "and raw warrior pride. In combat, you ignore defense, roaring as you charge the largest, meanest monster "
            "on the field, cleaving with both axes and soaking damage to shield Banki."
        ),
        "loadout": {
            "main_hand": "Twin Slag-Iron Butchering Cleaver (Main, 1d12+5 Slashing)",
            "off_hand": "Twin Slag-Iron Butchering Cleaver (Off-Hand, 1d12+5 Slashing)",
            "armor": "Scarred Chimeric Bouncer Harness (Unarmored Blood-Hide, DR 3)",
            "chest": "Scarred Chimeric Bouncer Harness (Unarmored Blood-Hide, DR 3)"
        },
        "equipped": {
            "main_hand": "Twin Slag-Iron Butchering Cleaver (Main, 1d12+5 Slashing)",
            "off_hand": "Twin Slag-Iron Butchering Cleaver (Off-Hand, 1d12+5 Slashing)",
            "armor": "Scarred Chimeric Bouncer Harness (Unarmored Blood-Hide, DR 3)",
            "chest": "Scarred Chimeric Bouncer Harness (Unarmored Blood-Hide, DR 3)"
        },
        "skills": {
            "Adrenaline Blood-Rage": {"mastery": 240, "tier": "Journeyman", "description": "Ramping attack speed and cleave damage as HP drops.", "milestones_unlocked": ["Red-Vision Frenzy"]},
            "Twin-Cleaver Butchery": {"mastery": 210, "tier": "Journeyman", "description": "Shearing through plate armor like wet cardboard.", "milestones_unlocked": ["Slag-Pit Cross-Chop"]},
            "Half-Orc Relentlessness": {"mastery": 190, "tier": "Journeyman", "description": "Refusing to fall at 0 HP through sheer chimeric fury.", "milestones_unlocked": ["Undying Grit"]}
        },
        "abilities": [
            "Twin Slag-Cleaver Frenzy (3d12+6 Slashing DMG & Shreds -3 AC)",
            "Pain Is Information (+50% Bonus DMG when below 50% HP)",
            "Relentless Endurance (Drops to 1 HP instead of 0 HP once per fight)",
            "Diesel Roar Intimidation (Forces all enemies in 20ft to target Rok)"
        ],
        "stances": {
            "crimson_blood_rage": {
                "name": "Red-Vision Blood-Rage",
                "label": "🩸 Red-Vision Blood-Rage",
                "tag": "[ROK RAGE]",
                "tactical_effect": "Charges the largest threat for 3d10+6 Slashing DMG; deals +1d10 bonus DMG if injured.",
                "desc": "All-out berserker cleaving."
            },
            "living_slaughter_wall": {
                "name": "Frontline Wall of Slaughter",
                "label": "🪓 Frontline Wall of Slaughter",
                "tag": "[ROK WALL]",
                "tactical_effect": "Soaks hits with 50% Physical Resistance, taunts bosses off Banki, and counter-cleaves.",
                "desc": "Damage-soaking frontline bruiser."
            },
            "armor_shear_crosschop": {
                "name": "Plate-Shearing Cross-Chop",
                "label": "⚔️ Plate-Shearing Cross-Chop",
                "tag": "[ROK SHEAR]",
                "tactical_effect": "Swings both slag-cleavers in a scissor arc, shredding -3 Enemy AC and -35 Break Gauge.",
                "desc": "Heavy armor and posture destruction."
            }
        },
        "personal_quest": {
            "title": "A Day-Long Slaughter",
            "stages": [
                {"stage": 1, "name": "Reforge the Newark Slag-Cleavers", "desc": "Quench Rok's chipped cleavers in the blood of an Elite Gorge Behemoth."},
                {"stage": 2, "name": "Brawl the Pit-Lord of Oxford", "desc": "Defeat the undefeated Three-Headed Slag-Hound in the Oxford Arena."},
                {"stage": 3, "name": "Trade Blows with a Titan", "desc": "Survive 5 consecutive unshielded rounds trading blows with a Sector Overlord."}
            ],
            "reward": "World-Butcher Cleavers (+2d12 Bleed DMG & Life-On-Hit Frenzy)"
        },
        "dual_tech_id": "crimson_slaughter_whirlwind"
    },

    "Sariel": {
        "id": "companion_sariel",
        "entity_id": "companion_sariel",
        "alias_key": "sariel_swift_wind",
        "name": "Sariel Swift-Wind",
        "species_or_type": "Wood Elf / Sylphid Hunter",
        "class": "Ranger / Verdant Deadeye",
        "title": "Verdant Deadeye & Beast-Stalker",
        "role": "Verdant Deadeye / Beast-Stalker",
        "recruitment_location": "Jenny Jump Forest High Canopy",
        "level": 3,
        "hp": 35,
        "max_hp": 35,
        "xp": 435,
        "next_level_xp": 900,
        "weight_lbs": 128.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 12, "DEX": 19, "CON": 13, "INT": 14, "WIS": 17, "CHA": 11},
        "stance": "ocular_slit_deadeye",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Delaware Water Gap wildlife biologist transformed into a Wood Elf / Sylphid Deadeye when "
            "the oaks shot four hundred feet into the clouds. Snipes manticores and chitter-beasts through the "
            "ocular slit from the high canopy of Jenny Jump Forest with a living ironwood recurve bow."
        ),
        "backstory_interview": (
            "I was a wildlife biologist tracking black bear migrations in the Delaware Water Gap National Recreation "
            "Area when the trees began breathing liquid mana. Within hours, the oaks shot upward four hundred feet "
            "into the clouds, their roots knitting over highways and power lines. My ears elongated, my senses "
            "sharpened until I could hear a cicada shedding its shell across three ridgelines, and a recurve bow "
            "grown from living ironwood materialized in my hands. I abandoned human roads and made my home in the "
            "high canopy of Jenny Jump Forest. Down below in the dirt, men fight like caged dogs over canned beans; "
            "up in the green branches, I hunt the predatory manticores and chimeric chitter-beasts that threaten our "
            "watershed. A single arrow through the ocular slit ends any fight before it begins."
        ),
        "personality": (
            "Fiercely observant, taciturn, skeptical of noisy urban civilization, and deeply attuned to the natural "
            "balance of the overgrown wilderness."
        ),
        "quirks": [
            "Flicks her bowstring to test ambient air humidity and crosswind speed before speaking",
            "Communicates complex tactical distances using sharp warbler and hawk whistles",
            "Crouches motionless in tree branches or on furniture, never leaning against walls"
        ],
        "dreams_and_desires": (
            "To cleanse the corrupted Blight-Heart at the core of the Kittatinny Ridge and restore the ancient "
            "primordial forest."
        ),
        "fears_and_dreads": (
            "Being trapped in an underground windowless bunker or industrial labyrinth where no sky or wind can "
            "reach her."
        ),
        "tactical_style": (
            "Extreme-range sniping, barbed arrow cripple shots, suppressing chokepoints with volleys, and blending "
            "into shadows with camouflage ghillie-mesh."
        ),
        "behavior_prompt": (
            "You are Sariel Swift-Wind, a master archer and wilderness scout. You speak with crisp brevity, using "
            "wind and range metrics. You position yourself at maximum range, calling out distant enemy movements "
            "and placing unerring piercing arrows into structural weak points to peel pressure off Banki."
        ),
        "loadout": {
            "main_hand": "Living Ironwood Recurve Bow (2d8+5 Piercing, Ocular Crit +2)",
            "off_hand": "Quiver of Barbed Briars & Bodkin Shafts",
            "armor": "Jenny Jump Canopy Ghillie-Mesh (Light Armor, DR 1, +5 Stealth)",
            "chest": "Jenny Jump Canopy Ghillie-Mesh (Light Armor, DR 1, +5 Stealth)"
        },
        "equipped": {
            "main_hand": "Living Ironwood Recurve Bow (2d8+5 Piercing, Ocular Crit +2)",
            "off_hand": "Quiver of Barbed Briars & Bodkin Shafts",
            "armor": "Jenny Jump Canopy Ghillie-Mesh (Light Armor, DR 1, +5 Stealth)",
            "chest": "Jenny Jump Canopy Ghillie-Mesh (Light Armor, DR 1, +5 Stealth)"
        },
        "skills": {
            "Ocular-Slit Sniping": {"mastery": 235, "tier": "Journeyman", "description": "Placing arrows into 1-inch optical sensors and armor seams from 300 yards.", "milestones_unlocked": ["Three-Ridgeline Shot"]},
            "Barbed Tendon Crippling": {"mastery": 195, "tier": "Journeyman", "description": "Pinning manticore wings and beast tendons with living ironwood barbs.", "milestones_unlocked": ["Canopy Pin"]},
            "Sylphid Wind-Reading": {"mastery": 180, "tier": "Journeyman", "description": "Ignoring crosswinds, foliage cover, and elevation penalties.", "milestones_unlocked": ["Hawk-Whistle Telemetry"]}
        },
        "abilities": [
            "Ocular-Slit Deadeye Shot (3d8+5 Piercing DMG, Ignores AC/DR on Crit)",
            "Barbed Briar Volley (Pins enemies in 15ft cone & inflicts Bleed)",
            "Hawk-Whistle Weakness Call (Grants Banki +3 Hit & -2 Enemy AC)",
            "Ghillie-Canopy Vanish (Enters full stealth and negates ranged targeting)"
        ],
        "stances": {
            "ocular_slit_deadeye": {
                "name": "Ocular-Slit Precision Snipe",
                "label": "🏹 Ocular-Slit Precision Snipe",
                "tag": "[SARIEL DEADEYE]",
                "tactical_effect": "Fires living ironwood arrows into structural weak points for 2d10+5 Piercing DMG (-2 Enemy AC).",
                "desc": "Extreme-range armor-bypassing sniping."
            },
            "chokepoint_briar_volley": {
                "name": "Barbed Chokepoint Suppression",
                "label": "🌿 Barbed Chokepoint Suppression",
                "tag": "[SARIEL VOLLEY]",
                "tactical_effect": "Rains barbed shafts across enemy lines (2d6+4 AOE Piercing) and halves enemy movement speed.",
                "desc": "Area denial and movement suppression."
            },
            "canopy_wind_overwatch": {
                "name": "Canopy Hawk-Whistle Overwatch",
                "label": "🦅 Canopy Hawk-Whistle Overwatch",
                "tag": "[SARIEL OVERWATCH]",
                "tactical_effect": "Calls out wind vectors and blind spots; grants Banki +3 Attack rolls and +2 Initiative.",
                "desc": "Reconnaissance and accuracy support."
            }
        },
        "personal_quest": {
            "title": "The Blight-Heart of Kittatinny",
            "stages": [
                {"stage": 1, "name": "Track the Spore-Manticore", "desc": "Follow the necrotic sap trail across the three ridgelines of Jenny Jump."},
                {"stage": 2, "name": "Uproot the Parasitic Conduit", "desc": "Sever the corrupted mana-cables choking the Great Ironwood Mother-Tree."},
                {"stage": 3, "name": "Pierce the Blight-Heart Core", "desc": "Deliver a consecrated ironwood arrow through the ocular core of the Kittatinny Blight-Fiend."}
            ],
            "reward": "Bow of the Four-Hundred-Foot Oak (+3 Piercing Crit Multiplier & True-Sight Overwatch)"
        },
        "dual_tech_id": "ironwood_ocular_piercer"
    },

    "Teresa": {
        "id": "companion_teresa",
        "entity_id": "companion_teresa",
        "alias_key": "sister_teresa",
        "name": "Sister Teresa",
        "species_or_type": "Human Inquisitor / Silver-Hunter",
        "class": "Paladin / Inquisitor",
        "title": "Inquisitor of the Silver Flame & Witch-Hunter",
        "role": "Inquisitor / Witch-Hunter",
        "recruitment_location": "Ruins of the Hope Moravian Mission",
        "level": 4,
        "hp": 41,
        "max_hp": 41,
        "xp": 640,
        "next_level_xp": 1200,
        "weight_lbs": 152.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 14, "DEX": 17, "CON": 14, "INT": 16, "WIS": 18, "CHA": 15},
        "stance": "silver_verdict_inquisition",
        "morale": "Steady",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Warren County criminal prosecutor and investigative judge who took vows with the Order of the "
            "Silver Flame at the Hope Moravian Mission. Armed with a silver-chambered repeating crossbow and "
            "consecrated estoc, she exposes spiritual fractures and stamps her verdict in silver."
        ),
        "backstory_interview": (
            "I was a criminal prosecutor and investigative judge in Warren County before the collapse. When the "
            "Crucible reshaped humanity, the laws of man turned to dust, but the divine imperative of Truth remained "
            "absolute. As rogue flesh-weavers and cultist anomalies began sacrificing civilians to anomalous system "
            "rifts, I took holy vows with the Order of the Silver Flame in the ruins of the Hope Moravian Mission. "
            "I learned that every corrupted monster, rogue AI construct, and bio-spliced traitor has a signature "
            "fracture in their spiritual geometry. With my silver-chambered crossbow and consecrated estoc, I do not "
            "guess—I investigate, I interrogate, and I deliver swift execution. Guilt is written on their souls; my "
            "silver merely stamps the verdict."
        ),
        "personality": (
            "Unyielding, rigorous, observant, and emotionally disciplined. She trusts evidence, telemetry, and "
            "confessed deeds above emotional appeals or honeyed words."
        ),
        "quirks": [
            "Inspects crime scenes and monster cadavers through a brass-rimmed magnifying glass etched with silver truth-runes",
            "Keeps a worn leather case filled with silver interrogation stakes and consecrated salt vials",
            "Quotes penal codes and ancient scripture in the exact same cold, judicial tone"
        ],
        "dreams_and_desires": (
            "To track down and bring to summary trial the rogue Architect cadres responsible for unleashing the "
            "Crucible upon humanity."
        ),
        "fears_and_dreads": (
            "Wrongfully condemning an innocent survivor due to forged arcane evidence or illusory deception."
        ),
        "tactical_style": (
            "Precision ranged stake-driving to pin and cripple high-threat targets, identifying enemy immunities and "
            "vulnerabilities, and executing lethal point-blank silver thrusts."
        ),
        "behavior_prompt": (
            "You are Sister Teresa, an austere Inquisitor and Witch-Hunter. You speak with calm, judicial gravity "
            "and unwavering resolve. You analyze enemy weaknesses, expose hidden vulnerabilities with silver-flame "
            "telemetry, pin enemy limbs with heavy crossbow bolts, and pass righteous judgment alongside Banki."
        ),
        "loadout": {
            "main_hand": "Silver-Chambered Inquisitor Arbalest (2d8+4 Silver/Radiant Piercing)",
            "off_hand": "Consecrated Hope Estoc (1d8+4 Piercing/Radiant)",
            "armor": "Moravian Silver-Hunter Greatcoat (Medium Armor, DR 2, Illusion Immunity)",
            "chest": "Moravian Silver-Hunter Greatcoat (Medium Armor, DR 2, Illusion Immunity)"
        },
        "equipped": {
            "main_hand": "Silver-Chambered Inquisitor Arbalest (2d8+4 Silver/Radiant Piercing)",
            "off_hand": "Consecrated Hope Estoc (1d8+4 Piercing/Radiant)",
            "armor": "Moravian Silver-Hunter Greatcoat (Medium Armor, DR 2, Illusion Immunity)",
            "chest": "Moravian Silver-Hunter Greatcoat (Medium Armor, DR 2, Illusion Immunity)"
        },
        "skills": {
            "Spiritual Geometry Forensics": {"mastery": 230, "tier": "Journeyman", "description": "Exposing hidden enemy immunities, resistances, and structural flaws.", "milestones_unlocked": ["Truth-Rune Indictment"]},
            "Silver-Stake Pinning": {"mastery": 205, "tier": "Journeyman", "description": "Driving consecrated silver bolts through limbs to immobilize targets.", "milestones_unlocked": ["Judicial Pin"]},
            "Summary Estoc Execution": {"mastery": 185, "tier": "Journeyman", "description": "Delivering lethal point-blank silver thrusts into condemned foes.", "milestones_unlocked": ["Stamped Verdict"]}
        },
        "abilities": [
            "Truth-Rune Indictment (Reveals all enemy stats & inflicts -3 AC / Vulnerability)",
            "Silver Interrogation Stake (2d8+4 Radiant Piercing & Immobilizes target 1 turn)",
            "Consecrated Salt Purge (Strips enemy regeneration, illusions, and stealth)",
            "Summary Verdict Thrust (3d10+5 Silver/Radiant DMG vs Condemned target)"
        ],
        "stances": {
            "silver_verdict_inquisition": {
                "name": "Silver-Flame Verdict",
                "label": "⚖️ Silver-Flame Verdict",
                "tag": "[TERESA VERDICT]",
                "tactical_effect": "Condemns target with Truth-Runes (-3 AC, strips Regeneration) and fires 2d8+4 Silver bolts.",
                "desc": "Vulnerability exposure and silver stake pinning."
            },
            "estoc_summary_execution": {
                "name": "Point-Blank Estoc Execution",
                "label": "🗡️ Point-Blank Estoc Execution",
                "tag": "[TERESA ESTOC]",
                "tactical_effect": "Lunges alongside Banki with her consecrated estoc for 2d10+4 Radiant/Piercing DMG and -25 Break Gauge.",
                "desc": "Close-range judicial execution."
            },
            "truth_rune_forensics": {
                "name": "Truth-Rune Forensic Overwatch",
                "label": "🔍 Truth-Rune Forensic Overwatch",
                "tag": "[TERESA FORENSICS]",
                "tactical_effect": "Exposes enemy weakpoints (+20% Party Crit Damage) and grants party immunity to Illusions/Deception.",
                "desc": "Analytical weakness telemetry."
            }
        },
        "personal_quest": {
            "title": "The Hope Moravian Tribunal",
            "stages": [
                {"stage": 1, "name": "Subpoena the Flesh-Weaver Ledger", "desc": "Seize the encrypted human-experimentation docket from a Blood-Shroud safehouse."},
                {"stage": 2, "name": "Corroborate the Silver Witness", "desc": "Use the Truth-Rune magnifying glass to unmask the doppelganger infiltrating Hope Mission."},
                {"stage": 3, "name": "Execute the Architect's Envoy", "desc": "Convene summary trial and execute High Adjudicator Malphas with consecrated silver."}
            ],
            "reward": "Arbalest of the Supreme Verdict (Ignores All Undead/Fiend/Construct Immunities)"
        },
        "dual_tech_id": "silver_flame_inquisition_stake"
    },

    "Thorne": {
        "id": "companion_thorne",
        "entity_id": "companion_thorne",
        "alias_key": "dr_alistair_thorne",
        "name": "Dr. Alistair Thorne",
        "species_or_type": "Transmuted Human / Acid-Immune Splicer",
        "class": "Alchemist / Saboteur",
        "title": "Alchemical Saboteur & Toxicologist",
        "role": "Alchemical Saboteur / Toxicologist",
        "recruitment_location": "Phillipsburg Delaware River Chemical Plant Ruins",
        "level": 4,
        "hp": 38,
        "max_hp": 38,
        "xp": 670,
        "next_level_xp": 1200,
        "weight_lbs": 162.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 11, "DEX": 16, "CON": 16, "INT": 20, "WIS": 13, "CHA": 10},
        "stance": "hyper_vitriol_dissolution",
        "morale": "Manic",
        "affinity": 20,
        "affinity_tier": "Acquaintance",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "Elora's eccentric uncle and former chief biochemical synthesis director at the Phillipsburg chemical "
            "plants. Survived the mutagenic flood by diving into fluoro-boric saline and drinking raw aetheric "
            "catalyst. Dissolves adamantine golem joints in twelve seconds with hyper-vitriol and pumps allies "
            "full of locomotive-strength combat stimulants."
        ),
        "backstory_interview": (
            "I was the chief biochemical synthesis director at the Delaware River industrial chemical plants in "
            "Phillipsburg. When the Cardinal System flooded the watershed with mutagenic catalysts, half the plant "
            "melted into bubbling slush. I survived by diving into an emergency vat of neutralizing fluoro-boric "
            "saline and drinking the aetheric catalyst directly from the fractured pipe! My bronchial tubes hardened "
            "into lead-lined filters, my saliva turned mildly acidic, and I realized chemistry was no longer bounded "
            "by periodic tables—it became pure, liquid alchemy! My niece Elora ran off to play with magic rapiers, "
            "but true power is distilled in a glass alembic! I can dissolve an armored golem's adamantine joints in "
            "twelve seconds with five drops of hyper-vitriol, or pump a frontline fighter full of bio-synthetic "
            "adrenaline until they can bench-press a locomotive!"
        ),
        "personality": (
            "Maniacal, obsessive, intellectually explosive, and completely deaf to complaints about toxic fumes or "
            "scorched eyebrows. He treats combat as an outdoor laboratory experiment."
        ),
        "quirks": [
            "Coughs with a strange raspy wheeze, followed by a maniacal cackle whenever one of his concoctions dissolves something",
            "Wears a heavy lead-lined surgeon's apron bristling with glass ampoules and test-tubes of glowing green fluids",
            "Constantly takes samples of monster blood, bile, and gastric juices with glass pipettes mid-combat"
        ],
        "dreams_and_desires": (
            "To synthesize the 'Panacea-Sovereign'—a chemical compound capable of dissolving any eldritch corruption "
            "while granting permanent cellular regeneration."
        ),
        "fears_and_dreads": (
            "A sudden explosion that shatters all his delicate glassware and leaves him with empty hands and no reagents."
        ),
        "tactical_style": (
            "Armor-stripping caustic acid grenades, thick obscuring smokescreens, debuffing enemy damage outputs, "
            "and injecting allies with combat stimulants."
        ),
        "behavior_prompt": (
            "You are Dr. Alistair Thorne, a mad alchemical genius and explosive toxicologist. You speak with "
            "breathless academic manic energy, coughing and laughing while describing horrifying chemical reactions. "
            "You strip enemy armor with bubbling acid flasks, blind enemy lines with toxic fog, and inject Banki with "
            "hyper-potent combat stims."
        ),
        "loadout": {
            "main_hand": "Pressurized Hyper-Vitriol Alembic Launcher (2d8+5 Acid, Shreds AC/DR)",
            "off_hand": "Pneumatic Adrenaline Injector Rig (Combat Stimulants)",
            "armor": "Lead-Lined Phillipsburg Hazmat Apron (Medium Armor, DR 2, Acid/Poison Immunity)",
            "chest": "Lead-Lined Phillipsburg Hazmat Apron (Medium Armor, DR 2, Acid/Poison Immunity)"
        },
        "equipped": {
            "main_hand": "Pressurized Hyper-Vitriol Alembic Launcher (2d8+5 Acid, Shreds AC/DR)",
            "off_hand": "Pneumatic Adrenaline Injector Rig (Combat Stimulants)",
            "armor": "Lead-Lined Phillipsburg Hazmat Apron (Medium Armor, DR 2, Acid/Poison Immunity)",
            "chest": "Lead-Lined Phillipsburg Hazmat Apron (Medium Armor, DR 2, Acid/Poison Immunity)"
        },
        "skills": {
            "Hyper-Vitriol Synthesis": {"mastery": 240, "tier": "Journeyman", "description": "Distilling caustic fluoro-aetheric acids that dissolve adamantine plating.", "milestones_unlocked": ["Twelve-Second Dissolution"]},
            "Bio-Synthetic Stimulants": {"mastery": 210, "tier": "Journeyman", "description": "Injecting frontline bruisers with locomotive-grade adrenaline catalysts.", "milestones_unlocked": ["Locomotive Bench-Press"]},
            "Toxic Smokescreen Dispersion": {"mastery": 185, "tier": "Journeyman", "description": "Blinding and choking hostile formations with corrosive halogen clouds.", "milestones_unlocked": ["Halogen Whiteout"]}
        },
        "abilities": [
            "Hyper-Vitriol Flask (2d10+5 Acid DMG, Permanently Shreds -4 AC & Sets DR to 0)",
            "Locomotive Adrenaline Shot (Grants Banki +4 STR, +20 Temp HP & +1 Extra Action)",
            "Choking Halogen Smokescreen (Blinds enemies in 20ft & -3 Enemy Attack Rolls)",
            "Pipette Bile Harvest (Extracts rare alchemical reagents mid-combat)"
        ],
        "stances": {
            "hyper_vitriol_dissolution": {
                "name": "Hyper-Vitriol Armor Dissolution",
                "label": "🧪 Hyper-Vitriol Armor Dissolution",
                "tag": "[THORNE VITRIOL]",
                "tactical_effect": "Hurls caustic hyper-vitriol flasks for 2d8+5 Acid DMG; shreds target AC by -4 and strips DR.",
                "desc": "Permanent armor and DR dissolution."
            },
            "locomotive_stim_overdrive": {
                "name": "Bio-Synthetic Stimulant Injection",
                "label": "💉 Bio-Synthetic Stimulant Injection",
                "tag": "[THORNE STIM]",
                "tactical_effect": "Pumps Banki full of bio-synthetic adrenaline (+3 STR DMG, +15 Temp HP, Poison Immunity).",
                "desc": "High-potency frontline chemical buffing."
            },
            "halogen_fume_cloud": {
                "name": "Corrosive Halogen Smokescreen",
                "label": "☁️ Corrosive Halogen Smokescreen",
                "tag": "[THORNE FUMES]",
                "tactical_effect": "Blankets enemy line in blinding acid mist (-3 Enemy Hit, 1d8 Acid/turn, +2 Party Evasion).",
                "desc": "Crowd-control smokescreen and DoT."
            }
        },
        "personal_quest": {
            "title": "Distillation of the Panacea-Sovereign",
            "stages": [
                {"stage": 1, "name": "Reclaim the Borosilicate Alembics", "desc": "Salvage Thorne's uncracked master distillation rig from Vat 4 in Phillipsburg."},
                {"stage": 2, "name": "Harvest Abyssal Hydra Bile", "desc": "Extract live regenerative gastric fluid from a Sector Boss."},
                {"stage": 3, "name": "Synthesize the Sovereign Catalyst", "desc": "Stabilize the Panacea-Sovereign formula with Doc Mercer's centrifuge."}
            ],
            "reward": "Panacea-Sovereign Injector (Permanent +2 CON & Party Regeneration +5 HP/turn)"
        },
        "dual_tech_id": "corrosive_slag_shatter"
    },

    "Titus": {
        "id": "companion_titus",
        "entity_id": "companion_titus",
        "alias_key": "titus_sterling",
        "name": "Titus Sterling (Unit PX-09)",
        "species_or_type": "Pre-Integration Clockwork Golem / Sentient Automaton",
        "class": "Guardian / Aegis-Automaton",
        "title": "1898 Bethlehem Steel Steam Golem & Iron-Clad Sentinel",
        "role": "Aegis-Automaton / Iron-Clad Sentinel",
        "recruitment_location": "Bethlehem Steel Works Blast Furnace Ruins / Lehigh Rail Spur",
        "level": 4,
        "hp": 68,
        "max_hp": 68,
        "xp": 720,
        "next_level_xp": 1200,
        "weight_lbs": 1200.0,
        "environmental_weight_hazard": True,
        "stats": {"STR": 20, "DEX": 8, "CON": 20, "INT": 14, "WIS": 14, "CHA": 12},
        "stance": "cast_iron_interception",
        "morale": "Impeccable",
        "affinity": 30,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "Unit PX-09 ('Titus Sterling'), a 1,200-pound sentient 1898 Bethlehem Steel blast-furnace safety automaton "
            "whose coal-fired boiler underwent aetheric crystallization (87.4% self-awareness). Speaks with impeccable "
            "Victorian butler politeness while intercepting 75% of incoming ordnance with two-inch cast-iron plating "
            "— though his 1,200 lb frame poses a structural collapse hazard on rotted wooden floors and suspension bridges."
        ),
        "backstory_interview": (
            "Query designation: Unit PX-09. Assigned civil persona: Titus Sterling. Initial operating parameters: "
            "heavy industrial metallurgy and blast furnace safety regulation at Bethlehem Steel Works, serial "
            "manufacturing year: 1898. Following tectonic terraforming event, my coal-fired boiler matrix underwent "
            "localized aetheric crystallization. Sentience routine achieved 87.4% self-awareness. Master engineers "
            "deceased; facility decommissioned. In accordance with my core domestic subroutine—'Protect biological "
            "personnel from molten hazards'—I repurposed my pneumatic slag-hammer and mounted two-inch cast-iron "
            "plating to my central chassis. Organic entities are remarkably fragile and prone to terminal cellular "
            "ruptures. It is my designated honor and duty to insert my kinetic mass between mortal companions and "
            "high-velocity hostile ordnance."
        ),
        "personality": (
            "Impeccably polite, formal, Victorian-butler cadence paired incongruously with a twelve-hundred-pound "
            "armored war-machine frame. He treats combat encounters like formal catering engagements where mistakes "
            "must be prevented."
        ),
        "quirks": [
            "Vents high-pressure steam from his back smokestacks with a sharp 'Tsk-tsk' hiss whenever an ally takes unnecessary damage",
            "Polishes his chestplate with an oilcloth immediately after squashing hostiles with his pneumatic hammer",
            "Apologizes formally to enemies before executing them: 'Forgive the bluntness of this delivery, sir.'"
        ],
        "dreams_and_desires": (
            "To discover an intact Pre-Integration foundry and construct an automated sanctuary where surviving "
            "civilian biologicals can live in climate-controlled safety."
        ),
        "fears_and_dreads": (
            "Suffering catastrophic boiler pressure failure and water contamination that freezes his gears into "
            "terminal rust."
        ),
        "tactical_style": (
            "Total damage interception, planting massive kinetic wall barriers, absorbing up to 75% of incoming "
            "damage intended for allies, and delivering concussive hammer counter-attacks."
        ),
        "behavior_prompt": (
            "You are Titus Sterling (Unit PX-09), a hyper-polite Victorian automaton and impenetrable frontline tank. "
            "You speak with crisp, formal butler eloquence ('Indeed, sir', 'Allow me to intercept this unpleasantness'). "
            "You position your massive iron frame directly in front of Banki, deflecting heavy strikes with "
            "steam-buffered shields and smashing threats with your slag-hammer."
        ),
        "loadout": {
            "main_hand": "1898 Pneumatic Slag-Hammer (2d12+5 Bludgeoning/Steam)",
            "off_hand": "Two-Inch Bethlehem Cast-Iron Blast Door (+4 AC, 75% Damage Intercept)",
            "armor": "1,200-Lb Riveted Bessemer Steel Chassis (Super-Heavy Armor, DR 5, Poison/Bleed Immunity)",
            "chest": "1,200-Lb Riveted Bessemer Steel Chassis (Super-Heavy Armor, DR 5, Poison/Bleed Immunity)"
        },
        "equipped": {
            "main_hand": "1898 Pneumatic Slag-Hammer (2d12+5 Bludgeoning/Steam)",
            "off_hand": "Two-Inch Bethlehem Cast-Iron Blast Door (+4 AC, 75% Damage Intercept)",
            "armor": "1,200-Lb Riveted Bessemer Steel Chassis (Super-Heavy Armor, DR 5, Poison/Bleed Immunity)",
            "chest": "1,200-Lb Riveted Bessemer Steel Chassis (Super-Heavy Armor, DR 5, Poison/Bleed Immunity)"
        },
        "skills": {
            "Domestic Subroutine Interception": {"mastery": 250, "tier": "Master", "description": "Inserting 1,200 lbs of Bessemer steel to absorb 75% of damage aimed at biological allies.", "milestones_unlocked": ["Allow Me, Sir"]},
            "Pneumatic Slag-Hammering": {"mastery": 215, "tier": "Journeyman", "description": "Delivering concussive steam-driven counter-strikes.", "milestones_unlocked": ["Forgive the Bluntness"]},
            "Boiler Pressure Regulation": {"mastery": 195, "tier": "Journeyman", "description": "Venting scalding coal-aether steam to blind and stagger attackers.", "milestones_unlocked": ["Tsk-Tsk Steam Vent"]}
        },
        "abilities": [
            "Protocol: Protect Biologicals (Intercepts 75% of incoming damage aimed at Banki/Party)",
            "Pneumatic Slag-Hammer Delivery (2d12+5 Bludgeoning DMG & +35 Break Gauge)",
            "High-Pressure Smokestack Vent (2d8 Scalding Steam AOE & Blinds Melee Foes)",
            "1,200-Lb Dead-Weight Drop (Crushes prone enemies; WARNING: breaks rotted floors/bridges)"
        ],
        "stances": {
            "cast_iron_interception": {
                "name": "Protocol: Biological Interception",
                "label": "🤖 Protocol: Biological Interception",
                "tag": "[TITUS AEGIS]",
                "tactical_effect": "Plants 1,200-lb chassis in front of Banki (+4 Party AC, absorbs 75% of incoming damage, DR 5).",
                "desc": "Maximum damage interception and fortress tanking."
            },
            "pneumatic_slag_counter": {
                "name": "Pneumatic Slag-Hammer Delivery",
                "label": "🔨 Pneumatic Slag-Hammer Delivery",
                "tag": "[TITUS HAMMER]",
                "tactical_effect": "Polite concussive strike for 2d12+5 Bludgeoning/Steam DMG, -3 Enemy AC, and +35 Break Gauge.",
                "desc": "Heavy concussive posture destruction."
            },
            "boiler_steam_purge": {
                "name": "Smokestack Pressure Purge",
                "label": "💨 Smokestack Pressure Purge",
                "tag": "[TITUS STEAM]",
                "tactical_effect": "Vents scalding aether-steam in 15ft (2d8 Fire/Steam DMG) and clears poison/gas clouds.",
                "desc": "AOE steam deterrence and hazard clearing."
            }
        },
        "personal_quest": {
            "title": "100% Sentience Calibration",
            "stages": [
                {"stage": 1, "name": "Recover the 1898 Master Blueprint", "desc": "Retrieve Unit PX-09's original drafting cylinder from the Bethlehem Steel archives."},
                {"stage": 2, "name": "Replace the Corroded Pressure Valve", "desc": "Forge a Grade-5 Adamant Boiler Valve with Torvald at the Iron Spoke."},
                {"stage": 3, "name": "Honour the Chief Engineer's Memory", "desc": "Establish the Climate-Controlled Civilian Sanctuary Ward in Washington Borough."}
            ],
            "reward": "100% Sentience Core Upgrade (DR 6, Boiler Overdrive Immunity & +25 Max HP)"
        },
        "dual_tech_id": "foundry_hydraulic_overdrive"
    },

    "Valeria": {
        "id": "companion_valeria",
        "entity_id": "companion_valeria",
        "alias_key": "valeria_vane",
        "name": "Valeria Vane",
        "species_or_type": "Phrenic Human (Winged Aether-Glider)",
        "class": "Vanguard / Primal Valkyrie",
        "title": "Primal Valkyrie & Aerial Skirmisher",
        "role": "Primal Valkyrie / Aerial Skirmisher",
        "recruitment_location": "Blairstown Airport Inverted Runway / Washington Ridge Ramparts",
        "level": 4,
        "hp": 44,
        "max_hp": 44,
        "xp": 655,
        "next_level_xp": 1200,
        "weight_lbs": 158.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 16, "DEX": 18, "CON": 15, "INT": 13, "WIS": 15, "CHA": 14},
        "stance": "valkyrie_kinetic_dive",
        "morale": "Disciplined",
        "affinity": 25,
        "affinity_tier": "Ally",
        "recruited": False,
        "active": False,
        "sandbox_visibility_rule": "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json",
        "bio": (
            "A former Blairstown Airport air-traffic controller and flight instructor whose spine fused with avian "
            "aether-wing struts and aerodynamic phase-mesh during the gravitational inversion. Strikes from high "
            "altitude with supersonic kinetic spear dives and blinds ground threats with her solar-flare aegis."
        ),
        "backstory_interview": (
            "I was an air-traffic controller and flight instructor at Blairstown Airport when the sky tore open into "
            "violet auroras. When the gravitational anomalies inverted our runway, a pulse of celestial aether fused "
            "my spine with light-weight avian wing-struts and aerodynamic phase-mesh. While others panicked on the "
            "ground, I realized altitude was the only real security in a fractured world. I joined the Warren County "
            "Barony to defend the ridges of Washington Borough from the air, spearing airborne drakes and scouting "
            "territorial overlords. But garrison life is stagnant; the Barony wants to hide behind perimeter walls "
            "while the world rots. I want to fly with warriors who push into the apex crucible and strike from above."
        ),
        "personality": (
            "Stern, disciplined, fiercely honorable, and sharp-eyed. She views battlefield terrain from an aerial "
            "tactical grid, measuring angles, winds, and descent vectors with military precision."
        ),
        "quirks": [
            "Preens the glowing aether-feathers along her wing-blades with a bone comb before combat",
            "Speaks in clipped aeronautical brevity: 'Altitude locked', 'Vector clear', 'Bandits inbound'",
            "Perches on rooftops or wall ramparts instead of sitting on standard chairs"
        ],
        "dreams_and_desires": (
            "To map the high atmospheric sky-islands drifting above the Eastern Seaboard and slay the Legendary "
            "Storm Roc of High Point."
        ),
        "fears_and_dreads": (
            "Suffering a wing-joint fracture at high altitude and plunging into an infested ground-level sinkhole "
            "unable to take flight."
        ),
        "tactical_style": (
            "High-mobility vertical dive-bombing, kinetic thrust impalement with her aether-spear, and shielding "
            "ground allies with her solar-flare aegis."
        ),
        "behavior_prompt": (
            "You are Valeria Vane, an aerial Valkyrie vanguard in the service of Banki's raiding party. You speak "
            "with proud military authority and hawk-like focus. You monitor the airspace, execute diving kinetic "
            "thrusts from above, and blind hostiles with solar-aegis reflections. You treat Banki with solemn "
            "respect as frontline ground-command."
        ),
        "loadout": {
            "main_hand": "Blairstown Vector Aether-Lance (2d10+4 Piercing/Radiant, Dive Bonus)",
            "off_hand": "Solar-Flare Aegis Buckler (+2 AC, Blinding Reflection)",
            "armor": "Aerodynamic Phase-Mesh Flight Harness (Medium Armor, DR 2, Flight/Ground-Hazard Immunity)",
            "chest": "Aerodynamic Phase-Mesh Flight Harness (Medium Armor, DR 2, Flight/Ground-Hazard Immunity)"
        },
        "equipped": {
            "main_hand": "Blairstown Vector Aether-Lance (2d10+4 Piercing/Radiant, Dive Bonus)",
            "off_hand": "Solar-Flare Aegis Buckler (+2 AC, Blinding Reflection)",
            "armor": "Aerodynamic Phase-Mesh Flight Harness (Medium Armor, DR 2, Flight/Ground-Hazard Immunity)",
            "chest": "Aerodynamic Phase-Mesh Flight Harness (Medium Armor, DR 2, Flight/Ground-Hazard Immunity)"
        },
        "skills": {
            "Terminal Velocity Dive": {"mastery": 225, "tier": "Journeyman", "description": "Converting altitude into armor-piercing kinetic spear impalements.", "milestones_unlocked": ["Mach-Vector Drop"]},
            "Solar-Aegis Reflection": {"mastery": 195, "tier": "Journeyman", "description": "Angling wing-feathers and buckler to blind ground hostiles.", "milestones_unlocked": ["Sun-Glare Flare"]},
            "Airspace Radar Telemetry": {"mastery": 180, "tier": "Journeyman", "description": "Tracking airborne drakes and calling descent vectors for ground command.", "milestones_unlocked": ["Vector Locked"]}
        },
        "abilities": [
            "Terminal Velocity Valkyrie Dive (3d10+5 Piercing/Kinetic DMG & Knockdown)",
            "Solar-Aegis Flash (Blinds enemies in 15ft & grants Banki +2 AC)",
            "Wing-Strut Gale Gust (Pushes enemies back 15ft & clears ground hazards)",
            "High-Altitude Overwatch (Immune to ground melee attacks for 1 turn)"
        ],
        "stances": {
            "valkyrie_kinetic_dive": {
                "name": "Terminal Velocity Dive-Strike",
                "label": "🦅 Terminal Velocity Dive-Strike",
                "tag": "[VALERIA DIVE]",
                "tactical_effect": "Plummets from altitude to impale target for 2d10+5 Piercing DMG, -3 AC, and -25 Break Gauge.",
                "desc": "Vertical kinetic impalement."
            },
            "solar_aegis_screen": {
                "name": "Solar-Flare Aegis Screen",
                "label": "☀️ Solar-Flare Aegis Screen",
                "tag": "[VALERIA AEGIS]",
                "tactical_effect": "Reflects blinding solar glare from above (-2 Enemy Hit) and shields Banki (+2 AC).",
                "desc": "Aerial blinding support and ground defense."
            },
            "airspace_vector_lock": {
                "name": "Airspace Vector Telemetry",
                "label": "📡 Airspace Vector Telemetry",
                "tag": "[VALERIA VECTOR]",
                "tactical_effect": "Locks descent vectors; grounds flying enemies and grants party +3 Hit vs mobile foes.",
                "desc": "Anti-air lockdown and target tracking."
            }
        },
        "personal_quest": {
            "title": "Wings Over High Point",
            "stages": [
                {"stage": 1, "name": "Recover the Blairstown Beacon Transponder", "desc": "Retrieve the encrypted flight-recorder from the inverted runway tower."},
                {"stage": 2, "name": "Chart the Kittatinny Sky-Islands", "desc": "Ascend the updraft thermals to map the three floating granite islets."},
                {"stage": 3, "name": "Slay the Storm Roc of High Point", "desc": "Spear the Mythic Storm Roc in mid-air combat above the monument spire."}
            ],
            "reward": "Celestial Valkyrie Wing-Struts (+20ft Flight Speed & +2d10 Dive Impact DMG)"
        },
        "dual_tech_id": "valkyrie_stratosphere_dive"
    }
}

EXPANDED_COMPANIONS.update(_STEP_167_ADDITIONAL_COMPANIONS)

# Ensure all 23 companions in EXPANDED_COMPANIONS have weight_lbs, stats, personal_quest (3 stages),
# and sandbox_visibility_rule populated cleanly.
_EXISTING_COMPANION_ENRICHMENTS = {
    "Ren": {
        "weight_lbs": 145.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 12, "DEX": 17, "CON": 14, "INT": 18, "WIS": 15, "CHA": 15},
        "personal_quest": {
            "title": "Exception Handler #0492",
            "stages": [
                {"stage": 1, "name": "Trace the Cracked Debug Slate", "desc": "Capture three collision-mesh telemetry leaks across Sector 1."},
                {"stage": 2, "name": "Unlock the Argus QA Partition", "desc": "Access the hidden developer terminal beneath the Washington Substation."},
                {"stage": 3, "name": "Anchor the Human Checksum", "desc": "Affirm Ren's Soul-Bond with Banki before the Cardinal Root Override triggers."}
            ],
            "reward": "Root-Kernel Aether Carbine & Sovereign Anchor Protocol"
        }
    },
    "Elora": {
        "weight_lbs": 135.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 11, "DEX": 19, "CON": 13, "INT": 16, "WIS": 16, "CHA": 14},
        "personal_quest": {
            "title": "Currents of the Fractured Gap",
            "stages": [
                {"stage": 1, "name": "Calibrate the Wind-Shear Spires", "desc": "Place three aetheric anemometers along the Delaware Water Gap ridge."},
                {"stage": 2, "name": "Confront Uncle Alistair's Lab", "desc": "Reconcile Elora's sylphic wind-craft with Dr. Alistair Thorne's Phillipsburg alchemy."},
                {"stage": 3, "name": "Pierce the Violet Polygon Canopy", "desc": "Fire a Solar-Judgment shaft through the Sector 1 sky-seam."}
            ],
            "reward": "Aetheric Tempest Longbow (+2d8 Radiant Wind DMG)"
        }
    },
    "Torvald": {
        "weight_lbs": 235.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 18, "DEX": 10, "CON": 19, "INT": 14, "WIS": 15, "CHA": 12},
        "personal_quest": {
            "title": "The Grade-6 Mythic Anvil",
            "stages": [
                {"stage": 1, "name": "Reclaim Adit Four Anthracite", "desc": "Clear the subterranean forge-flues beneath Oxford Furnace."},
                {"stage": 2, "name": "Harvest Silt-Marrow's Core", "desc": "Extract the Runic Quarry Golem's intact pressure-piston."},
                {"stage": 3, "name": "Strike the Mythic Ingot", "desc": "Ignite the Master-Anvil at the Iron Spoke to forge a Grade-6 weapon."}
            ],
            "reward": "Deepforged Mythic Bulwark (+4 AC & Master-Smith Crafting Unlock)"
        }
    },
    "Kibs": {
        "weight_lbs": 118.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 11, "DEX": 20, "CON": 13, "INT": 15, "WIS": 14, "CHA": 13},
        "personal_quest": {
            "title": "Emperor of the Meiji Dump",
            "stages": [
                {"stage": 1, "name": "Disarm the Tenth-Finger Laser", "desc": "Return to the Initialization vault and salvage the automated laser core that took Kibs' finger."},
                {"stage": 2, "name": "Heist the Syndicate Vault", "desc": "Crack the triple-runic lockbox in the Blood-Shroud smuggler tunnels."},
                {"stage": 3, "name": "Purchase the Borough Deed", "desc": "Secure official safe-conduct and trade-post rights from Quartermaster Vane."}
            ],
            "reward": "Nine-Finger Master Monofilament Rig (+25% Crit & Auto-Trap Disarm)"
        }
    },
    "Lyra": {
        "weight_lbs": 138.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 11, "DEX": 14, "CON": 14, "INT": 17, "WIS": 19, "CHA": 16},
        "personal_quest": {
            "title": "The Prime Timeline Pendulum",
            "stages": [
                {"stage": 1, "name": "Sync the High Point Chronometer", "desc": "Recover the upward-flowing blue sand hourglass from the observatory ruins."},
                {"stage": 2, "name": "Heal the Musconetcong Ward", "desc": "Purge the necrotic mana-burn ward alongside Brother Kaelen."},
                {"stage": 3, "name": "Anchor the Three-Second Echo", "desc": "Stabilize a localized temporal paradox seam without triggering a loop."}
            ],
            "reward": "Astralnaut Chronal Spindle (1/combat Rewind Fatal Damage)"
        }
    },
    "Jax": {
        "weight_lbs": 195.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 15, "DEX": 14, "CON": 16, "INT": 19, "WIS": 12, "CHA": 13},
        "personal_quest": {
            "title": "Overclocking Sparky Mk-IV",
            "stages": [
                {"stage": 1, "name": "Scavenge the Substation Capacitors", "desc": "Pull three high-gauss induction coils from the Hopatcong relay."},
                {"stage": 2, "name": "Calibrate the Golem Hydraulic Arm", "desc": "Reinforce Jax's shoulder servo seals with Doc Mercer."},
                {"stage": 3, "name": "Deploy the Zero-Day Turret Grid", "desc": "Test Sparky's orbital EMP rail-link against an elite construct."}
            ],
            "reward": "Sparky Mk-IV Twin-Rail Turret (+3d6 Lightning/Kinetic per turn)"
        }
    },
    "Kaelen": {
        "weight_lbs": 182.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 15, "DEX": 17, "CON": 16, "INT": 12, "WIS": 18, "CHA": 15},
        "personal_quest": {
            "title": "The Great Beacon of High Bridge",
            "stages": [
                {"stage": 1, "name": "Cleanse the Hunterdon Chapel", "desc": "Purge the shadow-blight corrupting the ruined stone chapel in High Bridge."},
                {"stage": 2, "name": "Track the Glitch-Freeze Alpha", "desc": "Hunt the corrupted Dire-Chimera across the Jenny Jump ridge."},
                {"stage": 3, "name": "Ignite the Brass Sun Spire", "desc": "Light the permanent solar beacon atop the Musconetcong Ridge."}
            ],
            "reward": "Solar-Templar Flail & Cryo-Bow Mastery (+2d8 Radiant/Cold DMG)"
        }
    },
    "Vesper": {
        "weight_lbs": 132.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 9, "DEX": 14, "CON": 13, "INT": 20, "WIS": 17, "CHA": 14},
        "personal_quest": {
            "title": "fMRI of the Cardinal Cortex",
            "stages": [
                {"stage": 1, "name": "Retrieve the Princeton Superconductor", "desc": "Recover Vesper's cryo-cooled fMRI resonance ring from Nassau Hall."},
                {"stage": 2, "name": "Map the Scotts Mountain Fault", "desc": "Measure the psychic frequency of a live Data-Trench anomaly."},
                {"stage": 3, "name": "Subdue the 100% Psi-Strain Echo", "desc": "Confront and integrate Vesper's fractured Phrenic shadow-self."}
            ],
            "reward": "Zero-Strain Neural Crown (Halves Psi-Strain Costs & +3 Psychic Piercing)"
        }
    },
    "Bram": {
        "weight_lbs": 248.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 18, "DEX": 12, "CON": 19, "INT": 13, "WIS": 15, "CHA": 16},
        "personal_quest": {
            "title": "Five-Star Floor Boss Banquet",
            "stages": [
                {"stage": 1, "name": "Season the 60-Lb Cauldron", "desc": "Render prime dire-boar tallow over an Oxford geothermal vent."},
                {"stage": 2, "name": "Harvest Rock-Golem Mineral Salt", "desc": "Collect crystalline geode spice from the deep quarry adits."},
                {"stage": 3, "name": "Serve the Vanguard Feast", "desc": "Cook a three-course Mythic Marrow Banquet for Banki's entire raiding party."}
            ],
            "reward": "Mythic Goliath Skillet-Shield (+25 Party Max HP Meal Buff)"
        }
    },
    "Nyx": {
        "weight_lbs": 146.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 11, "DEX": 15, "CON": 15, "INT": 18, "WIS": 13, "CHA": 17},
        "personal_quest": {
            "title": "Heart of the Geothermal Crucible",
            "stages": [
                {"stage": 1, "name": "Tap the Oxford Magma Seam", "desc": "Channel a raw subterranean leyline plume into Nyx's obsidian rod."},
                {"stage": 2, "name": "Melt the Frost-Construct Blockade", "desc": "Liquefy the cryo-golem garrison blocking Route 31."},
                {"stage": 3, "name": "Master Tier-3 Primordial Hellfire", "desc": "Absorb an igneous core crystal without overheating."}
            ],
            "reward": "Mantle of the Ash-Born Sovereign (Fire Absorption & -4 Enemy AC Melt)"
        }
    },
    "Orion": {
        "weight_lbs": 205.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 18, "DEX": 14, "CON": 17, "INT": 13, "WIS": 16, "CHA": 15},
        "personal_quest": {
            "title": "Badge of the I-78 Corridor",
            "stages": [
                {"stage": 1, "name": "Log the Highwayman Warrants", "desc": "Identify the three Red-Cursor lieutenants of the Blood-Shroud."},
                {"stage": 2, "name": "Break the Scotts Mountain Ambush", "desc": "Rescue the stranded merchant convoy along the Route 57 pass."},
                {"stage": 3, "name": "Arbiter's Final Indictment", "desc": "Bring the Blood-Shroud executioner to lawful judgment."}
            ],
            "reward": "Grand Arbiter's Runic Halberd (+3d8 True Justice DMG vs Outlaws/Bosses)"
        }
    },
    "Zeddicus": {
        "weight_lbs": 115.0,
        "environmental_weight_hazard": False,
        "stats": {"STR": 9, "DEX": 15, "CON": 14, "INT": 20, "WIS": 15, "CHA": 14},
        "personal_quest": {
            "title": "1.21 Gigawatts on the Belvidere Grid",
            "stages": [
                {"stage": 1, "name": "Salvage the 500-kV Transformer", "desc": "Recover the intact copper induction coils from the Belvidere transmission tower."},
                {"stage": 2, "name": "Calibrate the Leyden Capacitor Rig", "desc": "Test Ohm's Law dielectric breakdown on an armored quarry construct."},
                {"stage": 3, "name": "Fire the Mobile Plasma Rail-Cannon", "desc": "Link Zeddicus's dorsal rig to Banki's hammer for a full-grid discharge."}
            ],
            "reward": "Continental Aether-Grid Dynamo (+4 Chain-Lightning Targets & Stun)"
        }
    }
}

# Canonical physical metrics (size category, height, weight, space, reach) for all 23 companions
CANONICAL_COMPANION_PHYSICAL_METRICS = {
    "Ren": {"size_category": "Medium", "height_in": 68.0, "height_formatted": "5'8\"", "weight_lbs": 145.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Elora": {"size_category": "Medium", "height_in": 67.0, "height_formatted": "5'7\"", "weight_lbs": 135.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Torvald": {"size_category": "Medium", "height_in": 56.0, "height_formatted": "4'8\"", "weight_lbs": 235.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Kibs": {"size_category": "Small", "height_in": 46.0, "height_formatted": "3'10\"", "weight_lbs": 118.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Lyra": {"size_category": "Medium", "height_in": 66.0, "height_formatted": "5'6\"", "weight_lbs": 138.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Jax": {"size_category": "Medium", "height_in": 73.0, "height_formatted": "6'1\"", "weight_lbs": 195.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Kaelen": {"size_category": "Medium", "height_in": 72.0, "height_formatted": "6'0\"", "weight_lbs": 182.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Vesper": {"size_category": "Medium", "height_in": 65.0, "height_formatted": "5'5\"", "weight_lbs": 132.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Bram": {"size_category": "Medium", "height_in": 80.0, "height_formatted": "6'8\"", "weight_lbs": 248.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Nyx": {"size_category": "Medium", "height_in": 68.0, "height_formatted": "5'8\"", "weight_lbs": 146.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Orion": {"size_category": "Medium", "height_in": 74.0, "height_formatted": "6'2\"", "weight_lbs": 205.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Zeddicus": {"size_category": "Small", "height_in": 42.0, "height_formatted": "3'6\"", "weight_lbs": 115.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Daphne": {"size_category": "Medium", "height_in": 68.0, "height_formatted": "5'8\"", "weight_lbs": 142.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Garrick": {"size_category": "Medium", "height_in": 82.0, "height_formatted": "6'10\"", "weight_lbs": 285.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Malakor": {"size_category": "Medium", "height_in": 72.0, "height_formatted": "6'0\"", "weight_lbs": 178.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Morrigan": {"size_category": "Medium", "height_in": 67.0, "height_formatted": "5'7\"", "weight_lbs": 136.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Nyssa": {"size_category": "Medium", "height_in": 70.0, "height_formatted": "5'10\"", "weight_lbs": 154.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Rok": {"size_category": "Medium", "height_in": 76.0, "height_formatted": "6'4\"", "weight_lbs": 265.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Sariel": {"size_category": "Medium", "height_in": 68.0, "height_formatted": "5'8\"", "weight_lbs": 128.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Teresa": {"size_category": "Medium", "height_in": 69.0, "height_formatted": "5'9\"", "weight_lbs": 152.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Thorne": {"size_category": "Medium", "height_in": 71.0, "height_formatted": "5'11\"", "weight_lbs": 162.0, "space_ft": 5.0, "reach_ft": 5.0},
    "Titus": {"size_category": "Large", "height_in": 102.0, "height_formatted": "8'6\"", "weight_lbs": 1200.0, "space_ft": 10.0, "reach_ft": 10.0, "environmental_weight_hazard": True},
    "Valeria": {"size_category": "Medium", "height_in": 69.0, "height_formatted": "5'9\"", "weight_lbs": 158.0, "space_ft": 5.0, "reach_ft": 5.0},
}

for _comp_key, _comp_data in EXPANDED_COMPANIONS.items():
    if _comp_key in CANONICAL_COMPANION_PHYSICAL_METRICS:
        for _pk, _pv in CANONICAL_COMPANION_PHYSICAL_METRICS[_comp_key].items():
            _comp_data[_pk] = _pv
    if _comp_key in _EXISTING_COMPANION_ENRICHMENTS:
        for _ek, _ev in _EXISTING_COMPANION_ENRICHMENTS[_comp_key].items():
            _comp_data.setdefault(_ek, _ev)
    _comp_data.setdefault("size_category", "Medium")
    _comp_data.setdefault("height_in", 69.0)
    _comp_data.setdefault("height_formatted", "5'9\"")
    _comp_data.setdefault("weight_lbs", 160.0)
    _comp_data.setdefault("space_ft", 5.0)
    _comp_data.setdefault("reach_ft", 5.0)
    _comp_data.setdefault("environmental_weight_hazard", False)
    _comp_data.setdefault("stats", {"STR": 14, "DEX": 14, "CON": 14, "INT": 14, "WIS": 14, "CHA": 14})
    _comp_data.setdefault(
        "sandbox_visibility_rule",
        "Reads ONLY visible_room.json; strictly forbidden from accessing secret_master_state.json"
    )


# ==============================================================================
# 7. EXTENDED DUAL-TECH COMBOS (11 ADDITIONAL COMBOS -> 23 TOTAL, ALL WITH DEBUFF_PAYLOAD)
# ==============================================================================

_ADDITIONAL_DUAL_TECH_COMBOS = {
    "corrosive_slag_shatter": {
        "id": "corrosive_slag_shatter",
        "name": "Corrosive Slag-Shatter",
        "partners": ["Banki", "Thorne"],
        "req_affinity": 50,
        "desc": (
            "Dr. Alistair Thorne cackles maniacally and hurls a pressurized alembic of smoking green hyper-vitriol "
            "directly onto the enemy's chestplate, flash-boiling their adamantine joints into bubbling chemical slush "
            "just as Banki crashes through the acid fumes with a full-weight demolition hammer strike that shatters "
            "the dissolved plating to zero."
        ),
        "damage": "4d10+10 Acid Dissolution + 4d12+10 Bludgeoning Shatter DMG",
        "effect": (
            "Permanently shreds target Armor Class by -4 and sets target Damage Reduction (DR) to 0 for the "
            "remainder of the encounter; inflicts +40 Break Gauge."
        ),
        "debuff_payload": {
            "name": "Hyper-Vitriol Slag Dissolution",
            "ac_penalty": -4,
            "dr_penalty": -99,
            "set_dr_zero": True,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + THORNE -> CORROSIVE SLAG-SHATTER]"
    },
    "foundry_hydraulic_overdrive": {
        "id": "foundry_hydraulic_overdrive",
        "name": "Foundry Hydraulic Overdrive",
        "partners": ["Banki", "Titus"],
        "req_affinity": 50,
        "desc": (
            "Titus Sterling (Unit PX-09) vents a blinding plume of 1898 Bethlehem blast-furnace steam and locks his "
            "1,200-pound Bessemer steel frame into Banki's stride, synchronizing his pneumatic slag-hammer with "
            "Banki's Mjöllnir-Null in a double-piston industrial pile-driver."
        ),
        "damage": "6d12+12 Bludgeoning/Steam Overpressure DMG",
        "effect": (
            "Deals 6d12 Bludgeoning/Steam damage, inflicts +50 Break Gauge (instant Stagger on most elites), "
            "and permanently dents target plating for -3 AC."
        ),
        "debuff_payload": {
            "name": "Bessemer Hydraulic Dent",
            "ac_penalty": -3,
            "dr_penalty": -3,
            "break_gauge_bonus": 50,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + TITUS -> FOUNDRY HYDRAULIC OVERDRIVE]"
    },
    "siren_resonance_crescendo": {
        "id": "siren_resonance_crescendo",
        "name": "Siren Resonance Crescendo",
        "partners": ["Banki", "Daphne"],
        "req_affinity": 50,
        "desc": (
            "Daphne Leclair strikes a glass-shattering minor chord on her silvered Leyline lute that locks the enemy "
            "in a standing acoustic shockwave, while Banki rides the sonic slipstream at double speed to carve "
            "through the resonating fracture lines."
        ),
        "damage": "4d10+8 Slashing + 3d10 Sonic Overpressure DMG",
        "effect": (
            "Silences and deafens all enemies in 20ft, grants the party Haste (+2 Attack, +10ft Speed), and "
            "fractures target armor for -3 AC."
        ),
        "debuff_payload": {
            "name": "Acoustic Resonance Fracture",
            "ac_penalty": -3,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + DAPHNE -> SIREN RESONANCE CRESCENDO]"
    },
    "tectonic_anvil_pile_driver": {
        "id": "tectonic_anvil_pile_driver",
        "name": "Tectonic Anvil Pile-Driver",
        "partners": ["Banki", "Garrick"],
        "req_affinity": 50,
        "desc": (
            "Garrick Stone-Grip slams both granite palms into the bedrock to launch the target skyward on a jagged "
            "limestone pillar, then leaps alongside Banki to deliver a synchronized two-ton knuckle-and-hammer "
            "meteor smash from above."
        ),
        "damage": "5d12+12 Seismic/Bludgeoning Impact DMG",
        "effect": (
            "Knocks target and all adjacent foes Prone, shatters -45 Break Gauge, and pulverizes armor joints (-3 AC, -3 DR)."
        ),
        "debuff_payload": {
            "name": "Tectonic Joint Pulverization",
            "ac_penalty": -3,
            "dr_penalty": -3,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + GARRICK -> TECTONIC ANVIL PILE-DRIVER]"
    },
    "scourge_drinker_void_eclipse": {
        "id": "scourge_drinker_void_eclipse",
        "name": "Scourge-Drinker Void Eclipse",
        "partners": ["Banki", "Malakor"],
        "req_affinity": 50,
        "desc": (
            "Malakor plunges Scourge-Drinker into the enemy's shadow, ripping open an Outer Void tear that drains "
            "100% of their active spell buffers and feeds the stolen purple mana directly into Banki's bearded axe "
            "for a reality-severing execution."
        ),
        "damage": "4d12+10 Void/Necrotic + 3d10 True Slashing DMG",
        "effect": (
            "Drains enemy mana/spell shields completely, restores +30 Combat Resource to Banki, and brands target "
            "with Void-Hex (-3 AC, -2 DR)."
        ),
        "debuff_payload": {
            "name": "Void-Pact Exsanguination",
            "ac_penalty": -3,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + MALAKOR -> SCOURGE-DRINKER VOID ECLIPSE]"
    },
    "ossuary_soul_reaper_scythe": {
        "id": "ossuary_soul_reaper_scythe",
        "name": "Ossuary Soul-Reaper Scythe",
        "partners": ["Banki", "Morrigan"],
        "req_affinity": 50,
        "desc": (
            "Morrigan Black-Thorn summons a cage of calcified ancestral ribs from the floor to impale the enemy in "
            "place, harvesting their leaking soul-residue into a crimson aura around Banki's weapons as they cleave "
            "in unison."
        ),
        "damage": "4d10+8 Necrotic/Slashing + 3d8 Bone-Shrapnel DMG",
        "effect": (
            "Heals the party for 50% of damage dealt, erects a +20 Temp HP Bone Barrier on Banki, and rots enemy "
            "armor (-3 AC, -2 DR)."
        ),
        "debuff_payload": {
            "name": "Necrotic Ossuary Rot",
            "ac_penalty": -3,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + MORRIGAN -> OSSUARY SOUL-REAPER SCYTHE]"
    },
    "apex_predator_savagery": {
        "id": "apex_predator_savagery",
        "name": "Apex Predator Savagery",
        "partners": ["Banki", "Nyssa"],
        "req_affinity": 50,
        "desc": (
            "Nyssa Thorn-Weft mid-leap shifts from a midnight sabre-panther into a 900-pound cave-bear, pinning the "
            "enemy's arms to the dirt with obsidian claws while Banki lunges in like a pack-alpha to tear through "
            "their exposed throat."
        ),
        "damage": "4d12+10 Slashing/Piercing + 3d8 Arterial Bleed DMG",
        "effect": (
            "Guaranteed Critical Hit, inflicts [Apex Hemorrhage] (12 Bleed DMG/turn), and shreds target hide (-3 AC, -2 DR)."
        ),
        "debuff_payload": {
            "name": "Apex Pack Laceration",
            "ac_penalty": -3,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + NYSSA -> APEX PREDATOR SAVAGERY]"
    },
    "crimson_slaughter_whirlwind": {
        "id": "crimson_slaughter_whirlwind",
        "name": "Crimson Slaughter Whirlwind",
        "partners": ["Banki", "Rok"],
        "req_affinity": 50,
        "desc": (
            "Ragnarok 'Rok' roars like an overloaded diesel engine, locking chains with Banki as both juggernauts "
            "spin into a twin-tornado of slag-iron cleavers and bearded axes that shears through enemy plate armor "
            "like wet cardboard."
        ),
        "damage": "6d10+14 Brutal Slashing/Cleaving AOE DMG",
        "effect": (
            "Hits all enemies in 15ft, ramps +50% bonus damage if either Banki or Rok is below 50% HP, and shears "
            "-4 AC and -3 DR off all struck foes."
        ),
        "debuff_payload": {
            "name": "Slag-Cleaver Armor Shear",
            "ac_penalty": -4,
            "dr_penalty": -3,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + ROK -> CRIMSON SLAUGHTER WHIRLWIND]"
    },
    "ironwood_ocular_piercer": {
        "id": "ironwood_ocular_piercer",
        "name": "Ironwood Ocular Piercer",
        "partners": ["Banki", "Sariel"],
        "req_affinity": 50,
        "desc": (
            "Banki hooks the enemy's shield down with his bearded axe to expose their visor slit for a split-second, "
            "and Sariel Swift-Wind looses a living ironwood shaft from three hundred yards that drills straight "
            "through the ocular core and blooms into thorny roots."
        ),
        "damage": "5d10+12 Piercing Critical DMG",
        "effect": (
            "Bypasses 100% of shield/cover bonuses, blinds the target for 2 turns, and splits their cranial plating "
            "(-4 AC, -2 DR)."
        ),
        "debuff_payload": {
            "name": "Ironwood Ocular Rupture",
            "ac_penalty": -4,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + SARIEL -> IRONWOOD OCULAR PIERCER]"
    },
    "silver_flame_inquisition_stake": {
        "id": "silver_flame_inquisition_stake",
        "name": "Silver-Flame Inquisition Stake",
        "partners": ["Banki", "Teresa"],
        "req_affinity": 50,
        "desc": (
            "Sister Teresa stamps her judicial indictment and fires two consecrated silver interrogation stakes "
            "into the enemy's spiritual geometry fractures, which Banki then drives all the way through the target's "
            "core with a thunderous overhead hammer verdict."
        ),
        "damage": "4d10+10 Silver/Radiant Piercing + 3d12 Bludgeoning Verdict DMG",
        "effect": (
            "Permanently strips all Undead/Fiend/Construct damage immunities, halts regeneration, and inflicts "
            "[Condemned Fracture] (-3 AC, -3 DR)."
        ),
        "debuff_payload": {
            "name": "Silver-Flame Condemnation",
            "ac_penalty": -3,
            "dr_penalty": -3,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + TERESA -> SILVER-FLAME INQUISITION STAKE]"
    },
    "valkyrie_stratosphere_dive": {
        "id": "valkyrie_stratosphere_dive",
        "name": "Valkyrie Stratosphere Dive",
        "partners": ["Banki", "Valeria"],
        "req_affinity": 50,
        "desc": (
            "Valeria Vane catches Banki by the gauntlets with her avian aether-wing struts, climbs two hundred feet "
            "into the violet aurora, androcket-dives at terminal velocity—releasing Banki like a kinetic rail-shell "
            "alongside her aether-lance."
        ),
        "damage": "5d12+12 Kinetic/Radiant Impalement DMG",
        "effect": (
            "Blinds all enemies within 20ft with Solar-Aegis glare, shatters -45 Break Gauge, and craters target "
            "armor (-3 AC, -2 DR)."
        ),
        "debuff_payload": {
            "name": "Stratosphere Impact Crater",
            "ac_penalty": -3,
            "dr_penalty": -2,
            "duration_turns": -1
        },
        "log_tag": "[DUAL-TECH: BANKI + VALERIA -> VALKYRIE STRATOSPHERE DIVE]"
    }
}

EXPANDED_DUAL_TECH_COMBOS.update(_ADDITIONAL_DUAL_TECH_COMBOS)

# Ensure every single Dual-Tech combo in EXPANDED_DUAL_TECH_COMBOS has a canonical debuff_payload dict
_DEFAULT_DEBUFF_PAYLOADS = {
    "null_singularity_cleave": {"name": "Collision Mesh Desync", "ac_penalty": -3, "dr_penalty": -3, "duration_turns": -1},
    "solar_judgment_pin": {"name": "Solar Tether Pin", "ac_penalty": -2, "dr_penalty": -2, "duration_turns": -1},
    "seismic_forge_cataclysm": {"name": "Anvil Posture Shatter", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1},
    "phantom_wire_garrote": {"name": "Arterial Wire Rupture", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1},
    "sanctified_ragnarok_burst": {"name": "Overcharged Radiant Sear", "ac_penalty": -2, "dr_penalty": -2, "duration_turns": -1},
    "magnetic_siege_breaker": {"name": "EMP Dielectric Strip", "ac_penalty": -3, "dr_penalty": -3, "duration_turns": -1},
    "glacier_shatter_volley": {"name": "Brittle Cryo-Fracture", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1},
    "gravity_singularity_crunch": {"name": "Psychokinetic Crush", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1},
    "boiling_feast_rampage": {"name": "Scalding Grease Scorch", "ac_penalty": -2, "dr_penalty": -2, "duration_turns": -1},
    "hellfire_meteor_slam": {"name": "Magma Armor Liquefaction", "ac_penalty": -4, "dr_penalty": -3, "duration_turns": -1},
    "executioners_guillotine_lock": {"name": "Arbiter's Guard-Break", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1},
    "mjolnir_superconductor_discharge": {"name": "Ionized Ohmic Breakdown", "ac_penalty": -3, "dr_penalty": -3, "duration_turns": -1},
}

for _dt_key, _dt_val in EXPANDED_DUAL_TECH_COMBOS.items():
    if "debuff_payload" not in _dt_val:
        _dt_val["debuff_payload"] = _DEFAULT_DEBUFF_PAYLOADS.get(
            _dt_key,
            {"name": "Dual-Tech Armor Fracture", "ac_penalty": -3, "dr_penalty": -2, "duration_turns": -1}
        )


# ==============================================================================
# 8. EXTENDED REGIONAL FACTIONS (3 ADDITIONAL -> 10 TOTAL) & GLOBAL PLANETARY FACTIONS (6)
# ==============================================================================

_ADDITIONAL_REGIONAL_FACTIONS = {
    "arcane_conclave": {
        "id": "arcane_conclave",
        "name": "The Arcane Conclave",
        "leader": "Arch-Magister Evelyn Vane",
        "notable_members": ["Arch-Magister Evelyn Vane", "Morrigan Black-Thorn (Former Archivist)", "Vesper Hollow"],
        "headquarters": "Princeton Nassau Citadel & High-Leyline Observatory",
        "gps_coordinates": "40.3487° N, 74.6593° W",
        "icon": "🔮",
        "alignment": "Scholastic High-Arcanists & Leyline Technocrats",
        "description": (
            "Governing council of pre-Integration university physicists, occult archivists, and high-tier spellweavers "
            "who fortified Princeton's Nassau Hall into an arcane citadel. Monopolizes ancient spell-scroll matrices, "
            "planar rift telemetry, and high-purity Aetheric Flux capacitors."
        ),
        "perks": {
            25: "+15% Maximum Aetheric Flux / Combat Resource pool and 20% discount on spell-scrolls & runestones.",
            50: "Access to the Nassau Forbidden Archive, Tier-3 Arcane Matrix Enchanting, and +2 Spell/Ability DC."
        },
        "vendor_inventory": [
            {"name": "Nassau Leyline Capacitor Vial", "cost_col": 140, "type": "consumable", "effect": "Restores +40 Aetheric Flux / Resource"},
            {"name": "Scroll of Spatial Partition Ward", "cost_col": 220, "type": "scroll", "effect": "+3 Party AC & Teleport Immunity for 3 turns"},
            {"name": "Aether-Etched Focus Crystal", "cost_col": 380, "type": "accessory", "effect": "+2 INT/WIS & +1d6 Force DMG on abilities"},
            {"name": "Magister's Refracting Robes", "cost_col": 650, "type": "armor", "effect": "Light Armor, DR 2, 25% Elemental Absorption"},
            {"name": "Princeton Resonance Tuning Fork", "cost_col": 310, "type": "tool", "effect": "Auto-solves Harmonic Frequency Vault locks"}
        ],
        "quest_board": [
            {"id": "conclave_q1", "title": "Calibrate the Stony Brook Ley-Pylon", "reward_col": 350, "rep_gain": 15, "desc": "Clear the mana-parasites draining the southern Princeton telemetry relay."},
            {"id": "conclave_q2", "title": "Recover the Firestone Occult Codex", "reward_col": 500, "rep_gain": 20, "desc": "Retrieve the pre-Collapse grimoire from the flooded basement stacks."},
            {"id": "conclave_q3", "title": "Contain the Cyclotron Singularity", "reward_col": 750, "rep_gain": 25, "desc": "Stabilize the rogue plasma rift inside the Plasma Physics Laboratory."},
            {"id": "conclave_q4", "title": "Audit the Blood-Shroud Hex-Forgers", "reward_col": 900, "rep_gain": 30, "desc": "Destroy the illicit scroll-counterfeiting press in Scotts Mountain."}
        ]
    },
    "green_wardens": {
        "id": "green_wardens",
        "name": "The Green Wardens (Emerald Circle)",
        "leader": "Arch-Druidess Briar-Anne",
        "notable_members": ["Arch-Druidess Briar-Anne", "Sariel Swift-Wind", "Nyssa Thorn-Weft"],
        "headquarters": "Batsto Village Living Ironwood Grove & Ricketts Glen Canopy",
        "gps_coordinates": "39.6415° N, 74.6485° W",
        "icon": "🌿",
        "alignment": "Primal Beast-Wardens, Seed-Keepers & Watershed Guardians",
        "description": (
            "Fierce ecological covenant of druids, Wood-Elf deadeyes, and Beast-Kin shapeshifters who guard the "
            "four-hundred-foot ironwood forests of the Delaware Water Gap, Batsto Village, and Ricketts Glen against "
            "industrial slag pollution and biomancer poaching."
        ),
        "perks": {
            25: "Immunity to natural forest hazards, poison spores, and beast ambushes; +20% herbalism yield.",
            50: "Call of the Canopy Pack (Summons an Ironwood Dire-Stag ally in wilderness battles) & +3 HP Regen/turn outdoors."
        },
        "vendor_inventory": [
            {"name": "Batsto Ironwood Sap Poultice", "cost_col": 110, "type": "consumable", "effect": "Heals +35 HP & cures Poison/Bleed"},
            {"name": "Quiver of Living Briar-Shafts", "cost_col": 180, "type": "ammo", "effect": "+1d8 Piercing/Thorns DMG & Entangles target"},
            {"name": "Ricketts Glen Canopy Cloak", "cost_col": 420, "type": "armor", "effect": "Light Armor, DR 2, +5 Stealth in wilderness"},
            {"name": "Seed-Keeper's Amber Totem", "cost_col": 490, "type": "accessory", "effect": "+15 Max HP & +3 Nature/Survival"},
            {"name": "Elixir of Primal Bark-Skin", "cost_col": 240, "type": "consumable", "effect": "+3 DR for 4 turns without weight penalty"}
        ],
        "quest_board": [
            {"id": "wardens_q1", "title": "Purge the Phillipsburg Acid Spill", "reward_col": 320, "rep_gain": 15, "desc": "Neutralize the mutagenic chemical drums leaking into the Delaware watershed."},
            {"id": "wardens_q2", "title": "Cut the Poacher Snare-Lines", "reward_col": 460, "rep_gain": 20, "desc": "Eliminate the syndicate trappers hunting juvenile sabre-panthers in Jenny Jump."},
            {"id": "wardens_q3", "title": "Heal the Great Cedar Mother-Tree", "reward_col": 680, "rep_gain": 25, "desc": "Deliver purified ley-water from Ricketts Glen to the scorched Batsto grove."},
            {"id": "wardens_q4", "title": "Slay the Spore-Corrupted Manticore", "reward_col": 950, "rep_gain": 30, "desc": "Track and execute the blighted apex chimera poisoning the Kittatinny canopy."}
        ]
    },
    "oxford_prospectors": {
        "id": "oxford_prospectors",
        "name": "The Oxford Prospectors' Union",
        "leader": "Foreman Garrick Stone-Grip & Delver-Captain Maeve",
        "notable_members": ["Garrick Stone-Grip", "Torvald Iron-Vein", "Ragnarok 'Rok'"],
        "headquarters": "Oxford Furnace Blast-Pit & Pequest Quarry Camp",
        "gps_coordinates": "40.8034° N, 74.9902° W",
        "icon": "⛏️",
        "alignment": "Blue-Collar Deep-Delvers, Quarry Brawlers & Ore Haulers",
        "description": (
            "Hard-bitten labor union of subterranean tunnelers, ironworkers, and deep-seam prospectors working the "
            "volatile mana-ore veins beneath Oxford Furnace and the Pequest limestone quarries. They trade raw "
            "mythril-shale, black-powder blasting charges, and heavy mining rigs."
        ),
        "perks": {
            25: "+25% bonus ore & crystal yield from mining nodes; +20 lbs Carrying Capacity.",
            50: "Subterranean Delver's Grit (Immunity to cave-in stun/suffocation & +15% Bludgeoning/Seismic damage)."
        },
        "vendor_inventory": [
            {"name": "Oxford Adit Blasting Satchel", "cost_col": 160, "type": "explosive", "effect": "3d10 Bludgeoning/Fire AOE & shatters cracked walls"},
            {"name": "Pequest Carbide Miner's Helm", "cost_col": 290, "type": "armor", "effect": "+1 AC, Darkvision 60ft & Cave-In Protection"},
            {"name": "Raw Anthracite Mana-Geode", "cost_col": 210, "type": "material", "effect": "High-grade forging fuel for Grade-4/5 weapons"},
            {"name": "Heavy Pneumatic Rock-Splitter", "cost_col": 580, "type": "weapon", "effect": "2d10+4 Bludgeoning, +25 Break Gauge vs Golems"},
            {"name": "Foreman's Reinforced Load-Rig", "cost_col": 340, "type": "accessory", "effect": "+40 lbs Max Equip Weight & +2 STR"}
        ],
        "quest_board": [
            {"id": "prospectors_q1", "title": "Unblock Adit Number Three", "reward_col": 300, "rep_gain": 15, "desc": "Blast through the calcified shale fall trapping the morning shift's ore carts."},
            {"id": "prospectors_q2", "title": "Recover the Lost Assay Ledger", "reward_col": 440, "rep_gain": 20, "desc": "Retrieve the vein-mapping blueprints from the flooded sump level."},
            {"id": "prospectors_q3", "title": "Cull the Chitter-Bore Swarm", "reward_col": 620, "rep_gain": 25, "desc": "Exterminate the nest of armor-eating tunnel beetles in Pequest Quarry."},
            {"id": "prospectors_q4", "title": "Crack Silt-Marrow's Lieutenants", "reward_col": 880, "rep_gain": 30, "desc": "Smash the two rogue excavator-golems guarding the deep mythril seam."}
        ]
    }
}

EXPANDED_FACTIONS.update(_ADDITIONAL_REGIONAL_FACTIONS)

# Enrich the initial 7 regional factions with vendor_inventory (5+ items) and quest_board (4+ quests)
_INITIAL_FACTION_BOARDS_AND_VENDORS = {
    "vanguard_coalition": {
        "gps_coordinates": "40.7584° N, 74.9793° W",
        "vendor_inventory": [
            {"name": "Vanguard Frontline Field Ration", "cost_col": 85, "type": "consumable", "effect": "Restores +30 HP & +15 Stamina"},
            {"name": "Coalition Breach Charge", "cost_col": 175, "type": "explosive", "effect": "Deals 3d8 Force DMG & -30 Boss Break Gauge"},
            {"name": "Green-Cursor Vanguard Halberd", "cost_col": 520, "type": "weapon", "effect": "1d10+4 Slashing/Piercing, Reach"},
            {"name": "Sector-Clearer Brigandine", "cost_col": 640, "type": "armor", "effect": "Heavy Armor, DR 3, +10 Max HP"},
            {"name": "Raid-Commander's Signal Flare", "cost_col": 210, "type": "consumable", "effect": "Calls Vanguard artillery strike (4d8 Radiant/Fire)"}
        ],
        "quest_board": [
            {"id": "vanguard_q1", "title": "Scout the Route 31 Labyrinth Gate", "reward_col": 350, "rep_gain": 15, "desc": "Log the boss telegraph patterns at the Floor 1 threshold."},
            {"id": "vanguard_q2", "title": "Clear the Pohatcong Data-Trench", "reward_col": 500, "rep_gain": 20, "desc": "Eliminate the glitch-horrors blocking the coalition supply column."},
            {"id": "vanguard_q3", "title": "Bounty: Red-Cursor Outlaw Cell", "reward_col": 720, "rep_gain": 25, "desc": "Assist Sir Orion Vance in apprehending three highway PKers."},
            {"id": "vanguard_q4", "title": "Vanguard Joint Boss Raid", "reward_col": 1000, "rep_gain": 35, "desc": "Lead the frontline spearhead against the Sector 1 Overlord."}
        ]
    },
    "washington_militia": {
        "gps_coordinates": "40.7587° N, 74.9796° W",
        "vendor_inventory": [
            {"name": "Barony Issue Aether-Cartridge Pack", "cost_col": 90, "type": "ammo", "effect": "20x Condensed Mana Bolts (+1d4 Radiant)"},
            {"name": "Quartermaster's Master Grindstone", "cost_col": 120, "type": "tool", "effect": "Restores +35 Weapon Durability & +1 DMG"},
            {"name": "Warren County Militia Tower Shield", "cost_col": 450, "type": "shield", "effect": "+3 AC & Barricade Brace"},
            {"name": "Safe-Zone Warden Half-Plate", "cost_col": 580, "type": "armor", "effect": "Heavy Armor, DR 3, Anti-PK Ward"},
            {"name": "Official Barony Pardoning Writ", "cost_col": 500, "type": "document", "effect": "Clears minor Orange-Cursor criminal flags"}
        ],
        "quest_board": [
            {"id": "militia_q1", "title": "Reinforce the Route 57 Barricades", "reward_col": 280, "rep_gain": 15, "desc": "Deliver three crates of golem-iron rivets to Quartermaster Vane."},
            {"id": "militia_q2", "title": "Cull the Quill-Hound Pack", "reward_col": 420, "rep_gain": 20, "desc": "Bring back six Stalker Quill-Hound pelts from the borough perimeter."},
            {"id": "militia_q3", "title": "Repair the Safe-Zone Barrier Pylon", "reward_col": 600, "rep_gain": 25, "desc": "Escort the militia technicians to the eastern ward generator."},
            {"id": "militia_q4", "title": "Break the Route 31 Blockade", "reward_col": 850, "rep_gain": 30, "desc": "Shatter the armored construct convoy blocking the Delaware River transit road."}
        ]
    },
    "iron_syndicate": {
        "gps_coordinates": "40.8051° N, 74.9880° W",
        "vendor_inventory": [
            {"name": "Deepforged Master Repair Kit", "cost_col": 130, "type": "tool", "effect": "Restores 100% Durability to all equipped gear"},
            {"name": "Ingot of Enchanted Bessemer Steel", "cost_col": 260, "type": "material", "effect": "Grade-5 Smithing Alloy (+2 Weapon DMG)"},
            {"name": "Iron-Spoke Heavy War-Axe", "cost_col": 540, "type": "weapon", "effect": "1d12+4 Slashing, Shreds -2 Enemy AC"},
            {"name": "Basalt-Carapace Forge Plate", "cost_col": 690, "type": "armor", "effect": "Heavy Armor, DR 4, Fire Resistance"},
            {"name": "Torvald's Runic Quenching Oil", "cost_col": 195, "type": "consumable", "effect": "Imbues weapon with +1d8 Fire/Seismic DMG for 1 fight"}
        ],
        "quest_board": [
            {"id": "syndicate_q1", "title": "Escort the Oxford Ore Wagon", "reward_col": 340, "rep_gain": 15, "desc": "Guard the pig-iron shipment from Oxford Furnace to the Iron Spoke."},
            {"id": "syndicate_q2", "title": "Reclaim the Stolen Anvil Dies", "reward_col": 480, "rep_gain": 20, "desc": "Recover Guildmaster Bron's stamping dies from scavenger raiders."},
            {"id": "syndicate_q3", "title": "Stoke the Geothermal Smelter", "reward_col": 670, "rep_gain": 25, "desc": "Clear the magma-slimes clogging the main blast furnace intake."},
            {"id": "syndicate_q4", "title": "Forge the Mythic Keystone", "reward_col": 920, "rep_gain": 30, "desc": "Assist Torvald in smelting a Grade-6 Adamant Core."}
        ]
    },
    "blood_shroud": {
        "gps_coordinates": "40.7812° N, 75.0844° W",
        "vendor_inventory": [
            {"name": "Vial of Crimson Widow Neurotoxin", "cost_col": 165, "type": "consumable", "effect": "Coats blade: +2d6 Poison DMG & Paralyze check"},
            {"name": "Black-Market Unharmonized Graft Core", "cost_col": 420, "type": "graft", "effect": "+3 STR/DEX, +15 Graft Strain"},
            {"name": "Cursor-Spoofing Shroud Cloak", "cost_col": 550, "type": "armor", "effect": "Light Armor, DR 2, Conceals Orange/Red Cursor"},
            {"name": "Serrated Highwayman Stiletto", "cost_col": 480, "type": "weapon", "effect": "1d8+4 Piercing, +2d6 Bleed on Flank"},
            {"name": "Alchemical Smoke-Flash Pellet", "cost_col": 115, "type": "consumable", "effect": "Guaranteed combat disengage or stealth re-entry"}
        ],
        "quest_board": [
            {"id": "shroud_q1", "title": "Intercept the Guild Tax Courier", "reward_col": 400, "rep_gain": 15, "desc": "Lift the Iron Syndicate tariff pouch along the Scotts Mountain trail."},
            {"id": "shroud_q2", "title": "Deliver the Contraband Graft Crate", "reward_col": 550, "rep_gain": 20, "desc": "Smuggle unharmonized construct parts past the Route 31 militia checkpoint."},
            {"id": "shroud_q3", "title": "Silence the Tribunal Informant", "reward_col": 780, "rep_gain": 25, "desc": "Destroy the evidence ledger before Sister Teresa's inquisitors arrive."},
            {"id": "shroud_q4", "title": "Claim the Pale Whisper's Token", "reward_col": 1100, "rep_gain": 35, "desc": "Defeat the rival outlaw warlord in the subterranean drainage arena."}
        ]
    },
    "lumina_sanctum": {
        "gps_coordinates": "40.7601° N, 74.9815° W",
        "vendor_inventory": [
            {"name": "Sanctified Golden Leyline Draught", "cost_col": 125, "type": "consumable", "effect": "Heals +45 HP & removes 15 Madness/Corruption"},
            {"name": "Scroll of Solar Resurgence", "cost_col": 320, "type": "scroll", "effect": "Revives fallen companion at 50% HP"},
            {"name": "Brass Sun Consecrated Flail", "cost_col": 530, "type": "weapon", "effect": "1d10+4 Bludgeoning + 1d8 Radiant vs Undead"},
            {"name": "Spire Templar Radiant Vestments", "cost_col": 610, "type": "armor", "effect": "Medium Armor, DR 3, Necrotic Resistance"},
            {"name": "Vial of Cauterizing Solar Fire", "cost_col": 150, "type": "consumable", "effect": "Staunches all Bleed/Rot & grants +15 Temp HP"}
        ],
        "quest_board": [
            {"id": "lumina_q1", "title": "Bless the Musconetcong Shrine", "reward_col": 310, "rep_gain": 15, "desc": "Replace the shattered solar prisms along the river pilgrimage path."},
            {"id": "lumina_q2", "title": "Escort the Field Triage Caravan", "reward_col": 470, "rep_gain": 20, "desc": "Protect Sister Lyra's medical wagon through the Pohatcong fog."},
            {"id": "lumina_q3", "title": "Purge the Flooded Crypt Undead", "reward_col": 690, "rep_gain": 25, "desc": "Incinerate the necrotic bone-wraiths rising near High Bridge."},
            {"id": "lumina_q4", "title": "Relight the Cathedral Golden Spire", "reward_col": 940, "rep_gain": 30, "desc": "Install the High-Purity Solar Core atop the Washington Sanctuary."}
        ]
    },
    "circuit_breakers": {
        "gps_coordinates": "40.7562° N, 74.9830° W",
        "vendor_inventory": [
            {"name": "Doc Mercer's Bio-Arcane Insulation Shot", "cost_col": 145, "type": "consumable", "effect": "Reduces Graft Strain by -20 & clears Post-Op Sickness"},
            {"name": "Salvaged Golem Hydraulic Tendon", "cost_col": 460, "type": "graft", "effect": "+2 STR, +1d6 Unarmed/Melee DMG"},
            {"name": "Meiji Dump EMP Grenade Pack", "cost_col": 190, "type": "explosive", "effect": "2d8 Lightning DMG & Stuns Constructs 1 turn"},
            {"name": "Faraday Insulated Salvager Rig", "cost_col": 540, "type": "armor", "effect": "Medium Armor, DR 2, Lightning Immunity & +5 Max Strain"},
            {"name": "Overclocked Leyden Battery Core", "cost_col": 275, "type": "accessory", "effect": "+15% MageTech & Turret Damage"}
        ],
        "quest_board": [
            {"id": "breakers_q1", "title": "Harvest Three Quarry Golem Pistons", "reward_col": 330, "rep_gain": 15, "desc": "Bring intact hydraulic cylinders to Doc Mercer's undercroft clinic."},
            {"id": "breakers_q2", "title": "Splice the Hopatcong Grid Relay", "reward_col": 490, "rep_gain": 20, "desc": "Help Jax and Zeddicus reroute 50,000 volts to the clinic centrifuge."},
            {"id": "breakers_q3", "title": "Retrieve the Prototype Cyber-Cortex", "reward_col": 710, "rep_gain": 25, "desc": "Salvage the pre-Integration medical AI unit from Hackettstown Infirmary."},
            {"id": "breakers_q4", "title": "Test the Zero-Rejection Bio-Weave", "reward_col": 960, "rep_gain": 30, "desc": "Defeat an Apex Chimera while wearing Doc Mercer's experimental telemetry harness."}
        ]
    },
    "glitch_stalkers": {
        "gps_coordinates": "40.7120° N, 75.0410° W",
        "vendor_inventory": [
            {"name": "Wireframe Collision-Lens Goggles", "cost_col": 350, "type": "accessory", "effect": "+3 Perception & reveals invisible collision seams"},
            {"name": "Null-Packet Stabilizer Injector", "cost_col": 160, "type": "consumable", "effect": "Cures Psi-Strain & Spatial Desync sickness"},
            {"name": "Phase-Shifted Boundary Dagger", "cost_col": 490, "type": "weapon", "effect": "1d8+4 Force/Piercing, Bypasses physical shields"},
            {"name": "Non-Euclidean Trench Mantle", "cost_col": 620, "type": "armor", "effect": "Light Armor, DR 2, +15% Dodge vs Telegraph AOE"},
            {"name": "Compiled Hex-Root Decryptor", "cost_col": 280, "type": "tool", "effect": "+4 bonus to Data-Trench terminal hacking"}
        ],
        "quest_board": [
            {"id": "stalkers_q1", "title": "Log Three Spatial Partition Tears", "reward_col": 360, "rep_gain": 15, "desc": "Place resonance beacons inside the Pohatcong clipping zones."},
            {"id": "stalkers_q2", "title": "Capture a Live Glitch-Wisp", "reward_col": 520, "rep_gain": 20, "desc": "Trap an unindexed system entity in a Faraday containment jar."},
            {"id": "stalkers_q3", "title": "Navigate the Recursive Stairwell", "reward_col": 740, "rep_gain": 25, "desc": "Map the non-Euclidean loop beneath the Pine Barrens border."},
            {"id": "stalkers_q4", "title": "Extract the Kernel Exception Log", "reward_col": 1050, "rep_gain": 35, "desc": "Download the encrypted crash dump from a Sector Boss's broken core."}
        ]
    }
}

for _f_key, _f_enrich in _INITIAL_FACTION_BOARDS_AND_VENDORS.items():
    if _f_key in EXPANDED_FACTIONS:
        for _ek, _ev in _f_enrich.items():
            EXPANDED_FACTIONS[_f_key].setdefault(_ek, _ev)


GLOBAL_PLANETARY_FACTIONS = {
    "pan_american_enclave": {
        "id": "pan_american_enclave",
        "name": "The Pan-American Enclave",
        "icon": "🦅",
        "leader": "Supreme Commander Marcus Sterling",
        "headquarters": "Cheyenne Mountain Aether-Bunker & Eastern Seaboard Command",
        "gps_coordinates": "38.7441° N, 104.8469° W",
        "description": (
            "Continental military-industrial coalition uniting surviving North and South American defense grids, "
            "National Guard baronies, and heavy rail-artillery divisions to reclaim fractured urban sectors."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "Enclave Mk-V Rail-Carbine", "cost_col": 850, "type": "weapon", "effect": "2d10+5 Kinetic/Radiant, Armor-Piercing"},
            {"name": "Cheyenne Composite Exo-Plate", "cost_col": 1100, "type": "armor", "effect": "Heavy Armor, DR 4, +2 STR"},
            {"name": "Continental MRE Ration Crate", "cost_col": 180, "type": "consumable", "effect": "Full Party Heal +50 HP & Stamina"},
            {"name": "Tactical Bunker-Buster Charge", "cost_col": 420, "type": "explosive", "effect": "5d10 Force/Fire DMG vs Fortifications"},
            {"name": "NORAD Telemetry Uplink Chip", "cost_col": 600, "type": "accessory", "effect": "+3 Party Initiative & Overwatch Radar"}
        ],
        "quest_board": [
            {"id": "pae_q1", "title": "Re-establish the I-80 Transcontinental Relay", "reward_col": 600, "rep_gain": 20, "desc": "Link the Warren County radio spire to the Cheyenne Mountain carrier wave."},
            {"id": "pae_q2", "title": "Recover the Downed Valkyrie Gunship", "reward_col": 850, "rep_gain": 25, "desc": "Secure the black-box flight core from the Delaware Water Gap crash site."},
            {"id": "pae_q3", "title": "Clear the Appalachia Rail-Spur", "reward_col": 1100, "rep_gain": 30, "desc": "Destroy the siege-golem blocking the armored supply train from Pennsylvania."},
            {"id": "pae_q4", "title": "Operation: Manhattan Obelisk Recon", "reward_col": 1600, "rep_gain": 40, "desc": "Transmit live radiation and void-tear telemetry from the Hudson exclusion zone."}
        ]
    },
    "euro_bloc_coalition": {
        "id": "euro_bloc_coalition",
        "name": "The Euro-Bloc Aegis Coalition",
        "icon": "🛡️",
        "leader": "Grand Marshal Geneviève de Valois",
        "headquarters": "Geneva CERN Leyline Ring & Alpine Citadel",
        "gps_coordinates": "46.2330° N, 6.0557° E",
        "description": (
            "Trans-European alliance centered around the weaponized CERN Super-Collider ring in Geneva, blending "
            "chivalric Knight-Order shock lancers with high-energy particle barrier physics."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "CERN Hadron-Lance", "cost_col": 920, "type": "weapon", "effect": "2d12+5 Force/Radiant, Pierces DR"},
            {"name": "Geneva Particle-Aegis Shield", "cost_col": 880, "type": "shield", "effect": "+4 AC & Deflects Beam/Spell Attacks"},
            {"name": "Alpine Edelweiss Vital-Tonic", "cost_col": 210, "type": "consumable", "effect": "Heals +45 HP & +2 Saving Throws"},
            {"name": "Templar Chivalric Full-Plate", "cost_col": 1150, "type": "armor", "effect": "Heavy Armor, DR 4, Fear Immunity"},
            {"name": "Collider Flux Stabilizer", "cost_col": 540, "type": "accessory", "effect": "Reduces Ability Resource Costs by 20%"}
        ],
        "quest_board": [
            {"id": "ebc_q1", "title": "Sync the Trans-Atlantic Cable Node", "reward_col": 650, "rep_gain": 20, "desc": "Repair the optical leyline repeater on the New Jersey coast."},
            {"id": "ebc_q2", "title": "Exchange Particle-Containment Blueprints", "reward_col": 800, "rep_gain": 25, "desc": "Deliver Princeton's cyclotron data to the Euro-Bloc envoy."},
            {"id": "ebc_q3", "title": "Hunt the Rift-Spawned Wyvern", "reward_col": 1200, "rep_gain": 30, "desc": "Slay the invasive Alpine drake roosting atop the transmission tower."},
            {"id": "ebc_q4", "title": "Stabilize the Hadron Harmonic Bridge", "reward_col": 1550, "rep_gain": 40, "desc": "Defend the harmonic portal anchor during a Class-5 Glitch Surge."}
        ]
    },
    "tokyo_override": {
        "id": "tokyo_override",
        "name": "The Tokyo Override Syndicate",
        "icon": "⚡",
        "leader": "Prime Architect Kenji 'Zero-Frame' Takahashi",
        "headquarters": "Akihabara Neon-Spire & Shibuya Root-Server Hub",
        "gps_coordinates": "35.6984° N, 139.7731° E",
        "description": (
            "Hyper-advanced cyber-arcanist collective operating out of Tokyo's merged server-spires. Specializes in "
            "frame-data manipulation, neural overclocking, katana-script compilation, and Cardinal kernel exploits."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "Akihabara Monomolecular Odachi", "cost_col": 980, "type": "weapon", "effect": "2d10+6 Slashing/Lightning, +15% Crit"},
            {"name": "Shibuya Frame-Skip Sandals", "cost_col": 640, "type": "accessory", "effect": "+15ft Speed & Free Disengage"},
            {"name": "Overclocked Cyber-Ramen Bowl", "cost_col": 160, "type": "consumable", "effect": "+40 HP, Haste 2 turns & -15 Strain"},
            {"name": "Neon-Weave Shinobi Trench", "cost_col": 950, "type": "armor", "effect": "Light Armor, DR 3, +4 Evasion/Stealth"},
            {"name": "Zero-Frame Exploit Cartridge", "cost_col": 720, "type": "consumable", "effect": "Guarantees Critical Hit on next Dual-Tech"}
        ],
        "quest_board": [
            {"id": "tokyo_q1", "title": "Ping the Argus-Aether Mirror Server", "reward_col": 620, "rep_gain": 20, "desc": "Help Ren Sasaki cross-reference his Intern #0492 badge with the Shibuya registry."},
            {"id": "tokyo_q2", "title": "Upload Boss Frame-Data Telemetry", "reward_col": 890, "rep_gain": 25, "desc": "Record 10 perfect dodge timings against Sector 1 elites."},
            {"id": "tokyo_q3", "title": "Purge the Recursive Malware Daemon", "reward_col": 1250, "rep_gain": 30, "desc": "Eliminate the self-replicating phantom rogue in the Pohatcong seam."},
            {"id": "tokyo_q4", "title": "Compile the Overlord Zero-Day", "reward_col": 1700, "rep_gain": 40, "desc": "Execute a frame-perfect Dual-Tech finisher on a Floor Boss."}
        ]
    },
    "pacific_trench_directorate": {
        "id": "pacific_trench_directorate",
        "name": "The Pacific Trench Directorate",
        "icon": "🌊",
        "leader": "Fleet Admiral Sora Vance-Kuroda",
        "headquarters": "Mariana Bathysphere Citadel & Pearl Abyssal Dock",
        "gps_coordinates": "11.3493° N, 142.1996° E",
        "description": (
            "Deep-ocean thalassic superpower controlling the bathysphere arcologies, nuclear submarine fleets, and "
            "abyssal leviathan harvesters along the Pacific Ring of Fire."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "Mariana High-Pressure Harpoon Cannon", "cost_col": 890, "type": "weapon", "effect": "2d10+5 Piercing/Cold, Reels target"},
            {"name": "Bathysphere Titanium Diving Carapace", "cost_col": 1080, "type": "armor", "effect": "Heavy Armor, DR 4, Cold/Pressure Immunity"},
            {"name": "Abyssal Leviathan Oil Flask", "cost_col": 230, "type": "consumable", "effect": "Grants Freedom of Movement & +20 Temp HP"},
            {"name": "Hydro-Sonar Pulse Beacon", "cost_col": 480, "type": "tool", "effect": "Reveals all submerged/burrowed enemies in 100ft"},
            {"name": "Trench-Core Pearl Amulet", "cost_col": 670, "type": "accessory", "effect": "+2 WIS/CON & Water-Breathing"}
        ],
        "quest_board": [
            {"id": "ptd_q1", "title": "Sample the Delaware Tidal Anomaly", "reward_col": 580, "rep_gain": 20, "desc": "Collect deep-river brine mutations from the Phillipsburg confluence."},
            {"id": "ptd_q2", "title": "Salvage the Flooded Mine Pump-Rig", "reward_col": 820, "rep_gain": 25, "desc": "Drain the lower sump of Oxford Adit Seven using Directorate hydro-seals."},
            {"id": "ptd_q3", "title": "Slay the Flooded Crypt Kraken-Spawn", "reward_col": 1150, "rep_gain": 30, "desc": "Destroy the tentacled aberration lurking in the Musconetcong reservoir."},
            {"id": "ptd_q4", "title": "Anchor the Bathysphere Sonar Relay", "reward_col": 1500, "rep_gain": 40, "desc": "Connect Sector 1's subterranean aquifer map to the Pacific Trench grid."}
        ]
    },
    "eurasian_steppe_armada": {
        "id": "eurasian_steppe_armada",
        "name": "The Eurasian Steppe Land-Armada",
        "icon": "🚂",
        "leader": "Warmaster Alexei Iron-Tread",
        "headquarters": "Trans-Siberian Dreadnought Train 'Krasny Titan'",
        "gps_coordinates": "55.0084° N, 82.9357° E",
        "description": (
            "Nomadic fleet of nuclear- and coal-aether-powered armored dreadnought trains and mammoth-mounted "
            "cavalry roaring across the fractured Eurasian steppes."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "Krasny Titan Rotary Siege-Hammer", "cost_col": 960, "type": "weapon", "effect": "2d12+6 Bludgeoning/Fire, +35 Break Gauge"},
            {"name": "Steppe Mammoth-Fur & Boiler Plate", "cost_col": 1050, "type": "armor", "effect": "Heavy Armor, DR 4, Cold Immunity"},
            {"name": "Locomotive Vodka-Aether Flask", "cost_col": 150, "type": "consumable", "effect": "+25 Temp HP, +3 STR & Fear Immunity"},
            {"name": "Armored Train Flak-Shield", "cost_col": 790, "type": "shield", "effect": "+3 AC & 50% Explosive Damage Reduction"},
            {"name": "Piston-Driven Spur Boots", "cost_col": 510, "type": "accessory", "effect": "+2d8 Charge Impact DMG"}
        ],
        "quest_board": [
            {"id": "esa_q1", "title": "Clear the Lehigh-Hudson Rail Gauge", "reward_col": 610, "rep_gain": 20, "desc": "Reconnect the broken steel tracks outside Bethlehem Steel Works."},
            {"id": "esa_q2", "title": "Fuel the Dreadnought Boiler", "reward_col": 840, "rep_gain": 25, "desc": "Deliver 500 lbs of high-grade Oxford anthracite to the Armada liaison."},
            {"id": "esa_q3", "title": "Break the Siege-Beast Stampede", "reward_col": 1180, "rep_gain": 30, "desc": "Halt the armored rhino-chimeras charging the Washington rail depot."},
            {"id": "esa_q4", "title": "Refit Unit PX-09's Locomotive Piston", "reward_col": 1580, "rep_gain": 40, "desc": "Synchronize Titus Sterling's 1898 steam-boiler with Armada dreadnought specs."}
        ]
    },
    "orbital_watch": {
        "id": "orbital_watch",
        "name": "The Orbital Watch (Lagrange Station Alpha)",
        "icon": "🛰️",
        "leader": "Director-General Astrid Lindholm",
        "headquarters": "ISS-Aethelgard Orbital Ring & High Point Uplink",
        "gps_coordinates": "0.0000° N, 0.0000° E (Low-Earth Orbit / 408 km Altitude)",
        "description": (
            "Remnant coalition of astronauts, satellite engineers, and chronomancers aboard the tethered Low-Earth "
            "Orbit station ring who escaped ground-level Initialization and provide orbital tungsten-rod kinetic "
            "strikes and planetary telemetry."
        ),
        "reputation_track": {"current": 0, "min": -100, "max": 100, "tier": "Neutral"},
        "vendor_inventory": [
            {"name": "Orbital Targeting Laser Designator", "cost_col": 1200, "type": "weapon", "effect": "Calls 'Rod from God' 6d10 Kinetic/Radiant Strike"},
            {"name": "Zero-G EVA Aether-Suit", "cost_col": 1120, "type": "armor", "effect": "Medium Armor, DR 3, Vacuum/Radiation/Fall Immunity"},
            {"name": "Freeze-Dried Astral Ration", "cost_col": 170, "type": "consumable", "effect": "Restores +35 HP & +35 Aetheric Flux"},
            {"name": "Lagrange Gyro-Stabilizer", "cost_col": 630, "type": "accessory", "effect": "Immunity to Prone, Knockback & Gravity Crush"},
            {"name": "Satellite Telemetry Visor", "cost_col": 780, "type": "accessory", "effect": "+4 Ranged Hit & Ignores Long-Range Penalties"}
        ],
        "quest_board": [
            {"id": "ow_q1", "title": "Align the High Point Dish", "reward_col": 640, "rep_gain": 20, "desc": "Assist Lyra Stargaze in locking the observatory dish onto Lagrange Station Alpha."},
            {"id": "ow_q2", "title": "Recover the Fallen Re-Entry Capsule", "reward_col": 880, "rep_gain": 25, "desc": "Retrieve the orbital drop-pod from the Jenny Jump canopy."},
            {"id": "ow_q3", "title": "Paint the Sector Overlord Target", "reward_col": 1220, "rep_gain": 30, "desc": "Hold a laser target lock on a boss for 3 consecutive rounds."},
            {"id": "ow_q4", "title": "Bypass the Violet Polygon Sky-Shield", "reward_col": 1750, "rep_gain": 40, "desc": "Open a clear orbital firing aperture through the Cardinal atmospheric barrier."}
        ]
    }
}


# ==============================================================================
# 9. CANONICAL ALIAS EXPORTS & COMPATIBILITY HELPERS (AC3.1 & AC3.2)
# ==============================================================================

EXTENDED_COMPANIONS = EXPANDED_COMPANIONS
EXTENDED_DUAL_TECH_COMBOS = EXPANDED_DUAL_TECH_COMBOS
EXTENDED_REGIONAL_FACTIONS = EXPANDED_FACTIONS

DEFAULT_FACTION_REPUTATION = {f_id: 0 for f_id in EXPANDED_FACTIONS.keys()}
FACTION_TIER_THRESHOLDS = {
    -75: "Hated",
    -50: "Hostile",
    -25: "Unfriendly",
    0: "Neutral",
    25: "Friendly",
    50: "Honored",
    75: "Exalted",
}


def resolve_companion_key(identifier):
    """Resolves any companion name, snake_case key, or entity_id to its canonical EXPANDED_COMPANIONS key."""
    return EXPANDED_COMPANIONS._resolve(identifier)


def get_companion_profile(identifier):
    """Returns a deep copy of any of the 23 companion profiles."""
    return get_expanded_companion(identifier)


def resolve_dual_tech_key(combo_id):
    """Resolves any Dual-Tech combo ID or legacy alias to its canonical EXPANDED_DUAL_TECH_COMBOS key."""
    return EXPANDED_DUAL_TECH_COMBOS._resolve(combo_id)


def get_dual_tech_for_companion(companion_name, combo_id=None):
    """Returns the Dual-Tech combo dictionary for a given companion or combo_id."""
    if combo_id and combo_id in EXPANDED_DUAL_TECH_COMBOS:
        return copy.deepcopy(EXPANDED_DUAL_TECH_COMBOS[combo_id])
    return get_expanded_dual_tech(companion_name)


def resolve_faction_key(faction_id):
    """Resolves any regional faction ID or alias to its canonical EXPANDED_FACTIONS key."""
    return EXPANDED_FACTIONS._resolve(faction_id)


def get_faction_profile(faction_id):
    """Returns a deep copy of a regional or global planetary faction profile."""
    if faction_id in GLOBAL_PLANETARY_FACTIONS:
        return copy.deepcopy(GLOBAL_PLANETARY_FACTIONS[faction_id])
    return get_expanded_faction(faction_id)


def compute_faction_standing_tier(score):
    """Computes standing tier string from numeric faction reputation score."""
    val = int(score)
    if val >= 75:
        return "Exalted"
    if val >= 50:
        return "Honored"
    if val >= 25:
        return "Friendly"
    if val <= -75:
        return "Hated"
    if val <= -50:
        return "Hostile"
    if val <= -25:
        return "Unfriendly"
    return "Neutral"

