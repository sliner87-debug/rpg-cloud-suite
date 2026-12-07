"""
Progression & Lineages Expansion Engine for The Fractured Overlay (SAO TTRPG V2)
================================================================================
Implements Requirement R1 (Section 1 Expansion):
1. EXTENDED_CLASS_FEATS_TREE: Option 2 Cadence Base Class Feats (Levels 1, 3, 6, 10, 15, 20)
   across all 8 Core Classes + 4 Legacy Aliases, plus 5->10 Active Ability Slot expansion at Lv 11+.
2. CLASS_EVOLUTION_TREES: Option 2 Modular 10-Level Evolution Trees for Tier 2 Paragon (Lv 20-30,
   24 Subclasses) and Tier 3 Sovereign (Lv 30-40, 24 Subclasses) with 3-stage progression packages.
3. EXTENDED_SKILL_MILESTONES: All 24 Canonical Skills across all 7 Mastery Thresholds
   ("25", "50", "100", "250", "500", "750", "1000") = 168 canonical milestone perks.
4. EXTENDED_RACIAL_LINEAGES: All 47 Playable & World Lineages (20 Core + 27 Quad-State Atlas
   Dispersed Lineages) with stat mods, size, weight, 3-4 racial abilities (including flaws),
   100-Mile Atlas enclave strongholds, and Golem/Bio Graft metabolic interaction rules.
"""

import copy


class MilestoneThresholdDict(dict):
    """
    A dictionary for skill milestone thresholds ("25", "50", "100", "250", "500", "750", "1000")
    that transparently accepts both string keys ("50") and integer keys (50) for full backwards
    compatibility with mechanics.py while preserving canonical string keys.
    """
    def __getitem__(self, key):
        str_k = str(key)
        if super().__contains__(str_k):
            return super().__getitem__(str_k)
        return super().__getitem__(key)

    def __contains__(self, key):
        return super().__contains__(str(key)) or super().__contains__(key)

    def get(self, key, default=None):
        str_k = str(key)
        if super().__contains__(str_k):
            return super().__getitem__(str_k)
        return super().get(key, default)


# ==============================================================================
# 1. EXTENDED_CLASS_FEATS_TREE (Option 2 Cadence — Base Class Levels 1 to 20)
# ==============================================================================

def get_active_ability_slot_limit(level: int, has_neural_overclock_cortex: bool = False) -> int:
    """
    Returns the Active Class Ability Matrix slot limit for a given character level.
    - Levels 1 to 10: 5 Active Slots
    - Levels 11+: 10 Active Slots
    - +1 bonus slot if Neural Overclock Cortex graft is installed.
    """
    try:
        lvl = int(level)
    except (ValueError, TypeError):
        lvl = 1
    base_slots = 5 if lvl <= 10 else 10
    return base_slots + (1 if has_neural_overclock_cortex else 0)


EXTENDED_CLASS_FEATS_TREE = {
    "warrior": {
        "title": "Warrior (Frontline Anchor)",
        "resource": {"name": "Poise & Threat", "max": 100, "start": 0, "type": "poise"},
        "level_1": [
            "Shield Wall Stance (Active): Enter fortified defensive stance; gain +3 AC and Advantage on CON saves, movement halved.",
            "Taunting War-Cry (Active): Spend 20 Poise to force enemies within 30ft to make a WIS save (DC 13) or focus attacks on you."
        ],
        "level_3": [
            {"id": "A", "name": "Unyielding Mass", "type": "Passive", "cost": "0 Poise", "desc": "Max Poise increased by +25. You cannot be knocked down or moved against your will by creatures equal or smaller."},
            {"id": "B", "name": "Retaliatory Bulwark", "type": "Passive", "cost": "0 Poise", "desc": "Successfully blocking an attack reflects 1d6 + CON mod kinetic damage back to attacker."},
            {"id": "C", "name": "Inspiring Bastion", "type": "Active", "cost": "30 Poise", "desc": "Spend 30 Poise to rally companions within 30ft; grants +10 temporary HP for 3 turns."}
        ],
        "level_6": [
            {"id": "A", "name": "Guard Break", "type": "Active", "cost": "40 Poise", "desc": "Spend 40 Poise on melee strike to shatter enemy defenses, reducing target AC by -3 for 2 turns."},
            {"id": "B", "name": "Bodyguard Intercept", "type": "Reaction", "cost": "15 Poise", "desc": "When an adjacent ally is struck, instantly swap positions and absorb the hit using your Armor Class."},
            {"id": "C", "name": "Seismic Tremor", "type": "Active", "cost": "35 Poise", "desc": "Slam weapon into ground, dealing 2d8 bludgeoning damage and knocking down enemies in 10ft."}
        ],
        "level_10": [
            {"id": "A", "name": "Unbreakable Bastion", "type": "Passive", "cost": "0 Poise", "desc": "Gain 10% resistance to all physical damage. Max Poise increased to 125."},
            {"id": "B", "name": "Colossus Cleave", "type": "Active", "cost": "50 Poise", "desc": "Spend 50 Poise to swing in a 180-degree arc, dealing weapon damage + 2d10 to all adjacent foes."},
            {"id": "C", "name": "Battlefield Commander", "type": "Active", "cost": "40 Poise", "desc": "Spend 40 Poise to command all party members to strike simultaneously with Advantage."}
        ],
        "level_15": [
            {"id": "A", "name": "Aegis of the Iron Valley", "type": "Reaction", "cost": "45 Poise", "desc": "When a boss telegraph or AoE blast targets your party within 20ft, plant your shield/weapon to erect a directional shock-wall, reducing party damage taken by 4d10 + CON mod and generating +30 Threat."},
            {"id": "B", "name": "Spine-Shatter Piledriver", "type": "Active", "cost": "60 Poise", "desc": "Grapple and slam a Medium or Large enemy into the bedrock for 5d10 + STR bludgeoning damage; forces a DC 17 CON save or inflicts [Stunned] and [Fractured Armor (-4 AC)] for 2 turns."},
            {"id": "C", "name": "Blood-Forged Poise Engine", "type": "Passive", "cost": "0 Poise", "desc": "Max Poise increases by +50. Whenever you drop below 50% HP, you regenerate +20 Poise at the start of each turn and gain +2d6 bonus kinetic damage on all heavy weapon swings."}
        ],
        "level_20": [
            {"id": "A", "name": "Immortal Vanguard Stand", "type": "Active", "cost": "80 Poise", "desc": "For 3 rounds, your HP cannot drop below 1 from any non-execution source, your AC increases by +4, and every enemy within 30ft must pass a DC 19 WIS save or be locked onto you in forced aggro."},
            {"id": "B", "name": "Tectonic Sundering Strike", "type": "Active", "cost": "75 Poise", "desc": "Deliver an overhead earth-splitting cleave that propagates a 40ft fault line, dealing 8d10 + STR slashing/bludgeoning damage, ignoring 50% physical DR, and knocking all targets Prone (DC 19 DEX save)."},
            {"id": "C", "name": "Titan's Counter-Vortex", "type": "Reaction", "cost": "50 Poise", "desc": "When struck by a melee or ranged physical attack, negate 100% of the damage and immediately unleash a 15ft whirlwind riposte dealing 4d12 + STR slashing damage to all nearby enemies."}
        ]
    },
    "mage": {
        "title": "Mage (Aether-Weaver)",
        "resource": {"name": "Aetheric Flux", "max": 50, "start": 50, "type": "flux"},
        "level_1": [
            "Arcane Ward (Active): Conjure aetheric barrier absorbing up to 25 + (5 x Lvl) damage.",
            "Aetheric Dart (Active): Fire concentrated force bolt dealing 1d8 + INT mod force damage (costs 5 Flux)."
        ],
        "level_3": [
            {"id": "A", "name": "Mana Forking", "type": "Passive", "cost": "0 Flux", "desc": "Single-target offensive spells have a 35% chance to fork and strike a second adjacent target for half damage."},
            {"id": "B", "name": "Leyline Conduit", "type": "Passive", "cost": "0 Flux", "desc": "Standing within 15ft of an aether conduit doubles Flux regeneration to +20 Flux/turn."},
            {"id": "C", "name": "Kinetic Repulsion Pulse", "type": "Reaction", "cost": "15 Flux", "desc": "When an enemy enters melee reach, spend 15 Flux to trigger a shockwave pushing them back 15ft."}
        ],
        "level_6": [
            {"id": "A", "name": "Overcharge Singularity", "type": "Active", "cost": "40 Flux", "desc": "Spend 40 Flux to unleash a localized gravity vortex dealing 3d10 force damage in 15ft radius."},
            {"id": "B", "name": "Dimensional Blink", "type": "Active", "cost": "20 Flux", "desc": "Spend 20 Flux to instantaneously teleport up to 30ft to an unoccupied space in line of sight."},
            {"id": "C", "name": "Crystalline Rail-Lance", "type": "Active", "cost": "25 Flux", "desc": "Spend 25 Flux to fire a crystalline beam piercing up to 3 enemies in a straight line."}
        ],
        "level_10": [
            {"id": "A", "name": "Arcane Conduit Overdrive", "type": "Passive", "cost": "0 Flux", "desc": "Spells deal 20% increased force/elemental damage when cast at or above 30 Flux."},
            {"id": "B", "name": "Event Horizon", "type": "Active", "cost": "45 Flux", "desc": "Spend 45 Flux to create a gravitational collapse that pulls enemies in 30ft and immobilizes them."},
            {"id": "C", "name": "Aetheric Aegis", "type": "Active", "cost": "35 Flux", "desc": "Spend 35 Flux to grant all party members a 30 HP protective energy barrier for 3 turns."}
        ],
        "level_15": [
            {"id": "A", "name": "Prismatic Refraction Matrix", "type": "Reaction", "cost": "25 Flux", "desc": "When targeted by an elemental or arcane attack, halve the incoming damage and refract a beam of matching energy back at the caster for 4d8 + INT mod damage (DC 17 DEX save for half)."},
            {"id": "B", "name": "Twin-Core Spellweaver", "type": "Passive", "cost": "0 Flux", "desc": "Max Aetheric Flux increases by +25 (to 75). Once per combat encounter, you may cast two slotted spells with a combined cost of 45 Flux or less as a single Standard Action."},
            {"id": "C", "name": "Meteorite Star-Fall", "type": "Active", "cost": "50 Flux", "desc": "Call down three condensed aether-meteorites in a 25ft radius within 120ft; each impact deals 3d8 fire + 3d8 force damage and leaves burning leyline slag (2d6 fire/turn, DC 17 DEX save)."}
        ],
        "level_20": [
            {"id": "A", "name": "Collapse of the Seventh Seal", "type": "Active", "cost": "70 Flux", "desc": "Detonate a 30ft arcane implosion dealing 10d10 + INT mod pure force damage, stripping all magical barriers/buffs, and silencing affected targets for 2 turns (DC 19 CON save halves damage and negates silence)."},
            {"id": "B", "name": "Infinite Leyline Reservoir", "type": "Passive", "cost": "0 Flux", "desc": "Max Aetheric Flux increases by +25 (to 100). Critical spell hits refund 50% of their Flux cost and reduce all active spell cooldowns by 1 round."},
            {"id": "C", "name": "Chrono-Spatial Phase Mirror", "type": "Reaction", "cost": "40 Flux", "desc": "When an attack would reduce you below 25% HP, swap coordinates with a solidified mana-clone up to 60ft away; the clone shatters in a 15ft blast dealing 5d10 force damage and stunning foes (DC 18 WIS save)."}
        ]
    },
    "cleric": {
        "title": "Cleric (Spire Templar)",
        "resource": {"name": "Devotion & Grace", "max": 100, "start": 50, "type": "devotion"},
        "level_1": [
            "Sanctified Ward (Active Stance): Project 15ft aura; allies within gain +2 to saving throws and +1 AC.",
            "Purifying Grace (Active): Spend 25 Devotion to heal ally for 2d8 + WIS mod and cleanse one bleed/poison."
        ],
        "level_3": [
            {"id": "A", "name": "Consecrated Smite", "type": "Passive", "cost": "0 Devotion", "desc": "Melee strikes generate +10 Devotion and deal +1d6 radiant damage against corrupt/undead foes."},
            {"id": "B", "name": "Martyr's Exchange", "type": "Reaction", "cost": "30 Devotion", "desc": "When an ally in 30ft takes lethal damage, spend 30 Devotion to absorb 50% onto yourself."},
            {"id": "C", "name": "Cleansing Radiance", "type": "Active", "cost": "35 Devotion", "desc": "Spend 35 Devotion to emit a pulse that blinds adjacent enemies and grants allies +15 temp HP."}
        ],
        "level_6": [
            {"id": "A", "name": "Aegis of the Spire", "type": "Active", "cost": "50 Devotion", "desc": "Spend 50 Devotion to project a golden dome for 2 turns preventing all enemy projectile entry."},
            {"id": "B", "name": "Rebuke the Corrupt", "type": "Active", "cost": "40 Devotion", "desc": "Unleash pillar of light dealing 3d8 + WIS mod radiant damage and knocking down aberrant targets."},
            {"id": "C", "name": "Divine Resurgence", "type": "Passive", "cost": "0 Devotion", "desc": "Once per day, when HP drops to 0, instantly revive at 25% HP and emit radial heal pulse."}
        ],
        "level_10": [
            {"id": "A", "name": "Wrath of the Heavens", "type": "Active", "cost": "50 Devotion", "desc": "Spend 50 Devotion to call down radiant storm dealing 4d8 radiant damage and applying Blindness."},
            {"id": "B", "name": "Hand of Salvation", "type": "Active", "cost": "45 Devotion", "desc": "Spend 45 Devotion to fully heal an ally below 25% HP and grant them Immunity to all damage for 1 turn."},
            {"id": "C", "name": "Aura of the Incorruptible", "type": "Passive", "cost": "0 Devotion", "desc": "All party members within 30ft gain +3 to all saving throws and immune to Fear and Charm."}
        ],
        "level_15": [
            {"id": "A", "name": "Cathedral of Solar Chains", "type": "Active", "cost": "60 Devotion", "desc": "Anchor 4 pillars of solar light in a 25ft square; enemies inside take 4d10 radiant damage per turn and cannot teleport or dash out unless they pass a DC 17 CHA save, while allies inside heal 2d8 HP/turn."},
            {"id": "B", "name": "Inquisitor's Verdict", "type": "Active", "cost": "55 Devotion", "desc": "Brand a high-threat target for 3 turns; melee and spell attacks against the branded foe deal +2d8 radiant damage and restore 10 HP + 5 Devotion to the attacker."},
            {"id": "C", "name": "Grace Overflow Covenant", "type": "Passive", "cost": "0 Devotion", "desc": "Whenever your healing exceeds an ally's Maximum HP, 100% of the overhealing is converted into a Radiant Ward (up to 40% of their Max HP) that grants +2 AC while active."}
        ],
        "level_20": [
            {"id": "A", "name": "Miracle of the Undying Choir", "type": "Active", "cost": "85 Devotion", "desc": "Emit a 40ft sanctuary hymn that restores 8d10 + WIS mod HP to all allies, revives any fallen party member in the 10-second shatter window to 50% HP, and purges all curses, bleeds, and system debuffs."},
            {"id": "B", "name": "Hammer of the Dawn-Star", "type": "Active", "cost": "75 Devotion", "desc": "Condense solar fire into your weapon and strike the ground, dealing 9d10 + WIS mod radiant/bludgeoning damage in a 25ft radius and inflicting [Solar Blindness] and -25% Radiant Resistance (DC 19 CON save)."},
            {"id": "C", "name": "Seraphic Wings of Intercession", "type": "Reaction", "cost": "50 Devotion", "desc": "When an ally within 60ft would be reduced to 0 HP, teleport beside them on wings of hard-light, negate the triggering damage completely, and retaliate with a 3d10 radiant shockwave."}
        ]
    },
    "thief": {
        "title": "Thief (Shadow Infiltrator)",
        "resource": {"name": "Momentum Dice", "max": 5, "start": 1, "type": "momentum"},
        "level_1": [
            "Shadow Footwork (Active Stance): Gain +2 to Dodge DC and ignore terrain movement penalties.",
            "Serrated Backstab (Active): Spend 1 Momentum to strike from stealth or flank for +2d6 precision bleed damage."
        ],
        "level_3": [
            {"id": "A", "name": "Fluid Evasion", "type": "Passive", "cost": "0 Momentum", "desc": "Whenever an enemy misses an attack against you, immediately generate +1 Momentum die."},
            {"id": "B", "name": "Pocket Blind", "type": "Active", "cost": "1 Momentum", "desc": "Spend 1 Momentum die to blind target eyes; target suffers Disadvantage on attack rolls for 2 turns."},
            {"id": "C", "name": "Opportunistic Sprint", "type": "Active", "cost": "1 Momentum", "desc": "Spend 1 Momentum die to take Dash and Disengage simultaneously as a free bonus action."}
        ],
        "level_6": [
            {"id": "A", "name": "Shadow-Vanish", "type": "Active", "cost": "2 Momentum", "desc": "Spend 2 Momentum dice to drop smoke pellet and re-enter full Stealth in plain sight."},
            {"id": "B", "name": "Severing Tendon", "type": "Active", "cost": "2 Momentum", "desc": "Spend 2 Momentum on critical strike to reduce target movement to 0 and disable reaction attacks."},
            {"id": "C", "name": "Cunning Double-Strike", "type": "Passive", "cost": "0 Momentum", "desc": "Dual-wielding off-hand strikes have a 50% chance not to consume an action when spending Momentum."}
        ],
        "level_10": [
            {"id": "A", "name": "Death Lotus", "type": "Active", "cost": "3 Momentum", "desc": "Spend 3 Momentum to teleport between up to 4 enemies in 30ft, striking each for critical damage."},
            {"id": "B", "name": "Phase Shadow", "type": "Passive", "cost": "0 Momentum", "desc": "When dropping below 30% HP, automatically vanish into shadow for 2 turns without taking damage."},
            {"id": "C", "name": "Expose Fatal Flaw", "type": "Active", "cost": "2 Momentum", "desc": "Spend 2 Momentum to analyze target; all party members deal +50% critical damage to target for 2 turns."}
        ],
        "level_15": [
            {"id": "A", "name": "Umbral Doppelganger Swap", "type": "Reaction", "cost": "2 Momentum", "desc": "When targeted by an attack or AoE, leave behind a shadow decoy that absorbs the hit and explodes into blinding ink (DC 17 DEX save vs Blinded 2 turns) while you teleport 25ft behind the attacker."},
            {"id": "B", "name": "Arterial Exsanguination", "type": "Active", "cost": "3 Momentum", "desc": "Strike a bleeding or poisoned enemy to rupture every active DoT stack simultaneously for 6d8 + DEX piercing damage plus instant burst damage equal to 2 turns of all active bleed/poison effects."},
            {"id": "C", "name": "Relentless Tempo Engine", "type": "Passive", "cost": "0 Momentum", "desc": "Max Momentum Dice increases by +2 (to 7). Critical hits and Fatal Flaw triggers generate +2 Momentum Dice and grant +15ft movement speed for 1 round."}
        ],
        "level_20": [
            {"id": "A", "name": "Phantom Guillotine Execution", "type": "Active", "cost": "5 Momentum", "desc": "Step through the target's shadow to deliver a 7-hit monomolecular throat-and-heart combo dealing 10d8 + DEX slashing damage; if the target is below 30% HP, forces a DC 19 CON save or inflicts instant execution (or +10d8 true damage vs Bosses)."},
            {"id": "B", "name": "Ghost in the Collision Mesh", "type": "Passive", "cost": "0 Momentum", "desc": "While at 3 or more Momentum Dice, you gain Evasion (0 damage on successful DEX saves, half on failure), can move through enemy hitboxes and 1-foot walls, and cannot be detected by automated turrets or tremorsense."},
            {"id": "C", "name": "Midnight Curtain Hijack", "type": "Active", "cost": "4 Momentum", "desc": "Blanket a 30ft zone in pitch-black null-smoke for 3 turns; allies inside gain +3 AC and invisible ambush advantage, while enemies inside suffer -4 to hit and take +3d6 sneak attack damage from all sources."}
        ]
    },
    "ranger": {
        "title": "Ranger (Wilderness Marksman)",
        "resource": {"name": "Focus & Vantage", "max": 5, "start": 3, "type": "focus"},
        "level_1": [
            "Hunter's Mark (Active): Mark target within 60ft as quarry; attacks deal +1d6 damage and ignore cover.",
            "Deadeye Aim (Passive): Ranged attacks ignore cover and gain +2 to hit when standing still."
        ],
        "level_3": [
            {"id": "A", "name": "Predator's Camouflage", "type": "Passive", "cost": "0 Focus", "desc": "Advantage on Stealth in wild/ruined biomes; first shot from stealth does not break cover."},
            {"id": "B", "name": "Crippling Pin", "type": "Active", "cost": "1 Focus", "desc": "Spend 1 Focus charge to shoot enemy servo/leg; target movement reduced to 0 for 1 turn."},
            {"id": "C", "name": "Quick-Step Disengage", "type": "Reaction", "cost": "1 Focus", "desc": "When enemy closes to melee, spend 1 Focus to vault backward 15ft without provoking attacks of opportunity."}
        ],
        "level_6": [
            {"id": "A", "name": "Culling Shot", "type": "Active", "cost": "2 Focus", "desc": "Spend 2 Focus charges to fire execution shot; deals triple damage against targets below 30% HP."},
            {"id": "B", "name": "Shrapnel Rain", "type": "Active", "cost": "2 Focus", "desc": "Spend 2 Focus charges to blanket 20ft area with explosive shrapnel dealing 3d6 bleed damage."},
            {"id": "C", "name": "Wild Instincts", "type": "Passive", "cost": "0 Focus", "desc": "You can never be surprised in combat, and automatically roll with Advantage on Initiative checks."}
        ],
        "level_10": [
            {"id": "A", "name": "Apex Predator", "type": "Passive", "cost": "0 Focus", "desc": "Attacks against quarry expand critical threat range to 18-20 and deal x3 critical damage."},
            {"id": "B", "name": "Ballistic Barrage", "type": "Active", "cost": "3 Focus", "desc": "Spend 3 Focus charges to fire a stream of 5 piercing arrows into a single target."},
            {"id": "C", "name": "Perimeter Lockdown", "type": "Active", "cost": "2 Focus", "desc": "Spend 2 Focus charges to deploy a network of concealed trip-mines covering 40ft."}
        ],
        "level_15": [
            {"id": "A", "name": "Anti-Materiel Core Piercer", "type": "Active", "cost": "3 Focus", "desc": "Fire a hyper-velocity bodkin or runic slug in a 100ft line that pierces all enemies and cover, dealing 6d10 + DEX piercing damage, shattering shields, and inflicting [Sundering Bleed] (2d6/turn, DC 17 CON save)."},
            {"id": "B", "name": "Overwatch Kill-Box Protocol", "type": "Reaction", "cost": "2 Focus", "desc": "When any enemy within 90ft triggers a field trap, casts a spell, or attacks an ally, immediately fire an interrupt shot at +3 to hit dealing weapon damage + 3d8 and forcing a DC 17 Concentration/CON check to cancel their action."},
            {"id": "C", "name": "High-Ground Sovereign", "type": "Passive", "cost": "0 Focus", "desc": "Max Focus & Vantage increases by +2 (to 7). While elevated or more than 40ft from your target, you regenerate +2 Focus per turn and your ranged attacks ignore 35% of target Armor Class Bonus."}
        ],
        "level_20": [
            {"id": "A", "name": "Starfall Arrow of the Kittatinny", "type": "Active", "cost": "5 Focus", "desc": "Loose an aether-charged zenith projectile that splits mid-flight into a 30ft storm of 12 kinetic lances, dealing 10d8 + DEX piercing/force damage and pinning all surviving enemies to the ground for 2 turns (DC 19 STR save)."},
            {"id": "B", "name": "One Shot, One Extinction", "type": "Active", "cost": "4 Focus", "desc": "Spend a full aiming calibration to fire an un-dodgeable weakpoint shot at a marked Quarry within 300ft; automatic Critical Hit (x3 multiplier) dealing weapon damage + 6d12 piercing damage and blinding/crippling the target."},
            {"id": "C", "name": "Ghillie Wraith of the Pines", "type": "Passive", "cost": "0 Focus", "desc": "Eliminating an enemy or triggering a trap immediately resets your Stealth state and refunds 2 Focus. Attacks fired from Stealth deal +4d8 bonus ambush damage."}
        ]
    },
    "engineer": {
        "title": "Engineer / Artificer",
        "resource": {"name": "Heat & Overclock", "max": 100, "start": 0, "type": "heat"},
        "level_1": [
            "Deploy Sentry Turret (Active): Deploy kinetic/shock turret that fires 1d6 damage each turn (builds 20 Heat).",
            "Vent Overclock (Active): Vent Heat in 10ft frontal cone dealing damage equal to 50% of vented Heat."
        ],
        "level_3": [
            {"id": "A", "name": "Conductive Wiretap", "type": "Passive", "cost": "0 Heat", "desc": "Hacking enemy terminal/construct reveals sector stats and grants +2 to hit mechanized foes."},
            {"id": "B", "name": "Heat-Sink Plating", "type": "Passive", "cost": "0 Heat", "desc": "While Heat is above 50%, armor gains +3 AC and radiates 1d6 fire damage to melee attackers."},
            {"id": "C", "name": "Overclock Surge", "type": "Active", "cost": "40 Heat", "desc": "Spend 40 Heat to take an additional Standard Action on your current combat turn."}
        ],
        "level_6": [
            {"id": "A", "name": "Automated Decoy Drones", "type": "Active", "cost": "+25 Heat", "desc": "Deploy 2 holographic decoy drones that draw enemy attacks away from party for 2 turns."},
            {"id": "B", "name": "EMP Shock-Discharge", "type": "Active", "cost": "50 Heat", "desc": "Spend 50 Heat to discharge EMP burst that stuns constructs for 1 turn and disables energy weapons."},
            {"id": "C", "name": "Recursive Logic Virus", "type": "Active", "cost": "+30 Heat", "desc": "Upload corrupt logic into cybernetic/golem enemy, forcing it to attack nearest ally for 1 turn."}
        ],
        "level_10": [
            {"id": "A", "name": "Automated Siege Golem", "type": "Active", "cost": "+40 Heat", "desc": "Deploy heavy mechanized combat turret with 60 HP that taunts enemies and fires flak cannons."},
            {"id": "B", "name": "Core Melt Downcharge", "type": "Active", "cost": "100% Heat", "desc": "Vent 100% Heat into tactical blast dealing 5d10 thermal/kinetic damage in 20ft radius."},
            {"id": "C", "name": "Nanite Patch Field", "type": "Passive", "cost": "0 Heat", "desc": "Deploying gadgets or venting heat automatically repairs party armor and restores 10 HP."}
        ],
        "level_15": [
            {"id": "A", "name": "Railgun Capacitor Volley", "type": "Active", "cost": "50 Heat", "desc": "Channel accumulated Heat into a shoulder-mounted electromagnetic rail-cannon, firing a 90ft hyper-sonic slug for 6d10 + INT lightning/piercing damage that knocks back targets 20ft (DC 17 STR save)."},
            {"id": "B", "name": "Aegis Interceptor Pylons", "type": "Reaction", "cost": "+25 Heat", "desc": "When an enemy casts an AoE spell or fires a heavy projectile at the party, deploy two point-defense laser pylons that shoot down or ground the effect, reducing incoming party damage by 60%."},
            {"id": "C", "name": "Twin-Boiler Dynamo Core", "type": "Passive", "cost": "0 Heat", "desc": "Max Heat & Overclock threshold increases to 150 before Overheat warnings occur. You may maintain up to 3 active turrets/drones simultaneously, and each turret inherits 50% of your INT modifier to damage."}
        ],
        "level_20": [
            {"id": "A", "name": "Bessemer Titan Drop-Pod", "type": "Active", "cost": "+60 Heat", "desc": "Call down a heavily armored Mk-V Siege Automaton (150 HP, 20 AC) into a 20ft impact zone dealing 6d10 bludgeoning damage on landing; the Titan fights for 4 rounds with twin rotary aether-cannons (4d8/turn)."},
            {"id": "B", "name": "Supercritical Plasma Nova", "type": "Active", "cost": "100+ Heat", "desc": "Purge all accumulated Heat in a 30ft thermonuclear plasma ring dealing 10d10 + INT fire/lightning damage, melting 5 points of enemy AC, and granting you a 50 HP Magi-Tech Force Shield (DC 19 DEX save halves damage)."},
            {"id": "C", "name": "Master Artificer's Exo-Harness", "type": "Passive", "cost": "0 Heat", "desc": "Equipped weapons and armor never suffer durability loss in combat, Golem-Graft Strain capacity increases by +20, and all deployed turrets fire an extra synchronized salvo whenever you cast or shoot."}
        ]
    },
    "psion": {
        "title": "Psion / Phrenic",
        "resource": {"name": "Psi-Strain", "max": 100, "start": 0, "type": "strain"},
        "level_1": [
            "Kinetic Repulsion Barrier (Active Stance): Deflect projectiles (+3 AC vs ranged), builds +10% Strain/turn.",
            "Mind Spike (Active): Unleash psychic jolt dealing 1d10 + INT mod damage, bypassing armor (builds +15% Strain)."
        ],
        "level_3": [
            {"id": "A", "name": "High-Strain Resonance", "type": "Passive", "cost": "0% Strain", "desc": "While Psi-Strain is above 50%, all psychic abilities deal +25% bonus damage and +2 save DC."},
            {"id": "B", "name": "Telekinetic Toss", "type": "Active", "cost": "+20% Strain", "desc": "Hurl an enemy or heavy terrain object up to 30ft for 2d8 bludgeoning damage (builds +20% Strain)."},
            {"id": "C", "name": "Neural Dampening", "type": "Reaction", "cost": "+15% Strain", "desc": "When an ally suffers mental debuff, charm, or fear, spend 15% Strain to negate it instantly."}
        ],
        "level_6": [
            {"id": "A", "name": "Psychokinetic Implosion", "type": "Active", "cost": "+35% Strain", "desc": "Compress atmosphere in 15ft sphere, crushing for 3d10 force damage and pulling foes together (+35% Strain)."},
            {"id": "B", "name": "Neural Overwrite", "type": "Active", "cost": "+40% Strain", "desc": "Invade organic enemy motor cortex; contested WIS check to control target action for 1 turn (+40% Strain)."},
            {"id": "C", "name": "Subconscious Flush", "type": "Active", "cost": "-100% Strain", "desc": "Once per combat, instantly vent all Psi-Strain to 0%, deafening adjacent foes for 1 turn."}
        ],
        "level_10": [
            {"id": "A", "name": "Mind Over Matter", "type": "Passive", "cost": "0% Strain", "desc": "You can use INT modifier in place of STR or DEX for attack rolls, physical saves, and AC."},
            {"id": "B", "name": "Psionic Cataclysm", "type": "Active", "cost": "+40% Strain", "desc": "Suffer 40% Strain to detonate psychic shockwave dealing 5d8 force damage and stunning foes in 25ft."},
            {"id": "C", "name": "Neural Puppet Master", "type": "Active", "cost": "+35% Strain", "desc": "Suffer 35% Strain to seize complete control of an enemy commander or elite construct for 2 full turns."}
        ],
        "level_15": [
            {"id": "A", "name": "Synaptic Hemorrhage Lance", "type": "Active", "cost": "+30% Strain", "desc": "Project a spear of compressed psychic static through a target's mind, dealing 6d10 + INT psychic true damage (ignores physical AC and DR) and forcing a DC 18 INT save or inflicting [Amnesia] (cannot use active skills for 2 turns)."},
            {"id": "B", "name": "Vector Reflection Field", "type": "Reaction", "cost": "+20% Strain", "desc": "When targeted by a ranged projectile, boulder, or linear spell, invert its kinetic vector 180 degrees back at the attacker using your INT attack roll (+2d10 bonus kinetic damage)."},
            {"id": "C", "name": "Transcendental Ego Partition", "type": "Passive", "cost": "0% Strain", "desc": "Split your conscious mind into dual hemispheres: you can maintain two Concentration psionic effects simultaneously, and reaching 100% Psi-Strain no longer self-stuns—instead it vents 50% Strain as a 15ft 4d8 psychic pulse."}
        ],
        "level_20": [
            {"id": "A", "name": "Zero-G Psychokinetic Singularity", "type": "Active", "cost": "+50% Strain", "desc": "Nullify gravity in a 35ft radius for 2 rounds, lifting all enemies helplessly into the air (+4 to hit against them) before slamming them into the earth for 10d10 + INT force/bludgeoning damage (DC 19 STR save halves slam)."},
            {"id": "B", "name": "Hive-Mind Collective Dominate", "type": "Active", "cost": "+45% Strain", "desc": "Link the neural pathways of up to 4 enemies within 60ft (DC 19 WIS save); for 3 turns, whenever any linked enemy takes damage or a debuff, all other linked enemies suffer 50% of that exact damage and condition."},
            {"id": "C", "name": "Immortal Astral Projection", "type": "Passive", "cost": "0% Strain", "desc": "You hover 6 inches off the ground (immune to ground traps, caltrops, and difficult terrain), gain 25% resistance to psychic and force damage, and vent -15% Psi-Strain automatically whenever an enemy fails a saving throw against you."}
        ]
    },
    "pathless": {
        "title": "Pathless (Freeform Anomaly)",
        "resource": {"name": "Anomaly Resonance", "max": 100, "start": 0, "type": "resonance"},
        "level_1": [
            "Adaptive Weapon Mastery (Passive): Equip and dual-wield any weapon combination without off-hand penalties.",
            "Unshackled Potential (Passive): Can choose any 1 starting ability from any of the 7 anchor classes."
        ],
        "level_3": [
            {"id": "A", "name": "Cross-Discipline Synergy", "type": "Passive", "cost": "0 Resonance", "desc": "Executing a melee attack grants +2 to hit and +1d6 damage on your next ranged or magical action."},
            {"id": "B", "name": "Adaptive Will", "type": "Passive", "cost": "0 Resonance", "desc": "Max Anomaly Resonance increased to 125. Reroll one failed saving throw per combat encounter."},
            {"id": "C", "name": "System Glitch Step", "type": "Active", "cost": "25 Resonance", "desc": "Spend 25 Resonance to phase-shift through collision for 1 turn, passing through obstacles."}
        ],
        "level_6": [
            {"id": "A", "name": "Stolen Doctrine", "type": "Passive", "cost": "0 Resonance", "desc": "Choose any 1 Level 3 or Level 6 Class Feat from any of the seven anchor classes."},
            {"id": "B", "name": "Glitched Blade Edge", "type": "Active", "cost": "40 Resonance", "desc": "Spend 40 Resonance to coat weapons in null-void data; attacks bypass physical AC for 1 turn."},
            {"id": "C", "name": "Dual-Core Overclock", "type": "Active", "cost": "50 Resonance", "desc": "Spend 50 Resonance to gain an extra Standard Action this turn."}
        ],
        "level_10": [
            {"id": "A", "name": "Sovereign Glitch", "type": "Passive", "cost": "0 Resonance", "desc": "Equip weapons and armor of any grade or category without stat prerequisites or penalties."},
            {"id": "B", "name": "Dimensional Tear", "type": "Active", "cost": "50 Resonance", "desc": "Spend 50 Resonance to slash reality, dealing 4d12 null-void damage that bypasses all defenses."},
            {"id": "C", "name": "Limitless Resonance", "type": "Passive", "cost": "0 Resonance", "desc": "Max Resonance increased to 150. Generating Resonance restores 5% of max HP per trigger."}
        ],
        "level_15": [
            {"id": "A", "name": "Ouroboros Packet Spoofing", "type": "Reaction", "cost": "45 Resonance", "desc": "When an enemy boss or elite executes a signature ability within 60ft, intercept its Serpent-Script packet: reduce its damage to you by 50% and temporarily copy that exact ability into your Matrix for 2 rounds."},
            {"id": "B", "name": "Chimeric Doctrine Synthesis", "type": "Passive", "cost": "0 Resonance", "desc": "Select any 1 Level 10 or Level 15 Class Feat from any of the 7 anchor classes and permanently bind it to your character sheet; your Fused Abilities deal +2d8 bonus adaptive damage."},
            {"id": "C", "name": "Null-Vector Cascade", "type": "Active", "cost": "60 Resonance", "desc": "Unleash a 3-stage hybrid combo (1 melee strike, 1 ranged shot, 1 arcane pulse) in a single action, dealing 3d10 physical + 3d10 elemental + 3d10 true anomaly damage and scrambling target targeting AI (DC 17 WIS save)."}
        ],
        "level_20": [
            {"id": "A", "name": "Root-Kernel Breakpoint Slash", "type": "Active", "cost": "90 Resonance", "desc": "Freeze a 25ft spatial frame for 1.5 seconds and carve through the frozen hitboxes of all enemies inside for 10d12 + highest stat mod True Anomaly damage; ignores invulnerability phases and shatters Anti-Crystal wards."},
            {"id": "B", "name": "Unbound Matrix Omni-Slot", "type": "Passive", "cost": "0 Resonance", "desc": "Max Anomaly Resonance increases to 200, and your Active Ability Matrix gains +2 permanent Omni-Slots (up to 12 total). Switching slotted abilities in combat no longer requires an action."},
            {"id": "C", "name": "Paradox Reversal Protocol", "type": "Reaction", "cost": "75 Resonance", "desc": "Once per encounter when an attack would deal lethal damage or inflict a fatal status effect, invert the system outcome—healing for 50% of the would-be damage and reflecting the status condition back onto the source (DC 19 save)."}
        ]
    }
}

# Preserve legacy aliases with deep copies and canonical titles
EXTENDED_CLASS_FEATS_TREE["vanguard"] = copy.deepcopy(EXTENDED_CLASS_FEATS_TREE["warrior"])
EXTENDED_CLASS_FEATS_TREE["vanguard"]["title"] = "Vanguard (Heavy Frontliner)"
EXTENDED_CLASS_FEATS_TREE["magi_saboteur"] = copy.deepcopy(EXTENDED_CLASS_FEATS_TREE["engineer"])
EXTENDED_CLASS_FEATS_TREE["magi_saboteur"]["title"] = "Magi-Tech Saboteur"
EXTENDED_CLASS_FEATS_TREE["aether_slinger"] = copy.deepcopy(EXTENDED_CLASS_FEATS_TREE["mage"])
EXTENDED_CLASS_FEATS_TREE["aether_slinger"]["title"] = "Aether-Slinger"
EXTENDED_CLASS_FEATS_TREE["wilderness_ranger"] = copy.deepcopy(EXTENDED_CLASS_FEATS_TREE["ranger"])
EXTENDED_CLASS_FEATS_TREE["wilderness_ranger"]["title"] = "Wilderness Ranger"


# ==============================================================================
# 2. CLASS_EVOLUTION_TREES (Option 2 Cadence — Lv 20-30 Paragon & Lv 30-40 Sovereign)
# ==============================================================================
# Each of the 8 Core Classes contains:
# - tier_2 (Levels 20-30 Paragon Evolution: 3 Subclasses = 24 total)
#   * level_20_awakening: Resource mutation (+25% Max Resource & new trigger) + Awakening Passive
#   * level_25_core: Signature Active or Reaction Subclass Technique
#   * level_30_mastery: Tier 2 Mastery Capstone perk
# - tier_3 (Levels 30-40 Sovereign Evolution: 3 Subclasses = 24 total)
#   * level_30_awakening: Sovereign Resource Overwrite + Passive Immunity/Resistance
#   * level_35_domain: 30ft Battlefield Domain Aura
#   * level_40_capstone: Ultimate Level 40 Sovereign Execution / Reality-Overwriting Technique

CLASS_EVOLUTION_TREES = {
    "warrior": {
        "class_key": "warrior",
        "base_title": "Warrior (Frontline Anchor)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "ironclad_juggernaut": {
                "id": "ironclad_juggernaut",
                "title": "Ironclad Juggernaut",
                "aliases": ["Iron Juggernaut"],
                "category": "Pure Specialization",
                "desc": "Immovable defensive fortress wielding kinetic shockwaves, reinforced poise, and armor-crush dominance.",
                "level_20_awakening": {
                    "name": "Juggernaut Poise Reactor",
                    "resource_mutation": "+25% Max Poise (125 -> 156); generates 200% Poise from taking or blocking physical hits, and converts 10% of current Poise into flat Physical Damage Reduction.",
                    "awakening_passive": "Bastion of Oxford Iron: +50 Max HP, complete immunity to knockback, forced movement, and Prone effects."
                },
                "level_25_core": {
                    "name": "Cataclysmic Shield-Ram",
                    "type": "Active",
                    "cost": "50 Poise",
                    "desc": "Charge 30ft in a straight line through enemy formations, dealing 6d10 + CON + Shield AC bludgeoning damage to all foes in path and stunning them for 1 round (DC 18 STR save)."
                },
                "level_30_mastery": {
                    "name": "Unstoppable Mass Citadel",
                    "type": "Passive Capstone",
                    "desc": "While Poise is at 100+, your Armor Class increases by +4, critical hits against you are downgraded to normal hits, and allies behind you within 15ft gain Three-Quarters Cover (+5 AC)."
                }
            },
            "blade_master": {
                "id": "blade_master",
                "title": "Blade Master",
                "aliases": ["Skirmisher Duelist", "Nordic Berserker of the Rift"],
                "category": "Unique Deed Path",
                "desc": "Supreme weapon virtuoso capable of dual-wielding heavy armaments without off-hand penalties and chaining lethal multi-hit Sword Skills.",
                "level_20_awakening": {
                    "name": "Twin-Edge Tempo Poise",
                    "resource_mutation": "+25% Max Poise; every consecutive melee hit within the same turn generates +15 Poise and increases critical strike chance by +5% (stacking up to +15%).",
                    "awakening_passive": "Titan-Grip Ambidexterity: Dual-wielding one-handed or two-handed heavy blades/axes incurs 0 off-hand penalty and adds full STR modifier to off-hand damage."
                },
                "level_25_core": {
                    "name": "Vorpal Eclipse Octet",
                    "type": "Active",
                    "cost": "60 Poise",
                    "desc": "Unleash an 8-hit high-speed blade combo dealing 8d8 + (2 x STR) slashing damage; each hit that crits inflicts [Severed Armor] (-1 AC, stacking) and refunds 10 Poise."
                },
                "level_30_mastery": {
                    "name": "Flash-Step Counter Stance",
                    "type": "Passive Capstone",
                    "desc": "Your weapon critical threat range expands by +2 (to 18-20). Whenever you parry or an enemy misses you in melee, you automatically execute a free main-hand + off-hand cross-slash (once per enemy turn)."
                }
            },
            "spellblade_runeknight": {
                "id": "spellblade_runeknight",
                "title": "Spellblade Runeknight",
                "aliases": ["Paladin Crusader", "Siege Engineer Vanguard"],
                "category": "Hybrid Melded Path",
                "desc": "Fuses heavy frontline weapon strikes with condensed arcane flux and elder runes, detonating elemental seals on impact.",
                "level_20_awakening": {
                    "name": "Runic Poise-Flux Matrix",
                    "resource_mutation": "+25% Max Poise; spending Poise inscribes glowing Elder Runes (Frost, Flame, or Volt) onto your blade, adding +2d6 elemental damage to all melee attacks for 2 rounds.",
                    "awakening_passive": "Aether-Tempered Plate: Heavy armor no longer imposes Arcane Spell Failure; gain 20% resistance to all elemental and force damage."
                },
                "level_25_core": {
                    "name": "Runic Detonation Cleave",
                    "type": "Active",
                    "cost": "55 Poise",
                    "desc": "Strike a target for weapon damage + 4d10 force/elemental damage, detonating all active runes in a 20ft blast that silences and slows enemies by 50% for 2 turns (DC 18 CON save)."
                },
                "level_30_mastery": {
                    "name": "Sovereign Spell-Parry",
                    "type": "Passive Capstone",
                    "desc": "You can block spells with your weapon or shield; blocking a spell absorbs 50% of its damage into +40 Poise and empowers your next melee strike with +4d8 damage of that spell's element."
                }
            }
        },
        "tier_3": {
            "dread_berserker": {
                "id": "dread_berserker",
                "title": "Dread Berserker",
                "category": "Sovereign Carnage Path",
                "desc": "Apocalyptic frontline juggernaut whose fury scales exponentially with missing blood, defying death itself through sheer primal violence.",
                "level_30_awakening": {
                    "name": "Crimson Wrath Overwrite",
                    "resource_overwrite": "Poise & Threat mutates into [Blood-Wrath (Max 200)]; gain +1% all damage dealt and +0.5% lifesteal for every 1% of missing Maximum HP.",
                    "immunity_resistance": "Complete immunity to Fear, Charm, Paralysis, Exhaustion, and Stun while Blood-Wrath is above 50."
                },
                "level_35_domain": {
                    "name": "Domain of the Slaughter-Forge",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft crimson pressure field: enemies inside suffer -3 AC, cannot receive healing above 50%, and take 3d8 bleeding damage whenever they Dash or Disengage."
                },
                "level_40_capstone": {
                    "name": "Ragnarok Undying Frenzy",
                    "type": "Sovereign Ultimate",
                    "cost": "100 Blood-Wrath",
                    "desc": "Enter 2 full rounds of Absolute Undying Frenzy (cannot die or drop below 1 HP even from boss executions) and unleash a 10-hit cataclysmic cleave dealing 15d12 + STR physical/true damage in a 25ft arc, healing 50% of total damage dealt."
                }
            },
            "colossus_sovereign": {
                "id": "colossus_sovereign",
                "title": "Colossus Sovereign",
                "category": "Sovereign Bulwark Path",
                "desc": "Living mountain of adamantine and basalt who anchors entire raid strata and shrugs off megastructure siege cannons.",
                "level_30_awakening": {
                    "name": "Tectonic Core Overwrite",
                    "resource_overwrite": "Poise & Threat mutates into [Tectonic Mass (Max 200)]; your size category counts as one step larger for grappling/blocking, and you gain permanent 25% Physical Damage Reduction.",
                    "immunity_resistance": "Complete immunity to Critical Hits, armor-shredding debuffs, petrification, and forced teleportation."
                },
                "level_35_domain": {
                    "name": "Domain of the Living Citadel",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft gravitational bastion: all allies inside gain +4 AC, +30% resistance to AoE raid telegraphs, and redirect 25% of damage taken directly to your Tectonic Mass shield."
                },
                "level_40_capstone": {
                    "name": "Continental Crust Collapse",
                    "type": "Sovereign Ultimate",
                    "cost": "120 Tectonic Mass",
                    "desc": "Shatter the floor across a 50ft radius, dealing 14d10 + (2 x CON) bludgeoning/seismic damage, depleting 40% of any Boss Break Gauge instantly, and erecting impenetrable basalt ramparts that grant the party total cover for 2 rounds."
                }
            },
            "runic_war_god": {
                "id": "runic_war_god",
                "title": "Runic War-God",
                "category": "Sovereign Mythic Path",
                "desc": "Master of the Einherjar weapon arsenal who summons floating spectral armaments inscribed with primordial system runes.",
                "level_30_awakening": {
                    "name": "Einherjar Sovereign Arsenal",
                    "resource_overwrite": "Poise & Threat mutates into [Valhalla Sovereign Charge (Max 200)]; 4 spectral runic blades orbit you, striking adjacent foes for 4d6 force/slashing damage at the end of every turn.",
                    "immunity_resistance": "Complete immunity to weapon disarming, silence, anti-magic suppression, and 30% resistance to all elemental damage."
                },
                "level_35_domain": {
                    "name": "Domain of the Thousand Runic Blades",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft ring of hovering runic swords: party weapons inside gain +3 to hit and +2d8 elemental/force damage, while enemies casting or attacking inside take 3d10 runic counter-slash damage."
                },
                "level_40_capstone": {
                    "name": "Gungnir-Ouroboros Horizon Cleave",
                    "type": "Sovereign Ultimate",
                    "cost": "150 Sovereign Charge",
                    "desc": "Fuse all orbiting spectral armaments into a 60ft mythic lance-blade and cleave reality, dealing 16d12 + STR + INT true runic damage to all targets in a 60ft cone and sealing enemy boss phase regenerations for 3 rounds."
                }
            }
        }
    },
    "mage": {
        "class_key": "mage",
        "base_title": "Mage (Aether-Weaver)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "singularity_arcanist": {
                "id": "singularity_arcanist",
                "title": "Singularity Arcanist",
                "aliases": ["Arch-Singularist"],
                "category": "Pure Specialization",
                "desc": "Commands gravitational collapse and catastrophic raw mana rifts that crush enemy resistances.",
                "level_20_awakening": {
                    "name": "Hawking Flux Condenser",
                    "resource_mutation": "+25% Max Aetheric Flux; spells ignore 30% of enemy elemental and force resistance, and critical spell hits spawn a 10ft micro-singularity that pulls foes inward.",
                    "awakening_passive": "Zero-Point Focus: +2 to Spell Attack rolls and Spell Save DCs."
                },
                "level_25_core": {
                    "name": "Schwarzschild Gravity Crush",
                    "type": "Active",
                    "cost": "45 Flux",
                    "desc": "Compress a 20ft sphere within 120ft under 10x gravity, dealing 7d10 + INT force damage, grounding flying creatures, and inflicting [Crushed] (-4 DEX, speed 0) for 2 turns (DC 18 STR save)."
                },
                "level_30_mastery": {
                    "name": "Supermassive Cascade",
                    "type": "Passive Capstone",
                    "desc": "Area-of-effect spells deal +25% bonus damage to the primary center target, and eliminating any enemy with a spell triggers a free 15ft 3d10 force implosion."
                }
            },
            "chronomancer": {
                "id": "chronomancer",
                "title": "Chronomancer",
                "aliases": ["Chrono-Weaver"],
                "category": "Unique Deed Path",
                "desc": "Manipulates local Cardinal System tick-rates to rewind personal positioning, accelerate party actions, and freeze hostile vectors.",
                "level_20_awakening": {
                    "name": "Temporal Tick-Rate Flux",
                    "resource_mutation": "+25% Max Aetheric Flux; spending Flux grants +1 Temporal Charge (max 5). All offensive spells automatically apply [Slow] (-15ft speed, -2 AC) for 1 round.",
                    "awakening_passive": "Epoch Rewind: Once per combat encounter as a Reaction, rewind your personal position, HP, and active debuffs to their exact state 1 round prior."
                },
                "level_25_core": {
                    "name": "Tachyon Haste / Stasis Field",
                    "type": "Active",
                    "cost": "50 Flux",
                    "desc": "Project a 25ft chrono-dome for 2 rounds: allies inside gain an extra Action on their turn and +3 AC, while enemies inside must pass a DC 18 WIS save or be locked in [Temporal Stasis] for 1 round."
                },
                "level_30_mastery": {
                    "name": "Paradox Loop Double-Cast",
                    "type": "Passive Capstone",
                    "desc": "Once per short rest, any spell you cast echoes across the timeline, resolving a second time at the start of your next turn at 100% power for 0 Flux."
                }
            },
            "battle_mage_golem_breaker": {
                "id": "battle_mage_golem_breaker",
                "title": "Battle-Mage Golem-Breaker",
                "aliases": ["Arcane Conduit"],
                "category": "Hybrid Melded Path",
                "desc": "Arms reinforced medium armor and melee staves/hammers with high-voltage arcane discharge to shatter constructs and frontline shields.",
                "level_20_awakening": {
                    "name": "Kinetic-Aether Capacitor",
                    "resource_mutation": "+25% Max Aetheric Flux; melee weapon strikes restore +10 Flux and discharge 2d8 lightning/force damage in a 10ft cone behind the target.",
                    "awakening_passive": "War-Caster Chassis: Proficiency in Medium Armor and Shields with 0% Arcane Spell Failure; Arcane Ward capacity is doubled."
                },
                "level_25_core": {
                    "name": "Fulminating Siege-Lance Smash",
                    "type": "Active",
                    "cost": "40 Flux",
                    "desc": "Leap 20ft and drive an overcharged weapon into a target for 6d10 + INT lightning/bludgeoning damage (double damage vs Constructs/Golems/Shields) and stun them for 1 turn (DC 18 CON save)."
                },
                "level_30_mastery": {
                    "name": "Reactive Aegis Detonation",
                    "type": "Passive Capstone",
                    "desc": "Whenever your Arcane Ward absorbs damage or breaks, it unleashes a 15ft radial arc-blast dealing 4d8 force/lightning damage and instantly refreshes 25 HP of the ward."
                }
            }
        },
        "tier_3": {
            "rift_arcanist": {
                "id": "rift_arcanist",
                "title": "Rift Arcanist",
                "category": "Sovereign Void Path",
                "desc": "Tears open raw dimensional fissures between the Fractured Overlay and the Astral Void, bypassing anti-crystal null fields.",
                "level_30_awakening": {
                    "name": "Dimensional Rift Reservoir",
                    "resource_overwrite": "Aetheric Flux mutates into [Void-Rift Flux (Max 150)]; all spells convert 50% of their damage into Pure Cosmic True Damage and function normally inside Crimson Anti-Crystal Rooms.",
                    "immunity_resistance": "Complete immunity to Silence, Counterspell, Anti-Magic Cones, and planar banishment; 30% Force/Void resistance."
                },
                "level_35_domain": {
                    "name": "Domain of the Shattered Horizon",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft spatial fracture zone: allies inside can teleport 15ft as a free bonus action each turn, while enemies inside have their spell/elemental resistances reduced to 0%."
                },
                "level_40_capstone": {
                    "name": "Supernova Event-Horizon Collapse",
                    "type": "Sovereign Ultimate",
                    "cost": "100 Void-Rift Flux",
                    "desc": "Rip open a 40ft dimensional black hole that drags all enemies to its core, dealing 18d10 + (2 x INT) pure cosmic true damage, erasing enemy projectiles/summons, and inflicting 2 rounds of [Dimensional Lock & Stun] (DC 20 WIS save halves damage)."
                }
            },
            "chrono_sovereign": {
                "id": "chrono_sovereign",
                "title": "Chrono-Sovereign",
                "category": "Sovereign Temporal Path",
                "desc": "Lord of the Cardinal System's master clock who stops battleframes outright and rewrites fatal turns.",
                "level_30_awakening": {
                    "name": "Ouroboros Clockwork Flux",
                    "resource_overwrite": "Aetheric Flux mutates into [Chrono-Flux (Max 150)]; you always act first in Initiative, and your cooldowns tick down twice as fast.",
                    "immunity_resistance": "Complete immunity to Slow, Paralyze, Time-Stop, aging effects, and surprise rounds."
                },
                "level_35_domain": {
                    "name": "Domain of the Frozen Second",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft time-dilation sphere: party members inside gain +4 AC, +20ft speed, and +1 extra Bonus Action, while hostile projectiles and telegraphs inside suffer -4 to hit and +1 turn delay."
                },
                "level_40_capstone": {
                    "name": "Absolute Zero-Tick Time Stop",
                    "type": "Sovereign Ultimate",
                    "cost": "110 Chrono-Flux",
                    "desc": "Halt the Cardinal System clock across the entire encounter for 2 full consecutive turns during which only you and your party can move and act; all damage dealt during the Time Stop detonates simultaneously for +10d12 bonus temporal shear damage when time resumes."
                }
            },
            "astral_demiurge": {
                "id": "astral_demiurge",
                "title": "Astral Demiurge",
                "category": "Sovereign Creation Path",
                "desc": "Arch-mage who weaves solid hard-light constellations and commands all elemental states simultaneously.",
                "level_30_awakening": {
                    "name": "Astral Constellation Matrix",
                    "resource_overwrite": "Aetheric Flux mutates into [Astral Genesis Flux (Max 150)]; casting any spell summons an orbiting Star-Mote (max 6) that grants +1 AC and fires 2d6 radiant/force bolts every turn.",
                    "immunity_resistance": "35% resistance to Fire, Cold, Lightning, and Radiant damage; immune to Blindness and elemental terrain hazards."
                },
                "level_35_domain": {
                    "name": "Domain of the Star-Forge Planetarium",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft celestial canopy: allies inside regenerate +15 Flux/Resource and +15 HP per turn, and all party spells auto-maximize their lowest 3 damage dice."
                },
                "level_40_capstone": {
                    "name": "Big Bang Genesis Array",
                    "type": "Sovereign Ultimate",
                    "cost": "120 Astral Genesis Flux",
                    "desc": "Detonate all 6 Star-Motes into a 50ft cosmic birth-flare dealing 16d12 + INT radiant/fire/force damage to all enemies while encasing the entire party in 100 HP Astral Crystal Barriers for 3 rounds."
                }
            }
        }
    },
    "cleric": {
        "class_key": "cleric",
        "base_title": "Cleric (Spire Templar)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "high_templar_inquisitor": {
                "id": "high_templar_inquisitor",
                "title": "High Templar Inquisitor",
                "category": "Pure Specialization",
                "desc": "Radiant frontline judge wielding holy retribution, martyr shields, and divine storm aegis.",
                "level_20_awakening": {
                    "name": "Sanctified Judgment Reservoir",
                    "resource_mutation": "+25% Max Devotion (100 -> 125); whenever an enemy within 30ft deals damage to an ally, you gain +10 Devotion and mark the attacker with [Guilt] (-2 saves).",
                    "awakening_passive": "Incorruptible Plate: +2 AC and +25% healing power on all Devotion abilities."
                },
                "level_25_core": {
                    "name": "Pillar of the Grand Tribunal",
                    "type": "Active",
                    "cost": "55 Devotion",
                    "desc": "Call down a 20ft column of white-hot solar judgment dealing 7d8 + WIS radiant damage to enemies ( forcing DC 18 WIS save vs [Restrained in Light]) while healing allies in the column for 4d8 + WIS HP."
                },
                "level_30_mastery": {
                    "name": "Supreme Martyr's Covenant",
                    "type": "Passive Capstone",
                    "desc": "Damage absorbed via Martyr's Exchange is reduced by 50%, and whenever you drop below 40% HP, you emit a free 30ft Cleansing Radiance pulse (1/encounter)."
                }
            },
            "radiance_inquisitor": {
                "id": "radiance_inquisitor",
                "title": "Radiance Inquisitor",
                "category": "Unique Deed Path",
                "desc": "Solar zealot whose restorative prayers simultaneously sear undead, aberrations, and Red-Cursor outlaws with purifying fire.",
                "level_20_awakening": {
                    "name": "Solar Inversion Grace",
                    "resource_mutation": "+25% Max Devotion; 100% of all single-target or AoE healing you output is echoed as equal Radiant damage divided among adjacent corrupted/hostile foes within 15ft.",
                    "awakening_passive": "Searing Halo: Undead, Fiends, and Red-Cursor players within 20ft suffer Disadvantage on attack rolls and lose regeneration."
                },
                "level_25_core": {
                    "name": "Solaris Spear of Excommunication",
                    "type": "Active",
                    "cost": "50 Devotion",
                    "desc": "Hurl a spear of condensed sunlight up to 90ft dealing 6d10 + WIS radiant/fire damage, purging all enemy buffs, and blinding foes in a 15ft burst for 2 rounds (DC 18 CON save)."
                },
                "level_30_mastery": {
                    "name": "Noon-Day Apotheosis",
                    "type": "Passive Capstone",
                    "desc": "Your Radiant damage ignores all resistances and treats Radiant Immunity as 50% resistance; critical heals or radiant crits grant the party +20 temporary HP."
                }
            },
            "war_prelate": {
                "id": "war_prelate",
                "title": "War Prelate",
                "category": "Hybrid Melded Path",
                "desc": "Heavy-armored siege prelate whose warhammer strikes generate kinetic-divine shockwaves and group fortress barriers.",
                "level_20_awakening": {
                    "name": "Crusader's Kinetic Devotion",
                    "resource_mutation": "+25% Max Devotion; heavy melee strikes generate +15 Devotion and grant all allies within 20ft a stacking +10 HP Sanctified Barrier (up to 40 HP).",
                    "awakening_passive": "Prelate's Bastion: Aura of Protection grants +3 AC and +2 STR/CON saves to all party members within 20ft."
                },
                "level_25_core": {
                    "name": "Earthshaker Consecration Slam",
                    "type": "Active",
                    "cost": "50 Devotion",
                    "desc": "Slam your warhammer/flail into the ground, dealing 5d10 + STR bludgeoning + 3d10 radiant damage in a 20ft radius, knocking enemies Prone (DC 18 STR save), and consecrating the ground for 3 turns."
                },
                "level_30_mastery": {
                    "name": "Unbreakable Synod Phalanx",
                    "type": "Passive Capstone",
                    "desc": "While any ally within 30ft holds a Sanctified Barrier, they cannot be critically hit, knocked prone, or stunned."
                }
            }
        },
        "tier_3": {
            "aetheric_ascetic": {
                "id": "aetheric_ascetic",
                "title": "Aetheric Ascetic",
                "category": "Sovereign Enlightened Path",
                "desc": "Transcends physical armaments entirely; bare fists and palms channel devastating divine shockwaves and chakra resuscitation.",
                "level_30_awakening": {
                    "name": "EnlightenedPneuma Reservoir",
                    "resource_overwrite": "Devotion & Grace mutates into [Sovereign Pneuma (Max 150)]; unarmed strikes count as Grade 5 Mythic weapons dealing 3d10 + WIS + DEX radiant/force damage and striking 3 times per Action.",
                    "immunity_resistance": "Complete immunity to Disease, Poison, Curse, Necrotic damage, and Graft Rejection dissonance; adds WIS modifier to AC."
                },
                "level_35_domain": {
                    "name": "Domain of the Tranquil Lotus",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft harmonic mandala: hostile projectiles entering the domain are slowed to a halt (0 damage unless crit), and allies inside heal 20 HP at the start of every turn."
                },
                "level_40_capstone": {
                    "name": "Hundred-Palm Nirvana Shatter",
                    "type": "Sovereign Ultimate",
                    "cost": "100 Sovereign Pneuma",
                    "desc": "Deliver a 100-palm light-speed strike sequence against a target for 16d10 + (2 x WIS) pure radiant/force damage, instantly shattering 50% of a Boss Break Gauge and healing all party members to 100% Maximum HP."
                }
            },
            "seraphic_judge": {
                "id": "seraphic_judge",
                "title": "Seraphic Judge",
                "category": "Sovereign Wrath Path",
                "desc": "Six-winged avatar of the Spire Accord who executes absolute divine sentences upon bosses and outlaws alike.",
                "level_30_awakening": {
                    "name": "Six-Winged Seraphic Grace",
                    "resource_overwrite": "Devotion & Grace mutates into [Seraphic Decree (Max 150)]; grants permanent 60ft flight speed and causes all attacks to deal +3d8 bonus Radiant judgment damage.",
                    "immunity_resistance": "Complete immunity to Radiant, Fire, Fear, and Charm; 30% resistance to all physical damage."
                },
                "level_35_domain": {
                    "name": "Domain of the Final Assize",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft courtroom of blinding gold light: enemies inside cannot lie, hide, or turn invisible, and take 4d8 radiant retribution damage whenever they attack a party member."
                },
                "level_40_capstone": {
                    "name": "Decree of Extinction: Lux Aeterna",
                    "type": "Sovereign Ultimate",
                    "cost": "120 Seraphic Decree",
                    "desc": "Descend from the heavens as a pillar of solar annihilation across a 40ft radius, dealing 18d10 + WIS radiant/true damage to all enemies and granting the entire party 2 rounds of [Seraphic Invulnerability] (50% damage reduction and death-ward)."
                }
            },
            "immortal_hierophant": {
                "id": "immortal_hierophant",
                "title": "Immortal Hierophant",
                "category": "Sovereign Sanctuary Path",
                "desc": "Supreme anchor of life who overrides the Cardinal System's 10-second soul-dissolution protocol.",
                "level_30_awakening": {
                    "name": "Wellspring of Eternal Soul",
                    "resource_overwrite": "Devotion & Grace mutates into [Immortal Grace (Max 150)]; extends the party's 0 HP Shatter Countdown from 10 seconds to 30 seconds (3 full rounds) and doubles all healing dice.",
                    "immunity_resistance": "Complete immunity to instant-death mechanics, soul-drain, Max HP reduction, and Necrotic damage."
                },
                "level_35_domain": {
                    "name": "Domain of the Undying Cathedral",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft golden sanctuary: no ally inside can have their HP reduced below 1 while you have at least 25 Immortal Grace remaining (drains 15 Grace per prevented death)."
                },
                "level_40_capstone": {
                    "name": "Genesis Resurrection Covenant",
                    "type": "Sovereign Ultimate",
                    "cost": "125 Immortal Grace",
                    "desc": "Resurrect all fallen allies in the sector to 100% HP & Resource (even past the 10-second window if within the same encounter), grant everyone a 100 HP Divine Aegis, and deal 12d10 radiant backlash damage to all enemies within 40ft."
                }
            }
        }
    },
    "thief": {
        "class_key": "thief",
        "base_title": "Thief (Shadow Infiltrator)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "ghost_operative": {
                "id": "ghost_operative",
                "title": "Ghost Operative",
                "aliases": ["Nightstalker Assassin"],
                "category": "Pure Specialization",
                "desc": "Phantasmal assassin mastering monomolecular strikes, shadow-teleportation, and untraceable stealth.",
                "level_20_awakening": {
                    "name": "Wraith-Cell Momentum",
                    "resource_mutation": "+2 Max Momentum Dice (to 7); entering Stealth or eliminating a target immediately grants +2 Momentum Dice, and each spent Momentum Die adds +1d8 armor-piercing bleed damage.",
                    "awakening_passive": "Thermoptic Cloak: Stealth cannot be broken by non-magical light, radar, or thermal optics."
                },
                "level_25_core": {
                    "name": "Monomolecular Heart-Seeker",
                    "type": "Active",
                    "cost": "3 Momentum",
                    "desc": "Teleport 40ft behind a target and deliver a silent lethal puncture dealing 7d8 + DEX piercing damage; guaranteed Critical Hit if used from Stealth or against an isolated target."
                },
                "level_30_mastery": {
                    "name": "Zero-Trace Assassination",
                    "type": "Passive Capstone",
                    "desc": "Attacking from Stealth no longer reveals your position for 1 round, and critical backstabs silence the target for 2 turns."
                }
            },
            "phantom_stalker": {
                "id": "phantom_stalker",
                "title": "Phantom Stalker",
                "aliases": ["Shadow-Weaver"],
                "category": "Unique Deed Path",
                "desc": "Umbral phase-walker who slips directly through solid enemy hitboxes and strikes from inside shadows.",
                "level_20_awakening": {
                    "name": "Umbral Phase Momentum",
                    "resource_mutation": "+2 Max Momentum Dice; moving through an enemy's hitbox generates +1 Momentum Die and inflicts [Shadow-Chill] (-2 AC, -10ft speed) on them.",
                    "awakening_passive": "Collision Bypass: You can move through solid enemy hitboxes and thin walls without provoking opportunity attacks."
                },
                "level_25_core": {
                    "name": "Umbral Ribcage Ripper",
                    "type": "Active",
                    "cost": "3 Momentum",
                    "desc": "Phase your blades directly through up to 3 enemies in a 30ft dash line, dealing 6d8 + DEX necrotic/slashing true damage that completely ignores shields and parries."
                },
                "level_30_mastery": {
                    "name": "Living Shadow Form",
                    "type": "Passive Capstone",
                    "desc": "In dim light or darkness, you gain 30% physical damage avoidance (incorporeal miss chance) and +15ft movement speed."
                }
            },
            "arcane_trickster": {
                "id": "arcane_trickster",
                "title": "Arcane Trickster",
                "aliases": ["Magi-Tech Saboteur"],
                "category": "Hybrid Melded Path",
                "desc": "Guerrilla spell-thief who steals active enemy buffs, deploys holographic decoys, and weaves silent mana daggers.",
                "level_20_awakening": {
                    "name": "Legerdemain Flux-Momentum",
                    "resource_mutation": "+2 Max Momentum Dice; spending Momentum Dice generates +15 Aetheric Flux/Shield and allows casting illusion/sabotage spells as a free Bonus Action.",
                    "awakening_passive": "Spell-Pilfering Blades: Critical melee hits automatically steal 1 active positive buff or barrier from the target and apply it to yourself."
                },
                "level_25_core": {
                    "name": "Mirage Hall of Daggers",
                    "type": "Reaction",
                    "cost": "2 Momentum",
                    "desc": "When attacked, fracture into 4 illusory clones around the enemy; the attack misses, and all 4 clones strike the target simultaneously for 5d8 + DEX + INT force/piercing damage."
                },
                "level_30_mastery": {
                    "name": "Grand Heist of the Kernel",
                    "type": "Passive Capstone",
                    "desc": "You can steal boss telegraph buffs, disarm magical wards from 30ft away, and your sneak attacks deal +3d6 bonus arcane force damage."
                }
            }
        },
        "tier_3": {
            "lethal_assassin": {
                "id": "lethal_assassin",
                "title": "Lethal Assassin",
                "category": "Sovereign Execution Path",
                "desc": "Apex dealer of instant death whose blades sever the Cardinal System's HP tether directly.",
                "level_30_awakening": {
                    "name": "Death-Mark Momentum",
                    "resource_overwrite": "Momentum Dice mutate into [Execution Seals (Max 10)]; backstabs on targets below 30% HP trigger an instant execution DC 20 CON saving throw (or deal +12d10 bonus lethal damage vs Raid Bosses).",
                    "immunity_resistance": "Complete immunity to Poison, Bleed, Paralyze, and True Sight detection while cloaked."
                },
                "level_35_domain": {
                    "name": "Domain of the Silent Abattoir",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft soundless zone: no sound or alarm can escape the domain, enemy critical resistance is negated, and all party attacks against flanked targets automatically score Critical Hits on 16-20."
                },
                "level_40_capstone": {
                    "name": "Thanatos Single-Stroke Severance",
                    "type": "Sovereign Ultimate",
                    "cost": "7 Execution Seals",
                    "desc": "Vanish from the system entity table and deliver a single un-blockable, un-dodgeable strike dealing 20d10 + (3 x DEX) true piercing/slashing damage; instantly executes any non-boss below 50% HP or removes an entire HP bar segment from a Raid Boss."
                }
            },
            "void_wraith": {
                "id": "void_wraith",
                "title": "Void-Wraith",
                "category": "Sovereign Dimensional Path",
                "desc": "Incorporeal phantom existing half-outside spacetime who strikes from the astral gap between frames.",
                "level_30_awakening": {
                    "name": "Null-Phase Momentum",
                    "resource_overwrite": "Momentum Dice mutate into [Void-Phase Charges (Max 10)]; you are permanently semi-incorporeal (50% resistance to non-magical physical damage) and can teleport 30ft every turn for free.",
                    "immunity_resistance": "Complete immunity to Grapple, Restrained, Petrified, opportunity attacks, and environmental collision damage."
                },
                "level_35_domain": {
                    "name": "Domain of the Event-Horizon Mist",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft violet void-fog: allies inside gain +4 Dodge AC and phase-walk, while enemies inside suffer Blindness beyond 5ft and take 3d10 void damage each turn."
                },
                "level_40_capstone": {
                    "name": "Nightmare of a Thousand Shadows",
                    "type": "Sovereign Ultimate",
                    "cost": "8 Void-Phase Charges",
                    "desc": "Split into 12 dimensional shadow-wraiths that slash every enemy within 40ft simultaneously for 16d10 + DEX void/slashing true damage while making you completely untargetable for 2 rounds."
                }
            },
            "night_lord": {
                "id": "night_lord",
                "title": "Night-Lord",
                "category": "Sovereign Blood-Umbral Path",
                "desc": "Aristocratic sovereign of the Scotts Mountain Blood-Shroud who commands sanguine mist and scarlet blade storms.",
                "level_30_awakening": {
                    "name": "Sanguine Sovereign Dice",
                    "resource_overwrite": "Momentum Dice mutate into [Scarlet Sovereign Dice (Max 10)]; 25% of all bleed and melee damage you deal is siphoned as HP and Overheal Blood-Shields.",
                    "immunity_resistance": "Complete immunity to Necrotic, Bleed, Fear, and Charm; regenerates 15 HP/turn in dim light or near bleeding foes."
                },
                "level_35_domain": {
                    "name": "Domain of the Crimson Eclipse",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft blood-moon eclipse: extinguishes all light sources, causes all enemy bleed stacks inside to tick twice per turn, and heals party members for 20% of damage dealt to bleeding targets."
                },
                "level_40_capstone": {
                    "name": "Scarlet Requiem of the Blood-Moon",
                    "type": "Sovereign Ultimate",
                    "cost": "8 Scarlet Sovereign Dice",
                    "desc": "Rupture the blood of every hostile creature within 40ft for 16d12 + DEX necrotic/slashing damage, inflicting permanent [Abyssal Hemorrhage] (4d8 bleed/turn) and restoring 50% Max HP to all party members."
                }
            }
        }
    },
    "ranger": {
        "class_key": "ranger",
        "base_title": "Ranger (Wilderness Marksman)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "phantom_sniper": {
                "id": "phantom_sniper",
                "title": "Phantom Sniper",
                "aliases": ["Aether-Archer"],
                "category": "Pure Specialization",
                "desc": "Extreme-distance ghost marksman penetrating heavy armor plates with phase-charged anti-materiel precision.",
                "level_20_awakening": {
                    "name": "Phase-Ballistic Focus",
                    "resource_mutation": "+2 Max Focus & Vantage (to 7); shots fired from 60ft+ ignore 50% of target AC bonus and deal +2d8 bonus force/piercing damage.",
                    "awakening_passive": "Zero-Signature Camouflage: Firing a ranged weapon while hidden only reveals a phantom echo 15ft away, keeping you concealed."
                },
                "level_25_core": {
                    "name": "Ghost-Bore Rail Shot",
                    "type": "Active",
                    "cost": "3 Focus",
                    "desc": "Fire an intangible phase-arrow/slug that passes through solid walls and shields up to 200ft, striking the target's vital core for 7d10 + DEX piercing true damage."
                },
                "level_30_mastery": {
                    "name": "Wraith-Eye Headshot Protocol",
                    "type": "Passive Capstone",
                    "desc": "Ranged attacks against targets that have not detected you automatically score Critical Hits and inflict [Concussed & Silenced] for 1 round."
                }
            },
            "deadeye_sniper": {
                "id": "deadeye_sniper",
                "title": "Deadeye Sniper",
                "aliases": ["Wilderness Survivalist"],
                "category": "Unique Deed Path",
                "desc": "Master ballistician who eliminates all range penalties up to 500 yards and executes surgical weakpoint destruction.",
                "level_20_awakening": {
                    "name": "Ballistic Telemetry Focus",
                    "resource_mutation": "+2 Max Focus & Vantage; standing still for 1 Move Action grants +2 Focus and locks onto the target's structural weakpoint (+15% critical hit chance).",
                    "awakening_passive": "500-Yard Horizon Sight: Eliminates all distance, wind, and weather accuracy penalties up to 500 yards (1,500ft)."
                },
                "level_25_core": {
                    "name": "Surgical Ricochet Massacre",
                    "type": "Active",
                    "cost": "3 Focus",
                    "desc": "Fire a high-caliber shot that ricochets off armor plates and terrain to strike up to 4 targets within 40ft of each other for 5d10 + DEX piercing damage each, disarming or crippling them (DC 18 DEX save)."
                },
                "level_30_mastery": {
                    "name": "Executioner's Ballistic Calculus",
                    "type": "Passive Capstone",
                    "desc": "Critical ranged hits deal x4 damage (instead of x3) and permanently shred -2 AC from the target."
                }
            },
            "beast_master": {
                "id": "beast_master",
                "title": "Beast Master",
                "aliases": ["Sector Warden"],
                "category": "Hybrid Melded Path",
                "desc": "Forms a permanent neural-aetheric bond with a mutated apex predator (Primeval Owlbear, Displacer Stalker, or Fulgur-Wolf) to hunt in tandem.",
                "level_20_awakening": {
                    "name": "Alpha Pack-Link Focus",
                    "resource_mutation": "+2 Max Focus & Vantage; whenever your bonded Apex Companion strikes your Quarry, you regenerate +1 Focus and gain Advantage on your next shot.",
                    "awakening_passive": "Bonded Apex Companion: Summon and command a permanent CR-scaled Apex Beast Companion (HP = 80 + 10 x Level, AC = 16 + WIS mod, Attack = 3d8 + WIS)."
                },
                "level_25_core": {
                    "name": "Synchronized Predator Pounce & Volley",
                    "type": "Active",
                    "cost": "3 Focus",
                    "desc": "Your Apex Companion leaps 40ft to pin the target Prone (4d8 + WIS slashing, DC 18 STR save) while you simultaneously loose a 3-arrow point-blank barrage for 6d8 + DEX piercing damage."
                },
                "level_30_mastery": {
                    "name": "Shared Chimeric Vitality",
                    "type": "Passive Capstone",
                    "desc": "You and your Apex Companion share all healing and food buffs at 100% efficiency, and if either drops to 0 HP, the other enters [Pack Vengeance] (+50% damage) and revives the fallen partner at 30% HP after 1 round (1/rest)."
                }
            }
        },
        "tier_3": {
            "horizon_warden": {
                "id": "horizon_warden",
                "title": "Horizon Warden",
                "category": "Sovereign Overwatch Path",
                "desc": "Omniscient guardian of the Delaware Water Gap whose arrows phase through mountains and expose weakpoints across the entire battlefield.",
                "level_30_awakening": {
                    "name": "Omniscient Vantage Matrix",
                    "resource_overwrite": "Focus & Vantage mutates into [Horizon Sight (Max 10)]; your projectiles phase through all solid terrain and cover within 1 mile, and Hunter's Mark exposes enemy weakpoints to the entire party (+2d6 damage from all allies).",
                    "immunity_resistance": "Complete immunity to Blindness, Fog/Weather penalties, ranged projectile deflection, and Ambush/Surprise."
                },
                "level_35_domain": {
                    "name": "Domain of the All-Seeing Wind",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft cyclonic tailwind: allies inside gain +20ft movement speed, +3 ranged/melee attack rolls, and automatically evade non-magical ranged projectiles."
                },
                "level_40_capstone": {
                    "name": "Arrow of the World-Serpent Piercer",
                    "type": "Sovereign Ultimate",
                    "cost": "7 Horizon Sight",
                    "desc": "Loose a continental leyline arrow that tears a 120ft-long, 15ft-wide sonic vacuum corridor across the sector, dealing 18d10 + (2 x DEX) force/piercing true damage and inflicting [Exposed Core] (+50% damage taken from all sources for 2 rounds)."
                }
            },
            "apex_chimera_lord": {
                "id": "apex_chimera_lord",
                "title": "Apex Chimera-Lord",
                "category": "Sovereign Pack-Alpha Path",
                "desc": "Commands a triad of mythic Crucible monsters (Rathalos Wyvern, Displacer Panther, and Thunderlord Wolf) in overwhelming pack assaults.",
                "level_30_awakening": {
                    "name": "Sovereign Alpha Pheromone",
                    "resource_overwrite": "Focus & Vantage mutates into [Alpha Command (Max 10)]; your primary Apex Companion evolves into a Mythic Chimera (+100 HP, flight + breath attack), and wild beasts below your level refuse to attack you.",
                    "immunity_resistance": "Complete immunity to Poison, Acid, Fear, and Venom; +30% resistance to Fire and Lightning."
                },
                "level_35_domain": {
                    "name": "Domain of the Primeval Hunting Grounds",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft overgrowth of iron-bark snares and predator pheromones: enemies inside treat all terrain as difficult terrain and suffer -3 AC, while allies and companions gain +25% attack speed and +2d8 bleed on hit."
                },
                "level_40_capstone": {
                    "name": "Stampede of the Mythic Menagerie",
                    "type": "Sovereign Ultimate",
                    "cost": "8 Alpha Command",
                    "desc": "Summon the spectral avatars of the Quad-State Apex Beasts (Rathalos, Zinogre, and Primeval Owlbear) to rampage across a 50ft zone for 18d12 + DEX + WIS elemental/slashing damage, knocking all enemies Prone and Stunned for 2 rounds."
                }
            },
            "starlight_deadeye": {
                "id": "starlight_deadeye",
                "title": "Starlight Deadeye",
                "category": "Sovereign Astral Marksman Path",
                "desc": "Fires condensed photons and collapsing star-shards at relativistic velocities that strike before the sound of the bowstring arrives.",
                "level_30_awakening": {
                    "name": "Relativistic Photon Focus",
                    "resource_overwrite": "Focus & Vantage mutates into [Starlight Velocity (Max 10)]; ranged attacks travel at light-speed (cannot be dodged, parried, or reacted to) and deal pure Radiant/Piercing damage.",
                    "immunity_resistance": "Complete immunity to Radiant, Cold, Vacuum, and movement-impairing conditions."
                },
                "level_35_domain": {
                    "name": "Domain of the Starlit Vantage",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft constellation grid: illuminates all invisible or phased entities in 120ft, grants allies +15% critical hit chance, and causes every critical hit to rain a 3d8 starlight shard on the target."
                },
                "level_40_capstone": {
                    "name": "Quasar Superluminal Barrage",
                    "type": "Sovereign Ultimate",
                    "cost": "8 Starlight Velocity",
                    "desc": "Fire 10 relativistic star-arrows into the sky that descend as orbital laser pillars across the battlefield, dealing 20d10 + (2 x DEX) radiant/force damage divided among up to 5 targets and blinding all foes for 3 rounds."
                }
            }
        }
    },
    "engineer": {
        "class_key": "engineer",
        "base_title": "Engineer / Artificer",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "cyber_mancer": {
                "id": "cyber_mancer",
                "title": "Cyber-Mancer",
                "category": "Pure Specialization",
                "desc": "Deploys multi-turret defensive grids and overrides robotic/golem neural links with weaponized Serpent-Script.",
                "level_20_awakening": {
                    "name": "Overclocked Daemon Network",
                    "resource_mutation": "+25% Max Heat capacity (125); deployed turrets link via aether-laser beams that deal 2d8 lightning damage to any enemy crossing the line and grant you +10% damage reduction per active turret.",
                    "awakening_passive": "Root-Daemon Override: +4 on all Magi-Tech Hacking checks; hacked enemy constructs gain +50% damage while under your control."
                },
                "level_25_core": {
                    "name": "Tri-Turret Crossfire Overdrive",
                    "type": "Active",
                    "cost": "45 Heat",
                    "desc": "Instantly deploy or overcharge up to 3 Sentry Turrets to unleash a synchronized plasma-and-shock barrage dealing 7d8 + INT lightning/piercing damage and applying [Ionized] (-3 AC, -2 saves) for 2 turns."
                },
                "level_30_mastery": {
                    "name": "Ghost in the Golem Core",
                    "type": "Passive Capstone",
                    "desc": "When an enemy construct dies within 60ft, its chassis automatically reanimates as an allied Kamikaze Drone (40 HP) that charges the nearest hostile and detonates for 5d10 fire/force damage."
                }
            },
            "mech_armor_machinist": {
                "id": "mech_armor_machinist",
                "title": "Mech-Armor Machinist",
                "category": "Unique Deed Path",
                "desc": "Pilots a customized heavy Aether-Exosuit armed with hydraulic pile-bunkers, shoulder micro-missiles, and thermal shielding.",
                "level_20_awakening": {
                    "name": "Exosuit Reactor Core",
                    "resource_mutation": "+25% Max Heat capacity; while above 50 Heat, your Exosuit grants +3 AC, +4 STR, and +30 temporary HP that refreshes every short rest.",
                    "awakening_passive": "Mk-IV Vanguard Exo-Frame: Permanent heavy mechanized armor integration (+60 Max HP, ignores heavy armor encumbrance weight)."
                },
                "level_25_core": {
                    "name": "Pile-Bunker & Micro-Missile Salvo",
                    "type": "Active",
                    "cost": "50 Heat",
                    "desc": "Drive a tungsten hydraulic spike into a melee target for 5d10 + STR piercing damage while launching 6 heat-seeking micro-missiles at nearby foes for 4d8 fire/force damage (DC 18 DEX save)."
                },
                "level_30_mastery": {
                    "name": "Emergency Core Eject & Re-Drop",
                    "type": "Passive Capstone",
                    "desc": "If reduced to 0 HP while piloting your Exo-Frame, you automatically eject at 50% HP while the frame self-destructs for 8d10 fire damage in 20ft; a fresh Exo-Frame drops in after 2 rounds (1/rest)."
                }
            },
            "siege_artificer": {
                "id": "siege_artificer",
                "title": "Siege Artificer",
                "category": "Hybrid Melded Path",
                "desc": "Heavy ordnance specialist who deploys automated mortar batteries, runic landmines, and bunker-busting artillery.",
                "level_20_awakening": {
                    "name": "Exothermic Ordnance Boiler",
                    "resource_mutation": "+25% Max Heat capacity; all explosive traps, mines, and artillery skills have their blast radius doubled and ignore 35% of target Fire/Physical resistance.",
                    "awakening_passive": "Danger-Close Shielding: You and your party members take 0 friendly-fire damage from your explosives and traps."
                },
                "level_25_core": {
                    "name": "Picatinny Howitzer Battery",
                    "type": "Active",
                    "cost": "55 Heat",
                    "desc": "Deploy a twin-barrel runic mortar that bombards a 25ft target zone for 3 rounds, dealing 5d10 + INT fire/bludgeoning damage on impact and 3d10/turn thereafter while destroying enemy cover."
                },
                "level_30_mastery": {
                    "name": "Cluster-Munition Cascade",
                    "type": "Passive Capstone",
                    "desc": "Every explosive ability or mine detonation scatters 3 secondary cluster-charges around the blast perimeter that detonate for 2d8 fire damage when enemies move."
                }
            }
        },
        "tier_3": {
            "nano_technician": {
                "id": "nano_technician",
                "title": "Nano-Technician",
                "category": "Sovereign Nanite Path",
                "desc": "Commands self-replicating silver nanite clouds that simultaneously reconstruct party flesh/armor and disassemble enemy molecules.",
                "level_30_awakening": {
                    "name": "Grey-Goo Sovereign Reactor",
                    "resource_overwrite": "Heat & Overclock mutates into [Nanite Density (Max 150)]; nanite swarms automatically repair +10 armor durability and restore +15 HP to all allies within 30ft at the end of every turn.",
                    "immunity_resistance": "Complete immunity to Bleed, Poison, Disease, Acid, and Equipment Breakage."
                },
                "level_35_domain": {
                    "name": "Domain of the Silver Fog",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft cloud of programmable nanites: allies inside gain +3 AC and +20% damage, while enemies inside suffer 3d10 molecular disassembly damage per turn and -4 AC."
                },
                "level_40_capstone": {
                    "name": "Molecular Deconstruction Protocol",
                    "type": "Sovereign Ultimate",
                    "cost": "100 Nanite Density",
                    "desc": "Unleash a 40ft devouring nanite tsunami that deals 16d10 + (2 x INT) true acid/force damage to all enemies, converts 50% of the damage dealt into permanent Overheal Nanite Armor for the party, and fully repairs all party equipment to 100%."
                }
            },
            "omega_construct_prime": {
                "id": "omega_construct_prime",
                "title": "Omega Construct-Prime",
                "category": "Sovereign Dreadnought Path",
                "desc": "Fuses character and machine into an 18-foot sovereign war-golem powered by a miniature Bessemer star-furnace.",
                "level_30_awakening": {
                    "name": "Star-Furnace Dreadnought Core",
                    "resource_overwrite": "Heat & Overclock mutates into [Star-Furnace Output (Max 200)]; grants +100 Max HP, +4 Natural AC, and Zero Graft Strain on all installed Golem-Grafts.",
                    "immunity_resistance": "Complete immunity to Fire, Poison, Psychic, Exhaustion, and Critical Hits; 25% Physical DR."
                },
                "level_35_domain": {
                    "name": "Domain of the Automated Foundry",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft mechanized assembly field: spawns 1 free Mk-III Sentry Drone every round (up to 4), and grants party weapons +2d8 superheated plasma damage."
                },
                "level_40_capstone": {
                    "name": "Omega Giga-Buster Convergence",
                    "type": "Sovereign Ultimate",
                    "cost": "150 Star-Furnace Output",
                    "desc": "Link your chest reactor with all deployed turrets and grafts to fire a 100ft, 20ft-wide chest-cannon beam dealing 20d10 + (2 x INT) plasma/force damage, vaporizing barriers and depleting 50% of a Boss Break Gauge."
                }
            },
            "orbital_siege_lord": {
                "id": "orbital_siege_lord",
                "title": "Orbital Siege-Lord",
                "category": "Sovereign Artillery Path",
                "desc": "Uplinks directly to the Low-Earth Orbit Satellite Array via Bell Labs and Picatinny relays to call down kinetic tungsten rods from space.",
                "level_30_awakening": {
                    "name": "Orbital Uplink Telemetry",
                    "resource_overwrite": "Heat & Overclock mutates into [Orbital Telemetry Lock (Max 150)]; every ranged shot or gadget paints a target with a laser beacon, calling down a free 3d10 orbital micro-strike at the end of the round.",
                    "immunity_resistance": "Complete immunity to Lightning, Sonic/Thunder, Blindness, and jamming fields."
                },
                "level_35_domain": {
                    "name": "Domain of the Target-Acquisition Grid",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft holographic satellite reticle: enemies inside cannot benefit from cover or invisibility and take +25% damage from all ranged and AoE attacks."
                },
                "level_40_capstone": {
                    "name": "Project Thor: Kinetic Rod from God",
                    "type": "Sovereign Ultimate",
                    "cost": "120 Orbital Telemetry Lock",
                    "desc": "Drop a hyper-velocity tungsten kinetic lance from the Orbital Array onto a 50ft target zone, dealing 18d12 + (2 x INT) kinetic/thunder true damage, creating a permanent crater, and stunning all survivors for 2 rounds (DC 20 CON save halves damage)."
                }
            }
        }
    },
    "psion": {
        "class_key": "psion",
        "base_title": "Psion / Phrenic",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "awakened_telekineticist": {
                "id": "awakened_telekineticist",
                "title": "Awakened Telekineticist",
                "category": "Pure Specialization",
                "desc": "Bends physical reality and atmospheric pressure with unbridled mental telekinesis.",
                "level_20_awakening": {
                    "name": "Cryo-Cooled Synaptic Strain",
                    "resource_mutation": "Safe Psi-Strain capacity increases by +25% (to 125%); telekinetic abilities deal +2d8 bonus force damage and push/pull targets an extra 15ft.",
                    "awakening_passive": "Inertial Vector Shield: Passive +3 AC; ranged physical projectiles targeting you suffer Disadvantage."
                },
                "level_25_core": {
                    "name": "Atmospheric Crush Rail",
                    "type": "Active",
                    "cost": "+30% Strain",
                    "desc": "Compress a 60ft corridor of air into a solid battering ram, dealing 7d10 + INT force/bludgeoning damage to all enemies in the line and slamming them into the far wall (DC 18 STR save vs Stunned)."
                },
                "level_30_mastery": {
                    "name": "Zero-Strain Kinetic Mastery",
                    "type": "Passive Capstone",
                    "desc": "Base telekinetic attacks (Mind Spike, Telekinetic Toss) generate 50% less Psi-Strain, and Subconscious Flush now deals 4d10 force damage in 20ft when activated."
                }
            },
            "kinetic_sovereign": {
                "id": "kinetic_sovereign",
                "title": "Kinetic Sovereign",
                "category": "Unique Deed Path",
                "desc": "High-mass telekinetic juggernaut capable of lifting and hurling 2-ton boulders, highway vehicles, or boss constructs.",
                "level_20_awakening": {
                    "name": "Graviton-Synapse Strain",
                    "resource_mutation": "Safe Psi-Strain capacity increases by +25%; you can telekinetically lift and hurl objects, vehicles, or enemies weighing up to 2 tons (Large/Huge size).",
                    "awakening_passive": "Orbiting Debris Mantle: Rip 3 concrete/bedrock chunks from the ground to orbit you, absorbing up to 45 damage."
                },
                "level_25_core": {
                    "name": "Two-Ton Highway Meteor Throw",
                    "type": "Active",
                    "cost": "+35% Strain",
                    "desc": "Telekinetically rip a 2-ton boulder or rusted vehicle from the environment and hurl it into a 20ft zone within 90ft, dealing 8d10 + INT bludgeoning damage and pinning targets Prone (DC 18 DEX save)."
                },
                "level_30_mastery": {
                    "name": "Tectonic Levitation Flight",
                    "type": "Passive Capstone",
                    "desc": "Gain permanent 40ft telekinetic flight speed, and you can use a Reaction (+15% Strain) to catch and throw back giant boss boulders or siege projectiles."
                }
            },
            "telepathic_overlord": {
                "id": "telepathic_overlord",
                "title": "Telepathic Overlord",
                "category": "Hybrid Melded Path",
                "desc": "Dominates enemy neural networks, forcing hostile humanoids, beasts, and constructs to turn their weapons on their own allies.",
                "level_20_awakening": {
                    "name": "Neuro-Dominance Strain",
                    "resource_mutation": "Safe Psi-Strain capacity increases by +25%; whenever a dominated or charmed enemy takes damage, you vent -10% Psi-Strain and gain +15 temporary HP.",
                    "awakening_passive": "Absolute Telepathic Hub: 120ft party telepathy grants all allies +2 to Initiative and +2 to WIS/INT saving throws."
                },
                "level_25_core": {
                    "name": "Mass Fratricide Command",
                    "type": "Active",
                    "cost": "+40% Strain",
                    "desc": "Broadcast an irresistible psychic command to up to 4 enemies within 60ft (DC 18 WIS save); failed targets must immediately use their Reaction and next turn to attack their nearest ally at +2d8 psychic bonus damage."
                },
                "level_30_mastery": {
                    "name": "Sovereign Cortex Override",
                    "type": "Passive Capstone",
                    "desc": "Your mind-control and psychic abilities affect Constructs, Undead, and Bosses (if a Boss is immune to Dominate, it instead suffers 6d10 psychic damage and -3 to all rolls for 1 round)."
                }
            }
        },
        "tier_3": {
            "thought_weaver": {
                "id": "thought_weaver",
                "title": "Thought-Weaver",
                "category": "Sovereign Cognitive Path",
                "desc": "Projects a collective mental reality dome where party consciousness operates at double speed and precognitive clarity.",
                "level_30_awakening": {
                    "name": "Noosphere Collective Matrix",
                    "resource_overwrite": "Psi-Strain mutates into [Noosphere Resonance (0-150%)]; reaching 100%+ Resonance enters [Transcendental Omniscience] (+4 AC, +4 Save DC, zero self-stun).",
                    "immunity_resistance": "Complete immunity to Psychic damage, Charm, Fear, Confusion, Memory Modification, and Stun."
                },
                "level_35_domain": {
                    "name": "Domain of the Accelerated Noosphere",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft psychic reality dome: all party members inside act at double initiative tempo (gaining +1 extra Standard or Bonus Action per round) and roll all saving throws with Advantage."
                },
                "level_40_capstone": {
                    "name": "Akashic Reality Overwrite",
                    "type": "Sovereign Ultimate",
                    "cost": "+60% Noosphere Resonance",
                    "desc": "Rewrite the cognitive perception of all entities within 60ft: deal 16d10 + (2 x INT) pure psychic true damage to all enemies, erase their active buffs/telegraphs, and reset all party member ability cooldowns."
                }
            },
            "psionic_singularity": {
                "id": "psionic_singularity",
                "title": "Psionic Singularity",
                "category": "Sovereign Psychokinetic Path",
                "desc": "Living psychokinetic star who crushes matter at the atomic level with pure willpower.",
                "level_30_awakening": {
                    "name": "Atomic Telekinesis Core",
                    "resource_overwrite": "Psi-Strain mutates into [Singularity Willpower (0-150%)]; your INT modifier is added to AC, all saving throws, and HP per level.",
                    "immunity_resistance": "Complete immunity to Force, Bludgeoning, Gravity, and Prone/Knockback effects; permanent 60ft flight."
                },
                "level_35_domain": {
                    "name": "Domain of Crushing Will",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft telekinetic pressure field: enemies inside have their movement speed halved, suffer -4 to attack rolls, and take 4d8 force damage at the start of their turn."
                },
                "level_40_capstone": {
                    "name": "Psychokinetic Big-Crunch Implosion",
                    "type": "Sovereign Ultimate",
                    "cost": "+75% Singularity Willpower",
                    "desc": "Telekinetically compress an entire 50ft battlefield sector into a pinpoint sphere before detonating it outward, dealing 20d10 + (2 x INT) force/psychic true damage and stunning all enemies for 2 rounds."
                }
            },
            "mind_flayer_sovereign": {
                "id": "mind_flayer_sovereign",
                "title": "Mind-Flayer Sovereign",
                "category": "Sovereign Elder-Brain Path",
                "desc": "Assimilated Brookhaven Illithid psionics without losing mortal free will, wielding abyssal mind-blasts and synaptic thralldom.",
                "level_30_awakening": {
                    "name": "Elder-Cortex Psi-Matrix",
                    "resource_overwrite": "Psi-Strain mutates into [Elder-Brain Dominion (0-150%)]; psychic damage heals you for 25% of damage dealt and drains 10% of the target's combat resource.",
                    "immunity_resistance": "Complete immunity to Psychic, Necrotic, Abyssal Corruption, and Telepathic Intrusion."
                },
                "level_35_domain": {
                    "name": "Domain of the Synaptic Hive",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft psionic web: enemies inside suffer -3 to INT/WIS/CHA saves and have their thoughts broadcast, granting the party +3 AC against their attacks."
                },
                "level_40_capstone": {
                    "name": "Abyssal Mind-Blast Cataclysm",
                    "type": "Sovereign Ultimate",
                    "cost": "+70% Elder-Brain Dominion",
                    "desc": "Unleash a 60ft cone of eldritch psionic devastation dealing 18d10 + (2 x INT) psychic/necrotic true damage, stunning all targets for 2 rounds, and converting up to 2 non-boss enemies into permanent Psychic Thralls for the remainder of the encounter."
                }
            }
        }
    },
    "pathless": {
        "class_key": "pathless",
        "base_title": "Pathless (Freeform Anomaly)",
        "tier_2_requirements": {
            "min_level": 20,
            "boss_required": "Sector 1 Boss Defeated (The Gilded Spire Overlord)",
            "min_skill_mastery": 100
        },
        "tier_3_requirements": {
            "min_level": 30,
            "boss_required": "Regional Spire Boss Defeated",
            "min_skill_mastery": 350
        },
        "tier_2": {
            "sovereign_anomaly": {
                "id": "sovereign_anomaly",
                "title": "Sovereign Anomaly",
                "aliases": ["Resonant Synthesist"],
                "category": "Pure Specialization",
                "desc": "The ultimate unrestricted conduit, transcending system tier limits and fusing all combat disciplines.",
                "level_20_awakening": {
                    "name": "Unbound Resonance Core",
                    "resource_mutation": "+25% Max Anomaly Resonance (to 187); every attack, spell, or skill check generates +15 Resonance, and spending Resonance grants +2 to all 6 core stats for 2 rounds.",
                    "awakening_passive": "Omni-Mastery: Gain +1 additional Active Matrix Slot and +15% bonus to all Skill Mastery gains."
                },
                "level_25_core": {
                    "name": "Trinity Convergence Strike",
                    "type": "Active",
                    "cost": "60 Resonance",
                    "desc": "Execute a simultaneous Martial + Arcane + Psionic convergence attack dealing 8d10 + (highest 2 stat mods) adaptive true damage in a 20ft radius and restoring 30 HP to yourself."
                },
                "level_30_mastery": {
                    "name": "Limit-Break Synthesis",
                    "type": "Passive Capstone",
                    "desc": "You may fuse up to 3 abilities into a single Tier-4 Fused Technique in the Ability Matrix, and Fused Techniques cost 25% less resource."
                }
            },
            "anomaly_transcendence": {
                "id": "anomaly_transcendence",
                "title": "Anomaly Transcendence",
                "category": "Hybrid Melded Path",
                "desc": "Breaks the Cardinal class-lock table to equip two conflicting class evolution passives simultaneously.",
                "level_20_awakening": {
                    "name": "Dual-Vector Resonance",
                    "resource_mutation": "+25% Max Anomaly Resonance; your Resonance bar counts simultaneously as Poise, Flux, Devotion, Momentum, Focus, Heat, and Strain for triggering cross-class feats.",
                    "awakening_passive": "Dual-Class Partition: Select any 2 Tier-2 Awakening Passives from any other classes and bind both permanently."
                },
                "level_25_core": {
                    "name": "Cross-Class Chimera Overdrive",
                    "type": "Active",
                    "cost": "55 Resonance",
                    "desc": "Trigger any two slotted Active abilities from different class archetypes in a single Standard Action with +3d8 bonus resonance damage."
                },
                "level_30_mastery": {
                    "name": "Universal Doctrine Mastery",
                    "type": "Passive Capstone",
                    "desc": "Unlock 2 additional Class Feats from any class tree (up to Level 20 tier) and gain +20% resistance to all damage types."
                }
            },
            "eclipse_sovereign": {
                "id": "eclipse_sovereign",
                "title": "Eclipse Sovereign",
                "aliases": ["Glitch-Blade Sovereign", "Old-World Echo Agent"],
                "category": "Unique Deed Path",
                "desc": "Inverts system damage polarities at will (Physical to Cosmic, Radiant to Void) and carves through reality with corrupted source code.",
                "level_20_awakening": {
                    "name": "Polarity Inversion Resonance",
                    "resource_mutation": "+25% Max Anomaly Resonance; you can invert your damage type at will as a free action (Physical <-> Cosmic Force, Radiant <-> Void Necrotic) to always strike an enemy's lowest resistance.",
                    "awakening_passive": "Eclipse Cloak: Absorb 20% of incoming magical or elemental damage directly into Anomaly Resonance."
                },
                "level_25_core": {
                    "name": "Twilight Polarity Slash",
                    "type": "Active",
                    "cost": "50 Resonance",
                    "desc": "Deliver a twin-wave slash of blinding solar light and pitch-black void energy across a 30ft cone, dealing 4d10 radiant + 4d10 void true damage and inverting enemy healing into damage for 2 rounds (DC 18 WIS save)."
                },
                "level_30_mastery": {
                    "name": "Zero-Sum Equilibrium",
                    "type": "Passive Capstone",
                    "desc": "Whenever you deal both Physical/Radiant and Magical/Void damage in the same turn, trigger an Eclipse Detonation for +4d8 true damage and stun the target for 1 round (1/turn)."
                }
            }
        },
        "tier_3": {
            "system_null": {
                "id": "system_null",
                "title": "System Null",
                "category": "Sovereign Unindexed Path",
                "desc": "Completely decouples from Cardinal System surveillance; invisible to System Enforcers and immune to administrative overrides.",
                "level_30_awakening": {
                    "name": "Unindexed Null-Resonance",
                    "resource_overwrite": "Anomaly Resonance mutates into [Null-Entropy (Max 200)]; you are erased from Cardinal System telemetry (immune to System Enforcer auto-targeting, cursor tracking, and boss auto-lock).",
                    "immunity_resistance": "Complete immunity to True Damage from system hazards, Anti-Crystal room suppression, and administrative debuffs."
                },
                "level_35_domain": {
                    "name": "Domain of the Unindexed Blank",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft static null-zone: suppresses all enemy boss aura passives and Anti-Crystal jamming fields inside, while granting party members +4 AC and untraceable stealth."
                },
                "level_40_capstone": {
                    "name": "Exception Zero: Entity Deletion",
                    "type": "Sovereign Ultimate",
                    "cost": "120 Null-Entropy",
                    "desc": "Strike a target with an unindexed null-pointer blade dealing 20d12 + (highest stat mod) True Null Damage that bypasses all armor, shields, and invulnerability phases, permanently deleting non-boss targets or stripping 25% of a Raid Boss's Break Gauge and buffs."
                }
            },
            "ouroboros_root_breaker": {
                "id": "ouroboros_root_breaker",
                "title": "Ouroboros Root-Breaker",
                "category": "Sovereign Kernel-Architect Path",
                "desc": "Seizes administrative Serpent-Script privileges over the local Ouroboros Kernel v3.14 to rewrite combat parameters in real time.",
                "level_30_awakening": {
                    "name": "Root-Kernel Privilege Escalation",
                    "resource_overwrite": "Anomaly Resonance mutates into [Root Authority (Max 200)]; once per round, you can spend 30 Root Authority to add or subtract 5 from any d20 roll made within 60ft.",
                    "immunity_resistance": "Complete immunity to Polymorph, Banishment, Stat Drain, Cooldown Lock, and Glitch Corruption."
                },
                "level_35_domain": {
                    "name": "Domain of the Root Terminal",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft wireframe Serpent-Script console: exposes exact HP, cooldowns, and weakpoints of all enemies inside; party attacks against enemies in the wireframe deal +3d8 bonus true damage."
                },
                "level_40_capstone": {
                    "name": "Sudo Override: Reality Recompile",
                    "type": "Sovereign Ultimate",
                    "cost": "150 Root Authority",
                    "desc": "Execute a root-level kernel recompile across a 50ft radius: deal 18d12 + INT + WIS True Serpent-Script damage to all enemies, restore the party to 100% HP and 50% Resource, and force all enemies into a 2-round [System Reboot Stun]."
                }
            },
            "glitch_god": {
                "id": "glitch_god",
                "title": "Glitch-God",
                "category": "Sovereign Polygon-Shatter Path",
                "desc": "Weaponizes memory leaks, frame-skipping, and polygonal reality tearing to exist in multiple battleframes at once.",
                "level_30_awakening": {
                    "name": "Polygon-Tear Resonance",
                    "resource_overwrite": "Anomaly Resonance mutates into [Glitch Cascade (Max 200)]; every attack has a 50% chance to frame-duplicate, striking a second time for 50% damage at 0 action cost.",
                    "immunity_resistance": "Complete immunity to Opportunity Attacks, Critical Hits (glitches through the frame), and Spatial Traps."
                },
                "level_35_domain": {
                    "name": "Domain of the Fractured Frame",
                    "radius_ft": 30,
                    "type": "Domain Aura",
                    "desc": "Projects a 30ft visual-tearing anomaly: enemies inside have a 35% miss chance on all attacks due to hitbox desync, while allies can teleport between any two glitch seams in the domain."
                },
                "level_40_capstone": {
                    "name": "Catastrophic Buffer Overflow",
                    "type": "Sovereign Ultimate",
                    "cost": "140 Glitch Cascade",
                    "desc": "Flood the battlefield's collision buffer with 16 glitched phantom afterimages that unleash every slotted ability in your Matrix simultaneously across a 40ft zone, dealing 22d10 True Glitch Damage and shattering all barriers."
                }
            }
        }
    }
}


# ==============================================================================
# 3. EXTENDED_SKILL_MILESTONES (All 24 Canonical Skills Across All 7 Thresholds)
#    Thresholds: "25" (Novice), "50" (Apprentice), "100" (Journeyman),
#                "250" (Adept), "500" (Master), "750" (Grandmaster), "1000" (Transcendence)
# ==============================================================================

EXTENDED_MILESTONE_THRESHOLDS = [25, 50, 100, 250, 500, 750, 1000]

EXTENDED_SKILL_TIER_THRESHOLDS = [
    (1000, "Transcendence", "👑 [Transcendence]"),
    (750,  "Grandmaster",   "⚜️ [Grandmaster]"),
    (500,  "Master",        "🌟 [Master]"),
    (250,  "Adept",         "🔷 [Adept]"),
    (100,  "Journeyman",    "🔶 [Journeyman]"),
    (50,   "Apprentice",    "🟢 [Apprentice]"),
    (25,   "Initiate",      "🔹 [Initiate]"),
    (1,    "Novice",        "⚪ [Novice]")
]


def _build_skill_milestones(skill_name: str, entries: dict) -> MilestoneThresholdDict:
    """Normalizes a skill's 7 milestone threshold entries into a MilestoneThresholdDict."""
    out = MilestoneThresholdDict()
    for t_str, data in entries.items():
        k_str = str(t_str)
        t_int = int(k_str)
        m_type = data.get("type", "Passive")
        target_slot = data.get("target_slot")
        if not target_slot:
            target_slot = "feats" if "passive" in m_type.lower() else "spells"
        out[k_str] = {
            "tier": data["tier"],
            "name": data["name"],
            "type": m_type,
            "target_slot": target_slot,
            "threshold": t_int,
            "skill_name": skill_name,
            "effect": data["effect"],
            "description": data["description"]
        }
    return out


EXTENDED_SKILL_MILESTONES = {
    # 1. One-Handed Axes (Upgraded with "25" threshold + existing 50..1000)
    "One-Handed Axes": _build_skill_milestones("One-Handed Axes", {
        "25": {
            "tier": "Novice",
            "name": "Chopping Wrist-Snap",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Balanced wrist-snap technique maximizes the biting wedge of hatchets and bearded axes.",
            "effect": "+1 flat slashing damage with one-handed axes; chopping wooden barriers or vine snares costs 50% less stamina."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Hewing Edge",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your strikes find structural seams in armor and hide with ruthless economy of motion.",
            "effect": "+1 to Attack rolls with one-handed axes; attacks deal +2 flat slashing damage and gain 10% critical strike chance against unarmored or light targets."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Gale Cleave",
            "type": "Active",
            "target_slot": "spells",
            "description": "A 2-hit horizontal centrifugal spin that tears through enemy hitboxes with accelerated momentum.",
            "effect": "Action: 2 consecutive axe strikes at +2 to hit, dealing weapon damage + 1d8 slashing and inflicting [Hemorrhage] (3 bleed/turn for 2 turns)."
        },
        "250": {
            "tier": "Adept",
            "name": "Bearded Hook",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Utilize the recessed beard of your axe blade to catch enemy shields, parry weapons, and manipulate hitboxes.",
            "effect": "Disarming or tripping gains Advantage. Reaction: When an enemy misses in melee, retaliate with an off-balance hook that reduces target AC by -2 for 1 round."
        },
        "500": {
            "tier": "Master",
            "name": "Executioner's Descent",
            "type": "Active",
            "target_slot": "spells",
            "description": "A devastating overhead vertical leap-cleave focused entirely on the target's primary structural core or neck joint.",
            "effect": "Action: Leap 15 ft; deals 4d10 + STR slashing damage. Ignores 50% DR. If target is below 25% HP, triggers DC 18 CON save vs instant decapitation."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Einherjar's Blood-Frenzy",
            "type": "Passive",
            "target_slot": "feats",
            "description": "The spirit of the fallen Nordic vanguard infuses your neural interface; physical pain accelerates attack rate.",
            "effect": "For every 10% max HP lost, gain +1 to hit, +2 damage, and +5% attack speed. Critical hits trigger a free cleave on a nearby enemy within 5 ft."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Fenrir's Howling Ruin",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "A reality-fracturing 5-hit phantom axe combo that shears directly into Cardinal's collision geometry, leaving spatial vacuum tears.",
            "effect": "Action: 5 strikes delivering 10d12 spatial/slashing damage. Bypasses 100% armor/invulnerability. Disables target regeneration for 1 min and creates a 15-ft vortex."
        }
    }),

    # 2. Trench Hammers (Upgraded with "25" threshold + existing 50..1000)
    "Trench Hammers": _build_skill_milestones("Trench Hammers", {
        "25": {
            "tier": "Novice",
            "name": "Weighted Pendulum Swing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Letting the hammer's head weight carry the arc conserves shoulder stamina while maximizing kinetic transfer.",
            "effect": "+1 bludgeoning damage with hammers and clubs; +2 bonus on STR checks to smash rusted locks or brittle masonry."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Concussive Impact",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Heavy blunt force vibrates through solid protection, transferring trauma directly to interior organs and chassis.",
            "effect": "Blunt attacks ignore 2 points of target AC and deal +2 bludgeoning damage. Successful hits inflict [Disoriented] (-1 on target's next roll)."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Pneumatic Back-Pick",
            "type": "Active",
            "target_slot": "spells",
            "description": "Reversing swing direction, drive the diamond-hard armor-piercing raven-bill or pick into a pressurized joint.",
            "effect": "Action: Strike with rear pick at +2 to hit. Deals 2d8 + STR piercing damage, inflicts -3 permanent AC debuff, and forces DC 14 STR save vs Knockdown."
        },
        "250": {
            "tier": "Adept",
            "name": "Kinetic Rebound",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Channel massive recoil vibration of dense alloy strikes back into posture and subsequent swings.",
            "effect": "Blocking/parrying absorbs up to STR mod incoming kinetic damage. Next attack within 1 turn deals +1d6 bonus kinetic damage."
        },
        "500": {
            "tier": "Master",
            "name": "Seismic Fracture",
            "type": "Active",
            "target_slot": "spells",
            "description": "Slam the weighted head of the hammer into bedrock or pavement, propagating a directional piezoelectric seismic shockwave.",
            "effect": "Action: 20-ft cone shockwave. Entities take 4d8 bludgeoning damage and must pass DC 16 DEX save or be knocked Prone and Stunned for 1 turn. Destroys light cover."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Colossus Breaker",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Heavy blunt impacts deform high-density exo-chassis, boss-grade carapace, and golem-grafts on a molecular level.",
            "effect": "Double damage to structures, constructs, golems, and armored chitin. Crits inflict [Fractured Exoskeleton] (+50% damage from all physical sources for 2 turns)."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Mjölnir-Null Singularity",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Overcharging the depleted-uranium core, bring the hammer down with the crushing gravitational weight of a collapsing star.",
            "effect": "Action: Deals 12d10 dense gravitational bludgeoning damage in a 30-ft radius. Shatters barriers/shields and imposes 100% Gravity Stasis for 3 turns."
        }
    }),

    # 3. Field Trapping (Upgraded with "25" threshold + existing 50..1000)
    "Field Trapping": _build_skill_milestones("Field Trapping", {
        "25": {
            "tier": "Novice",
            "name": "Camouflaged Anchor-Pin",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Rubbing silt, pine needles, and rust over wire anchors hides reflection glints from patrolling beasts.",
            "effect": "+1 to Trap Concealment Stealth DC and +1d4 bonus piercing damage on triggered tripwires."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Hair-Trigger Rigging",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Rapid deployment techniques allow setting mechanical snares, anchors, and tripwires in seconds.",
            "effect": "Traps deploy 50% faster (deploy tripwires/snares as Bonus Action). +2 to Trap Concealment DC (base DC 14)."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Serrated Deadfall Snare",
            "type": "Active",
            "target_slot": "spells",
            "description": "Rig a spring-loaded carbon-line snare armed with micro-serrated barbs and weighted tension pins across a transit path.",
            "effect": "Action: 10-ft snare zone. First creature entering must pass DC 15 DEX save or be [Rooted] for 2 turns, taking 2d6 piercing + 3 bleed/turn."
        },
        "250": {
            "tier": "Adept",
            "name": "Pheromone Baiting & Marrow-Grafting",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Imbue trap triggers with synthesized marrow mash and biological attractants to manipulate monster aggro scripts.",
            "effect": "Beasts and cyber-monsters within 60 ft must pass DC 15 WIS save or be drawn to baited kill-zones. Traps triggered by baited targets gain +100% crit damage."
        },
        "500": {
            "tier": "Master",
            "name": "Micro-Capacitor Overload Trap",
            "type": "Active",
            "target_slot": "spells",
            "description": "Splice a corroded micro-capacitor and copper wiring into a tension net, discharging high-voltage EMP lightning when tripped.",
            "effect": "Action: Detonates in 15-ft radius for 5d8 Lightning damage, paralyzing biologicals (DC 17 CON save) and disabling golems/automatons for 2 turns."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Tactical Ambush Mastery",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Seamlessly integrate multiple trap lines into overlapping crossfire kill-boxes.",
            "effect": "Maintain up to 5 active trap zones simultaneously. Party gains Advantage on attack rolls against trapped enemies, with +3d6 sneak attack damage."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Cardinal Net: Spatial Quarantine",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Project a hard-light spatial quarantine grid anchored by anchor pins, sealing an entire battlefield node from the Cardinal network.",
            "effect": "Action: 50-ft containment dome. Prevents teleportation/reinforcements. Enemies take 3d10 neural static damage/turn, lose passive buffs, and cannot evade for 1 min."
        }
    }),

    # 4. Cartography (Upgraded with "25" threshold + existing 50..1000)
    "Cartography": _build_skill_milestones("Cartography", {
        "25": {
            "tier": "Novice",
            "name": "Dead-Reckoning Pacing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Counting footsteps and ridge-line bearings prevents disorientation inside dense Runic Mist.",
            "effect": "+2 on Navigation/Survival checks to avoid getting lost; party overland travel speed on roads and trails increases by +10%."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Topographic Awareness",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your eye parses elevation gradients, contour lines, and natural choke points with effortless clarity.",
            "effect": "Passive Fog of War reveal radius on Sector 1 Map increased by +25%. Automatically detects low-tier hidden caches and elevation advantage (+1 hit from high ground)."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Sub-Level Nav-Mesh Bypass",
            "type": "Active",
            "target_slot": "spells",
            "description": "Analyze glitching geometry to identify decommissioned maintenance ducts, old subway shafts, and unindexed paths.",
            "effect": "Action (Exploration): Reveals hidden connections and bypasses on the map. Party travel through bypasses reduces encounter threat by 50% and avoids Stalker aggro."
        },
        "250": {
            "tier": "Adept",
            "name": "Geodetic Triangulation",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Cross-reference satellite telemetry, radio pings, and ancient colonial survey markers to locate valuable anomalies.",
            "effect": "Detects high-yield resource nodes, hidden vendor caches, and Aether-Wells within a 10-grid radius. Grants Advantage on Initiative checks in mapped sectors."
        },
        "500": {
            "tier": "Master",
            "name": "Chorographer's Sight: Ley-Line Mapping",
            "type": "Active",
            "target_slot": "spells",
            "description": "Project an arcane aetheric compass overlay that traces subterranean mana-currents and firewall boundaries.",
            "effect": "Action: Reveals dungeon bosses, firewall pylons, and corrupted nodes across the sector. Dispels visual illusions, spatial mirages, and false landmarks within 100 ft."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Macro-Territory Cartogram",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Read macro-geopolitical faction shifts, troop movements, and global glitch-horde migrations before they strike.",
            "effect": "Global Threat Intelligence uplink provides advance warning (1 turn ahead) of roaming elite bosses. Travel across explored nodes consumes 0 supplies; map speed doubled."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Architect's Omniscient Overlay",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Interface directly with Cardinal's root coordinate engine, rendering the entire world map in transparent wireframe.",
            "effect": "Passive & Active: Permanently lifts 100% Fog of War across all sectors. Reveals every hidden cache, backdoor, and enemy coordinate in real time. Can open Phase Portal once/rest."
        }
    }),

    # 5. Heavy Blades & Greatswords
    "Heavy Blades & Greatswords": _build_skill_milestones("Heavy Blades & Greatswords", {
        "25": {
            "tier": "Novice",
            "name": "Fulcrum Pommel Balance",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Leveraging the counterweight pommel allows smooth recovery after wide two-handed sweeps.",
            "effect": "+1 damage with greatswords and heavy longswords; negates the -1 recovery AC penalty after power attacks."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Momentum Great-Arc",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your greatsword swings carry relentless centrifugal force that cleaves through adjacent foes.",
            "effect": "+1 to hit and +2 slashing damage with heavy blades; melee attacks deal 1d4 splash slashing damage to one enemy adjacent to your primary target."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Avalanche Diagonal Slash",
            "type": "Active",
            "target_slot": "spells",
            "description": "A heavy SAO-style 2-hit diagonal-to-upward sword skill glowing with crimson motion trails.",
            "effect": "Action: 2 heavy strikes dealing weapon damage + 2d8 + STR slashing damage and knocking the target back 10 ft (DC 15 STR save)."
        },
        "250": {
            "tier": "Adept",
            "name": "Half-Swording Murder-Stroke",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Grip the ricasso of your greatsword to deflect incoming blows and drive the crossguard into armor visors.",
            "effect": "Reaction: Gain +3 AC against a melee attack; if the attack misses, counter-strike for 2d8 + STR piercing/bludgeoning damage that ignores 50% armor."
        },
        "500": {
            "tier": "Master",
            "name": "Sonic Boom Horizon Wave",
            "type": "Active",
            "target_slot": "spells",
            "description": "Swing with such supersonic velocity that a crescent vacuum blade shears across the battlefield.",
            "effect": "Action: 40-ft linear wave dealing 5d10 + STR slashing/force damage to all enemies in line and inflicting [Sundering Bleed] (2d6/turn for 3 turns, DC 17 DEX save halves)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Zweihander Colossus Executioner",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your massive blade shears effortlessly through boss poise gauges and multi-layered chitin.",
            "effect": "Heavy blade critical threat range expands to 18-20, attacks deal +25% bonus Break Gauge damage to Bosses, and killing a target grants a free Cleave attack."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Excalibur-Eclipse World Splitter",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Condense a 50-foot pillar of golden-black aether around your greatsword and bisect the sector horizon.",
            "effect": "Action: 60-ft cone cleave dealing 14d12 + (2 x STR) slashing/true damage, bypassing all shields/invulnerability and splitting terrain into a molten chasm."
        }
    }),

    # 6. Dual-Wielding & Twin Fangs
    "Dual-Wielding & Twin Fangs": _build_skill_milestones("Dual-Wielding & Twin Fangs", {
        "25": {
            "tier": "Novice",
            "name": "Balanced Off-Hand Grip",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Conditioned neural coordination reduces the awkwardness of striking with both hands.",
            "effect": "Reduces dual-wielding off-hand accuracy penalty by 2 and adds +1 flat damage to off-hand strikes."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Cross-Fang Tempo",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Main-hand and off-hand blades weave in figure-eight patterns that overwhelm single-shield guards.",
            "effect": "Add half your DEX or STR modifier to off-hand damage; gain +1 Parry AC while wielding two weapons."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Double Circular Blitz",
            "type": "Active",
            "target_slot": "spells",
            "description": "Spin forward like a twin-bladed buzzsaw, delivering 4 rapid alternating slashes.",
            "effect": "Action: Dash 15 ft and strike 4 times for 4d6 + DEX + STR slashing damage, inflicting 2 stacks of [Bleed] (4 dmg/turn)."
        },
        "250": {
            "tier": "Adept",
            "name": "Scissor-Trap Parry",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Catch an enemy's melee weapon between your crossed blades and twist violently.",
            "effect": "Reaction: Reduce incoming melee damage by 2d8 + DEX mod and force the attacker to pass a DC 16 STR save or be Disarmed / suffer -3 AC for 1 round."
        },
        "500": {
            "tier": "Master",
            "name": "End Revolver Octet",
            "type": "Active",
            "target_slot": "spells",
            "description": "An acrobatic 8-hit twin-blade cyclone that shreds every target surrounding you.",
            "effect": "Action: Deals 6d8 + (2 x DEX) slashing/piercing damage to all enemies within 10 ft; each critical hit refunds 15% of your class resource."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Relentless Chain-Accelerando",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Every consecutive twin-blade hit accelerates your nervous system's frame rate.",
            "effect": "Full STR/DEX modifier applies to off-hand attacks; every hit in a turn grants +1 to hit and +2 damage on the next hit (stacking up to +10 damage)."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Starburst Stream: Sixteen-Fold Eclipse",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Unleash the legendary 16-hit dual-blade combo that blurs into a blue-and-cyan meteor shower of steel.",
            "effect": "Action: 16 consecutive strikes dealing 16d8 + (3 x DEX) slashing/true damage to a target, stunning them for 2 rounds and shattering 60% of a Boss Break Gauge."
        }
    }),

    # 7. Shield Mastery & Aegis Blocking
    "Shield Mastery & Aegis Blocking": _build_skill_milestones("Shield Mastery & Aegis Blocking", {
        "25": {
            "tier": "Novice",
            "name": "Angled Glancing Rim",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Tilting the shield boss by 15 degrees causes heavy blows to skitter harmlessly off the rim.",
            "effect": "Shield durability loss from blocking is reduced by 50%; gain +1 bonus on saves vs knockback."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Iron Bulwark Bracing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Locking your rear heel and forearm strap turns your shield into a mobile bunker door.",
            "effect": "Equipped shields grant an additional +1 AC (+3 total) and apply your Shield AC bonus to DEX saving throws against cone and line effects."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Concussive Shield Bash",
            "type": "Active",
            "target_slot": "spells",
            "description": "Drive the reinforced iron boss of your shield squarely into an enemy's jaw or casting focus.",
            "effect": "Action/Bonus Action: Deals 2d6 + STR bludgeoning damage, interrupts spellcasting, and forces DC 15 CON save vs [Stunned] for 1 turn."
        },
        "250": {
            "tier": "Adept",
            "name": "Perfect Frame-Parry",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Snap your shield forward at the exact millisecond of impact to deflect projectiles or stagger bosses.",
            "effect": "Reaction: Reduce incoming attack damage by 2d10 + CON mod; if reduced to 0, reflect ranged projectiles back or stagger melee attackers (-2 AC)."
        },
        "500": {
            "tier": "Master",
            "name": "Phalanx Tower Deployment",
            "type": "Active",
            "target_slot": "spells",
            "description": "Expand hard-light runic flanges from your shield to form a 15-foot-wide impenetrable wall.",
            "effect": "Action: Grants you and all allies behind you +5 AC and 50% AoE damage reduction for 2 rounds while pulsing 3d8 kinetic shock damage to charging foes."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Unbreakable Aegis Fortress",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your shield is an extension of your soul; even dragon breath and railgun slugs part around you.",
            "effect": "Your shield can never be broken or disarmed; gain Evasion on DEX/CON AoE saves (0 damage on success, half on fail) while wielding a shield."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Aegis of Avalon: Absolute Invulnerability",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Manifest a 30-foot golden-iron hexagonal dome that denies the Cardinal System permission to deal damage.",
            "effect": "Action: For 2 full rounds, you and all allies within 30 ft gain 100% Immunity to all damage and debuffs, reflecting 50% of blocked damage back at attackers."
        }
    }),

    # 8. Crossbows & Compound Bows
    "Crossbows & Compound Bows": _build_skill_milestones("Crossbows & Compound Bows", {
        "25": {
            "tier": "Novice",
            "name": "Smooth Anchor Draw",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Consistent cheek-anchor and breath control eliminate string-slap and bolt wobble.",
            "effect": "+1 to ranged damage rolls with bows and crossbows; increases effective normal range by +20 ft."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Broadhead Tendon-Splice",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Razor-honed carbon arrows and bolts slice deep into muscle groups.",
            "effect": "+1 to hit and +2 piercing damage with bows/crossbows; hits reduce target movement speed by -5 ft for 1 round."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Twin-Nock Rapid Volley",
            "type": "Active",
            "target_slot": "spells",
            "description": "Nock two arrows or cycle a double-ratchet crossbow lever in a single breath.",
            "effect": "Action: Fire 2 projectiles at one or two targets at +2 to hit, each dealing weapon damage + 1d8 piercing damage."
        },
        "250": {
            "tier": "Adept",
            "name": "Point-Blank Snap-Shot",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Fire instinctively from the hip without Disadvantage even when an enemy lunges into melee.",
            "effect": "Eliminates ranged Disadvantage within 5 ft. Reaction: When an enemy moves within 15 ft of you, fire a free snap-shot dealing 2d8 + DEX piercing damage."
        },
        "500": {
            "tier": "Master",
            "name": "Skewer-Bolt Armor Piercer",
            "type": "Active",
            "target_slot": "spells",
            "description": "Over-draw your compound cams to fire a spinning tungsten-core shaft through an entire column of foes.",
            "effect": "Action: 80-ft line shot dealing 5d10 + DEX piercing damage to all targets in line, ignoring 100% of shield/cover bonuses and pinning them together (DC 17 STR save)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Silent Wind-Reader",
            "type": "Passive",
            "target_slot": "feats",
            "description": "You feel air density, Coriolis drift, and heartbeat vibrations across hundreds of yards.",
            "effect": "Bows and crossbows gain +2 critical threat range (18-20), ignore Half and Three-Quarters Cover, and deal +3d6 bonus damage to targets over 40 ft away."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Failnaught Astral Rain of Ruin",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Loose a single arrow into the stratosphere that multiplies into 1,000 hard-light siege bolts.",
            "effect": "Action: 40-ft radius bombardment dealing 14d10 + (2 x DEX) piercing/force damage, destroying all cover/constructs and pinning survivors for 2 rounds."
        }
    }),

    # 9. Runic Firearms & Aether-Casters
    "Runic Firearms & Aether-Casters": _build_skill_milestones("Runic Firearms & Aether-Casters", {
        "25": {
            "tier": "Novice",
            "name": "Crystal Chamber Venting",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Properly timing the mana-crystal condenser prevents chamber fouling and arc misfires.",
            "effect": "+1 damage with Runic Firearms and Aether-Casters; weapons never jam on a natural 1."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Condensed Aether-Slug",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Over-compressing ambient mana in the barrel imparts high-velocity kinetic punch.",
            "effect": "+1 to hit and +2 force/lightning damage with Runic Firearms; attacks ignore 2 points of natural or chitin armor."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Fan-the-Rune Rapid Salvo",
            "type": "Active",
            "target_slot": "spells",
            "description": "Cycle the arcane striker array at blinding speed, unleashing a 3-round burst of glowing mana bolts.",
            "effect": "Action: Fire 3 rapid shots dealing 3d8 + DEX + INT force/lightning damage and forcing DC 15 CON save vs [Staggered]."
        },
        "250": {
            "tier": "Adept",
            "name": "Spell-Shell Elemental Cycling",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Rotate the multi-chamber rune cylinder to attune shots to Cryo, Pyro, Volt, or Pure Force on the fly.",
            "effect": "Switch firearm damage type freely each turn (+1d8 elemental damage); critical hits inflict the corresponding elemental status (Burn, Chill, or Shock)."
        },
        "500": {
            "tier": "Master",
            "name": "Overcharged Rail-Caster Beam",
            "type": "Active",
            "target_slot": "spells",
            "description": "Link all internal mana-capacitors into a continuous 60-foot beam of blinding cerulean plasma.",
            "effect": "Action: 60-ft line dealing 6d10 + INT force/lightning damage, melting -4 AC from all targets hit, and paralyzing constructs for 1 round (DC 17 DEX save)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Gun-Kata Equilibrium",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Blend point-blank martial evasion with dual-pistol or rifle geometric firing vectors.",
            "effect": "Add both DEX and INT modifiers to Runic Firearm damage. Reaction: When attacked within 30 ft, step aside (+3 AC) and fire a free 2d10 counter-shot."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Black-Star Requiem Cannon",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Collapse an entire Grade 5 mana core in the breach to fire a miniature black-hole projectile.",
            "effect": "Action: Deals 15d10 + DEX + INT void/force true damage in a 25-ft blast at up to 200 ft, pulling all enemies into the crater and silencing/stunning them for 2 rounds."
        }
    }),

    # 10. Stealth & Umbral Infiltration
    "Stealth & Umbral Infiltration": _build_skill_milestones("Stealth & Umbral Infiltration", {
        "25": {
            "tier": "Novice",
            "name": "Muffled Boot-Tread",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Rolling from outer heel to toe over gravel and broken glass eliminates acoustic footstep pings.",
            "effect": "+2 bonus to all Stealth checks; moving at up to 75% normal speed no longer imposes stealth penalties."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Shadow-Seam Blending",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Use ruined concrete pillars, mist banks, and flickering light to break up your silhouette.",
            "effect": "+3 to Stealth in dim light or urban/subterranean ruins; surprise ambush attacks deal +1d6 bonus precision damage."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Umbral Smoke-Slip",
            "type": "Active",
            "target_slot": "spells",
            "description": "Detonate a pouch of alchemical soot and mana-ash to break enemy target-lock instantly.",
            "effect": "Bonus Action: Drop a 10-ft smoke screen, break all active aggro locks, and immediately re-enter Stealth without provoking opportunity attacks."
        },
        "250": {
            "tier": "Adept",
            "name": "Blind-Spot Telemetry Mask",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Suppress body heat and ambient mana emissions to fool monster smell and construct radar.",
            "effect": "Undetectable by tremorsense, scent, and thermal/radar turrets while sneaking; ambush attacks from Stealth gain +3 to hit and +2d6 damage."
        },
        "500": {
            "tier": "Master",
            "name": "Shadow-Step Assassination",
            "type": "Active",
            "target_slot": "spells",
            "description": "Sink into a patch of shadow and emerge directly behind an enemy's neck up to 50 feet away.",
            "effect": "Action: Teleport 50 ft to a target in dim light and strike for weapon damage + 5d8 necrotic/piercing damage; if target was unaware, automatic Critical Hit."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Phantom in Plain Sight",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your presence slips out of the observer's short-term cognitive buffer even in bright torchlight.",
            "effect": "Can Hide in plain sight without cover; eliminating a target with a single strike keeps you in Stealth and refreshes your Bonus Action."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Oblivion Cloak: Non-Existence",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Erase your avatar's entry from the Cardinal System's local perception matrix for 3 rounds.",
            "effect": "Action: Become completely Invisible and Imperceptible to all senses (including Boss True Sight) for 3 rounds; attacks do not break invisibility and deal +6d10 ambush damage."
        }
    }),

    # 11. Tactical Reflexes & Evasion
    "Tactical Reflexes & Evasion": _build_skill_milestones("Tactical Reflexes & Evasion", {
        "25": {
            "tier": "Novice",
            "name": "Combat Snap-Pivot",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Low center of gravity allows instantaneous directional pivots when telegraphs flash.",
            "effect": "+1 to Initiative rolls and +1 to DEX saving throws against traps and AoE blasts."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Kinetic Roll-Recovery",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Tuck and roll through concussive shockwaves to bleed off impact force.",
            "effect": "+1 Dodge AC in Light or Medium armor; standing up from Prone costs 0 movement speed and grants +2 AC against opportunity attacks."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Flash-Step Sidestep",
            "type": "Reaction",
            "target_slot": "spells",
            "description": "Burst-step 10 feet laterally just as a blade or projectile intersects your hitbox.",
            "effect": "Reaction: Gain +4 AC or +4 DEX save against one triggering attack/telegraph and move 10 ft without provoking opportunity attacks."
        },
        "250": {
            "tier": "Adept",
            "name": "Uncanny Evasion Matrix",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your nervous system predicts projectile vectors and dragon breath cones before they fire.",
            "effect": "When subjected to an effect allowing a DEX save for half damage, you take 0 damage on a success and only half damage on a failure."
        },
        "500": {
            "tier": "Master",
            "name": "Mirage Counter-Blitz",
            "type": "Reaction",
            "target_slot": "spells",
            "description": "Slip inside an enemy's swing arc, leaving an afterimage while striking their exposed ribs.",
            "effect": "Reaction: When an enemy misses you with an attack, teleport or step behind them and deliver a counter-attack dealing weapon damage + 4d8 with Advantage."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Bullet-Time Hyper-Reflex",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Adrenaline dilates your perception of time to 300 frames per second.",
            "effect": "Gain +2 extra Reactions per round, +3 to AC and Initiative, and complete immunity to being Flanked or Surprised."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Ultra-Instinct Autonomous Flow",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Your body moves faster than conscious thought, weaving effortlessly through impossible curtains of death.",
            "effect": "Action (3 rounds): Automatically evade the first 2 attacks against you each round, gain +20 ft speed, and counter-attack every dodged blow for 5d10 true kinetic damage."
        }
    }),

    # 12. Aether-Weaving
    "Aether-Weaving": _build_skill_milestones("Aether-Weaving", {
        "25": {
            "tier": "Novice",
            "name": "Loom-Thread Focusing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Stabilizing ambient mana filaments between your fingertips reduces fizzle waste.",
            "effect": "+1 to Spell Attack rolls and +1 flat force/elemental damage on all woven spells."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Harmonic Mana-Mesh",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Cross-stitching mana threads increases the tensile strength of shields and offensive bolts.",
            "effect": "Spell Save DCs increase by +1; protective barriers and wards you weave gain +15% bonus absorption HP."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Prismatic Lash-Volley",
            "type": "Active",
            "target_slot": "spells",
            "description": "Spin three braided ribbons of fire, frost, and lightning aether that whip across a 30ft arc.",
            "effect": "Action: Deals 3d8 + INT elemental damage to up to 3 targets within 30 ft and inflicts -2 AC for 1 round."
        },
        "250": {
            "tier": "Adept",
            "name": "Counter-Weave Unraveling",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Pluck the anchor thread of an incoming hostile spell to unravel its matrix mid-flight.",
            "effect": "Reaction: Make an INT + Aether-Weaving check vs enemy spell DC to Counterspell/negate it and absorb +15 Flux/Mana."
        },
        "500": {
            "tier": "Master",
            "name": "Grand Tapestry of the Leyline",
            "type": "Active",
            "target_slot": "spells",
            "description": "Weave a 25-foot glowing geometric floor mandala that amplifies ally magic and sears intruders.",
            "effect": "Action: For 3 rounds, allies on the mandala gain +25% spell/skill damage and +2 AC, while enemies inside take 4d10 force damage per turn."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Dual-Loom Arch-Weaver",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Weave offensive and defensive spell patterns simultaneously with both hands.",
            "effect": "All spells cost 20% less Flux/Resource, ignore 25% resistance, and automatically grant you a 15 HP Aetheric Ward whenever cast."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Loom of Fate: Reality Re-Stitching",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Seize the raw aetheric threads of the sector itself and re-weave the outcome of battle.",
            "effect": "Action: Deals 14d12 + (2 x INT) pure arcane force damage in a 40-ft radius, re-weaves all allies to 100% HP, and strips all enemy immunities for 3 rounds."
        }
    }),

    # 13. Arcane Triage
    "Arcane Triage": _build_skill_milestones("Arcane Triage", {
        "25": {
            "tier": "Novice",
            "name": "Cauterizing Aether-Stitch",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Sterilizing lacerations with a micro-pulse of warm mana halts arterial bleeding immediately.",
            "effect": "+3 HP restored on all medical/healing actions; any heal you apply automatically removes 1 stack of [Bleed]."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Combat Trauma Stabilization",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Hands trained in mass-casualty chaos apply bandages and mana-salves in half the time.",
            "effect": "Can use Bandages, Healing Potions, or Triage kits on adjacent allies as a Bonus Action; all healing increased by +1d6 + WIS mod."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Defibrillating Aether-Shock",
            "type": "Active",
            "target_slot": "spells",
            "description": "Press charged palms to a critically wounded or downed ally's chest to jump-start their vitals.",
            "effect": "Action: Restores 3d8 + WIS mod HP, cures Poison/Paralysis, and revives a 0 HP ally in the 10-second shatter window to 30% HP."
        },
        "250": {
            "tier": "Adept",
            "name": "Immunosuppressant Bio-Purge",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Harmonize aetheric circulation with surgical grafts and purge necrotic toxins.",
            "effect": "Reduces Post-Op Surgery Sickness duration by 50%, adds +10 Graft Strain tolerance to treated allies, and grants +3 on all Surgery Medicine checks."
        },
        "500": {
            "tier": "Master",
            "name": "Panacea Field Dome",
            "type": "Active",
            "target_slot": "spells",
            "description": "Deploy a pressurized sterile bio-dome that floods the party with regenerative mist.",
            "effect": "Action: 20-ft dome for 3 rounds; restores 4d8 + WIS HP per turn to all allies inside and grants immunity to Poison, Bleed, Disease, and Necrotic damage."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Miracle Trauma Surgeon",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Intercept fatal organ rupture with an instantaneous long-range aether-suture.",
            "effect": "All heals can critically hit (2x healing). Reaction (1/encounter): When an ally within 30 ft drops to 0 HP, instantly heal them for 50% Max HP."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Asclepius Soul-Anchor Override",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Lock the biological and digital soul-vectors of your entire party against polygonal dissolution.",
            "effect": "Action: Restores 100% HP and Stamina to all allies in 60 ft, revives fallen allies within 3 rounds of death, and grants +75 Overheal Shield for 1 minute."
        }
    }),

    # 14. Field Smithing
    "Field Smithing": _build_skill_milestones("Field Smithing", {
        "25": {
            "tier": "Novice",
            "name": "Whetstone Edge-Trueing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Ten minutes with an aether-carborundum stone restores a razor bevel to dulled steel.",
            "effect": "Field repairs restore +25% more durability per scrap unit; sharpened weapons gain +1 damage for the next encounter."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Rivet & Plate Patching",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Cold-hammering scrap iron patches over cracked breastplates keeps armor combat-ready in the field.",
            "effect": "Equipped party armor and shields have their maximum durability increased by +20% and suffer 25% less durability loss."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Molten Slag-Temper Strike",
            "type": "Active",
            "target_slot": "spells",
            "description": "Strike your weapon with a smith's tuning hammer, igniting white-hot forge sparks along the edge.",
            "effect": "Bonus Action: Repairs 20 durability to your equipped weapon and imbues it with +2d6 fire/bludgeoning damage and -2 enemy AC shred for 3 turns."
        },
        "250": {
            "tier": "Adept",
            "name": "Oxford Alloy Metallurgy",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Master the smelting ratios of Warren County magnetite, ley-silver, and monster chitin.",
            "effect": "Crafted and upgraded weapons/armor gain +1 bonus Enhancement level (+1 to hit/damage/AC) and require 30% fewer rare ingots."
        },
        "500": {
            "tier": "Master",
            "name": "Battlefield Anvil Shockwave",
            "type": "Active",
            "target_slot": "spells",
            "description": "Drop a portable runic anvil and strike it with a deafening harmonic forge-ring.",
            "effect": "Action: Repairs 50 durability to all party gear in 30 ft, grants allies +2 AC and +1d8 weapon damage, and deals 5d8 thunder damage to enemies (DC 17 CON save vs Stun)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Master Smith's Lisbeth Safeguard",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your hammer strikes read the internal crystalline lattice of +11 to +30 mythic armaments.",
            "effect": "+25% success chance on +1 to +50 weapon/armor enhancements; failed upgrades NEVER downgrade or shatter the item."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Volundr Mythic God-Forging",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Hammer a boss soul-core and void-star ingot directly into a weapon on the living battlefield.",
            "effect": "Passive & Active: Can forge Grade 6 Sovereign Mythic (+50) armaments; once per rest, over-forge all party weapons for 1 min (+4d10 true damage, ignore 100% DR)."
        }
    }),

    # 15. Golem-Graft Rigging
    "Golem-Graft Rigging": _build_skill_milestones("Golem-Graft Rigging", {
        "25": {
            "tier": "Novice",
            "name": "Hydraulic Seal Bleeding",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Venting air bubbles from prosthetic pressure lines stops servo lockups.",
            "effect": "Reduces total installed Golem-Graft Strain by -3 and grants +1 on checks to harvest construct/beast parts."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Nerve-Shunt Calibration",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Insulating copper-aether nerve couplings prevents painful feedback spikes.",
            "effect": "Increases Maximum Graft Strain capacity by +10 and reduces clinic surgical installation fees by 25%."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Overdrive Servo-Purge",
            "type": "Active",
            "target_slot": "spells",
            "description": "Bypass safety governors on your installed grafts for a burst of inhuman biomechanical power.",
            "effect": "Bonus Action: For 2 rounds, gain +2 STR, +2 DEX, +15 ft speed, and +2d6 bonus damage on graft/melee attacks."
        },
        "250": {
            "tier": "Adept",
            "name": "Harmonic Conduit Splicing",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Route mana cleanly around metallic prosthetics and biological organs.",
            "effect": "Harmonizes 2 installed grafts (negating Arcane Spell Failure and Divine Healing reduction penalties) and unlocks +1 Auxiliary Graft Slot."
        },
        "500": {
            "tier": "Master",
            "name": "Chimeric Organ Synthesis",
            "type": "Active",
            "target_slot": "spells",
            "description": "Splice two compatible monster/golem grafts into a single dual-core hybrid implant.",
            "effect": "Downtime/Active: Fuse 2 grafts into 1 anatomical slot with 50% combined Strain; in combat, activate to unleash a 4d10 elemental/kinetic graft discharge."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Apex Flesh-Architect",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your body's immune system and aether-channels welcome any construct or apex boss organ.",
            "effect": "Increases Max Graft Strain by +25, reduces all graft Strain costs by 35%, and completely eliminates Post-Op Cellular Re-Knitting sickness."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Deus Ex Chimera: Omega Metamorphosis",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Awaken the dormant boss consciousness within every installed graft simultaneously in a synchronized war-form.",
            "effect": "Action (3 rounds): Double all stat bonuses from installed grafts, gain +100 Temp HP, +4 AC, and fire a free 6d10 Chimeric Breath/Laser barrage every turn."
        }
    }),

    # 16. Magi-Tech Hacking
    "Magi-Tech Hacking": _build_skill_milestones("Magi-Tech Hacking", {
        "25": {
            "tier": "Novice",
            "name": "Packet-Sniffer Ping",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Reading residual diagnostic echoes on ancient terminals reveals active security loops.",
            "effect": "+2 on checks to hack terminals, keypads, and electronic locks; reveals hidden camera/turret arcs within 30 ft."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Firewall Port-Injection",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Slip malformed Serpent-Script strings past automated dungeon ward-gates.",
            "effect": "Failed hacking checks no longer trigger alarm shockwaves; +2 to hit and +1d6 damage against Constructs, Turrets, and Golems."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Logic-Bomb Short-Circuit",
            "type": "Active",
            "target_slot": "spells",
            "description": "Transmit a recursive overflow packet into an enemy construct or cyber-grafted target.",
            "effect": "Action (60 ft): Deals 3d8 + INT lightning/psychic damage; target must pass DC 15 INT/CON save or be [Stunned / Rebooting] for 1 round."
        },
        "250": {
            "tier": "Adept",
            "name": "IFF Transponder Spoofing",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Rewrite the Identify-Friend-Foe table of an enemy turret or golem mid-attack.",
            "effect": "Reaction: When targeted by a construct or automated trap, force a DC 16 INT save; on failure, it redirects its attack onto the nearest hostile enemy."
        },
        "500": {
            "tier": "Master",
            "name": "Anti-Crystal Ward Jammer",
            "type": "Active",
            "target_slot": "spells",
            "description": "Override the frequency of Crimson Anti-Crystal Obelisks and boss shield generators.",
            "effect": "Action: Disables Anti-Crystal jamming fields in a 40-ft radius for 3 rounds, strips 100% of enemy energy shields, and deals 5d10 lightning damage."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Zero-Day Rootkit Puppeteer",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Every dungeon terminal you touch grants you backdoor control over the entire floor's traps and doors.",
            "effect": "Automatically dominate up to 2 enemy constructs/turrets per encounter; party gains +3 AC and +20% damage inside mechanized dungeons."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Ouroboros Kernel Panic: Blue-Screen",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Inject a fatal exception directly into the local Cardinal System encounter director.",
            "effect": "Action: Deals 14d10 + (2 x INT) true neural/lightning damage to all enemies in 50 ft, stuns all constructs/bosses for 2 rounds, and disables boss phase transitions for 2 turns."
        }
    }),

    # 17. Aether-Circuit Query
    "Aether-Circuit Query": _build_skill_milestones("Aether-Circuit Query", {
        "25": {
            "tier": "Novice",
            "name": "Leyline Voltage Reading",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Sense the directional flow of subterranean mana conduits through floors and walls.",
            "effect": "+2 on Investigation/Arcana checks to trace power cables, hidden switches, and mana-fountains."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Telemetry Hitbox Scan",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Query the local room dictionary to read enemy HP bars and elemental vulnerabilities.",
            "effect": "Automatically reveals exact enemy HP, AC, and lowest saving throw at the start of combat; grants +1 to hit scanned foes."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Conduit Siphon Tap",
            "type": "Active",
            "target_slot": "spells",
            "description": "Drive a grounding probe into the floor to siphon ambient leyline charge into your party.",
            "effect": "Action: Restores +25% Combat Resource (Flux/Poise/Devotion/Focus) and +15 Temp HP to all allies within 20 ft."
        },
        "250": {
            "tier": "Adept",
            "name": "Predictive Telegraph Query",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Read the boss's next queued attack function call 0.5 seconds before its animation starts.",
            "effect": "Reaction: Warn the party of an incoming Boss Telegraph, granting all allies Advantage on their saving throw and +3 AC against it."
        },
        "500": {
            "tier": "Master",
            "name": "Leyline Surge Backfire",
            "type": "Active",
            "target_slot": "spells",
            "description": "Invert the polarity of ambient mana circuits beneath an enemy group, causing an upward arc-geyser.",
            "effect": "Action: 20-ft radius eruption dealing 5d10 + INT force/lightning damage and draining 30% of enemy mana/cast bars (DC 17 DEX save)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Deep-Logic Oracle",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your mind maintains a live read-only socket into the sector's telemetry bus.",
            "effect": "Party cannot be ambushed or tricked by illusions/mimics; all allies gain +2 to hit, +2 Save DC, and +10% critical hit chance."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Root-Bus Omniscience: Read/Write",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Escalate a read-only circuit query into a sector-wide write operation that re-routes all leyline energy.",
            "effect": "Action: Deals 15d10 + (2 x INT) pure leyline force damage to all foes in 60 ft, refills 100% of all party Combat Resources, and grants +5 to all party rolls for 3 rounds."
        }
    }),

    # 18. Provisions & Alchemy
    "Provisions & Alchemy": _build_skill_milestones("Provisions & Alchemy", {
        "25": {
            "tier": "Novice",
            "name": "Purified Marrow Simmer",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Skimming corrupted scum off boiling monster marrow removes bitter metallic toxins.",
            "effect": "Campfire meals and brewed teas restore +20% more HP and never risk food poisoning."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Reagent Yield Distillation",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Careful fractional distillation doubles the active alkaloids extracted from mutated herbs.",
            "effect": "Crafting potions, elixirs, or bombs has a 50% chance to produce x2 copies at no extra cost; Well-Fed meal buffs last twice as long."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Volatile Alchemical Flask-Toss",
            "type": "Active",
            "target_slot": "spells",
            "description": "Hurl a pressurized glass ampoule of exothermic acid-fire or liquid cryo-nitrogen.",
            "effect": "Action (40 ft): 15-ft splash dealing 3d8 + INT acid, fire, or cold damage and inflicting [-3 AC Corroded] or [Chilled] for 2 turns (DC 15 DEX save)."
        },
        "250": {
            "tier": "Adept",
            "name": "Aerosolized Combat Infusion",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Fit micro-atomizers onto potion vials so a single shattered flask bathes nearby allies in restorative vapor.",
            "effect": "When you consume or administer a potion, up to 2 adjacent allies within 10 ft receive 50% of its healing and stat buff effects for free."
        },
        "500": {
            "tier": "Master",
            "name": "Gourmet Banquet of the Vanguard",
            "type": "Active",
            "target_slot": "spells",
            "description": "Prepare a 5-course alchemical feast from apex monster cuts during a short or long rest.",
            "effect": "Rest Action: Grants entire party +30 Max HP, +2 to all 6 stats, and +25% elemental resistance for 24 hours."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Philosopher's Catalyst Stone",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Synthesize a stable crimson catalyst crystal that transmutes base scrap into high-grade reagents.",
            "effect": "Potions and elixirs you craft have +100% potency, clear all debuffs on use, and can be consumed even inside Anti-Crystal Rooms."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Elixir of Immortality: Ambrosia",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Distill liquid starlight and boss ichor into the mythic draught of the gods.",
            "effect": "Action (1/rest): Vaporize an Ambrosia flask across 40 ft, healing the party to 100% HP, granting 1 round of Damage Immunity, and permanently increasing 1 chosen stat by +1 (once per character)."
        }
    }),

    # 19. Structural Breach
    "Structural Breach": _build_skill_milestones("Structural Breach", {
        "25": {
            "tier": "Novice",
            "name": "Pry-Bar Fulcrum Leverage",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Slotting a Halligan bar or heavy blade into doorframe hinges multiplies prying force.",
            "effect": "+2 bonus on STR checks to force open warped doors, rusted grates, and jammed chests."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Load-Bearing Seam Sight",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Instantly spot mortar cracks, keystone weaknesses, and rusted weld joints.",
            "effect": "Deal double damage to doors, barricades, walls, and siege engines; +2 bonus damage against Stone/Iron Golems."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Battering-Ram Shoulder Charge",
            "type": "Active",
            "target_slot": "spells",
            "description": "Lower your shoulder and smash through a wooden wall, locked door, or enemy shield-line.",
            "effect": "Action: Charge 20 ft, shattering light barriers/cover and dealing 3d8 + STR bludgeoning damage while knocking the target Prone (DC 15 STR save)."
        },
        "250": {
            "tier": "Adept",
            "name": "Shaped-Charge Demolition",
            "type": "Active",
            "target_slot": "spells",
            "description": "Tamp an aether-thermite wedge against a vault door, ceiling pillar, or boss carapace.",
            "effect": "Action: Breaches reinforced steel/stone walls up to 3 ft thick, or deals 5d8 fire/bludgeoning damage and shreds -4 AC from an armored target."
        },
        "500": {
            "tier": "Master",
            "name": "Controlled Ceiling Collapse",
            "type": "Active",
            "target_slot": "spells",
            "description": "Strike the exact resonant keystone of a tunnel or ruin to drop tons of masonry onto the enemy.",
            "effect": "Action: 20-ft radius cave-in dealing 6d10 + STR bludgeoning damage and burying/restraining enemies under rubble for 2 rounds (DC 17 DEX save)."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Siege-Breaker Titan",
            "type": "Passive",
            "target_slot": "feats",
            "description": "No mortal wall, forcefield, or boss carapace can withstand your impact.",
            "effect": "All attacks ignore 50% of target Physical DR and Shield bonuses; deal +50% bonus damage to Boss Break Gauges and Anti-Crystal Obelisks."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Jericho Resonance: Citadel Shatter",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Strike the ground at the exact structural resonant frequency of the entire dungeon floor.",
            "effect": "Action: Collapses all enemy fortifications, turrets, and barriers within 60 ft, dealing 15d10 + (2 x STR) seismic true damage and instantly breaking Boss Break Gauges."
        }
    }),

    # 20. Resource Barter
    "Resource Barter": _build_skill_milestones("Resource Barter", {
        "25": {
            "tier": "Novice",
            "name": "Scrap-Weight Appraisal",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Hefting an ingot or monster core tells you its exact purity and Col market value.",
            "effect": "Automatically reveals exact Col value of all loot; +5% better buy/sell prices with all merchants."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Hard-Nosed Haggler",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Quartermasters and caravan traders respect a survivor who knows supply-line margins.",
            "effect": "15% discount on all shop purchases and +15% Col earned when selling salvage, organs, and commodities."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Black-Market Stock Request",
            "type": "Active",
            "target_slot": "spells",
            "description": "Flash a discreet syndicate hand-sign to convince a vendor to open their under-the-counter crate.",
            "effect": "Social Action: Unlocks 2 hidden Rare/Grade-3+ items in any merchant's inventory and waives Orange-Cursor surcharges."
        },
        "250": {
            "tier": "Adept",
            "name": "Arbitrage & Bulk Futures",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Corner local commodity shortages between Washington Borough, Hackettstown, and Easton.",
            "effect": "25% shop discount; Homestead Commodity Market trades yield +35% profit and generate +100 passive Col per rest day."
        },
        "500": {
            "tier": "Master",
            "name": "Mercenary Contract Buyout",
            "type": "Active",
            "target_slot": "spells",
            "description": "Toss a heavy pouch of Col to bribe hostile humanoids or hire an emergency caravan guard mid-field.",
            "effect": "Action (500 Col): Force a non-boss humanoid/mercenary enemy to pass a DC 17 WIS save or switch sides and fight for your party for the encounter."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Syndicate Trade Baron",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your credit chip carries executive clearing authority across all 7 regional factions.",
            "effect": "35% discount on all purchases, surgeries, and Lisbeth smithing commissions; vendors stock Grade 5 Einherjar relics for you."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Golden Sovereign: Everything Has a Price",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Bribe the Cardinal System's own resource-allocation ledger with pure condensed Col.",
            "effect": "Action (2,500 Col): Convert Col directly into a 15d12 Golden Coin-Storm AoE attack, OR pay 5,000 Col to instantly purchase a guaranteed Critical Success (Nat 20) on any roll."
        }
    }),

    # 21. Faction Diplomacy
    "Faction Diplomacy": _build_skill_milestones("Faction Diplomacy", {
        "25": {
            "tier": "Novice",
            "name": "Signet & Banner Etiquette",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Recognizing barony heraldry and militia ranks prevents accidental border incidents.",
            "effect": "+2 on Persuasion/Diplomacy checks; +10% bonus Faction Reputation gained from completed quests."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Parley Under Truce-Flag",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Project calm, authoritative body language that halts itchy trigger fingers at checkpoints.",
            "effect": "+3 to Persuasion and Intimidation; hostile humanoid patrols hesitate 1 round before opening fire, allowing a Diplomacy check to avoid combat."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Rallying Decree of the Accord",
            "type": "Active",
            "target_slot": "spells",
            "description": "Deliver a booming battlefield exhortation that steels the nerves of companions and militia.",
            "effect": "Bonus Action: All allies within 30 ft clear [Fear]/[Charmed], gain +2 to attack rolls and saves, and receive +15 Temp HP for 3 rounds."
        },
        "250": {
            "tier": "Adept",
            "name": "Coalition Envoy Immunity",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Carry sealed diplomatic credentials recognized by Vanguard, Iron Syndicate, and Collegium commanders.",
            "effect": "+25% Faction Reputation gains, free safe-passage through toll gates/canals, and +1 extra NPC Strike Squad slot during Raid Briefings."
        },
        "500": {
            "tier": "Master",
            "name": "Call Reinforcements: Vanguard Drop",
            "type": "Active",
            "target_slot": "spells",
            "description": "Fire a diplomatic flare to summon an allied 3-man Faction Strike Team to your coordinates.",
            "effect": "Action (1/rest): Summons 3 Veteran Coalition Guards (65 HP, 17 AC, 2d8+4 attacks) who fight alongside your party for 4 rounds."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Voice of the High Council",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your words carry the weight of treaties; even rival guild lords defer to your strategic counsel.",
            "effect": "Companion Affinity gains are doubled; allied NPC strike squads deal +50% damage in raids, and you can pardon Orange/Red Cursor infamy once per week."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Grand Alliance Mobilization",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Unite the banners of all Quad-State factions into a single overwhelming front-line offensive.",
            "effect": "Action (1/raid): Summon an all-out Faction Artillery & Vanguard Assault dealing 16d10 damage to all enemies, suppressing 50% Raid Anomaly Bleed, and granting the party +4 to all stats for the encounter."
        }
    }),

    # 22. Ancient Glyph Deciphering
    "Ancient Glyph Deciphering": _build_skill_milestones("Ancient Glyph Deciphering", {
        "25": {
            "tier": "Novice",
            "name": "Elder-Rune Phonetics",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Sounding out pre-collapse phonetic roots reveals warnings on dungeon lintels.",
            "effect": "+2 on Arcana/Deciphering checks; automatically reads basic warning runes and directional markers."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Cryptographic Cipher Key",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Cross-reference harmonic frequencies with Elder Futhark and Serpent-Script hex codes.",
            "effect": "+3 to deciphering dungeon puzzles (such as Harmonic Frequency Vaults), cursed tomes, and encrypted slates; reduces puzzle backlash damage by 50%."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Speak the Word of Unsealing",
            "type": "Active",
            "target_slot": "spells",
            "description": "Intone the resonant true-name of a sealed glyph to discharge its stored mana outward.",
            "effect": "Action: Unlocks runic chests/wards within 30 ft OR detonates an active floor glyph for 3d10 + INT radiant/force damage against nearby enemies."
        },
        "250": {
            "tier": "Adept",
            "name": "Scroll & Grimoire Mastery",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Read high-tier arcane scrolls and relic inscriptions regardless of class restrictions.",
            "effect": "Can cast any spell scroll without class/stat prerequisites at +2 Save DC, with a 35% chance not to consume the scroll."
        },
        "500": {
            "tier": "Master",
            "name": "Inscribe Elder Ward of Binding",
            "type": "Active",
            "target_slot": "spells",
            "description": "Trace a glowing primordial seal in the air that locks planar, undead, or construct entities.",
            "effect": "Action: Deals 5d10 + INT force/radiant damage and forces target to pass DC 17 WIS/CHA save or be [Paralyzed & Dimensional-Locked] for 2 rounds."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "True-Name Lexicon of the Architects",
            "type": "Passive",
            "target_slot": "feats",
            "description": "You comprehend the pre-human symbolic language of the Architects who built the Cardinal System.",
            "effect": "Automatically solves all non-boss glyph puzzles, reveals hidden lore/curses on all relics, and grants party spells +2d8 bonus damage against Bosses."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "First Word of Creation: Logos",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Utter a single syllable of the Architect's Genesis Language that shakes the foundations of the sector.",
            "effect": "Action: Deals 16d10 + (2 x INT) true cosmic damage to all enemies in 50 ft, strips all enemy buffs/wards, and grants the party +4 AC and 50% resource cost reduction for 3 rounds."
        }
    }),

    # 23. Beast Empathy & Field Xenobiology
    "Beast Empathy & Field Xenobiology": _build_skill_milestones("Beast Empathy & Field Xenobiology", {
        "25": {
            "tier": "Novice",
            "name": "Predator Posture Reading",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Recognizing flattened ears and flared chitin spiracles tells you when a beast is about to lunge.",
            "effect": "+2 on Animal Handling and Xenobiology checks; +1 AC against melee attacks from Beasts and Monstrosities."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Anatomical Gland Extraction",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Precision field dissection excises venom sacs, marrow cores, and scales without rupturing them.",
            "effect": "+25% organ and graft harvesting yield from slain monsters; attacks against Beasts/Monstrosities deal +2 bonus damage."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Pacifying Alpha Whistle",
            "type": "Active",
            "target_slot": "spells",
            "description": "Emit a low-frequency territorial hum that calms feral predators or rattles chimeric mounts.",
            "effect": "Action (60 ft): Target Beast or Monstrosity must pass DC 15 WIS save or become [Pacified / Charmed] for 2 rounds (or suffer -3 to hit if a Boss)."
        },
        "250": {
            "tier": "Adept",
            "name": "Xenobiological Weakpoint Callout",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Identify the exact nerve cluster or unarmored spiracle of any mutated creature on sight.",
            "effect": "Party attacks against Beasts, Dragons, and Chimeric Monsters gain +1 to hit, expand crit range by +1, and ignore 25% of natural armor."
        },
        "500": {
            "tier": "Master",
            "name": "Tame Crucible War-Mount",
            "type": "Active",
            "target_slot": "spells",
            "description": "Bond with a weakened wild predator (Owlbear, Dire-Wolf, or Wyvern-Drake) as a loyal field companion.",
            "effect": "Action: Permanently tame a non-boss Beast/Monstrosity below 25% HP (up to your Level) to serve as an armored mount/combat ally."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Apex Monster Hunter's Instinct",
            "type": "Passive",
            "target_slot": "feats",
            "description": "You know the biology of Rathalos, Zinogre, Behemoths, and Linnorms better than they know themselves.",
            "effect": "Guarantees 100% intact Boss Organ/Graft drops on kills; you and your party take 25% reduced damage from monster breath weapons and tail-swipes."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Voice of the Primeval Wilds: Leviathan Call",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Echo the primordial roar of an Apex Dragon across the sector to summon the wrath of the ecosystem.",
            "effect": "Action: Summons an Apex Chimera/Wyvern strike dealing 15d12 + (2 x WIS) elemental/slashing damage to all enemies in 50 ft and frightening all foes for 2 rounds."
        }
    }),

    # 24. Tumbler Decryption & Perimeter Intrusion
    "Tumbler Decryption & Perimeter Intrusion": _build_skill_milestones("Tumbler Decryption & Perimeter Intrusion", {
        "25": {
            "tier": "Novice",
            "name": "Feather-Tension Pick Feel",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Feeling the micro-click of a binding brass pin prevents over-torquing the tension wrench.",
            "effect": "+2 on Lockpicking and Disarm Trap checks; lockpicks never break on a roll failure of 4 or less."
        },
        "50": {
            "tier": "Apprentice",
            "name": "Tripwire & Pressure-Plate Sight",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Your eyes automatically sweep floor tiles and doorframes for hairline wires and glyph triggers.",
            "effect": "+3 Passive Perception to spot hidden traps, mines, and secret doors; disarming a trap salvages 1 free crafting component."
        },
        "100": {
            "tier": "Journeyman",
            "name": "Combat Bypass Shim",
            "type": "Active",
            "target_slot": "spells",
            "description": "Pop a locked vault door, chest, or enemy construct maintenance hatch in a single fluid motion.",
            "effect": "Bonus Action: Attempt to unlock a door/chest in combat OR unlatch an adjacent construct's armor plate (-3 AC and 2d8 piercing damage)."
        },
        "250": {
            "tier": "Adept",
            "name": "Trap Inversion Rewiring",
            "type": "Reaction",
            "target_slot": "feats",
            "description": "Snip and cross the trigger leads of an enemy snare or dungeon trap so it fires at its own masters.",
            "effect": "Disarmed traps are converted into allied traps (+2 DC, +2d6 damage). Reaction: When an ally steps on a trap within 15 ft, roll DEX check to jam it before it detonates."
        },
        "500": {
            "tier": "Master",
            "name": "Master Skeleton-Key Resonance",
            "type": "Active",
            "target_slot": "spells",
            "description": "Vibrate a lockpick or tuning probe at ultrasonic frequency to pop multi-tumbler bank vaults and runic seals.",
            "effect": "Action: Automatically opens any non-boss mechanical or runic lock up to DC 22, or disables all enemy turrets/mines within 30 ft for 2 rounds."
        },
        "750": {
            "tier": "Grandmaster",
            "name": "Ghost Intruder of the Vault",
            "type": "Passive",
            "target_slot": "feats",
            "description": "Wards, laser grids, and pressure floors treat your footsteps as authorized maintenance access.",
            "effect": "You and allies within 10 ft never trigger floor traps, mines, or alarm wards; looted chests yield +50% bonus Col and +1 rarity tier."
        },
        "1000": {
            "tier": "Transcendence",
            "name": "Universal Backdoor: Open Sesame",
            "type": "Capstone",
            "target_slot": "spells",
            "description": "Insert your pick into empty air and turn the spatial tumbler of the Cardinal System itself.",
            "effect": "Action: Unseals any locked gate, vault, or sealed Leyline Transit Node in the sector, OR tears open a spatial backdoor behind an enemy boss for a guaranteed party Surprise Round (+5d10 ambush damage)."
        }
    })
}


# ==============================================================================
# 4. EXTENDED_RACIAL_LINEAGES (All 47 Playable & World Lineages)
#    Includes all 20 lineages from character_generator.py PLUS 27 Quad-State
#    100-Mile Atlas Lineages from Section VII of the Master Gazetteer.
# ==============================================================================

EXTENDED_RACIAL_LINEAGES = {
    # ------------------------------------------------------------------
    # CORE 20 LINEAGES (Upgraded with Size, Weight, Enclaves, Flaws & Graft Rules)
    # ------------------------------------------------------------------
    "pure_human": {
        "name": "Pure Human",
        "genre": "Universal",
        "desc": "Resisted genetic mutation during the Aetheric Rift collapse. Highly adaptable, tenacious, and versatile.",
        "stat_mods": {"STR": 1, "DEX": 1, "CON": 1, "INT": 1, "WIS": 1, "CHA": 1},
        "size_category": "Medium",
        "base_weight_lbs": 165.0,
        "base_height_in": 69.0,
        "height_range_in": [58.0, 78.0],
        "weight_range_lbs": [110.0, 250.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Tenacious Will: +10% bonus experience gain from all combat and discovery actions.",
            "Versatile Conditioning: +1 additional starting Feat slot.",
            "Adaptive Resolve: Once per short rest, add +1d4 to any failed saving throw or skill check.",
            "Flaw - Unmutated Baseline: Lacks innate darkvision or elemental resistances; suffers +10% ambient Aether-Storm fatigue without protective gear."
        ],
        "enclave_zones": [
            "Washington Borough Safe-Zone (Routes 31 & 57)",
            "Easton-Phillipsburg Confluence Bastion",
            "Hackettstown Musconetcong Hub",
            "Belvidere Pequest Outpost"
        ],
        "graft_interaction": {
            "strain_cap_mod": 5,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Universal (Balanced Bio & Golem)",
            "dissonance_rule": "Standard baseline tolerance; first installed Bio or Golem graft incurs -2 less Strain due to diploid genetic adaptability."
        }
    },
    "phrenic_human": {
        "name": "Phrenic Human",
        "genre": "Psionic / Sci-Fi",
        "desc": "Awakened latent psionic neural pathways when flooded by atmospheric mana. Projects telekinetic forces.",
        "stat_mods": {"INT": 2, "WIS": 2, "DEX": 1, "STR": 0, "CON": 0, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 150.0,
        "base_height_in": 68.0,
        "height_range_in": [58.0, 76.0],
        "weight_range_lbs": [105.0, 220.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Aether-Telepathy: Communicate silently with party members within 60ft.",
            "Telekinetic Grip: Manipulate lightweight objects remotely and recall thrown weapons to your hand.",
            "Psionic Shielding: Project a minor kinetic barrier to absorb incoming impacts.",
            "Flaw - Sensory Overload: Vulnerable to high-frequency sonic or psychic distortion."
        ],
        "enclave_zones": [
            "Bell Labs Holmdel Horn Antenna",
            "Princeton Plasma Physics Tokamak (PPPL)",
            "Centenary Collegium (Hackettstown)",
            "Camp Evans Signal Bunkers"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -5,
            "divine_heal_efficiency_pct": 95,
            "favored_graft_type": "Neural & Psionic Cortex Grafts",
            "dissonance_rule": "Neural and Ocular grafts cost -3 Strain; heavy Golem limb grafts cause +10% baseline Psi-Strain buildup per turn."
        }
    },
    "deepforged_dwarf": {
        "name": "Deepforged Dwarf",
        "genre": "Fantasy",
        "desc": "Underground heritage fused with aether-furnaces. Unmatched physical fortitude and geological intuition.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 1, "DEX": -1, "INT": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 195.0,
        "base_height_in": 54.0,
        "height_range_in": [48.0, 60.0],
        "weight_range_lbs": [150.0, 280.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Stone-Sense: Instantly detect structural hollows, secret vaults, and ore seams in subterranean sectors.",
            "Toxic Hardening: Advantage on saving throws against atmospheric poisons, radiation, and spores.",
            "Blast-Furnace Blood: 25% resistance to Fire damage and +2 bonus on Field Smithing checks.",
            "Flaw - High-Density Frame: Base overland movement speed reduced by -5ft; suffers -4 penalty on swimming checks in deep water."
        ],
        "enclave_zones": [
            "Washington Borough Iron Spoke Depot",
            "Oxford Furnace & Washington Mine",
            "Bethlehem Steel Stacks (PA)",
            "Jim Thorpe & Scranton Steamtown"
        ],
        "graft_interaction": {
            "strain_cap_mod": 10,
            "asf_mod_pct": 10,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Runic Golem & Geothermal Forge Grafts",
            "dissonance_rule": "Runic Iron, Brass, and Basalt grafts have their Strain reduced by 25%, but increase Arcane Spell Failure by +10%."
        }
    },
    "scrapper_goblinoid": {
        "name": "Scrapper Goblinoid",
        "genre": "Fantasy / Steampunk",
        "desc": "Warped into an agile, sharp-eyed industrial scavenger. Masters of salvage, stealth, and evasion.",
        "stat_mods": {"DEX": 3, "INT": 2, "STR": -1, "CON": 0, "WIS": 0, "CHA": 0},
        "size_category": "Small",
        "base_weight_lbs": 68.0,
        "base_height_in": 40.0,
        "height_range_in": [34.0, 46.0],
        "weight_range_lbs": [45.0, 95.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Junk-Engine Intuition: Assemble and repair crude weapons/tools using 50% fewer materials.",
            "Scurry: Disengage from melee combat without drawing free hostile attacks.",
            "Dark-Tunnel Scavenger: 60ft Darkvision and +2 bonus on salvaging construct scrap.",
            "Flaw - Volatile Jury-Rigging: Rolling a Natural 1 on an attack with a Runic Firearm or trap causes a 1d6 spark backfire."
        ],
        "enclave_zones": [
            "Route 31 Scrap-Pile Barricades",
            "Port Colden Morris Canal Plane",
            "Oxford Slag Heaps",
            "Allentown Rail Yards"
        ],
        "graft_interaction": {
            "strain_cap_mod": 5,
            "asf_mod_pct": 5,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Jury-Rigged Mechanical & Capacitor Grafts",
            "dissonance_rule": "Can install Golem grafts in field campsites at 50% Col cost, but unharmonized grafts emit audible ticking (-1 Stealth)."
        }
    },
    "aether_elf": {
        "name": "Aether-Touched Elf",
        "genre": "Fantasy",
        "desc": "Infused with raw ambient leyline energy. Graceful, sharp-eyed, and inherently sensitive to magic.",
        "stat_mods": {"DEX": 2, "INT": 2, "CHA": 1, "STR": -1, "CON": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 135.0,
        "base_height_in": 72.0,
        "height_range_in": [64.0, 78.0],
        "weight_range_lbs": [95.0, 175.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Mana Resonance: Low-light vision and natural passive detection of magical wardings.",
            "Quickstep: Base overland travel speed increased by +15%.",
            "Fey Trance: Complete a full Long Rest in 4 hours of conscious meditation while remaining alert.",
            "Flaw - Cold-Iron Allergy: Suffers +2 bonus damage from unenchanted cold-iron weapons and +5 Strain from crude iron Golem grafts."
        ],
        "enclave_zones": [
            "Hacklebarney & Black River Gorge",
            "Princeton Arcane Conclave",
            "Ricketts Glen 22-Falls Sanctuary",
            "Ken Lockwood Gorge"
        ],
        "graft_interaction": {
            "strain_cap_mod": -5,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 110,
            "favored_graft_type": "Aetheric Conduit & Sylvan Bio-Grafts",
            "dissonance_rule": "Aetheric and Leyline grafts incur 0% Arcane Spell Failure; heavy steel Golem grafts inflict +5 extra Strain."
        }
    },
    "golem_reborn": {
        "name": "Golem Reborn",
        "genre": "MageTech / Construct",
        "desc": "Organic consciousness salvaged into a heavy mechanized construct of blackened steel and runic stone.",
        "stat_mods": {"CON": 4, "STR": 2, "DEX": -2, "CHA": -2, "INT": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 340.0,
        "base_height_in": 76.0,
        "height_range_in": [68.0, 84.0],
        "weight_range_lbs": [260.0, 480.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Living Construct: Immune to biological diseases, starvation, and natural sleep exhaustion.",
            "Reinforced Chassis: Natural Armor Class increased by +2.",
            "Integrated Siege-Mount: Can bolt a shield or heavy weapon directly to forearm (cannot be disarmed).",
            "Flaw - Machine Maintenance: Biological healing items are only 50% effective; requires tool repairs."
        ],
        "enclave_zones": [
            "Andover Mine & Waterloo Forge Village",
            "Friedensville Engine House (PA)",
            "Edison Ogden Concentrator",
            "Oxford Blast Furnace"
        ],
        "graft_interaction": {
            "strain_cap_mod": 20,
            "asf_mod_pct": 20,
            "divine_heal_efficiency_pct": 50,
            "favored_graft_type": "Runic Golem & Hydraulic Construct Grafts",
            "dissonance_rule": "Golem grafts cost -30% Strain and can be swapped with Field Smithing tools; Biological Beast grafts suffer +50% Strain rejection."
        }
    },
    "hellforged_tiefling": {
        "name": "Hellforged Fiendblood (Tiefling)",
        "genre": "Fantasy",
        "desc": "Infernal heritage manifested when the rift tore into planar fire-realms. Curled obsidian horns, sulfurous blood, and fiery resilience.",
        "stat_mods": {"CHA": 2, "INT": 2, "DEX": 1, "STR": 0, "CON": 0, "WIS": -1},
        "size_category": "Medium",
        "base_weight_lbs": 160.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 78.0],
        "weight_range_lbs": [115.0, 230.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Hellfire Flare: Can ignite melee weapon strikes with +1d4 infernal fire damage once per encounter.",
            "Infernal Resistance: Gain 25% passive damage reduction against fire and heat hazards.",
            "Darkvision: See clearly in non-magical darkness up to 60ft.",
            "Flaw - Sanctified Brand: Takes +20% bonus damage from Radiant/Holy weapons and suffers -2 on Diplomacy with Aether-Ward Synod zealots."
        ],
        "enclave_zones": [
            "Centralia 1,000°F Anthracite Breach (PA)",
            "Lost River Caverns (Hellertown, PA)",
            "New Hope Black-Market",
            "Scotts Mountain Rift-Faults"
        ],
        "graft_interaction": {
            "strain_cap_mod": 5,
            "asf_mod_pct": -5,
            "divine_heal_efficiency_pct": 80,
            "favored_graft_type": "Infernal Planar & Pyro-Thermal Grafts",
            "dissonance_rule": "Geothermal and Flame-Marrow grafts grant +1d6 bonus fire damage; Celestial/Radiant grafts trigger severe necrotic rejection."
        }
    },
    "celestial_aasimar": {
        "name": "Celestial Radiant (Aasimar)",
        "genre": "Fantasy",
        "desc": "Blessed with ambient astral light from uncorrupted celestial planes. Faint golden luminescence, halo-reflections, and purifying grace.",
        "stat_mods": {"WIS": 2, "CHA": 3, "CON": 1, "STR": 0, "DEX": 0, "INT": -1},
        "size_category": "Medium",
        "base_weight_lbs": 158.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 78.0],
        "weight_range_lbs": [110.0, 225.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Luminescent Touch: Release a burst of healing light restoring 15 HP to an ally (once per rest).",
            "Radiant Resistance: Passive 25% damage reduction against necrotic and void corruption.",
            "Celestial Visage: +2 on diplomacy and leadership checks.",
            "Flaw - Beacon of the Spire: Faint golden aura imposes -2 on Stealth checks in darkness unless cloaked; Abyssal/Undead foes prioritize you."
        ],
        "enclave_zones": [
            "High Point Monument Obelisk (NJ)",
            "Washington Borough Aether-Ward Synod Chapel",
            "Mohonk Sky-Citadel (NY)",
            "Bethlehem Moravian Sanctuary"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 125,
            "favored_graft_type": "Celestial Planar & Radiant Ocular Grafts",
            "dissonance_rule": "Receives +25% bonus healing from Divine/Triage sources; installing Undead, Venom, or Abyssal grafts reduces Max Devotion/CHA by -2."
        }
    },
    "draconic_scion": {
        "name": "Draconic Scion (Dragonborn)",
        "genre": "Fantasy",
        "desc": "Dormant primeval reptile genomes mutated into thick iridescent dragon scales, slit pupils, and an elemental breath organ.",
        "stat_mods": {"STR": 3, "CHA": 2, "CON": 1, "DEX": -1, "INT": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 245.0,
        "base_height_in": 74.0,
        "height_range_in": [66.0, 82.0],
        "weight_range_lbs": [180.0, 340.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Draconic Breath: Exhale a 15ft cone of elemental energy dealing 2d6 damage (once per rest).",
            "Dragon-Scale Armor: Natural AC increased by +1; resistant to elemental blasts.",
            "Intimidating Roar: Advantage on Intimidation checks against beasts and humanoids.",
            "Flaw - Ectothermic Torpor: Extreme Cold / Glitch-Freeze weather reduces movement speed by -5ft and imposes -1 DEX unless warmed."
        ],
        "enclave_zones": [
            "Delaware Water Gap Tammany Eyrie",
            "Centralia Red-Wyrm Caldera",
            "Lakehurst Hangar No. 1 Blue-Wyrm Roost",
            "Sam's Point Ice Caves"
        ],
        "graft_interaction": {
            "strain_cap_mod": 10,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Draconic & Apex Wyrm Bio-Grafts",
            "dissonance_rule": "Wyrm-Scale Sheath and Rathalos Flame-Marrow grafts cost 50% less Strain and upgrade Draconic Breath damage by +2d6."
        }
    },
    "changeling_mimic": {
        "name": "Changeling / Faceless Mimic",
        "genre": "Fantasy / Sci-Fi",
        "desc": "Unstable cellular matrix allowing rapid restructuring of facial features, voice chords, skin pigmentation, and body height.",
        "stat_mods": {"CHA": 3, "DEX": 2, "INT": 1, "STR": -1, "CON": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 140.0,
        "base_height_in": 67.0,
        "height_range_in": [56.0, 76.0],
        "weight_range_lbs": [100.0, 200.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Cellular Shift: Magically alter facial appearance, voice, and build to impersonate any humanoid.",
            "Slippery Identity: +4 bonus to Deception and Stealth checks when undercover.",
            "Malleable Anatomy: Squeeze through narrow 1-foot gaps and gain Advantage on checks to escape grapples/restraints.",
            "Flaw - Identity Dissonance: Takes double psychic strain from mental probes."
        ],
        "enclave_zones": [
            "New Hope-Lambertville Shadow Bazaar",
            "Netcong Terminal Speakeasy",
            "Manhattan Undercity",
            "Atlantic City Boardwalk Ruins"
        ],
        "graft_interaction": {
            "strain_cap_mod": 10,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Malleable Biological & Mimic Grafts",
            "dissonance_rule": "Can visually conceal any installed graft beneath shifting dermal tissue; rigid heavy Golem grafts lock Cellular Shift on that limb."
        }
    },
    "neuromancer_cyborg": {
        "name": "MageTech Cyborg (Crucible Conscript)",
        "genre": "MageTech / Biomechanical",
        "desc": "Survivors whose catastrophic trauma or pre-collapse medical implants were seized during Initialization and forcibly welded to high-torque pneumatic servos, runic copper conduits, and an aether-ocular reticle by the Cardinal System's auto-forges. Rebuilt as frontline biomechanical conscripts of the Crucible.",
        "stat_mods": {"STR": 2, "CON": 2, "INT": 1, "DEX": 1, "WIS": -1, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 230.0,
        "base_height_in": 71.0,
        "height_range_in": [62.0, 80.0],
        "weight_range_lbs": [170.0, 330.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Cardinal Telemetry Ocular: Retinal HUD crosshair scans enemy armor seams and weakpoints, granting +1 to hit against analyzed targets and displaying exact enemy HP percentages.",
            "Pneumatic Endoskeleton: Heavy titanium-composite bone reinforcement grants +1 Natural Armor Class, adds +25 lbs carrying capacity before encumbrance penalties, and grants +2 on Strength checks to break barriers or resist grappling.",
            "Innate Graft-Tolerance: Biomechanical conditioning increases baseline Golem-Graft Strain threshold by +15, allowing the character to install advanced cybernetic and monster grafts without neuro-vascular rejection.",
            "Flaw - Arc & EMP Conductivity: Lightning damage, electric arc spells, and electromagnetic pulse hazards deal +20% bonus damage and cause motor-servo jitter (-1 DEX penalty for 1 round following electrical damage)."
        ],
        "enclave_zones": [
            "Washington Borough Doc Mercer's Catacomb Clinic",
            "Picatinny Arsenal Ordnance Foundry",
            "Edison Ogden Magnetic Mine",
            "Tobyhanna Signal Depot"
        ],
        "graft_interaction": {
            "strain_cap_mod": 15,
            "asf_mod_pct": 5,
            "divine_heal_efficiency_pct": 85,
            "favored_graft_type": "MageTech & Golem-Graft Prosthetics",
            "dissonance_rule": "+15 innate Max Graft Strain; starts with pre-routed copper nerve shunts that reduce surgical installation time by 50%."
        }
    },
    "mantid_insectoid": {
        "name": "Mantid Insectoid (Chittering Carapace)",
        "genre": "Sci-Fi / Alien",
        "desc": "Radical insectoid metamorphosis featuring chitinous armor plates, compound eyes, compound antennae, and barbed forearms.",
        "stat_mods": {"DEX": 3, "CON": 2, "STR": 1, "INT": 0, "WIS": 0, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 175.0,
        "base_height_in": 75.0,
        "height_range_in": [66.0, 84.0],
        "weight_range_lbs": [130.0, 240.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Chitinous Exoskeleton: Natural +2 AC against slashing and piercing attacks.",
            "Wall-Climber: Climb vertical surfaces and ceilings without movement speed penalties.",
            "Compound Vision: Cannot be flanked or caught flat-footed from behind.",
            "Flaw - Exoskeletal Molt Vulnerability: Blunt/Bludgeoning critical hits crack carapace plates (-1 Natural AC until short rest); cannot wear standard human boots/gloves without modification."
        ],
        "enclave_zones": [
            "NJ Pine Barrens Chitin Hives",
            "Jenny Jump Forest Canopy",
            "Round Valley Pine Ridges",
            "Hibernia Mine Shafts"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 95,
            "favored_graft_type": "Insectoid Chitin & Venom Gland Bio-Grafts",
            "dissonance_rule": "Subdermal Carapace Weave and Beast Claw grafts integrate seamlessly at -4 Strain; internal spinal metal grafts cost +4 Strain."
        }
    },
    "shade_touched": {
        "name": "Shade-Touched (Shadowstalker)",
        "genre": "Fantasy / Umbral",
        "desc": "Soul fused with umbral rift energies. Casts no natural shadow; skin has a faint dusky hue that absorbs direct light.",
        "stat_mods": {"DEX": 3, "WIS": 2, "INT": 1, "STR": -1, "CON": 0, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 130.0,
        "base_height_in": 68.0,
        "height_range_in": [58.0, 76.0],
        "weight_range_lbs": [90.0, 185.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Shadowstep: Teleport up to 30ft between two areas of dim light or darkness (once per encounter).",
            "Umbral Camouflage: Advantage on Stealth checks in dark or subterranean environments.",
            "Whisper-Foot: Footsteps emit zero sound on stone, wood, or metal grates.",
            "Flaw - Photosensitivity: -1 to attack rolls in direct blinding sunlight without eye protection."
        ],
        "enclave_zones": [
            "Jenny Jump & Shades of Death Road",
            "Scotts Mountain Blood-Shroud Outposts",
            "Lost River Caverns",
            "Manhattan Subway Undercity"
        ],
        "graft_interaction": {
            "strain_cap_mod": 2,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 85,
            "favored_graft_type": "Umbral Tendon & Phase-Spider Grafts",
            "dissonance_rule": "Stalker Shadow-Tendon and Phase-Spider grafts grant +10ft bonus Shadowstep range; Radiant healing is 15% less efficient."
        }
    },
    "ironjaw_orc": {
        "name": "Iron-Jaw Orc / Savage Born",
        "genre": "Fantasy",
        "desc": "Hulking muscular frame, prominent lower tusk canines, and a volcanic battle fury that shrugs off mortal wounds.",
        "stat_mods": {"STR": 4, "CON": 3, "WIS": 0, "DEX": -1, "INT": -1, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 255.0,
        "base_height_in": 75.0,
        "height_range_in": [68.0, 84.0],
        "weight_range_lbs": [200.0, 350.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Relentless Endurance: When reduced to 0 HP, drop to 1 HP instead (once per long rest).",
            "Savage Critical: Melee weapon critical hits roll an extra weapon damage die.",
            "Menacing Presence: +2 to Intimidation and morale break checks.",
            "Flaw - Blood-Boiling Adrenaline: While below 50% HP in combat, suffers -2 on INT/WIS concentration and ranged precision checks."
        ],
        "enclave_zones": [
            "Jugtown Mountain & Musconetcong Tunnel",
            "Bethlehem Blast-Furnace Camps",
            "Allamuchy Mountain Strongholds",
            "Lehigh Gorge Iron-Clans"
        ],
        "graft_interaction": {
            "strain_cap_mod": 12,
            "asf_mod_pct": 10,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Heavy Hydraulic & Apex Muscle Grafts",
            "dissonance_rule": "Dense musculature supports +12 Strain and ignores Post-Op movement speed penalties; delicate Neural grafts cost +5 Strain."
        }
    },
    "nanite_host": {
        "name": "Nanite Swarm Symbiote",
        "genre": "Sci-Fi",
        "desc": "Ingested military nanite colonies in pre-integration research, now sustained by ambient aether and living tissue.",
        "stat_mods": {"CON": 3, "INT": 2, "DEX": 1, "STR": 0, "WIS": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 168.0,
        "base_height_in": 69.0,
        "height_range_in": [58.0, 78.0],
        "weight_range_lbs": [115.0, 240.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Cellular Regeneration: Passively regenerates 2 HP per minute when out of active combat.",
            "Micro-Tool Extrusion: Extrude lockpicks, scalpel blades, or soldering tips directly from fingertips.",
            "Autonomic Clotting: Automatically stabilizes when bleeding and reduces Bleed duration by 1 turn.",
            "Flaw - High Caloric Drain: Starvation and dehydration accumulate at double the normal rate."
        ],
        "enclave_zones": [
            "Picatinny Arsenal Bio-Labs",
            "Murray Hill / Bell Labs Cleanrooms",
            "Princeton Research Corridor",
            "Fort Monmouth / Camp Evans"
        ],
        "graft_interaction": {
            "strain_cap_mod": 10,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Synthetic Nanite & Cybernetic Grafts",
            "dissonance_rule": "Internal nanites cure Post-Op Surgery Sickness in 12 hours (instead of 24); EMP/Lightning hits suppress Cellular Regeneration for 1 minute."
        }
    },
    "sylph_windstrider": {
        "name": "Sylph (Zephyr-Born)",
        "genre": "Fantasy",
        "desc": "Airy, buoyant biology infused with elemental aer-spirits. Unusually light on their feet, with hair that drifts as if caught in a breeze.",
        "stat_mods": {"DEX": 3, "WIS": 2, "CHA": 1, "STR": -2, "CON": 0, "INT": 0},
        "size_category": "Medium",
        "base_weight_lbs": 105.0,
        "base_height_in": 66.0,
        "height_range_in": [58.0, 74.0],
        "weight_range_lbs": [75.0, 145.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Feather Fall: Naturally glide down from any height, immune to standard falling damage.",
            "Zephyr Burst: Increase movement speed by +50% for 2 rounds (once per encounter).",
            "Wind Guidance: Ranged arrow and spell accuracy penalty from heavy winds is ignored.",
            "Flaw - Hollow-Bone Buoyancy: Suffers -2 penalty on STR saves against being knocked back or pulled by gravity/vortex effects."
        ],
        "enclave_zones": [
            "Kittatinny Ridge & Sunfish Pond",
            "Hawk Mountain Sanctuary (PA)",
            "Shawangunk Sky-Cliffs (NY)",
            "Merrill Creek Wind-Ridge"
        ],
        "graft_interaction": {
            "strain_cap_mod": -4,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 105,
            "favored_graft_type": "Avian Wing & Pneumatic Greave Grafts",
            "dissonance_rule": "Spring-Loaded Greaves and Wing grafts cost -4 Strain; heavy armor or iron Golem torso grafts disable Feather Fall."
        }
    },
    "sylvan_dryad": {
        "name": "Sylvan Thornborn (Fey-Touched)",
        "genre": "Fantasy",
        "desc": "Flesh intertwined with living chlorophytic vines, bark-like knuckles, and deep connection to wild flora and leyline root-networks.",
        "stat_mods": {"WIS": 3, "CON": 2, "CHA": 1, "STR": 0, "DEX": 0, "INT": -1},
        "size_category": "Medium",
        "base_weight_lbs": 152.0,
        "base_height_in": 68.0,
        "height_range_in": [60.0, 76.0],
        "weight_range_lbs": [110.0, 210.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Root-Mend: Heal 10 HP when resting directly on fertile earth or natural soil.",
            "Thorn Bramble Skin: Melee attackers that strike you without reach suffer 1d4 piercing recoil damage.",
            "Flora Rapport: Communicate basic concepts with natural plants and trees.",
            "Flaw - Desiccation & Blight: Takes +20% bonus damage from Fire and Necrotic defoliation; suffers -1 CON regeneration in sterile underground concrete bunkers."
        ],
        "enclave_zones": [
            "Hacklebarney Old-Growth Gorge",
            "Worthington State Forest",
            "NJ Pine Barrens Heartwood",
            "Wissahickon Valley (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 6,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 115,
            "favored_graft_type": "Botanical, Leshen Heartwood & Mycelial Grafts",
            "dissonance_rule": "Leshen Heartwood and Biological grafts grant +5 Max HP each; installing metallic Golem grafts causes Necrotic Sap-Rot (+5 Strain)."
        }
    },
    "void_walker": {
        "name": "Void-Walker (Singularity Drifter)",
        "genre": "Sci-Fi / Cosmic",
        "desc": "Exposed directly to a zero-point spatial rift. Reality slightly bends around their periphery with faint distortion ripples.",
        "stat_mods": {"WIS": 3, "INT": 2, "DEX": 1, "STR": 0, "CON": -1, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 128.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 78.0],
        "weight_range_lbs": [90.0, 175.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Phase Shift: Become incorporeal for 1 turn, avoiding all non-magical physical damage (once per combat).",
            "Spatial Anchor: Immune to being forcibly pushed, pulled, or banished through rifts.",
            "Zero-Point Sight: Detect spatial anomalies, invisible portals, and phase-spiders within 60ft.",
            "Flaw - Gravity Drift: Takes +25% increased fall damage if phase shift is on cooldown."
        ],
        "enclave_zones": [
            "Ong's Hat Dimensional Anomaly (Pine Barrens)",
            "Brookhaven Relativistic Collider (NY)",
            "Yards Creek Pumped-Storage Rift",
            "Round Valley Abyssal Trench"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 85,
            "favored_graft_type": "Spatial, Aetheric & Aberrant Ocular Grafts",
            "dissonance_rule": "Phase-Spider and Beholder Ocular grafts carry 0% ASF and -4 Strain; standard Divine healing is reduced by 15% due to phase drift."
        }
    },
    "amphibian_lizardfolk": {
        "name": "Saurian Dredge (Lizardfolk)",
        "genre": "Fantasy",
        "desc": "Cold-blooded scaled hunter adapted to marshlands, sewers, and flooded subway tunnels. Serrated claws and swimming tail.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 1, "DEX": 0, "INT": -1, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 210.0,
        "base_height_in": 72.0,
        "height_range_in": [64.0, 80.0],
        "weight_range_lbs": [155.0, 290.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Amphibious Vigor: Hold breath for up to 30 minutes underwater; swim speed matches land speed.",
            "Natural Jaws: Secondary bite attack in melee dealing 1d6 piercing damage.",
            "Scavenger Guts: Immune to food poisoning and diseases from stale or raw meat.",
            "Flaw - Cold-Blooded Sluggishness: Taking Cold damage or fighting in Glitch-Freeze weather reduces Initiative by -3 and speed by -5ft for 1 round."
        ],
        "enclave_zones": [
            "Great Swamp National Wildlife Refuge",
            "Paulinskill Viaduct Marshes",
            "Delaware River Flooded Locks",
            "Meadowlands Tidal Reed-Beds"
        ],
        "graft_interaction": {
            "strain_cap_mod": 10,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Reptilian, Gill-Lung & Venom Bio-Grafts",
            "dissonance_rule": "Basilisk Venom Gland and Pneuma-Filter Gill grafts cost -5 Strain; regenerative biology reduces surgical scars."
        }
    },
    "synthetic_android": {
        "name": "Synthetic Android (Printed Soul-Vessel)",
        "genre": "Pathfinder / Bio-Synthetic",
        "desc": "Derived from Pathfinder's Numerian synthetic humanoids and the Cardinal System's automated bio-foundries. Fabricated in deep subterranean print-vats from living carbon polymers, nanite circulatory fluid, and cold-forged porcelain/composite dermal plating. Created as disposable automated conscripts for the death-game, the planetary mana rupture unexpectedly seeded emergent souls and mortal consciousness into their logic cores.",
        "stat_mods": {"INT": 3, "DEX": 2, "CON": 1, "STR": 0, "WIS": 0, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 185.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 80.0],
        "weight_range_lbs": [135.0, 260.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Synthetic Biology (Dual Nature): Counts as both Humanoid and Construct. Fully immune to biological diseases, atmospheric spores, and magical sleep effects. Biological healing and nanite repair items both function at full efficiency.",
            "Nanite Surge: Once per combat encounter or short rest, can trigger an internal nanite circulatory burst as a free action, adding a +4 bonus to any single attack roll, saving throw, or skill check, or immediately self-stabilizing at 1 HP upon falling unconscious.",
            "Logic-Core Discipline: Emotional suppression grants complete immunity to fear, intimidation, and charm/confusion spells. Grants +2 on tactical deduction, cryptography, and complex system query checks.",
            "Flaw - Empathy Void & Core Flush: Suffers a -2 penalty on Charisma (Persuasion, Animal Handling, and Empathy) checks with organic survivors. Requires a 4-hour stationary diagnostic stasis during long rests to cycle internal coolant and vent memory buffers."
        ],
        "enclave_zones": [
            "Bell Labs Murray Hill Print-Vats",
            "Picatinny Autonomous Foundry",
            "Princeton Cyber-Conclave",
            "Scranton Steamtown Synth-Yards"
        ],
        "graft_interaction": {
            "strain_cap_mod": 12,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Dual-Nature (Both Golem & Bio-Synthetic)",
            "dissonance_rule": "Modular polymer sockets accept both Golem and Bio grafts without metabolic dissonance (+12 Max Strain)."
        }
    },

    # ------------------------------------------------------------------
    # 27 ADDITIONAL QUAD-STATE 100-MILE ATLAS LINEAGES (Section VII)
    # ------------------------------------------------------------------
    "underdark_drow": {
        "name": "Underdark Drow / Obsidian Deep-Elf",
        "genre": "D&D 3.5e / 5E Underdark",
        "desc": "Subterranean obsidian-skinned elven houses who claimed the UV-fluorescent zinc caverns of Sterling Hill and the Manhattan Undercity. Masters of levitation sigils, hand-crossbow neurotoxins, and faerie-fire ambushes.",
        "stat_mods": {"DEX": 3, "CHA": 2, "INT": 1, "STR": 0, "CON": -1, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 132.0,
        "base_height_in": 68.0,
        "height_range_in": [60.0, 76.0],
        "weight_range_lbs": [95.0, 175.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Superior Darkvision (120ft): See in pitch-black subterranean mines and UV-fluorescent caverns with perfect clarity.",
            "Faerie Fire & Darkness Innate Magic: Once per encounter, outline enemies in violet luminescent fire (granting party Advantage to hit) or conjure a 15ft globe of ink-darkness.",
            "Drow Sleep-Venom Mastery: Crossbow bolts and daggers coated in spider-venom gain +1 Save DC and deal +1d6 poison damage.",
            "Flaw - Sunlight Hypersensitivity: Suffers -2 to Attack rolls and Perception checks when standing in direct, unobstructed midday surface sunlight."
        ],
        "enclave_zones": [
            "Sterling Hill & Franklin UV-Fluorescent Mines (NJ)",
            "Lost River Caverns (Hellertown, PA)",
            "Manhattan Undercity",
            "New Hope Black-Market"
        ],
        "graft_interaction": {
            "strain_cap_mod": 2,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Arachnid, Venom Gland & Umbral Bio-Grafts",
            "dissonance_rule": "Spider Spinneret and Venom Gland grafts cost -4 Strain; surface solar/radiant grafts inflict permanent Dazzle (-1 to hit)."
        }
    },
    "ashen_duergar": {
        "name": "Ashen Duergar / Gray Dwarf Mind-Forger",
        "genre": "D&D 3.5e / 5E Subterranean Psionic",
        "desc": "Grim, ash-skinned deep dwarves tempered in the 800-foot flooded anthracite sumps of Lansford No. 9 and Centralia's burning seams. They combine dwarven metallurgy with psionic molecular expansion and invisibility.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 2, "DEX": -1, "INT": 0, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 205.0,
        "base_height_in": 52.0,
        "height_range_in": [46.0, 58.0],
        "weight_range_lbs": [160.0, 290.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Psionic Enlarge: Once per combat encounter as a Bonus Action, double in size to Large for 2 rounds (+2 STR, +1d6 melee weapon damage, Advantage on grapple/breach checks).",
            "Duergar Mind-Cloak: Vanish into psionic invisibility for 1 round or until you attack (once per rest); Advantage on saves vs illusions, charm, and paralysis.",
            "Anthracite Sump Fortitude: 120ft Darkvision and 25% resistance to Poison and Psychic damage.",
            "Flaw - Grim Paranoia & Sun-Glare: Suffers -1 to attack rolls in bright surface sunlight and -2 on Charisma (Persuasion) checks with surface factions."
        ],
        "enclave_zones": [
            "Lansford No. 9 Mine (800-ft Sump, PA)",
            "Lackawanna #190 Slope (Scranton, PA)",
            "Hibernia & Mount Hope Iron Mines (NJ)",
            "Centralia Deep Coal Seams (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 12,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 85,
            "favored_graft_type": "Psionic-Forged Golem & Geothermal Grafts",
            "dissonance_rule": "Installed Golem grafts automatically expand alongside Psionic Enlarge; +12 Max Strain tolerance."
        }
    },
    "svirfneblin": {
        "name": "Svirfneblin / Deep Gnome Gem-Delver",
        "genre": "D&D 3.5e / 5E Underdark",
        "desc": "Wiry, stone-skinned subterranean gnomes who navigate the crystalline skarns of Hopewell, Rosendale's Widow Jane cement mines, and Sterling Hill's Rainbow Tunnel. Peerless illusionists and gem-cutters who blend into living rock.",
        "stat_mods": {"DEX": 3, "INT": 2, "WIS": 1, "STR": -2, "CON": 1, "CHA": -1},
        "size_category": "Small",
        "base_weight_lbs": 48.0,
        "base_height_in": 38.0,
        "height_range_in": [32.0, 44.0],
        "weight_range_lbs": [35.0, 70.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Stone Camouflage: Advantage (+4) on all Stealth checks made to hide in rocky, subterranean, or concrete ruin terrain.",
            "Gnomish Magic Resistance: Advantage on INT, WIS, and CHA saving throws against all arcane and psionic spells.",
            "Nondetection Aura: Naturally shielded from Cardinal telemetry divination, scrying sensors, and crystal resonance radars.",
            "Flaw - Small Stride & Light Sensitivity: Base speed 25ft; suffers -1 on STR checks to wield Heavy two-handed weapons and -1 Perception in glaring surface noon light."
        ],
        "enclave_zones": [
            "Sterling Hill Rainbow Tunnel (Ogdensburg, NJ)",
            "Crystal Cave (Kutztown, PA)",
            "Rosendale Widow Jane Mine (NY)",
            "Hopewell French Creek Skarn (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Crystalline Ocular & Mineral Carapace Grafts",
            "dissonance_rule": "Aether-Resonant Ocular and mineral grafts incur 0% ASF and -3 Strain; oversized Large monster grafts cannot be installed."
        }
    },
    "lightfoot_halfling": {
        "name": "Lightfoot Halfling / Shire-Born",
        "genre": "D&D 3.5e / 5E & Tolkien",
        "desc": "Nimble, big-hearted survivors who fortified the rolling farmsteads of Warren County, Blairstown's Paulinskill valley, and Hackettstown's breweries. Gifted with uncanny fate-bending luck and fearless grit against towering monsters.",
        "stat_mods": {"DEX": 3, "CHA": 2, "WIS": 1, "STR": -2, "CON": 1, "INT": 0},
        "size_category": "Small",
        "base_weight_lbs": 42.0,
        "base_height_in": 36.0,
        "height_range_in": [30.0, 42.0],
        "weight_range_lbs": [30.0, 60.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Halfling Luck: Whenever you roll a Natural 1 on a d20 Attack roll, Ability check, or Saving throw, you immediately reroll the die and must use the new result.",
            "Brave & Nimble: Advantage on saving throws against Fear; can move freely through the space of any creature Medium or larger.",
            "Naturally Stealthy: Can attempt to Hide even when obscured only by a companion who is at least one size larger than you.",
            "Flaw - Pint-Sized Leverage: Base carrying capacity multiplier is STR x 12 (instead of x15); suffers Disadvantage when wielding Heavy-tag greatswords or polearms."
        ],
        "enclave_zones": [
            "Washington Borough Safe-Zone",
            "Hackettstown Musconetcong Farms",
            "Blairstown Paulinskill Valley",
            "Kingston Rondout Harbor (NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": -2,
            "asf_mod_pct": -5,
            "divine_heal_efficiency_pct": 115,
            "favored_graft_type": "Light Reflex & Sensory Bio-Grafts",
            "dissonance_rule": "Receives +15% bonus from food and triage healing; heavy hydraulic Golem limbs impose -5ft movement speed."
        }
    },
    "clockwork_gnome": {
        "name": "Clockwork Tinker Gnome",
        "genre": "D&D 5E (Lantan) & Pathfinder 2E (Golarion)",
        "desc": "Hyper-inventive mechanical savants who turned Edison's Ogden Mine labs, the Mercer Mile concrete castles, and Washington Borough's organ factories into whirring brass-and-aether workshops.",
        "stat_mods": {"INT": 3, "DEX": 2, "CON": 1, "STR": -2, "WIS": 0, "CHA": 1},
        "size_category": "Small",
        "base_weight_lbs": 45.0,
        "base_height_in": 38.0,
        "height_range_in": [32.0, 44.0],
        "weight_range_lbs": [32.0, 65.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Master Clockwork Artificer: +3 bonus on Field Smithing, Magi-Tech Hacking, and Golem-Graft Rigging checks; can construct a tiny wind-up Clockwork Scout Drone.",
            "Gnomish Cunning: Advantage on INT, WIS, and CHA saves against magic and system logic traps.",
            "Aether-Spring Boots: Can release a coiled spring jump of 20ft as a Bonus Action (once per encounter).",
            "Flaw - Obsessive Over-Engineering: Compelled to inspect strange mechanisms; critical failures on gadget/hacking checks cause a 1-round static flash that reveals your position."
        ],
        "enclave_zones": [
            "Washington Borough Organ-Works Foundry",
            "Edison Ogden Mine Labs (Sparta Mtn)",
            "Princeton Arcane-Tech Conclave",
            "Doylestown Mercer Mile Castles (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 95,
            "favored_graft_type": "Clockwork Brass, Turret & Neural Grafts",
            "dissonance_rule": "Can self-install and tune Golem/Clockwork grafts during a Long Rest with -20% Strain cost."
        }
    },
    "goliath_cragwalker": {
        "name": "Goliath Crag-Walker",
        "genre": "D&D 3.5e / 5E Half-Giant",
        "desc": "Eight-foot-tall, lithoderm-marked mountain titans who roam the Catskill High Peaks, the Delaware Water Gap cliffs, and the Hickory Run boulder fields. Built to haul artillery-grade loads and shrug off bone-shattering impacts.",
        "stat_mods": {"STR": 4, "CON": 3, "WIS": 1, "DEX": -1, "INT": -1, "CHA": -1},
        "size_category": "Large",
        "base_weight_lbs": 310.0,
        "base_height_in": 96.0,
        "height_range_in": [84.0, 114.0],
        "weight_range_lbs": [250.0, 450.0],
        "space_ft": 10.0,
        "reach_ft": 10.0,
        "racial_abilities": [
            "Stone's Endurance: Once per short rest as a Reaction when taking damage, roll 1d12 + CON mod and reduce the damage taken by that total.",
            "Powerful Build (Mountain-Born): Carrying capacity is doubled (STR x 30 lbs); acclimated to high altitudes and immune to natural cold weather.",
            "Titan Athletics: Advantage on Strength (Athletics) checks to grapple, shove, climb sheer rock faces, or hurl boulders.",
            "Flaw - Towering Silhouette: Large profile imposes -2 on Stealth checks and prevents squeezing through narrow 2-foot mine vents without crawling at half speed."
        ],
        "enclave_zones": [
            "Catskill High Peaks & Slide Mountain (NY)",
            "Delaware Water Gap Mt. Tammany",
            "Hickory Run Boulder Field (PA)",
            "Shawangunk Sky-Cliffs (NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 15,
            "asf_mod_pct": 5,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Colossus Basalt, Bulette & Giant-Class Grafts",
            "dissonance_rule": "Can equip Large boss-grade grafts (Basalt Carapace, Golem Hydraulic Arms) at -5 Strain."
        }
    },
    "firbolg_warden": {
        "name": "Firbolg Primeval Warden",
        "genre": "D&D 5E Primeval Fey-Giant",
        "desc": "Gentle, towering forest guardians with velvety blue-grey furred ears who tend the ancient hemlocks of Ricketts Glen, the Pine Barrens, and Wissahickon Gorge. When their woods are desecrated, they vanish into mist and strike with primal fury.",
        "stat_mods": {"WIS": 3, "STR": 2, "CON": 2, "DEX": -1, "INT": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 265.0,
        "base_height_in": 82.0,
        "height_range_in": [74.0, 90.0],
        "weight_range_lbs": [200.0, 360.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Hidden Step: Once per encounter as a Bonus Action, turn magically Invisible until the start of your next turn or until you attack/cast a damage spell.",
            "Firbolg Nature Magic: Can cast Detect Magic and Disguise Self (appearing up to 3ft shorter) once per rest; beasts and plants understand your speech.",
            "Primeval Carry: Counts as one size larger when determining carrying capacity and the weight you can push, drag, or lift.",
            "Flaw - Iron & Smog Aversion: Suffers -1 on attack rolls and saving throws when fighting inside heavily polluted industrial slag-furnaces or toxic chemical zones."
        ],
        "enclave_zones": [
            "Ricketts Glen 22-Falls Gorge (PA)",
            "Wissahickon Gorge (Philadelphia, PA)",
            "Batsto & NJ Pine Barrens",
            "Harriman Bear Mountain Wilds (NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 5,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 115,
            "favored_graft_type": "Sylvan Heartwood & Primeval Beast Grafts",
            "dissonance_rule": "Botanical and Beast grafts harmonize automatically (0% ASF); industrial cybernetic grafts incur +6 extra Strain."
        }
    },
    "tabaxi_amurrun": {
        "name": "Tabaxi / Amurrun Felid Stalker",
        "genre": "D&D 5E / Pathfinder 2E / Elder Scrolls Khajiit",
        "desc": "Sleek, leopard- and lynx-furred feline nomads whose trade caravans run the Route 57 corridor from Hackettstown to the New Hope-Lambertville river bazaar. Capable of explosive sprints that outrun highway vehicles.",
        "stat_mods": {"DEX": 4, "CHA": 2, "WIS": 0, "STR": -1, "CON": 0, "INT": 0},
        "size_category": "Medium",
        "base_weight_lbs": 138.0,
        "base_height_in": 69.0,
        "height_range_in": [60.0, 76.0],
        "weight_range_lbs": [100.0, 185.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Feline Agility: Once per combat turn, you can double your movement speed for that turn (recharges whenever you spend 1 turn moving 0 feet).",
            "Cat's Claws & Night-Eyes: 60ft Darkvision, 20ft climb speed, and retractable claws dealing 1d6 + DEX slashing damage.",
            "Cat's Talent: Innate proficiency (+2 bonus) in Perception and Stealth checks.",
            "Flaw - Curiosity & Drenched Pelt: Compelled to inspect locked chests/shiny relics; being submerged in water or hit by heavy Cold/Hydro blasts imposes -5ft speed for 1 round."
        ],
        "enclave_zones": [
            "Hackettstown Caravan Bazaar",
            "New Hope-Lambertville Delaware Bridge",
            "Bushkill Falls Canyon (PA)",
            "Kingston Rondout Harbor (NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 2,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Predatory Tendon, Claw & Displacer Grafts",
            "dissonance_rule": "Stalker Shadow-Tendon and Displacer Mantle grafts grant +10ft base speed and cost -3 Strain."
        }
    },
    "tengu_kenku": {
        "name": "Tengu / Kenku Storm-Crow",
        "genre": "D&D 5E & Pathfinder 1E/2E",
        "desc": "Corvid-featured sword-masters and storm-callers roosting atop Hawk Mountain Sanctuary, Bannerman's Island Arsenal, and the Palisades cliffs. Renowned as 'Jinx-Eaters' who devour curses and master every bladed weapon on sight.",
        "stat_mods": {"DEX": 3, "WIS": 2, "INT": 1, "STR": -1, "CON": 0, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 115.0,
        "base_height_in": 62.0,
        "height_range_in": [54.0, 70.0],
        "weight_range_lbs": [80.0, 155.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Tengu Weapon Familiarity: Instant proficiency with all swords, katanas, daggers, and bows; +1 critical threat range with one-handed blades.",
            "Jinx-Eater & Mimicry: Can perfectly mimic any voice or sound heard, and once per rest can devour an active curse or hex on an ally to gain +15 Temp HP.",
            "Squall-Feather Glide: Reduce fall damage by 75% and unleash a 15ft gust of wind or 2d6 lightning beak/blade strike once per encounter.",
            "Flaw - Hollow Avian Frame: Suffers +2 bonus damage from Bludgeoning attacks and -2 on saves against high-velocity sonic shockwaves."
        ],
        "enclave_zones": [
            "Hawk Mountain Sanctuary Aerie (PA)",
            "Delaware Water Gap Cliffs",
            "Bannerman's Castle Island (Hudson River, NY)",
            "Palisades Diabase Cliffs (NJ/NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Avian, Storm-Capacitor & Blade Grafts",
            "dissonance_rule": "Zinogre Fulgur-Capacitor and Wing grafts cost -4 Strain; heavy torso plating reduces glide speed by 50%."
        }
    },
    "kitsune_starlight": {
        "name": "Kitsune / Nine-Tailed Starlight Fox",
        "genre": "Pathfinder 1E & 2E",
        "desc": "Shape-changing vulpine mystics who weave starlight foxfire around Jenny Jump's Ghost Lake, the Princeton Arcane Conclave, and New Hope's lantern-lit alleys. Each milestone of mastery awakens an additional spectral tail.",
        "stat_mods": {"CHA": 3, "DEX": 2, "INT": 2, "STR": -2, "CON": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 125.0,
        "base_height_in": 66.0,
        "height_range_in": [58.0, 74.0],
        "weight_range_lbs": [90.0, 165.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Change Shape (Dual-Form): Shift seamlessly between a specific human guise and your true vulpine-humanoid form as a Bonus Action.",
            "Starlight Foxfire: Fire a zero-cost bolt of blue-white foxfire (1d8 + CHA radiant/fire damage, 60ft range) that illuminates invisible foes.",
            "Nine-Tailed Mysticism: +2 to Save DCs of illusion and enchantment spells; gain +1 spectral tail for every 150 points in your highest Skill Mastery.",
            "Flaw - True-Name & Iron Vulnerability: Takes +20% damage from cold-iron weapons and suffers Disadvantage on saves against zone-of-truth or true-name binding glyphs."
        ],
        "enclave_zones": [
            "Jenny Jump Ghost Lake (Warren Co, NJ)",
            "New Hope-Lambertville Lantern Bazaar",
            "Princeton Arcane Conclave",
            "Mohonk Mountain Citadel (NY)"
        ],
        "graft_interaction": {
            "strain_cap_mod": -2,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 105,
            "favored_graft_type": "Aetheric, Illusory & Leyline Grafts",
            "dissonance_rule": "Leyline Conduit and Aether Ocular grafts carry 0% ASF; crude mechanical Golem grafts disrupt Change Shape on that limb."
        }
    },
    "leshy_vessel": {
        "name": "Leshy / Immortal Nature Spirit-Vessel",
        "genre": "Pathfinder 2E",
        "desc": "Immortal nature spirits bound into small, fiercely martial bodies woven from Pine Barrens bog-iron vines, Ricketts Glen fern-bark, and bioluminescent Hacklebarney fungi.",
        "stat_mods": {"WIS": 3, "CON": 2, "DEX": 2, "STR": -1, "INT": -1, "CHA": 0},
        "size_category": "Small",
        "base_weight_lbs": 38.0,
        "base_height_in": 34.0,
        "height_range_in": [28.0, 42.0],
        "weight_range_lbs": [25.0, 55.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Photosynthetic Sustenance: Does not need to eat conventional meat rations; 1 hour of sunlight or bioluminescent leyline light provides full Well-Fed sustenance.",
            "Seedpod Volley & Vine Lash: Fire impacting seedpods (30ft range, 1d6 bludgeoning) that burst into 10ft entangling vines on a critical hit.",
            "Verdant Burst on Death: If reduced to 0 HP, releases a 15ft spore-and-pollen burst that heals allies for 2d8 HP and blinds adjacent enemies.",
            "Flaw - Pyrophoric Cellulose: Vulnerable (+25% damage taken) to Fire and Alchemical Acid attacks."
        ],
        "enclave_zones": [
            "Ricketts Glen Old-Growth Gorge (PA)",
            "NJ Pine Barrens & Batsto Bog-Iron Pits",
            "Hacklebarney State Park Gorge",
            "Great Swamp Mycelial Fen"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 120,
            "favored_graft_type": "Botanical, Fungal & Bog-Iron Grafts",
            "dissonance_rule": "Plant, Fungal, and Biological grafts integrate with -50% Strain; thermal/fire grafts cause continuous 1 HP/min scorch unless insulated."
        }
    },
    "githyanki_astral": {
        "name": "Githyanki / Astral Silver-Blade Warrior",
        "genre": "D&D 3.5e / 5E Planescape",
        "desc": "Gaunt, golden-eyed astral warmongers who descended upon Brookhaven's particle collider and Princeton's Tokamak to hunt Mind Flayers. Clad in ornate Baroque runic plate and wielding psionically resonant greatswords.",
        "stat_mods": {"STR": 2, "INT": 3, "DEX": 1, "CON": 0, "WIS": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 155.0,
        "base_height_in": 73.0,
        "height_range_in": [65.0, 80.0],
        "weight_range_lbs": [115.0, 205.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Astral Silver-Blade Mastery: Proficient with all greatswords, longswords, and medium/heavy armor; melee attacks deal +1d6 psychic damage against psionic or aberrant foes.",
            "Githyanki Psionics (Misty Step & Jump): Once per encounter, psionically teleport 30ft as a Bonus Action or triple your jump distance.",
            "Decadent Mastery: Instant proficiency in any 1 chosen Skill (+15 starting Mastery) downloaded from astral memory.",
            "Flaw - Illithid Blood-Vendetta: Must pass a DC 13 WIS check to retreat when Mind Flayers or Aberrations are present; -2 Diplomacy with peaceful civilian councils."
        ],
        "enclave_zones": [
            "Brookhaven RHIC Particle Collider (Long Island, NY)",
            "Princeton Tokamak Fusion Lab (PPPL)",
            "Bell Labs Holmdel Horn Antenna",
            "Manhattan Crystalline Spire"
        ],
        "graft_interaction": {
            "strain_cap_mod": 5,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 95,
            "favored_graft_type": "Psionic Cortex & Astral Alloy Grafts",
            "dissonance_rule": "Psionic and Golem blade grafts incur 0% ASF; installing Illithid/Aberrant grafts triggers violent immune fury (+8 Strain)."
        }
    },
    "githzerai_zerth": {
        "name": "Githzerai / Zerth Cenobite of Limbo",
        "genre": "D&D 3.5e / 5E Planescape",
        "desc": "Ascetic monastic philosophers who established gravity-defying monasteries atop the Shawangunk quartz cliffs of Mohonk and the dimensional vortex of Ong's Hat. Their iron monastic discipline shapes raw chaos into impenetrable psychic shields.",
        "stat_mods": {"WIS": 3, "DEX": 2, "INT": 1, "STR": 0, "CON": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 145.0,
        "base_height_in": 72.0,
        "height_range_in": [64.0, 79.0],
        "weight_range_lbs": [110.0, 195.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Mental Discipline of the Zerth: Advantage on all saving throws against Charm, Fear, Stun, and Psychic domination.",
            "Innate Psionic Shield: Once per encounter as a Reaction, erect an invisible psychic barrier granting +5 AC until the start of your next turn.",
            "Adamantine Unarmed Focus: Unarmed strikes deal 1d8 + DEX/WIS force/bludgeoning damage and count as magical.",
            "Flaw - Ascetic vows of Limbo: Wearing Heavy Armor disables Innate Psionic Shield and imposes -2 on WIS concentration checks."
        ],
        "enclave_zones": [
            "Mohonk Sky-Citadel (Shawangunk Ridge, NY)",
            "Ong's Hat Dimensional Anomaly (NJ)",
            "Bell Labs Horn Antenna",
            "High Point Ridge Monastery"
        ],
        "graft_interaction": {
            "strain_cap_mod": 4,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 105,
            "favored_graft_type": "Neural, Ocular & Monastic Bio-Grafts",
            "dissonance_rule": "Mental discipline reduces Psi-Strain and Graft Strain by -3; bulky mechanical Golem limbs disrupt monastic balance (-1 Dodge AC)."
        }
    },
    "tortle_kappa": {
        "name": "Tortle / Kappa Razorback Shell-Guard",
        "genre": "D&D 5E & Japanese Folklore",
        "desc": "Stout, snapping-turtle humanoids with iron-hard domed carapaces who guard the Delaware-Lehigh river confluence at Easton-Phillipsburg and the deep waters of Round Valley Reservoir.",
        "stat_mods": {"CON": 3, "STR": 2, "WIS": 2, "DEX": -2, "INT": 0, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 420.0,
        "base_height_in": 68.0,
        "height_range_in": [60.0, 76.0],
        "weight_range_lbs": [320.0, 560.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Razorback Carapace (Natural Armor): Base Armor Class is a fixed 17 + Shield bonus (cannot wear standard chest armor, but shell can be enhanced at an anvil).",
            "Shell Defense Withdrawal: As an Action, withdraw into your shell to gain +4 additional AC (+21 base), Advantage on STR/CON saves, and 50% AoE resistance (speed 0).",
            "River-Bowl Vitality: Hold breath for 1 hour underwater; grappling attacks in water or mud gain Advantage and deal +1d6 crushing jaw damage.",
            "Flaw - Inverted Carapace Balance: If knocked Prone on dry land, standing up requires 100% of your movement speed (unless assisted by an ally)."
        ],
        "enclave_zones": [
            "Phillipsburg-Easton Delaware-Lehigh Confluence",
            "Round Valley Reservoir Deep-Basin",
            "Sandy Hook Sea-Fortress",
            "Philadelphia Navy Yard Basin"
        ],
        "graft_interaction": {
            "strain_cap_mod": 12,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Dorsal Carapace, Hydro & Basalt Grafts",
            "dissonance_rule": "Basalt Carapace and Bulette Dorsal grafts fuse directly into the shell (+2 AC, -5 Strain); agile leg grafts are capped at +5ft speed."
        }
    },
    "aarakocra_strix": {
        "name": "Aarakocra / Strix Raptor-Born Sky-Scout",
        "genre": "D&D 5E & Pathfinder 2E",
        "desc": "Fierce, broad-winged raptor and night-owl humanoids who control the thermal updrafts of the Kittatinny Ridge, the Delaware Water Gap, and the colossal girders of Lakehurst Hangar No. 1.",
        "stat_mods": {"DEX": 3, "WIS": 2, "STR": 0, "CON": -1, "INT": 0, "CHA": 1},
        "size_category": "Medium",
        "base_weight_lbs": 92.0,
        "base_height_in": 62.0,
        "height_range_in": [54.0, 70.0],
        "weight_range_lbs": [70.0, 125.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Raptor Wing Flight: 45ft Flight speed while wearing Light Armor and not Overencumbered; cannot end turn mid-air inside narrow 5ft tunnels.",
            "Dive-Talon Strike: If you fly at least 20ft straight down toward a target before hitting with a melee or talon attack, deal an extra +2d6 piercing damage.",
            "Thermal Eyrie Sight: Advantage on all visual Perception checks made from high elevation or during night flight (60ft Darkvision).",
            "Flaw - Claustrophobic Hollow-Bones: Suffers -1 to attack rolls in cramped subterranean tunnels (<10ft ceiling) and takes +20% damage from Bludgeoning hits."
        ],
        "enclave_zones": [
            "Hawk Mountain Sanctuary Aerie (PA)",
            "Delaware Water Gap Tammany Crags",
            "Shawangunk Sky-Ridge (NY)",
            "Lakehurst Airship Hangar No. 1 (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": -4,
            "asf_mod_pct": -5,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Avian Ocular, Talon & Lightweight Bio-Grafts",
            "dissonance_rule": "Ocular and Talon grafts cost -3 Strain; installing heavy metallic Golem grafts (>15 lbs) grounds Raptor Wing Flight."
        }
    },
    "yuanti_vishkanya": {
        "name": "Yuan-Ti / Vishkanya Serpent-Blooded",
        "genre": "D&D 3.5e / 5E & Pathfinder",
        "desc": "Cold, calculating ophidian aristocrats with golden-slit eyes, fine jade-and-jasper scales, and venomous blood who rule the timber-rattlesnake ruins of Overlook Mountain and the prehistoric Vera Cruz jasper quarries.",
        "stat_mods": {"INT": 2, "CHA": 3, "DEX": 1, "STR": 0, "CON": 0, "WIS": -1},
        "size_category": "Medium",
        "base_weight_lbs": 148.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 78.0],
        "weight_range_lbs": [105.0, 200.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Venomous Blood & Envenomed Strike: Complete Immunity to Poison damage and the Poisoned condition; once per turn, coat a blade or arrow with your own blood to deal +1d8 poison damage.",
            "Ophidian Magic Resistance: Advantage on saving throws against arcane spells and magical effects.",
            "Serpentine Hypnosis: Cast Suggestion or charm snakes/reptiles at will once per short rest (DC = 10 + CHA mod + Proficiency).",
            "Flaw - Cold-Blooded Empathy Deficit: Takes +20% damage from Cold attacks and suffers -2 on insight/rapport checks requiring genuine emotional warmth."
        ],
        "enclave_zones": [
            "Overlook Mountain Hotel Ruins (Catskills, NY)",
            "Vera Cruz Prehistoric Jasper Quarries (PA)",
            "Split Rock Reservoir Crags",
            "Sourland Mountain Devil's Half-Acre"
        ],
        "graft_interaction": {
            "strain_cap_mod": 6,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Venom Gland, Serpentine & Bio-Arcane Grafts",
            "dissonance_rule": "Basilisk Venom Gland and Malboro grafts incur 0 Strain and +2 Save DC; Cryo/Frost grafts cause cellular torpor."
        }
    },
    "witcher_vattghern": {
        "name": "Trial-Mutated Monster Slayer / Vatt'ghern",
        "genre": "The Witcher Series",
        "desc": "Survivors subjected to the Cardinal System's brutal 'Trial of the Crucible Grasses' in the alchemical vaults of Jenny Jump and Fort Mifflin. Cat-eyed, mutagenic-tolerant monster hunters who wield twin blades (steel and ley-silver) and cast rapid combat Signs.",
        "stat_mods": {"STR": 2, "DEX": 2, "CON": 2, "WIS": 2, "INT": 0, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 182.0,
        "base_height_in": 73.0,
        "height_range_in": [66.0, 80.0],
        "weight_range_lbs": [140.0, 240.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Cat-Eyed Mutation & Heartbeat Sense: 60ft Darkvision, immune to disease, and can track monsters by scent/heartbeat within 60ft.",
            "Witcher Combat Signs (Igni / Quen / Aard): Once per combat encounter as a Bonus Action, cast a one-handed Sign: [Quen] (20 HP shield), [Igni] (15ft 2d8 fire cone), or [Aard] (15ft telekinetic knockdown).",
            "Mutagenic Decoction Tolerance: Can consume toxic monster-marrow decoctions and alchemical potions at +50% potency without suffering toxicity poison.",
            "Flaw - Stripped Affect & Outcast Mark: Cat-slit eyes and pale scarred veins provoke superstition (-2 CHA Persuasion with fearful civilians); unstable arcane portals deal 1d6 nausea damage."
        ],
        "enclave_zones": [
            "Jenny Jump & Shades of Death Road (Warren Co, NJ)",
            "Blairstown Paulinskill Keep",
            "Batsto Village & Pine Barrens",
            "Fort Mifflin Siege-Keep (Philadelphia, PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 15,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 95,
            "favored_graft_type": "Chimeric Beast, Leshen & Apex Monster Bio-Grafts",
            "dissonance_rule": "+15 Max Strain for Biological Monster grafts; can harvest and install Beast grafts with zero rejection risk."
        }
    },
    "viera_caitsith": {
        "name": "Viera / Cait Sith Wood-Warden",
        "genre": "Final Fantasy & Sword Art Online (ALO)",
        "desc": "Tall, long-eared sylvan archers and agile beast-tamers who patrol the mist-shrouded waterfalls of Ricketts Glen, Bushkill Falls, and Clinton's Red Mill. Their hypersensitive ears detect aetheric vibrations and bowstrings from half a mile away.",
        "stat_mods": {"DEX": 3, "WIS": 2, "CHA": 1, "STR": -1, "CON": 0, "INT": 0},
        "size_category": "Medium",
        "base_weight_lbs": 134.0,
        "base_height_in": 74.0,
        "height_range_in": [66.0, 82.0],
        "weight_range_lbs": [95.0, 180.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Ultrasonic Wood-Warden Ears: +4 bonus on all hearing-based Perception checks; cannot be ambushed or surprised while conscious.",
            "Sylvan Fleet-Foot: Base movement speed is 35ft (+5ft bonus), and moving through forest, brush, or waterfall mist costs no extra movement.",
            "Beast-Bond & White-Wind Pulse: +3 to Beast Empathy checks; once per rest, release a soothing wind that restores 2d6 + WIS HP to all allies within 15ft.",
            "Flaw - Acoustic Overload Vulnerability: Sonic/Thunder damage (such as Ringing Rocks blasts or stun-grenades) deals +25% bonus damage and inflicts [Deafened] for 1 round."
        ],
        "enclave_zones": [
            "Ricketts Glen Falls Sanctuary (PA)",
            "Bushkill Falls & Promised Land (Poconos, PA)",
            "Wissahickon Gorge (PA)",
            "Clinton Red Mill & Spruce Run (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 2,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 110,
            "favored_graft_type": "Sylvan, Sensory & Agile Tendon Grafts",
            "dissonance_rule": "Stalker Shadow-Tendon and Aether Ocular grafts cost -3 Strain; noisy steam/hydraulic Golem grafts impose -2 Perception."
        }
    },
    "ashen_dunmer": {
        "name": "Ashen Dunmer / Eldar Star-Weaver",
        "genre": "The Elder Scrolls (Morrowind) & Tolkien",
        "desc": "Ash-grey skinned, crimson-eyed high elves who claimed the volcanic anthracite vents of Centralia, the scorched pine craters of Warren Grove, and the arcane spires of Princeton. Masters of simultaneously wielding destruction fire and ancestral blade-work.",
        "stat_mods": {"INT": 2, "DEX": 2, "WIS": 2, "STR": 0, "CON": -1, "CHA": 0},
        "size_category": "Medium",
        "base_weight_lbs": 142.0,
        "base_height_in": 70.0,
        "height_range_in": [62.0, 78.0],
        "weight_range_lbs": [100.0, 190.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Ash-Born Fire Immunity: 50% passive damage reduction against Fire, Magma, and Thermal hazards; completely immune to volcanic ash and smoke inhalation.",
            "Ancestor Guardian Sanctuary: Once per combat encounter as a Reaction, summon a spectral ancestral spirit shroud that imposes Disadvantage on all attacks against you for 2 rounds.",
            "Spellsword Dual-Aptitude: +1 to hit with both one-handed blades and elemental spells; casting a spell in melee does not provoke opportunity attacks.",
            "Flaw - Frost & Necrotic Chilling: Takes +20% increased damage from Cold/Cryo attacks and suffers -2 Diplomacy with outsider factions due to haughty house insularity."
        ],
        "enclave_zones": [
            "Centralia Hellfire Breach (PA)",
            "Princeton Arcane Conclave (NJ)",
            "Warren Grove Bombing Range Crater (NJ)",
            "Bake Oven Knob Ridge (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 4,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Geothermal, Chitin & Runic Spellsword Grafts",
            "dissonance_rule": "Silt-Marrow Geothermal Core and Chitin grafts incur 0% ASF and -4 Strain."
        }
    },
    "ysoki_skaven": {
        "name": "Ysoki / Skaven Warp-Tinker",
        "genre": "Pathfinder 1E/2E & Warhammer Fantasy",
        "desc": "Hyper-active, twitch-whiskered ratfolk engineers who colonized the decommissioned Morris Canal inclined-plane tunnels, the NYC Subway Undercity, and Tobyhanna Depot. They hoard warp-charged aether-capacitors in their cheek pouches and build terrifyingly unstable doom-gadgets.",
        "stat_mods": {"DEX": 3, "INT": 3, "WIS": 0, "STR": -2, "CON": 0, "CHA": -1},
        "size_category": "Small",
        "base_weight_lbs": 52.0,
        "base_height_in": 42.0,
        "height_range_in": [36.0, 48.0],
        "weight_range_lbs": [36.0, 75.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Cheek-Pouch Quick-Draw: Store up to 3 potions, grenades, or tools in cheek pouches/harnesses and retrieve or use them as a free action once per turn.",
            "Warp-Capacitor Overcharge: Can overcharge any Runic Firearm, trap, or turret to deal +2d6 bonus warp-lightning damage (builds +10 Heat or rolls 1d20; on a 1, takes 1d4 self-shock).",
            "Tunnel Swarm-Rat: 60ft Darkvision, +3 on Stealth and Tinkering checks, and can share the same 5ft square with another Small ally without penalty.",
            "Flaw - Twitch-Reflex Cowardice: Suffers -2 on saving throws against Fear when no allies are within 15ft."
        ],
        "enclave_zones": [
            "Manhattan Subway Undercity (NY)",
            "Morris Canal Inclined Plane Tunnels (Port Colden / Waterloo, NJ)",
            "Camp Evans Subterranean Bunkers (NJ)",
            "Tobyhanna Signal Depot (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 90,
            "favored_graft_type": "Warp-Capacitor, Neural & Salvaged Tech Grafts",
            "dissonance_rule": "Neural Overclock Cortex and Capacitor grafts cost -5 Strain and grant +1d6 lightning discharge on crits."
        }
    },
    "dhampir_strigoi": {
        "name": "Dhampir / Strigoi Scion",
        "genre": "D&D 5E / Pathfinder 2E / The Witcher",
        "desc": "Half-living, pale-fanged aristocrats and nocturnal hunters haunting the poured-concrete gothic vaults of Fonthill Castle, the bat-filled shafts of Hibernia Mine, and Eastern State Penitentiary. Sustained by vital ichor and negative aether.",
        "stat_mods": {"DEX": 2, "CHA": 2, "CON": 2, "STR": 1, "INT": 0, "WIS": -1},
        "size_category": "Medium",
        "base_weight_lbs": 146.0,
        "base_height_in": 71.0,
        "height_range_in": [62.0, 79.0],
        "weight_range_lbs": [105.0, 195.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Sanguine Bite Drain: Melee bite attack (1d6 + CON piercing + 1d6 necrotic); heals you for 100% of the necrotic damage dealt OR adds that value as a bonus to your next d20 roll.",
            "Spider-Climb & Deathless Nature: Walk on walls and ceilings hands-free; does not need to breathe and has 50% resistance to Necrotic damage.",
            "Blood-Scent Predator: Automatically detects bleeding or wounded creatures (<50% HP) within 60ft through walls, gaining +1 to hit them.",
            "Flaw - Negative Energy Inversion & Sun-Bane: Standard Radiant healing spells only heal you for 50% (while Necrotic/Blood triage heals 100%); direct midday sunlight disables Spider-Climb and imposes -1 CON saves."
        ],
        "enclave_zones": [
            "Fonthill Concrete Castle (Doylestown, PA)",
            "Hibernia & Mount Hope Bat-Caves (NJ)",
            "Eastern State Penitentiary Citadel (Philadelphia, PA)",
            "Merrill Creek Blood-Shroud Keep (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 50,
            "favored_graft_type": "Sanguine, Undead & Shadow-Stalker Grafts",
            "dissonance_rule": "Stalker Shadow-Tendon and Necrotic/Vampiric grafts heal +3 HP on kill; Sanctified/Radiant grafts burn for 1d4/turn."
        }
    },
    "conrasu_modron": {
        "name": "Conrasu / Modron Cosmic Aeon-Shard",
        "genre": "Pathfinder 2E & D&D Planescape",
        "desc": "Sentient geometric orbs of cosmic law and Ouroboros Kernel axiomatic energy housed within an articulated exoskeleton of Ringing Rocks diabase stone and petrified ironwood. Manifested around particle accelerators and acoustic boulder fields to enforce cosmic balance.",
        "stat_mods": {"WIS": 3, "CON": 3, "INT": 2, "STR": 0, "DEX": -1, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 290.0,
        "base_height_in": 70.0,
        "height_range_in": [60.0, 80.0],
        "weight_range_lbs": [220.0, 400.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Axiomatic Law-Core: Complete immunity to Polymorph, Chaos-glitch randomization, and Confusion; once per encounter, replace any d20 roll with a fixed 11 before rolling.",
            "Ringing-Stone Exoskeleton: Natural +2 AC and 25% resistance to Sonic/Thunder and Psychic damage.",
            "Solar-Light Rite: Once per short rest, channel cosmic sunlight into your frame to heal 2d8 + CON HP and harden your AC by +1 for 2 rounds.",
            "Flaw - Rigid Binary Logic: Suffers -3 on Deception, Bluff, and improvisational Chaos/Pathless checks; cannot willingly break a sworn contract."
        ],
        "enclave_zones": [
            "Ringing Rocks Sonic Boulder Field (Bucks Co, PA)",
            "Brookhaven Relativistic Collider (NY)",
            "Princeton Plasma Tokamak (NJ)",
            "Belvidere Bastion Monolith (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 12,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Axiomatic Construct, Wooden & Crystalline Grafts",
            "dissonance_rule": "Construct, Basalt, and Heartwood grafts slot directly into the exoskeleton at -5 Strain."
        }
    },
    "anadi_arachne": {
        "name": "Anadi / Arachne Star-Silk Weaver",
        "genre": "Pathfinder 2E",
        "desc": "Peaceful, scholarly spider-shifters who dwell in the glowing willemite caverns of Sterling Hill and Hopewell's skarn mines. They spin gossamer star-silk stronger than Kevlar and shift seamlessly between humanoid sage and giant iridescent weaver-spider.",
        "stat_mods": {"DEX": 3, "INT": 2, "WIS": 2, "STR": -1, "CON": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 136.0,
        "base_height_in": 66.0,
        "height_range_in": [58.0, 76.0],
        "weight_range_lbs": [95.0, 185.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Hybrid & Weaver-Spider Shape: Shift between Humanoid form, Arachne Hybrid form (8-legged lower body, 35ft climb speed, web-walking), and Giant Spider form as a Bonus Action.",
            "Star-Silk Tether & Web Trap: Fire a 30ft star-silk line to restrain a target (DC 15 DEX save) or weave a 10ft difficult-terrain web zone once per encounter.",
            "Tremorsense Web-Line: Detect the exact location of any creature touching your webs or the same stone floor within 30ft.",
            "Flaw - Arachnid Fragility to Pesticide/Acid: Takes +20% damage from Alchemical Acid and Poison gas clouds; revealing true spider form in towns causes panic (-3 CHA)."
        ],
        "enclave_zones": [
            "Sterling Hill UV Caverns (Ogdensburg, NJ)",
            "Crystal Cave (Kutztown, PA)",
            "Hopewell French Creek Skarn (PA)",
            "Hacklebarney Canopy Bridges"
        ],
        "graft_interaction": {
            "strain_cap_mod": 4,
            "asf_mod_pct": -10,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Phase-Spider Spinneret, Chitin & Venom Grafts",
            "dissonance_rule": "Phase-Spider Ethereal Spinneret and Chitin Weave grafts incur 0 Strain and double Star-Silk range."
        }
    },
    "hobgoblin_legionnaire": {
        "name": "Hobgoblin Iron-Legionnaire",
        "genre": "D&D 3.5e / 5E & Pathfinder 2E",
        "desc": "Disciplined, slate-red martial tacticians who organized the fortifications of Valley Forge, West Point's river batteries, and Morristown's Jockey Hollow into ironclad phalanx legions. They live for coordinated squad warfare and siege logistics.",
        "stat_mods": {"CON": 3, "INT": 2, "STR": 2, "DEX": 0, "WIS": 0, "CHA": -1},
        "size_category": "Medium",
        "base_weight_lbs": 198.0,
        "base_height_in": 73.0,
        "height_range_in": [66.0, 81.0],
        "weight_range_lbs": [150.0, 260.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Saving Face (Legion Pride): Once per short rest when you miss an attack roll or fail a saving throw/check, gain a bonus equal to the number of allies within 30ft (up to +5).",
            "Martial Phalanx Drill: Proficient with all martial weapons, Runic Firearms, and shields; gain +1 AC and +1 to hit whenever standing within 5ft of an ally.",
            "Tactical Overwatch Command: As a Bonus Action once per encounter, grant an ally within 30ft +10ft movement and +1d6 bonus damage on their next strike.",
            "Flaw - Rigid Chain of Command: If the party's designated leader or highest-HP frontliner drops to 0 HP, suffers -1 on WIS saves until order is restored."
        ],
        "enclave_zones": [
            "Valley Forge Star-Redoubt (PA)",
            "West Point USMA River Fortress (NY)",
            "Morristown Jockey Hollow Redoubts (NJ)",
            "Picatinny Perimeter Bastion (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 8,
            "asf_mod_pct": 5,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Military Golem, Shield-Arm & Tactical Ocular Grafts",
            "dissonance_rule": "Golem Hydraulic Arm and Aether Ocular grafts cost -3 Strain; disciplined conditioning prevents panic during surgery."
        }
    },
    "kobold_trapwright": {
        "name": "Kobold Dragon-Wrought Trapwright",
        "genre": "D&D 3.5e / 5E & Pathfinder 2E",
        "desc": "Ingenious, copper-and-cobalt scaled small draconic tunnelers who turned the narrow shafts of the Oxford Iron Mine, the Lehigh Tunnel bore, and the Watchung copper seams into lethal gauntlets of spring-spears, oil-pots, and collapsing ceilings.",
        "stat_mods": {"DEX": 3, "INT": 2, "CHA": 1, "STR": -2, "CON": 0, "WIS": 0},
        "size_category": "Small",
        "base_weight_lbs": 36.0,
        "base_height_in": 32.0,
        "height_range_in": [26.0, 38.0],
        "weight_range_lbs": [25.0, 52.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Pack Tactics: Gain Advantage on attack rolls against a creature if at least one of your allies is within 5ft of the creature and not incapacitated.",
            "Master Trapwright of the Warrens: +3 bonus to Field Trapping and Tumbler Decryption; traps you deploy gain +2 Stealth DC and +1d6 bonus damage.",
            "Draconic Cry / Grovel Distraction: Once per encounter as a Bonus Action, unleash a draconic yowl or feigned cower that grants all allies within 10ft Advantage on attacks until your next turn.",
            "Flaw - Small Frame & Tunnel Eyes: Base carrying capacity STR x 12 lbs; suffers -1 on visual Perception checks in glaring open-sky noon sunlight."
        ],
        "enclave_zones": [
            "Oxford Furnace Deep Adits (Warren Co, NJ)",
            "Pohatcong Labyrinth Ventilation Shafts (NJ)",
            "Lehigh Tunnel Bore (PA)",
            "Watchung Pahaquarry Copper Mines (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 4,
            "asf_mod_pct": -5,
            "divine_heal_efficiency_pct": 100,
            "favored_graft_type": "Draconic Scale, Venom & Trap-Rigging Grafts",
            "dissonance_rule": "Wyrm-Scale Sheath and Draconic grafts resonate with latent dragon blood (-5 Strain and +1d6 elemental breath)."
        }
    },
    "dwemer_scion": {
        "name": "Dwemer Alloy-Scion / Deep-Logic Automaton",
        "genre": "The Elder Scrolls (Dwemer) / Tonal MageTech",
        "desc": "Awakened tonal-brass constructs and deep-elf descendants forged inside the monumental 300-inch Cornish steam-engine house of Friedensville, Scranton's Steamtown roundhouse, and the Phoenixville ironworks. They manipulate reality through acoustic Tonal Architecture and pressurized steam.",
        "stat_mods": {"INT": 3, "CON": 3, "STR": 1, "DEX": -1, "WIS": 1, "CHA": -2},
        "size_category": "Medium",
        "base_weight_lbs": 285.0,
        "base_height_in": 68.0,
        "height_range_in": [60.0, 76.0],
        "weight_range_lbs": [210.0, 380.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Tonal Architecture Resonance: Once per encounter, strike a brass resonator to emit a 15ft tonal chord that deals 2d8 thunder/force damage, shatters brittle locks/wards, and grants +2 AC for 2 rounds.",
            "Dwarven Brass Alloy Chassis: +1 Natural AC, 50% resistance to Poison and Steam/Fire damage, and gear made of brass/metal never rusts or degrades below 50% durability.",
            "Soul-Gem Dynamo Core: Regenerates +5 Flux/Heat per turn when standing near active machinery, steam vents, or leyline conduits.",
            "Flaw - Tonal Feedback Vulnerability: If struck by a critical Sonic/Thunder or EMP attack, suffers [Harmonic Desync] (-2 DEX and -10ft speed for 1 round)."
        ],
        "enclave_zones": [
            "Friedensville 'The President' Engine House (PA)",
            "Scranton Steamtown Roundhouse (PA)",
            "Phoenixville Foundry Ruins (PA)",
            "Washington Borough Cornish Organ-Works (NJ)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 18,
            "asf_mod_pct": 0,
            "divine_heal_efficiency_pct": 65,
            "favored_graft_type": "Dwemer Steam-Piston, Tonal & Golem Grafts",
            "dissonance_rule": "+18 Max Strain for Golem and Steam-Tech grafts with 0% ASF; Divine healing is reduced to 65% efficiency (use Field Smithing/Triage repairs)."
        }
    },
    "eladrin_fey": {
        "name": "Eladrin Season-Shifter",
        "genre": "D&D 5E Feywild",
        "desc": "High-fey elves whose hair, eyes, and elemental aura shift across the four seasons (Autumn, Winter, Spring, Summer) in sync with the Fractured Overlay's Chrono-Atmosphere. They hold court in the autumnal gorges of the Poconos, Sunfish Pond, and Ringwood Manor.",
        "stat_mods": {"DEX": 2, "CHA": 3, "INT": 1, "STR": -1, "CON": 0, "WIS": 0},
        "size_category": "Medium",
        "base_weight_lbs": 135.0,
        "base_height_in": 71.0,
        "height_range_in": [62.0, 78.0],
        "weight_range_lbs": [95.0, 175.0],
        "space_ft": 5.0,
        "reach_ft": 5.0,
        "racial_abilities": [
            "Fey Step (Seasonal Teleport): Once per combat encounter as a Bonus Action, teleport up to 30ft and trigger your active Season rider: [Autumn] (Charm 2 foes, DC 15 WIS), [Winter] (Frighten 1 foe), [Spring] (Teleport an ally instead), or [Summer] (Deal +2d6 fire damage to adjacent foes).",
            "Seasonal Attunement: At the end of every rest (or when weather changes), shift your Season to gain 25% resistance to that season's element (Fire, Cold, Lightning, or Psychic).",
            "Fey Ancestry: Advantage on saving throws against being Charmed, and magic cannot put you to sleep.",
            "Flaw - Mercurial Mood & Cold-Iron Bane: Suffers +20% damage from industrial cold-iron/steel traps and -2 on CON saves inside sterile dead-magic bunkers."
        ],
        "enclave_zones": [
            "Sunfish Pond Glacial Kettle (Worthington Forest, NJ)",
            "Ringwood Manor & Skylands Gardens (NJ)",
            "Bushkill & Promised Land Fey-Glades (PA)",
            "Bowman's Hill Wildflower Preserve (PA)"
        ],
        "graft_interaction": {
            "strain_cap_mod": 0,
            "asf_mod_pct": -15,
            "divine_heal_efficiency_pct": 110,
            "favored_graft_type": "Fey, Elemental & Sylvan Bio-Grafts",
            "dissonance_rule": "Elemental and Botanical grafts shift damage types to match your active Season; heavy iron Golem grafts lock Fey Step distance to 15ft."
        }
    }
}


# ==============================================================================
# HELPER FUNCTIONS FOR V2 PROGRESSION, EVOLUTION, MILESTONES & LINEAGES
# ==============================================================================

def normalize_extended_class_key(class_str: str) -> str:
    """Maps class titles, legacy aliases, or subclass names to the 8 canonical core keys."""
    if not class_str or not isinstance(class_str, str):
        return "pathless"
    c_low = class_str.strip().lower()
    if c_low in ("warrior", "mage", "cleric", "thief", "ranger", "engineer", "psion", "pathless"):
        return c_low
    alias_map = {
        "vanguard": "warrior",
        "magi_saboteur": "engineer",
        "aether_slinger": "mage",
        "wilderness_ranger": "ranger"
    }
    if c_low in alias_map:
        return alias_map[c_low]

    # Check if it matches any Tier 2 or Tier 3 evolution title
    for core_k, tree in CLASS_EVOLUTION_TREES.items():
        for tier_k in ("tier_2", "tier_3"):
            for sub_k, sub_data in tree.get(tier_k, {}).items():
                if c_low == sub_k or c_low == sub_data.get("title", "").lower():
                    return core_k
                if any(c_low == al.lower() for al in sub_data.get("aliases", [])):
                    return core_k

    if "warrior" in c_low or "vanguard" in c_low or "juggernaut" in c_low or "berserker" in c_low:
        return "warrior"
    if "cleric" in c_low or "templar" in c_low or "inquisitor" in c_low or "prelate" in c_low:
        return "cleric"
    if "thief" in c_low or "rogue" in c_low or "infiltrator" in c_low or "assassin" in c_low or "stalker" in c_low:
        return "thief"
    if "ranger" in c_low or "hunter" in c_low or "marksman" in c_low or "sniper" in c_low:
        return "ranger"
    if "engineer" in c_low or "artificer" in c_low or "saboteur" in c_low or "machinist" in c_low:
        return "engineer"
    if "psion" in c_low or "phrenic" in c_low or "mentalist" in c_low or "telekinetic" in c_low:
        return "psion"
    if "mage" in c_low or "slinger" in c_low or "arcanist" in c_low or "chronomancer" in c_low:
        return "mage"
    return "pathless"


def get_class_feats_by_level(class_key: str, level: int) -> list:
    """Returns the feat options for a specific class and milestone level (1, 3, 6, 10, 15, 20)."""
    tree = EXTENDED_CLASS_FEATS_TREE.get(
        class_key,
        EXTENDED_CLASS_FEATS_TREE.get(normalize_extended_class_key(class_key), EXTENDED_CLASS_FEATS_TREE["pathless"])
    )
    return copy.deepcopy(tree.get(f"level_{int(level)}", []))


def get_evolution_options(class_key: str, tier: int = 2) -> list[dict]:
    """Returns the 3 modular subclass evolution packages for a class at Tier 2 (Lv 20-30) or Tier 3 (Lv 30-40)."""
    norm_k = normalize_extended_class_key(class_key)
    evo_tree = CLASS_EVOLUTION_TREES.get(norm_k, CLASS_EVOLUTION_TREES["pathless"])
    tier_key = "tier_3" if int(tier) == 3 else "tier_2"
    return [copy.deepcopy(v) for v in evo_tree.get(tier_key, {}).values()]


def check_option2_evolution_eligibility(player: dict) -> dict:
    """
    Evaluates Option 2 Cadence Evolution Eligibility:
    - Tier 2 Paragon (Lv 20-30): Level >= 20, Sector 1 Boss defeated, 1+ Skill at >= 100 Mastery
    - Tier 3 Sovereign (Lv 30-40): Level >= 30, Regional Spire Boss defeated, 1+ Skill at >= 350 Mastery
    """
    lvl = int(player.get("level", 1))
    skills = player.get("skills", {})
    bosses = player.get("bosses_defeated", [])
    if isinstance(bosses, str):
        bosses = [bosses]

    max_mastery = 0
    top_skill = None
    if isinstance(skills, dict):
        for s_name, s_data in skills.items():
            m = s_data.get("mastery", 0) if isinstance(s_data, dict) else (int(s_data) if isinstance(s_data, (int, float)) else 0)
            if m > max_mastery:
                max_mastery = m
                top_skill = s_name

    sector_boss_down = any("sector 1" in str(b).lower() or "gilded" in str(b).lower() or "spire" in str(b).lower() for b in bosses) or player.get("sector_boss_defeated", False)
    regional_boss_down = any("regional" in str(b).lower() or "sector 5" in str(b).lower() or "vulcan" in str(b).lower() for b in bosses) or player.get("regional_boss_defeated", False)

    current_tier = int(player.get("class_tier", 1))
    if current_tier == 1:
        unmet = []
        if lvl < 20:
            unmet.append(f"Level Requirement Unmet: Level {lvl} / 20")
        if not sector_boss_down:
            unmet.append("Sector 1 Spire Boss Not Yet Defeated")
        if max_mastery < 100:
            unmet.append(f"Skill Mastery Unmet: Highest Mastery {max_mastery} / 100")
        return {
            "eligible": len(unmet) == 0,
            "target_tier": 2,
            "current_tier": 1,
            "unmet_conditions": unmet,
            "top_skill": top_skill,
            "top_mastery": max_mastery
        }
    elif current_tier == 2:
        unmet = []
        if lvl < 30:
            unmet.append(f"Level Requirement Unmet: Level {lvl} / 30")
        if not regional_boss_down:
            unmet.append("Regional Spire Boss Not Yet Defeated")
        if max_mastery < 350:
            unmet.append(f"Skill Mastery Unmet: Highest Mastery {max_mastery} / 350")
        return {
            "eligible": len(unmet) == 0,
            "target_tier": 3,
            "current_tier": 2,
            "unmet_conditions": unmet,
            "top_skill": top_skill,
            "top_mastery": max_mastery
        }
    return {
        "eligible": False,
        "target_tier": current_tier,
        "current_tier": current_tier,
        "unmet_conditions": [],
        "top_skill": top_skill,
        "top_mastery": max_mastery
    }


def get_extended_skill_milestone(skill_name: str, threshold: int | str) -> dict | None:
    """Retrieves a milestone dict from EXTENDED_SKILL_MILESTONES supporting int or str threshold."""
    if skill_name in EXTENDED_SKILL_MILESTONES:
        return copy.deepcopy(EXTENDED_SKILL_MILESTONES[skill_name].get(str(threshold)))
    s_low = str(skill_name).strip().lower()
    for k, v in EXTENDED_SKILL_MILESTONES.items():
        if k.lower() == s_low or s_low in k.lower():
            return copy.deepcopy(v.get(str(threshold)))
    return None


def get_lineage_profile(lineage_key_or_name: str) -> dict | None:
    """Retrieves a full racial lineage entry by key or display name."""
    if not lineage_key_or_name:
        return None
    q = str(lineage_key_or_name).strip()
    if q in EXTENDED_RACIAL_LINEAGES:
        return copy.deepcopy(EXTENDED_RACIAL_LINEAGES[q])
    q_low = q.lower()
    for k, v in EXTENDED_RACIAL_LINEAGES.items():
        if k.lower() == q_low or v.get("name", "").lower() == q_low or q_low in v.get("name", "").lower():
            return copy.deepcopy(v)
    return None
