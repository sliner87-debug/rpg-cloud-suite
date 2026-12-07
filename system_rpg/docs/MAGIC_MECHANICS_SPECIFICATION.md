# MAGIC MECHANICS SPECIFICATION: EXPANDED MANA & 3-PILLAR RESERVES

**Document Version**: 1.0.0  
**Classification**: Game Systems Architecture Specification (R1)  
**Target Systems**: Baseline Vitals (Mana & Symbiotic Blood-MP), Arcane Aether-Geometry, Divine Covenant Grace & Zeal, Psionic Phrenic Manifestation.  
**Execution Context**: Deterministic D20 Resolution Engine, SQLite WAL State Persistence, Streamlit HUD Presentation.

---

## 1. System Overview & Design Philosophy

The System RPG magic architecture operates across two interconnected tiers:
1. **Tier 1 — Universal Vitals Reserve**:
   - **Baseline Mana (MP)**: Pure ambient mana channelled into somatic kinetic shields, weapon infusions, and metabolic recovery.
   - **Symbiotic Ormundr Blood-MP**: Symbiotic draconic blood-mana granted through Bindrune #4 (Shadow-Wyrm Ormundr), allowing zero-strain casting and emergency mana transfusion.
   - **Runic Metabolic Strain**: Heat and somatic corruption resulting from channeling high-density aether without proper grounding.
2. **Tier 2 — 3-Pillar Magic Reserves**:
   - **Arcane Aether-Geometry (`INT`)**: Governed by dielectrics, ley-capacitors, and cybernetic golem grafts. Uses **Aetheric Flux**, with risks of Arcane Spell Failure (ASF) that can be grounded through graft harmonization.
   - **Divine Covenant Grace & Zeal (`WIS/CHA`)**: Governed by sacred covenants, oaths to the Belvidere Sanctuary, and cosmic patrons. Uses **Devotion/Zeal** and **Divine Guidance Charges** to channel miraculous healing, radiant smites, and divine advantage.
   - **Psionic Phrenic Manifestation (`INT/WIS`)**: Governed by neural discipline, soulknife manifestation, and 120-ft telemetry meshes. Uses **Power Points (PP)**, binary **Psionic Focus (`Active 🧘` vs `Expended ⚠️`)**, and accumulating **Psi-Strain (0–100%)**.

All magic actions resolve deterministically with **zero cloud token consumption ($0.00 invariant)**, functioning fully offline or via local GPU inference.

---

## 2. Ability Catalog (16 Active Spendable Abilities)

```
========================================================================================
                               UNIFIED ABILITY MATRIX
========================================================================================
Traditional Pillar | Ability Key         | Cost                    | Resolution Type
-------------------|---------------------|-------------------------|--------------------
Baseline Mana      | mana_surge          | 12 MP                   | INSTANT_UTILITY
Baseline Mana      | arcane_infusion     | 10 MP                   | NEXT_TURN_BUFF
Baseline Mana      | mana_shield         | 15 MP                   | NEXT_TURN_BUFF
Baseline Mana      | blood_siphon        | 6 Ormundr Blood-MP      | INSTANT_UTILITY
-------------------|---------------------|-------------------------|--------------------
Arcane Flux        | arc_overcharge      | 15 Aetheric Flux        | NEXT_TURN_BUFF
Arcane Flux        | arc_phase_blink     | 10 Aetheric Flux        | NEXT_TURN_BUFF
Arcane Flux        | arc_discharge       | 20 Aetheric Flux        | TACTICAL_STRIKE
Arcane Flux        | arc_harmonize       | 5 Aetheric Flux         | INSTANT_UTILITY
-------------------|---------------------|-------------------------|--------------------
Divine Zeal        | div_guidance        | 1 Guidance Charge       | NEXT_TURN_BUFF
Divine Zeal        | div_smite           | 20 Devotion Zeal        | NEXT_TURN_BUFF
Divine Zeal        | div_heal_ward       | 25 Devotion Zeal        | INSTANT_UTILITY
Divine Zeal        | div_bastion         | 30 Devotion Zeal        | NEXT_TURN_BUFF
-------------------|---------------------|-------------------------|--------------------
Psionic PP/Focus   | psi_surge_focus     | Psionic Focus           | NEXT_TURN_BUFF
Psionic PP/Focus   | psi_meditate        | 3 PP (+5% Strain)       | INSTANT_UTILITY
Psionic PP/Focus   | psi_mind_thrust     | 6 PP (+10% Strain)      | TACTICAL_STRIKE
Psionic PP/Focus   | psi_collective      | 8 PP (+15% Strain)      | NEXT_TURN_BUFF
========================================================================================
```

---

## 3. Detailed Ability Specifications

### 3.1 Pillar 0: Baseline Mana & Ormundr Blood-MP

#### 1. `mana_surge` — Kinetic Conduit Overdrive
- **Pillar**: `MANA`
- **Resource Cost**: `12 MP` (`resources.mp_current >= 12`)
- **Execution Type**: `INSTANT_UTILITY`
- **Resource Deductions**: `resources.mp_current -= 12`
- **State Shifts**:
  - Restores `+25 Stamina` (`resources.sta_current = min(sta_max, sta_current + 25)`)
  - Purges `-3% Metabolic Strain` (`resources.metabolic_strain_pct = max(0, metabolic_strain_pct - 3)`)
- **Combat Buffs**: None (Instant field utility)
- **Telemetry Tag**: `Mana Surge (+25 STA, -3% Strain)`

#### 2. `arcane_infusion` — Somatic Weapon Infusion
- **Pillar**: `MANA`
- **Resource Cost**: `10 MP` (`resources.mp_current >= 10`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `resources.mp_current -= 10`
- **State Shifts**: None
- **Combat Buffs**:
  - `roll_bonus`: `+2`
  - `damage_bonus`: `1d6 Force`
- **Telemetry Tag**: `Arcane Infusion (+2 Roll, +1d6 Force Dmg)`

#### 3. `mana_shield` — Aetheric Force Ward
- **Pillar**: `MANA`
- **Resource Cost**: `15 MP` (`resources.mp_current >= 15`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `resources.mp_current -= 15`
- **State Shifts**: None
- **Combat Buffs**:
  - `dt_bonus`: `+4` (Personal kinetic barrier absorbing up to 4 incoming physical/energy damage)
- **Telemetry Tag**: `Mana Shield Ward (+4 DT)`

#### 4. `blood_siphon` — Ormundr Symbiotic Transfusion
- **Pillar**: `MANA`
- **Resource Cost**: `6 Ormundr Blood-MP` (`resources.ormundr_blood_mp_current >= 6`)
- **Execution Type**: `INSTANT_UTILITY`
- **Resource Deductions**: `resources.ormundr_blood_mp_current -= 6`
- **State Shifts**:
  - Restores `+10 regular MP` (`resources.mp_current = min(mp_max, mp_current + 10)`)
  - Generates `0% Metabolic Strain` (Bindrune #4 zero-strain invariant)
- **Combat Buffs**: None (Instant field utility)
- **Telemetry Tag**: `Ormundr Blood-Siphon (+10 MP)`

---

### 3.2 Pillar 1: Arcane Aether-Geometry (`INT`)

#### 5. `arc_overcharge` — Overcharge Singularity
- **Pillar**: `ARCANE`
- **Resource Cost**: `15 Aetheric Flux` (`arcane.aetheric_flux_current >= 15`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `arcane.aetheric_flux_current -= 15`
- **State Shifts**: None
- **Combat Buffs**:
  - `roll_bonus`: `+3`
  - `damage_bonus`: `1d8 Force`
  - `forking_pct`: `35%` (Mana-Forking chance to duplicate strike onto secondary hostile)
- **Telemetry Tag**: `Arcane Overcharge Singularity (+3 Roll, +1d8 Force Dmg, 35% Forking)`

#### 6. `arc_phase_blink` — Phase-Blink Refraction
- **Pillar**: `ARCANE`
- **Resource Cost**: `10 Aetheric Flux` (`arcane.aetheric_flux_current >= 10`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `arcane.aetheric_flux_current -= 10`
- **State Shifts**: None
- **Combat Buffs**:
  - `ac_bonus`: `+4 AC` (Defensive reaction, micro-blinking through incoming attack trajectories)
- **Telemetry Tag**: `Phase-Blink Refraction Armed (+4 AC)`

#### 7. `arc_discharge` — Ley-Capacitor Tactical Discharge
- **Pillar**: `ARCANE`
- **Resource Cost**: `20 Aetheric Flux` (`arcane.aetheric_flux_current >= 20`)
- **Execution Type**: `TACTICAL_STRIKE`
- **Resource Deductions**: `arcane.aetheric_flux_current -= 20`
- **State Shifts**: None
- **Direct Combat Resolution**:
  - Deals `15 Force Damage` directly to primary active hostile in `world_state.enemy_subagents`.
  - Shreds `4 Enemy Armor DT` permanently (`enemy.dt = max(0, enemy.dt - 4)`).
  - Deactivates enemy if remaining HP reaches 0.
- **Combat Buffs**: Queued as tactical strike record with `dt_shred: 4`.
- **Telemetry Tag**: `Ley-Capacitor Discharge (-4 Enemy DT, 15 Force Dmg)`

#### 8. `arc_harmonize` — Golem Graft Harmonization
- **Pillar**: `ARCANE`
- **Resource Cost**: `5 Aetheric Flux` (`arcane.aetheric_flux_current >= 5`)
- **Execution Type**: `INSTANT_UTILITY`
- **Resource Deductions**: `arcane.aetheric_flux_current -= 5`
- **State Shifts**:
  - Purges `-15% Arcane Spell Failure` (`arcane.asf_pct = max(0, asf_pct - 15)`)
  - Purges `-5% Metabolic Strain` (`resources.metabolic_strain_pct = max(0, metabolic_strain_pct - 5)`)
- **Combat Buffs**: None (Instant field utility)
- **Telemetry Tag**: `Graft Harmonization (-15% ASF, -5% Strain)`

---

### 3.3 Pillar 2: Divine Covenant Grace & Zeal (`WIS/CHA`)

#### 9. `div_guidance` — Invoke Covenant Guidance
- **Pillar**: `DIVINE`
- **Resource Cost**: `1 Divine Guidance Charge` (`divine.divine_guidance_charges >= 1`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `divine.divine_guidance_charges -= 1`
- **State Shifts**: None
- **Combat Buffs**:
  - `roll_bonus`: `+3`
  - `min_d20`: `15` (Clairvoyance Lock: d20 roll cannot roll below 15; converts failure into guaranteed success)
- **Telemetry Tag**: `Covenant Guidance Active (Min d20=15, +3 Roll)`

#### 10. `div_smite` — Righteous Zealot Smite
- **Pillar**: `DIVINE`
- **Resource Cost**: `20 Devotion/Zeal` (`divine.devotion_zeal_current >= 20`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `divine.devotion_zeal_current -= 20`
- **State Shifts**: None
- **Combat Buffs**:
  - `roll_bonus`: `+2`
  - `damage_bonus`: `1d10 Radiant`
  - `dt_shred`: `2` (Bypasses/shreds 2 DT; doubled against Glitch/Aberrations)
- **Telemetry Tag**: `Righteous Zealot Smite (+2 Roll, +1d10 Radiant Dmg, -2 DT)`

#### 11. `div_heal_ward` — Sanctified Ward & Grace
- **Pillar**: `DIVINE`
- **Resource Cost**: `25 Devotion/Zeal` (`divine.devotion_zeal_current >= 25`)
- **Execution Type**: `INSTANT_UTILITY`
- **Resource Deductions**: `divine.devotion_zeal_current -= 25`
- **State Shifts**:
  - Restores `+18 HP` (`resources.hp_current = min(hp_max, hp_current + 18)`)
  - Purges `-5% Metabolic Strain` (`resources.metabolic_strain_pct = max(0, metabolic_strain_pct - 5)`)
  - Cleanses 1 minor injury if present in `character["injuries"]`
- **Combat Buffs**: None (Instant field utility)
- **Telemetry Tag**: `Sanctified Ward & Grace (+18 HP, -5% Strain)`

#### 12. `div_bastion` — Sanctuary Oath Bastion
- **Pillar**: `DIVINE`
- **Resource Cost**: `30 Devotion/Zeal` (`divine.devotion_zeal_current >= 30`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: `divine.devotion_zeal_current -= 30`
- **State Shifts**: None
- **Combat Buffs**:
  - `party_ac_bonus`: `+3 AC/DT` aura to player character and all squad members for the next turn
- **Telemetry Tag**: `Sanctuary Oath Bastion (+3 Squad DT Aura)`

---

### 3.4 Pillar 3: Psionic Phrenic Manifestation (`INT/WIS`)

#### 13. `psi_surge_focus` — Expend Psionic Focus
- **Pillar**: `PSIONIC`
- **Resource Cost**: `Requires Focus` (`psionic.psionic_focus_active == True`)
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**: None (No PP cost)
- **State Shifts**:
  - `psionic.psionic_focus_active = False`
- **Combat Buffs**:
  - `roll_bonus`: `+4`
  - `max_damage`: `True` (Maximizes damage die rolls on next strike or guarantees save success)
- **Telemetry Tag**: `Psionic Focus Expended (+4 Roll, Max Damage Surge)`

#### 14. `psi_meditate` — Phrenic Meditation
- **Pillar**: `PSIONIC`
- **Resource Cost**: `3 Power Points` (`psionic.power_points_current >= 3`), adds `+5% Psi-Strain`
- **Constraint**: Usable only when `psionic.psionic_focus_active == False` (unless Karrick override active)
- **Execution Type**: `INSTANT_UTILITY`
- **Resource Deductions**:
  - `psionic.power_points_current -= 3`
  - `psionic.psi_strain_pct = min(100, psi_strain_pct + 5)`
- **State Shifts**:
  - `psionic.psionic_focus_active = True`
- **Combat Buffs**: None (Instant field utility)
- **Telemetry Tag**: `Phrenic Meditation (Focus Re-centered 🧘)`

#### 15. `psi_mind_thrust` — Mind Thrust Concussion
- **Pillar**: `PSIONIC`
- **Resource Cost**: `6 Power Points` (`psionic.power_points_current >= 6`), adds `+10% Psi-Strain`
- **Execution Type**: `TACTICAL_STRIKE`
- **Resource Deductions**:
  - `psionic.power_points_current -= 6`
  - `psionic.psi_strain_pct = min(100, psi_strain_pct + 10)`
- **State Shifts**: None
- **Direct Combat Resolution**:
  - Deals `14 Psychic Damage` directly to primary active hostile in `world_state.enemy_subagents`.
  - Completely bypasses enemy armor DT (psionic mind blast ignores kinetic plating).
  - Deactivates enemy if remaining HP reaches 0.
- **Combat Buffs**: Queued as tactical strike record with `bypasses_dt: True`.
- **Telemetry Tag**: `Mind Thrust Concussion (14 Psychic Dmg Bypassing DT)`

#### 16. `psi_collective` — Collective Mesh Telemetry
- **Pillar**: `PSIONIC`
- **Resource Cost**: `8 Power Points` (`psionic.power_points_current >= 8`), adds `+15% Psi-Strain`
- **Execution Type**: `NEXT_TURN_BUFF`
- **Resource Deductions**:
  - `psionic.power_points_current -= 8`
  - `psionic.psi_strain_pct = min(100, psi_strain_pct + 15)`
- **State Shifts**: None
- **Combat Buffs**:
  - `squad_roll_bonus`: `+2` to all actions taken by player and linked squad allies (`Ormundr`, `Julian Karrick`, `Officer Miller`, `Maya Lin`, `Ren Sasaki`)
  - `roll_bonus`: `+2`
- **Telemetry Tag**: `Collective Mesh Telemetry (+2 Squad Rolls)`

---

## 4. Priority #2 System Override: Karrick Mode Semantics

Under `karrick_override=True`:
1. **Resource Bypass**: All resource cost requirements (MP, Blood-MP, Flux, Zeal, Guidance Charges, PP, Focus) are completely waived.
2. **Constraint Bypass**: Even if Psionic Focus is already active, `psi_meditate` succeeds; even if Focus is expended, `psi_surge_focus` succeeds.
3. **State Preservation**: Resource pools are not depleted; strain is not accumulated.
4. **Guaranteed Execution**: All deterministic roll bonuses, healing, DT shred, and tactical strikes apply with 100% certainty.

---

## 5. UI Integration & Combat Turn Lifecycle

1. **Sidebar Activation**:
   - The player selects and activates abilities via dedicated buttons in the Streamlit HUD (`app.py`).
   - If resources are insufficient, buttons are set to `disabled=True` (with full tooltip explanation).
   - If Karrick override is toggled, all buttons become unconditionally active.
2. **Immediate Feedback & State Commit**:
   - Activating an ability invokes `execute_unified_magic_ability(...)`.
   - Vitals and reserves are updated in-memory.
   - `save_campaign_state(...)` writes mutated dictionaries to SQLite WAL.
   - `st.toast(...)` renders immediate sensory feedback.
   - `st.rerun()` refreshes all progress bars, meters, and button states.
3. **Combat Buff Queuing & Turn Resolution**:
   - Next-turn buffs are queued into `character["active_magic_buffs"]`.
   - The HUD sidebar displays an active banner: `✨ Armed Combat Buffs for Next Turn: [...]`.
   - On the player's next action turn, `roll_kernel_telemetry(...)` calls `resolve_unified_magic_action(...)`.
   - All primed buffs are drained, their `roll_bonus` and `dt_shred_bonus` are summed into the d20 roll and DT penetration math, their telemetry lines are prepended to the combat log, and one-time buffs are cleanly flushed.
