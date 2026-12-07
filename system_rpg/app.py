"""
🗡️ [fractured-cardinal-host] — Dedicated Webserver & Multi-AI Switch Edition
GUI styled after Fractured Reality (SAO Sandbox v2) for Sector-07882 (Washington, NJ).
Powered by GCP Webserver `fractured-cardinal-host` (Dedicated IP: 136.117.249.130, NVIDIA L4 24GB VRAM GPU,
65,536 Context Window KoboldCpp) + Gemini 3.8 Flash / 4.0 Argon Multi-AI Switch.
"""

from datetime import datetime
import json
import os
import re
import time
from typing import Any, Dict, List, Optional

import streamlit as st

from backend.ai_router import (
    AVAILABLE_GEMINI_IMAGE_MODELS,
    AVAILABLE_GEMINI_TEXT_MODELS,
    WEBSERVER_L4_GGUF_CATALOG,
    execute_master_turn_resolution,
    generate_tactical_scene_image,
    resolve_api_key,
    resolve_system_query,
    stage_squad_subagent_intents,
    switch_webserver_l4_model,
)
from backend.detangling_event_engine import (
    AVAILABLE_BASE_CLASSES,
    STANDARD_BASE_CLASSES,
    BASE_CLASS_ARCHETYPES,
    PAST_LIVES_CATALOG,
    PREPARATION_ACTIVITIES,
    PROTOCOL_PHASES,
    WAVE_TEMPLATES,
    advance_event_timer,
    execute_character_detangling_reset,
    execute_character_gear_refit,
    execute_detangling_wave_and_persist,
    execute_fort_preparation_activity,
    execute_malakor_qte_finisher,
    get_fort_wave_assault_state,
    get_prep_countdown_status,
    is_artifact_gear,
    select_unrestricted_base_class,
    select_past_life,
    spawn_event_wave,
    spawn_malakor_boss,
    trigger_worldwide_detangling_wave,
)
from backend.compendium_bridge import (
    get_slow_drip_status,
    unlock_slow_drip_entry,
)
from backend.context_engine import (
    compile_master_turn_prompt,
    estimate_tokens,
    load_worldbook,
    save_worldbook,
)
from backend.database import (
    DEFAULT_AI_CONFIG,
    DEFAULT_CONTEXT_CONFIG,
    attach_image_to_latest_turn,
    create_new_campaign,
    create_snapshot,
    get_db_path,
    init_database,
    list_campaigns,
    list_json_backups,
    list_snapshots,
    load_campaign_bundle,
    load_preemption_sentinel,
    load_setting,
    register_shutdown_checkpoint_handlers,
    repair_erroneous_query_damage,
    reset_campaign_to_canonical_seed,
    restore_snapshot,
    rewind_turns_to_index,
    save_campaign_state,
    save_preemption_sentinel,
    save_setting,
    update_turn_log_entry,
)
from backend.hardware_monitor import (
    check_l4_gpu_airgap_interlock,
    get_hardware_telemetry,
    purge_memory_and_checkpoint_wal,
)
from backend.mechanics_engine import (
    ATTRIBUTE_KEYS,
    UNLOCKABLE_SYSTEM_SKILLS_CATALOG,
    apply_telemetry_deltas_to_character,
    compute_attribute_modifier,
    compute_viewer_rating_perks,
    ensure_character_combat_ledgers,
    format_system_hud_block,
    is_system_query,
    load_universal_skill_tag_matrix,
    lookup_canonical_skill_details,
    resolve_enemy_combat_and_cooldowns,
    roll_kernel_telemetry,
)
from backend.progression_and_citadel_engine import (
    HOSTILE_SABOTAGE_CATALOG,
    PAID_ASSISTANCE_CATALOG,
    SYNDICATE_DEFENSE_COUNTERMEASURES,
    auto_decrypt_pending_loot_boxes,
    buy_syndicate_countermeasure,
    ensure_citadel_and_progression_state,
    evaluate_turn_achievements,
    generate_off_scenario_subagent_cutaway,
    intervene_in_off_scenario_plot,
    open_sponsor_loot_box,
    run_offscreen_garrison_and_viewer_tick,
    trigger_specific_audience_intervention,
    upgrade_citadel_facility,
)
from backend.seed_data import ELDER_FUTHARK_REGISTRY
from backend.subagent_spawner import (
    auto_extract_and_spawn_dynamic_subagents,
    ensure_enemy_and_director_state,
    spawn_custom_individual_subagent,
    stage_enemy_and_director_intents,
    stage_viewer_and_sponsor_intents,
)
from backend.tri_system_engine import (
    COMPETING_SYSTEMS_CATALOG,
    EXECUTION_PROTOCOLS,
    ensure_tri_system_state,
)
from backend.unified_world_engine import (
    ATMOSPHERIC_CONDITIONS,
    BASE_MATERIAL_TIERS,
    CITADEL_OPERATIONS,
    COSMIC_SPONSOR_BOUNTIES_CATALOG,
    DYNAMIC_CROWD_POLL_TEMPLATES,
    MAGIC_ENCHANTING_OVERLAYS,
    MASTERY_MILESTONE_THRESHOLDS,
    SHAPESHIFTING_FORMS,
    STAGGER_FINISHER_CATALOG,
    TACTICAL_ACTION_CATALOG,
    UNIFIED_MAGIC_ABILITY_CATALOG,
    UNIFIED_MAGIC_TRADITIONS,
    WORKING_SYSTEM_NAME,
    advance_continuous_skill_mastery,
    advance_weather,
    apply_karrick_override_pre_turn,
    apply_unified_boss_break_and_phases,
    cast_crowd_vote,
    craft_and_enchant_unified_item,
    detect_karrick_system_override,
    dispatch_autonomous_off_scenario_tick,
    dispatch_citadel_operation,
    ensure_sponsor_bounties_and_polls,
    ensure_unified_magic_ledgers,
    evaluate_dynamic_tri_system_battlefield_modifiers,
    evaluate_turn_sponsor_bounties,
    evaluate_unified_companion_and_physics_hooks,
    execute_boss_stagger_finisher_and_la_relic,
    execute_unified_magic_ability,
    fuse_unified_skills_or_spells,
    generate_party_banter,
    get_current_weather,
    harvest_all_defeated_hostiles,
    manual_equip_item,
    manual_unequip_item,
    resolve_three_action_economy,
    set_character_shapeshift_form,
    write_sanitized_visible_room_snapshot,
)
from backend.map_engine import (
    LAYERS,
    SECTORS,
    WAYPOINT_LANDMARKS,
    calculate_gis_gradient_and_ap,
    render_sector_layer,
    render_tactical_radar_svg,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="[System RPG: The Third System]",
    page_icon="🗡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- FRACTURED REALITY + CARDINAL SYSTEM WAR STYLING ---
st.markdown(
    """
    <style>
    .block-container { padding-top: 1.0rem; padding-bottom: 2.2rem; max-width: 1460px; }
    .csw-banner {
        background: linear-gradient(135deg, #0b1120 0%, #172036 55%, #1e1b4b 100%);
        border: 1px solid #f59e0b;
        border-left: 6px solid #f59e0b;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 12px;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.45);
    }
    .vn-stage-card {
        background: linear-gradient(180deg, rgba(15,23,42,0.95) 0%, rgba(30,41,59,0.92) 100%);
        border: 1px solid #334155;
        border-top: 3px solid #38bdf8;
        border-radius: 9px;
        padding: 10px;
        text-align: center;
        min-height: 125px;
    }
    .vn-stage-card-boss {
        background: linear-gradient(180deg, rgba(38,12,18,0.95) 0%, rgba(69,10,10,0.92) 100%);
        border: 1px solid #ef4444;
        border-top: 3px solid #f59e0b;
        border-radius: 9px;
        padding: 10px;
        text-align: center;
        min-height: 125px;
    }
    .announcer-callout {
        background: linear-gradient(90deg, rgba(69,26,3,0.78) 0%, rgba(30,27,75,0.78) 100%);
        border-left: 4px solid #f59e0b;
        border-radius: 7px;
        padding: 10px 14px;
        margin: 8px 0;
        color: #fef3c7;
        font-family: 'Segoe UI', sans-serif;
    }
    .hud-code-box {
        background-color: #090d16;
        border: 1px solid #1e293b;
        border-left: 4px solid #10b981;
        border-radius: 6px;
        padding: 10px 12px;
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 0.85rem;
        color: #a7f3d0;
        white-space: pre-wrap;
        margin-top: 8px;
    }
    .threat-alert {
        background: rgba(127, 29, 29, 0.35);
        border: 1px solid #ef4444;
        border-left: 5px solid #ef4444;
        border-radius: 7px;
        padding: 9px 13px;
        color: #fecaca;
        font-size: 0.92rem;
        margin-bottom: 10px;
    }
    .vn-banter-bubble {
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(56, 189, 248, 0.4);
        border-radius: 6px;
        padding: 5px 8px;
        font-size: 0.72rem;
        color: #e2e8f0;
        font-style: italic;
        margin-top: 6px;
        line-height: 1.25;
        min-height: 48px;
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
    }
    @media (max-width: 768px) {
        .block-container { padding-left: 0.5rem; padding-right: 0.5rem; }
        .stTabs [data-baseweb="tab-list"] { gap: 4px; flex-wrap: wrap; }
        .stTabs [data-baseweb="tab"] { font-size: 0.78rem; padding: 6px 10px; }
        .vn-stage-card, .vn-stage-card-boss { min-height: auto; margin-bottom: 8px; }
    }
    @media (max-width: 768px) {
        .block-container { padding-left: 0.5rem; padding-right: 0.5rem; }
        .stTabs [data-baseweb="tab-list"] { gap: 4px; flex-wrap: wrap; }
        .stTabs [data-baseweb="tab"] { font-size: 0.78rem; padding: 6px 10px; }
        .vn-stage-card, .vn-stage-card-boss { min-height: auto; margin-bottom: 8px; }
    /* --- WORLDWIDE DETANGLING WAVE HUD & COUNTDOWN STYLING --- */
    .detangling-banner {
        background: linear-gradient(135deg, #130a24 0%, #261042 50%, #0b1120 100%);
        border: 1px solid #c084fc;
        border-left: 6px solid #a855f7;
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 14px;
        box-shadow: 0 4px 20px rgba(168, 85, 247, 0.28);
    }
    .detangling-clock {
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 1.85rem;
        font-weight: 800;
        color: #f59e0b;
        letter-spacing: 0.08em;
        text-shadow: 0 0 12px rgba(245, 158, 11, 0.55);
        line-height: 1.1;
    }
    .protocol-badge {
        display: inline-block;
        padding: 3px 9px;
        border-radius: 4px;
        font-size: 0.74rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }
    .protocol-alpha { background: rgba(56, 189, 248, 0.2); border: 1px solid #38bdf8; color: #38bdf8; }
    .protocol-beta  { background: rgba(245, 158, 11, 0.2); border: 1px solid #f59e0b; color: #f59e0b; }
    .protocol-gamma { background: rgba(168, 85, 247, 0.2); border: 1px solid #a855f7; color: #a855f7; }
    .protocol-delta { background: rgba(239, 68, 68, 0.2); border: 1px solid #ef4444; color: #ef4444; }
    .protocol-assault { background: rgba(220, 38, 38, 0.3); border: 1px solid #f87171; color: #fecaca; }

    .fort-defense-card {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.95) 0%, rgba(30, 41, 59, 0.92) 100%);
        border: 1px solid #38bdf8;
        border-top: 3px solid #38bdf8;
        border-radius: 8px;
        padding: 12px 14px;
        margin-bottom: 12px;
    }
    .qte-finisher-card {
        background: linear-gradient(135deg, rgba(69, 10, 10, 0.95) 0%, rgba(88, 28, 135, 0.92) 100%);
        border: 2px solid #ef4444;
        border-radius: 9px;
        padding: 14px;
        margin-bottom: 14px;
        box-shadow: 0 0 18px rgba(239, 68, 68, 0.4);
    }
    .reset-notice-card {
        background: linear-gradient(135deg, rgba(20, 24, 39, 0.95) 0%, rgba(45, 26, 75, 0.95) 100%);
        border: 1px solid #f59e0b;
        border-left: 6px solid #fbbf24;
        border-radius: 8px;
        padding: 14px;
        margin-bottom: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- DATABASE & SESSION STATE INITIALIZATION ---
init_database(BASE_DIR)
register_shutdown_checkpoint_handlers(BASE_DIR)

if "active_campaign_id" not in st.session_state:
    st.session_state.active_campaign_id = "jarl_banki_lv6_citadel"
if "last_compiled_context" not in st.session_state:
    st.session_state.last_compiled_context = None
if "last_subagent_meta" not in st.session_state:
    st.session_state.last_subagent_meta = None
if "last_subagent_intents" not in st.session_state:
    st.session_state.last_subagent_intents = []
if "turn_swipes" not in st.session_state:
    # Maps turn_id -> list of variant dicts + active index
    st.session_state.turn_swipes = {}
if "editing_turn_id" not in st.session_state:
    st.session_state.editing_turn_id = None
if "roll_attr_choice" not in st.session_state:
    st.session_state.roll_attr_choice = "AUTO"
if "roll_protocol_choice" not in st.session_state:
    st.session_state.roll_protocol_choice = "BALANCED_TRI_KERNEL"
if "tap_ormundr_blood_mp" not in st.session_state:
    st.session_state.tap_ormundr_blood_mp = True
if "dc_override_val" not in st.session_state:
    st.session_state.dc_override_val = 0
if "forced_d20_val" not in st.session_state:
    st.session_state.forced_d20_val = 0
if "auto_render_scene" not in st.session_state:
    st.session_state.auto_render_scene = False
if "last_system_query_result" not in st.session_state:
    st.session_state.last_system_query_result = None
if "system_query_history" not in st.session_state:
    st.session_state.system_query_history = []
if "detangling_modal_open" not in st.session_state:
    st.session_state.detangling_modal_open = False
if "detangling_reset_acknowledged" not in st.session_state:
    st.session_state.detangling_reset_acknowledged = False
if "last_qte_result" not in st.session_state:
    st.session_state.last_qte_result = None

ai_cfg = load_setting(BASE_DIR, "ai_config", DEFAULT_AI_CONFIG)
context_cfg = load_setting(BASE_DIR, "context_config", DEFAULT_CONTEXT_CONFIG)
worldbook = load_worldbook(BASE_DIR)
hw_telemetry = get_hardware_telemetry(BASE_DIR, get_db_path(BASE_DIR))
api_key = resolve_api_key(st.session_state.get("custom_api_key", ""))


def handle_system_query(
    query_text: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    worldbook: Dict[str, Any],
    api_key: str,
    ai_cfg: Dict[str, Any],
) -> Dict[str, Any]:
    """Resolves an out-of-character (OOC) system query without rolling dice or dealing damage."""
    res = resolve_system_query(
        query_text=query_text,
        character=character,
        world_state=world_state,
        worldbook=worldbook,
        api_key=api_key,
        ai_cfg=ai_cfg,
    )
    if res.get("attribute_allocations"):
        try:
            bundle = load_campaign_bundle(BASE_DIR, st.session_state.active_campaign_id)
            save_campaign_state(
                BASE_DIR,
                st.session_state.active_campaign_id,
                character,
                world_state,
                bundle.get("squad", []),
            )
        except Exception:
            pass
    st.session_state.last_system_query_result = res
    st.session_state.system_query_history.append(res)
    st.toast(f"📜 [System Archive] Query Resolved: {res.get('model_used')}", icon="📜")
    return res


def execute_and_commit_turn(
    action_text: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
    turns: List[Dict[str, Any]],
    campaign_id: str,
) -> None:
    """Executes the full 4-Stage [Cardinal System War] turn pipeline and persists to SQLite WAL."""
    if not action_text or not action_text.strip():
        return

    with st.spinner("🎲 Rolling Deterministic d20 Telemetry & Evaluating Tri-System Jurisdiction Clash..."):
        dc_arg = int(st.session_state.dc_override_val) if int(st.session_state.dc_override_val) > 0 else None
        d20_arg = int(st.session_state.forced_d20_val) if int(st.session_state.forced_d20_val) > 0 else None
        can_tap_blood = (
            bool(st.session_state.tap_ormundr_blood_mp)
            and int(character.get("resources", {}).get("ormundr_blood_mp_current", 0)) >= 4
        )
        world_state["selected_action_economy"] = {
            "standard": st.session_state.get("sel_std_action", "AUTO"),
            "bonus": st.session_state.get("sel_bon_action", "AUTO"),
            "movement": st.session_state.get("sel_mov_action", "AUTO"),
        }
        kernel_telemetry = roll_kernel_telemetry(
            action_text=action_text,
            character=character,
            explicit_attr=st.session_state.roll_attr_choice,
            dc_override=dc_arg,
            forced_d20=d20_arg,
            use_ormundr_blood_mp=can_tap_blood,
            protocol_key=st.session_state.roll_protocol_choice,
            world_state=world_state,
        )

        updated_world = dict(world_state)
        combat_report = resolve_enemy_combat_and_cooldowns(
            action_text=action_text,
            kernel_telemetry=kernel_telemetry,
            character=character,
            world_state=updated_world,
        )
        st.session_state.last_combat_report = combat_report
        if combat_report.get("enemies_damaged") or combat_report.get("enemies_defeated"):
            dmg_summary = " | ".join(combat_report.get("enemies_damaged", []) + [f"{d}: DEFEATED (0 HP)" for d in combat_report.get("enemies_defeated", [])])
            kernel_telemetry["enemy_combat_summary"] = dmg_summary
            kernel_telemetry["enemies_defeated"] = combat_report.get("enemies_defeated", [])
            kernel_telemetry["formatted_block"] += f"\n• Verified Combat & Familiar Damage Ledger: {dmg_summary}"
            kernel_telemetry["directive"] += f" VERIFIED POST-STRIKE HOSTILE HP LOCK: {dmg_summary}. Use these EXACT remaining HP numbers in your narrative beats and 1-Turn Threat Telegraph!"

    with st.spinner("🛡️ Staging Proximity-Filtered Vanguard, Beast & Enemy SubAgent Intents..."):
        subagent_intents, sub_meta = stage_squad_subagent_intents(
            action_text=action_text,
            squad=squad,
            active_threat=updated_world.get("active_threat", ""),
            api_key=api_key,
            ai_cfg=ai_cfg,
            world_state=updated_world,
        )
        enemy_intents = stage_enemy_and_director_intents(
            action_text=action_text,
            world_state=updated_world,
            api_key=api_key,
            ai_cfg=ai_cfg,
        )
        for e_int in enemy_intents:
            subagent_intents.append(
                {
                    "name": f"HOSTILE: {e_int.get('name')}",
                    "role": e_int.get("tier", "Enemy SubAgent"),
                    "intent": e_int.get("counter_intent", ""),
                }
            )
        viewer_and_sponsor_intents = stage_viewer_and_sponsor_intents(
            action_text=action_text,
            world_state=updated_world,
            api_key=api_key,
            ai_cfg=ai_cfg,
            character=character,
            combat_report=combat_report,
        )
        subagent_intents.extend(viewer_and_sponsor_intents)
        st.session_state.last_subagent_meta = sub_meta
        st.session_state.last_subagent_intents = subagent_intents

    with st.spinner("📚 Compiling 5-Layer Context Token Budget & Scanning 0-Token Dormant Worldbook..."):
        compiled_ctx = compile_master_turn_prompt(
            character=character,
            world_state=updated_world,
            squad=squad,
            turns=turns,
            kernel_telemetry=kernel_telemetry,
            subagent_intents=subagent_intents,
            worldbook=worldbook,
            context_cfg=context_cfg,
        )
        st.session_state.last_compiled_context = compiled_ctx

    with st.spinner("⚡ Routing Turn via Multi-AI Switch (Webserver NVIDIA L4 64K / Gemini Cloud)..."):
        resolved = execute_master_turn_resolution(
            compiled_context=compiled_ctx,
            kernel_telemetry=kernel_telemetry,
            character=character,
            world_state=updated_world,
            api_key=api_key,
            ai_cfg=ai_cfg,
        )

    # Apply deterministic + narrative deltas
    updated_char = apply_telemetry_deltas_to_character(character, resolved["deltas"])
    updated_world["active_threat"] = resolved["next_threat_telegraph"]
    updated_world["timestamp"] = datetime.now().strftime("2026-10-25 %H:%M:%S EST")
    if resolved["deltas"].get("updated_location"):
        updated_world["current_location"] = str(resolved["deltas"]["updated_location"])

    if combat_report.get("enemies_defeated"):
        st.toast(
            f"💀 Eliminated {', '.join(combat_report['enemies_defeated'])}! Harvested Cores added to Trophy Vault!",
            icon="💀",
        )
    elif combat_report.get("damage_dealt", 0) > 0 and combat_report.get("target_enemy"):
        st.toast(
            f"⚔️ Dealt -{combat_report['damage_dealt']} HP (Banki + Ormundr) to {combat_report['target_enemy']}!",
            icon="⚔️",
        )

    # Off-Screen Citadel Garrison 3-Turn Tick, Symmetrical Paid Assistance vs. Sabotage Engine, & Off-Scenario Grand Strategy Tick
    tick_report = run_offscreen_garrison_and_viewer_tick(
        action_text=action_text,
        character=updated_char,
        world_state=updated_world,
        kernel_telemetry=kernel_telemetry,
        squad=squad,
    )
    if tick_report.get("garrison_event"):
        st.toast(tick_report["garrison_event"], icon="🏰")
    if tick_report.get("sabotage_alert"):
        resolved["announcer_block"] = f"{resolved['announcer_block']}\n\n{tick_report['sabotage_alert']}"
        st.toast(tick_report["sabotage_alert"], icon="💀")
    if tick_report.get("fan_drop_alert"):
        resolved["announcer_block"] = f"{resolved['announcer_block']}\n\n{tick_report['fan_drop_alert']}"
        st.toast(tick_report["fan_drop_alert"], icon="🌟")
    if tick_report.get("resolved_plots"):
        for r_plot in tick_report["resolved_plots"]:
            resolved["announcer_block"] = f"{resolved['announcer_block']}\n\n{r_plot}"
            st.toast(r_plot, icon="🌍")

    # Item #6: Autonomous 5-Turn Off-Scenario SubAgent Scheming Dispatcher (0ms CPU, zero GPU contention)
    next_turn_idx_preview = (max([int(t.get("turn_index", 0)) for t in turns]) + 1) if turns else 1
    off_tick_res = dispatch_autonomous_off_scenario_tick(
        world_state=updated_world,
        character=updated_char,
        turn_index=next_turn_idx_preview,
        force_tick=False,
    )
    if off_tick_res.get("triggered") and off_tick_res.get("episodic_flashes"):
        for flash_msg in off_tick_res["episodic_flashes"]:
            resolved["announcer_block"] = f"{resolved['announcer_block']}\n\n{flash_msg}"
        st.toast("📡 Off-Scenario 5-Turn Episodic Radio & Galactic Wire Flash Received!", icon="📡")

    # Dynamic [NEW ACHIEVEMENT!] & Tiered Sponsor Loot Box Detector
    new_achievements = evaluate_turn_achievements(
        character=updated_char,
        world_state=updated_world,
        kernel_telemetry=kernel_telemetry,
        combat_report=combat_report,
        sabotage_triggered=bool(tick_report.get("sabotage_triggered", False)),
    )
    for ach in new_achievements:
        resolved["announcer_block"] = (
            f"{resolved['announcer_block']}\n\n🏆 **{ach['announcer_snark']}** "
            f"*(Reward: 1x {ach['reward_box']} Sponsor Box & +{ach['bc_bonus']:,} BC | Passive: {ach['passive_perk']})*"
        )
        st.toast(f"🏆 NEW ACHIEVEMENT: [{ach['title']}]! (+1 {ach['reward_box']} Sponsor Box)", icon="🏆")

    # Item #5: Dynamic Cosmic Sponsor Bounties Evaluation
    claimed_bounties = evaluate_turn_sponsor_bounties(
        character=updated_char,
        world_state=updated_world,
        kernel_telemetry=kernel_telemetry,
        combat_report=combat_report,
        action_text=action_text,
    )
    for b_item in claimed_bounties:
        resolved["announcer_block"] = (
            f"{resolved['announcer_block']}\n\n{b_item['reward_text']}"
        )
        st.toast(b_item["reward_text"], icon="🏆")

    # Autonomous Background Logistics: Decrypt and equip any pending loot boxes
    auto_loot_logs = auto_decrypt_pending_loot_boxes(updated_char, updated_world)

    # Assemble Structured Cognitive Reasoning Process ("Thinking" mode)
    thinking_process = {
        "tactical_intent": {
            "player_action": action_text.strip(),
            "target": combat_report.get("target_enemy", "Sector-07882 Frontline"),
            "damage_dealt": int(combat_report.get("damage_dealt", 0)),
            "enemies_defeated": combat_report.get("enemies_defeated", []),
            "ormundr_co_action": combat_report.get("ormundr_co_action", True),
            "tier_key": str(kernel_telemetry.get("tier_key", "CLEAN_SUCCESS")),
            "protocol": str(kernel_telemetry.get("protocol_key", "CROSS_SYSTEM_PARADOX_CLASH")),
            "stagger_break_gauge": str(combat_report.get("stagger_break_gauge", "0%")),
        },
        "tri_system_cognition": {
            "dominant_system": kernel_telemetry.get("tri_system_clash", {}).get("dominant_system", "Yggdrasil"),
            "friction_index": int(kernel_telemetry.get("tri_system_clash", {}).get("friction_index", 60)),
            "decrees": kernel_telemetry.get("tri_system_clash", {}).get("decrees", []),
        },
        "broadcast_and_audience": {
            "desk": updated_world.get("showrunner_desk_dialogue", {}),
            "recent_chat": updated_world.get("live_stream_chat", [])[-4:],
            "sabotage_pool_pct": int(updated_world.get("viewer_intervention_ledger", {}).get("hostile_sabotage_pool_pct", 0)),
            "fan_pool_pct": int(updated_world.get("viewer_intervention_ledger", {}).get("friendly_fan_pool_pct", 0)),
            "recent_intervention": tick_report.get("sabotage_alert") or tick_report.get("fan_drop_alert") or "Audience wagers accumulating.",
        },
        "autonomous_world_simulation": {
            "citadel_log": tick_report.get("garrison_event", "Citadel garrison holding perimeter and refining slag."),
            "off_scenario_flashes": off_tick_res.get("episodic_flashes", []) if off_tick_res.get("triggered") else [updated_world.get("off_scenario_intrigue_log", ["Factions maneuvering quietly."])[-1]],
            "auto_loot_decrypted": auto_loot_logs,
            "new_achievements": [a.get("title") for a in new_achievements],
            "bounties_claimed": [b.get("reward_text") for b in claimed_bounties],
        },
    }

    # Dynamically extract & spawn Individual SubAgents for any newly encountered NPCs, Tamed Beasts, or Spotlight Enemies
    spawn_report = auto_extract_and_spawn_dynamic_subagents(
        action_text=action_text,
        narrative_text=resolved["narrative_block"],
        squad=squad,
        world_state=updated_world,
        api_key=api_key,
        ai_cfg=ai_cfg,
    )
    if spawn_report["spawned_npcs"] or spawn_report["spawned_enemies"]:
        st.session_state.last_spawn_report = spawn_report

    clash_rep = kernel_telemetry.get("tri_system_clash")
    if isinstance(clash_rep, dict):
        updated_world["tri_system_state"] = {
            "jurisdiction": clash_rep["jurisdiction"],
            "dominant_system": clash_rep["dominant_system"],
            "friction_index": clash_rep["friction_index"],
            "active_clash_condition": clash_rep["active_clash_condition"],
            "last_system_decrees": clash_rep["decrees"],
        }

    hud_block = format_system_hud_block(updated_char, updated_world)

    img_path = None
    if st.session_state.auto_render_scene:
        with st.spinner("🎨 Rendering Tactical Scene Art..."):
            img_path, _ = generate_tactical_scene_image(
                resolved["narrative_block"], BASE_DIR, api_key, ai_cfg
            )

    next_turn_idx = (max([int(t.get("turn_index", 0)) for t in turns]) + 1) if turns else 1
    new_turn_entry = {
        "turn_index": next_turn_idx,
        "timestamp": updated_world["timestamp"],
        "player_action": action_text.strip(),
        "kernel_block": resolved["kernel_block"],
        "announcer_block": resolved["announcer_block"],
        "narrative_block": resolved["narrative_block"],
        "hud_block": hud_block,
        "thinking_process": thinking_process,
        "model_used": f"{resolved['model_used']} ({resolved['latency_ms']}ms)",
        "tokens_used": int(compiled_ctx["total_tokens"]),
        "image_path": img_path,
    }

    save_campaign_state(
        base_dir=BASE_DIR,
        campaign_id=campaign_id,
        character=updated_char,
        world_state=updated_world,
        squad=squad,
        new_turn=new_turn_entry,
    )


def render_sector_07882_svg_map(world_state: Dict[str, Any]) -> str:
    """Renders an interactive SVG tactical map of Sector-07882 (Washington, NJ) & Tri-System Overlay."""
    cur_loc = (world_state.get("current_location", "") + " " + world_state.get("current_zone", "")).lower()
    tri = ensure_tri_system_state(world_state)
    jur = tri.get("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22})

    nodes = [
        {"id": "Z1", "x": 110, "y": 145, "label": "Zone 1: 401 Rt 57 Dollar Tree", "sub": "Tutorial Rift / Herbalist", "kw": "dollar tree", "color": "#10b981"},
        {"id": "Z2", "x": 250, "y": 155, "label": "Zone 2: 2 Club House ShopRite", "sub": "Allied Raider Fortress", "kw": "shoprite", "color": "#38bdf8"},
        {"id": "Z3", "x": 395, "y": 125, "label": "Zone 3: 100 Belvidere Citadel", "sub": "Jarl Banki Slag-Citadel", "kw": "belvidere", "color": "#f59e0b"},
        {"id": "Z4", "x": 385, "y": 225, "label": "Zone 4: Shabbecong Culverts", "sub": "<3R0R1010> Brood Tunnels", "kw": "shabbecong", "color": "#ef4444"},
        {"id": "Z5", "x": 540, "y": 75, "label": "Zone 5: Pohatcong Ridge Relay", "sub": "Syndicate Orbital Uplink", "kw": "pohatcong", "color": "#a855f7"},
    ]

    svg_nodes = []
    for n in nodes:
        is_active = n["kw"] in cur_loc or (n["id"] == "Z3" and "belvidere" in cur_loc)
        ring = (
            f'<circle cx="{n["x"]}" cy="{n["y"]}" r="22" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="4,3"/>'
            if is_active
            else ""
        )
        svg_nodes.append(
            f'{ring}'
            f'<circle cx="{n["x"]}" cy="{n["y"]}" r="12" fill="{n["color"]}" stroke="#0f172a" stroke-width="2.5"/>'
            f'<text x="{n["x"]}" y="{n["y"] - 17}" fill="#f8fafc" font-size="11" font-weight="bold" text-anchor="middle">{n["label"]}</text>'
            f'<text x="{n["x"]}" y="{n["y"] + 27}" fill="#94a3b8" font-size="9.5" text-anchor="middle">{n["sub"]}</text>'
        )

    return f"""
    <div style="background:#090d16;border:1px solid #334155;border-radius:9px;padding:8px;">
      <svg viewBox="0 0 660 270" width="100%" height="235" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <radialGradient id="citadelGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.28"/>
            <stop offset="100%" stop-color="#090d16" stop-opacity="0.0"/>
          </radialGradient>
        </defs>
        <rect width="660" height="270" rx="8" fill="#090d16"/>
        <circle cx="395" cy="125" r="95" fill="url(#citadelGlow)"/>
        <!-- Route 57 & Route 31 Corridors -->
        <path d="M 30 150 L 250 155 L 395 125 L 630 115" stroke="#475569" stroke-width="5" fill="none"/>
        <path d="M 395 20 L 395 255" stroke="#475569" stroke-width="4" stroke-dasharray="7,4" fill="none"/>
        <path d="M 395 125 L 385 225" stroke="#ef4444" stroke-width="2.5" stroke-dasharray="4,4" fill="none"/>
        <path d="M 395 125 L 540 75" stroke="#a855f7" stroke-width="2.5" stroke-dasharray="4,4" fill="none"/>
        <text x="16" y="24" fill="#f59e0b" font-size="11.5" font-weight="bold">SECTOR-07882 GEOSPATIAL TACTICAL GRID // WASHINGTON, NJ (WARREN COUNTY)</text>
        <text x="16" y="42" fill="#38bdf8" font-size="10">Tri-System Split: Syndicate {jur.get('SYNDICATE')}% | Yggdrasil Runic {jur.get('YGGDRASIL')}% | &lt;3R0R1010&gt; Glitch {jur.get('GLITCH_3R0R')}%</text>
        {''.join(svg_nodes)}
      </svg>
    </div>
    """


# =====================================================================
# LEFT SIDEBAR: FRACTURED REALITY PLAYER HUD & SYSTEM SWITCHBOARD
# =====================================================================
campaigns_list = list_campaigns(BASE_DIR)
campaign_titles = {c["campaign_id"]: c["title"] for c in campaigns_list}
slot_options = list(campaign_titles.keys()) + ["➕ Create New Avatar"]

with st.sidebar:
    st.markdown(
        """
        <div style="background:rgba(22, 27, 34, 0.85); border:1px solid #30363d; border-radius:8px; padding:8px 10px; margin-bottom:12px;">
          <div style="font-size:10px; text-transform:uppercase; letter-spacing:0.08em; color:#8b949e; font-weight:700; margin-bottom:6px;">
            🌐 Tri-System Switchboard
          </div>
          <div style="display:flex; flex-direction:column; gap:5px;">
            <a href="javascript:void(0)" onclick="window.location.href=window.location.protocol+'//'+window.location.hostname+':80/'" style="text-decoration:none; display:flex; align-items:center; justify-content:space-between; background:#161b22; border:1px solid #30363d; border-radius:5px; padding:5px 8px; color:#58a6ff; font-size:11px; font-weight:600;">
              <span>🏠 Webpage Home Studio</span> <span style="font-size:10px; background:#21262d; color:#8b949e; padding:1px 4px; border-radius:3px;">:80</span>
            </a>
            <a href="javascript:void(0)" onclick="window.location.href=window.location.protocol+'//'+window.location.hostname+':8060/'" style="text-decoration:none; display:flex; align-items:center; justify-content:space-between; background:#161b22; border:1px solid rgba(245,158,11,0.4); border-radius:5px; padding:5px 8px; color:#f59e0b; font-size:11px; font-weight:600;">
              <span>⚡ Cardinal System War</span> <span style="font-size:10px; background:#451a03; color:#f59e0b; padding:1px 4px; border-radius:3px;">:8060</span>
            </a>
            <a href="javascript:void(0)" onclick="window.location.href=window.location.protocol+'//'+window.location.hostname+':8050/'" style="text-decoration:none; display:flex; align-items:center; justify-content:space-between; background:#161b22; border:1px solid rgba(63,185,80,0.4); border-radius:5px; padding:5px 8px; color:#3fb950; font-size:11px; font-weight:600;">
              <span>🛡️ Fractured Reality SAO</span> <span style="font-size:10px; background:#052e16; color:#3fb950; padding:1px 4px; border-radius:3px;">:8050</span>
            </a>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.title("🛡️ Player HUD")
    st.caption("🗡️ **[fractured-reality-host]** // System RPG: The Third System (:8070)")

    current_slot_idx = (
        slot_options.index(st.session_state.active_campaign_id)
        if st.session_state.active_campaign_id in slot_options
        else 0
    )
    selected_slot = st.selectbox(
        "Active Avatar / Campaign Slot",
        options=slot_options,
        index=current_slot_idx,
        format_func=lambda cid: campaign_titles.get(cid, cid),
    )

    if selected_slot != "➕ Create New Avatar" and selected_slot != st.session_state.active_campaign_id:
        st.session_state.active_campaign_id = selected_slot
        st.rerun()

# --- AVATAR CALIBRATION SCREEN (IF CREATING NEW AVATAR) ---
if selected_slot == "➕ Create New Avatar":
    st.title("🗡️ [System RPG] — Avatar Calibration")
    st.markdown(
        "Initialize a new Survivor or Sovereign Avatar inside **Sector-07882 (Washington, New Jersey)** "
        "under the three-way clash of **[Cardinal/Syndicate Broadcast]**, **[Yggdrasil Elder Futhark Root]**, and **[<Sy-ERR0R! 3R0R1010!!!!>]**."
    )
    with st.form("new_avatar_calibration_form"):
        c1, c2 = st.columns(2)
        with c1:
            new_name = st.text_input("Survivor / Avatar Designation", value="Valkyrie // \"Sovereign-07\"")
            new_archetype = st.selectbox(
                "Tri-System Awakening Archetype",
                [
                    "Runic Vanguard / Mythic Beast-Binder (Yggdrasil Root)",
                    "Broadcast Switchboard Executor (Syndicate Kernel)",
                    "Paradox Glitch-Stalker (<Sy-ERR0R! 3R0R1010!!!!> Splicer)",
                    "Heavy Ordnance & Slag-Citadel Engineer",
                ],
            )
            start_zone = st.selectbox(
                "Starting Sector-07882 Drop-Zone",
                [
                    "Zone 3 — 100 Belvidere Ave Slag-Citadel (Washington, NJ)",
                    "Zone 1 — 401 Route 57 East (Dollar Tree / CB Pet Market)",
                    "Zone 2 — 2 Club House Dr (ShopRite Fortress)",
                    "Zone 4 — Shabbecong Creek Subterranean Culverts",
                    "Zone 5 — Pohatcong Mountain Ridge Broadcast Overlook",
                ],
            )
        with c2:
            s_str = st.slider("STR (Kinetic & Heavy Melee)", 8, 18, 12)
            s_dex = st.slider("DEX (Ballistics & Reflex)", 8, 18, 14)
            s_con = st.slider("CON (Carapace Endurance)", 8, 18, 12)
            s_int = st.slider("INT (Elder Futhark Runes & Telemetry)", 8, 18, 16)
            s_wis = st.slider("WIS (Ginnungagap Instinct)", 8, 18, 11)
            s_cha = st.slider("CHA (Sponsor Wagers & Broadcast Hype)", 8, 18, 13)

        submitted_new = st.form_submit_button("⚡ Initialize Avatar in Sector-07882", type="primary")
        if submitted_new and new_name.strip():
            new_cid = f"avatar_{int(time.time())}"
            seed_base = load_campaign_bundle(BASE_DIR, "jarl_banki_lv6_citadel")
            custom_char = dict(seed_base["character"])
            custom_char["name"] = new_name.strip()
            custom_char["archetype"] = new_archetype
            custom_char["level"] = 1
            custom_char["attributes"] = {"STR": s_str, "DEX": s_dex, "CON": s_con, "INT": s_int, "WIS": s_wis, "CHA": s_cha}
            custom_world = dict(seed_base["world_state"])
            custom_world["campaign_id"] = new_cid
            custom_world["current_zone"] = start_zone
            custom_world["current_location"] = start_zone
            init_turn = dict(seed_base["turns"][0])
            init_turn["player_action"] = f"[AVATAR INITIALIZATION: {new_name.strip()} ({new_archetype}) at {start_zone}]"
            create_new_campaign(
                BASE_DIR,
                new_cid,
                f"{new_name.strip()} — {new_archetype[:28]}",
                custom_char,
                custom_world,
                seed_base["squad"],
                init_turn,
            )
            st.session_state.active_campaign_id = new_cid
            st.rerun()
    st.stop()

# Load active campaign bundle
bundle = load_campaign_bundle(BASE_DIR, st.session_state.active_campaign_id)
character = bundle["character"]
world_state = bundle["world_state"]
squad = bundle["squad"]
turns = bundle["turns"]
tri_state = ensure_tri_system_state(world_state)
world_state, squad = ensure_enemy_and_director_state(world_state, squad)
ensure_character_combat_ledgers(character)
ensure_citadel_and_progression_state(character, world_state)

# --- POPULATE LEFT SIDEBAR WITH FRACTURED REALITY HUD ---
with st.sidebar:
    res = character.get("resources", {})
    bcast = character.get("broadcast", {})
    attrs = character.get("attributes", {})

    st.subheader(f"{character.get('name', 'Jarl Banki')}")
    st.caption(f"**Lv.{character.get('level', 6)}** {character.get('archetype', '')}")
    if character.get("past_life_title"):
        st.caption(f"🕰️ **Past Life**: `{character.get('past_life_title')}`")
    st.caption(f"📍 `{world_state.get('current_location', '100 Belvidere Ave')}`")

    # TOP SIDEBAR: Worldwide Detangling Wave Event Master Switch
    with st.expander("🌌 Worldwide Detangling Wave Event Controls", expanded=(not world_state.get("event_active", False))):
        if not world_state.get("event_active"):
            st.markdown(
                "**World Event Available**: Trigger the planetary degaussing pulse to reset level bloat to Level 1, "
                "grant 3,100 XP to reach Level 5, unlock Unrestricted 7 Base Classes, and begin the 3-hour Fort preparation countdown."
            )
            if st.button("⚡ Trigger Worldwide Detangling Wave", type="primary", use_container_width=True, key="btn_trigger_event_sidebar_top"):
                rst_char, upd_ws, ev_summary = trigger_worldwide_detangling_wave(character, world_state)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, rst_char, upd_ws, squad)
                st.toast("Worldwide Detangling Wave triggered! Reseed confirmed.", icon="🌌")
                st.rerun()
        else:
            st.markdown(f"**Event Status**: `ACTIVE`\n- Phase: `{world_state.get('event_phase')}`\n- Wave: `{world_state.get('current_wave')}/5`")
            if st.button("🔄 Reset Event to Pre-Event State", use_container_width=True, key="btn_reset_event_sidebar_top"):
                world_state["event_active"] = False
                world_state["event_phase"] = "PRE_EVENT"
                world_state["prep_time_remaining_seconds"] = 0
                world_state["current_wave"] = 0
                world_state["detangling_reset_notified"] = False
                character["unrestricted_base_class_pending"] = False
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast("Detangling event state cleared.", icon="🔄")
                st.rerun()

    # MECH-6: Persistent Priority #2 {{System Override: Karrick}} Toggle
    cur_override = bool(character.get("system_override_karrick_active", False) or world_state.get("system_override_karrick_active", False))
    override_val = st.toggle("⚡ {{System Override: Karrick}}", value=cur_override, key="persistent_karrick_toggle")
    if override_val != cur_override:
        character["system_override_karrick_active"] = override_val
        world_state["system_override_karrick_active"] = override_val
        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
        st.toast(f"Priority #2 Karrick Override {'ENGAGED (Root Lock Active)' if override_val else 'DISENGAGED (Standard Rules Active)'}!", icon="⚡")
        st.rerun()

    if override_val:
        st.markdown(
            """
            <div style="background:linear-gradient(90deg, #7f1d1d, #991b1b);border:1px solid #f87171;padding:6px 10px;border-radius:6px;margin-bottom:8px;font-size:0.75rem;color:#fecaca;font-weight:bold;">
              ⚡ PRIORITY #2 KARRICK OVERRIDE ENGAGED // ALL RULES & SCENE-GATES BYPASSED
            </div>
            """,
            unsafe_allow_html=True,
        )

    hp_c, hp_m = int(res.get("hp_current", 30)), max(1, int(res.get("hp_max", 62)))
    sta_c, sta_m = int(res.get("sta_current", 152)), max(1, int(res.get("sta_max", 167)))
    mp_c, mp_m = int(res.get("mp_current", 8)), max(1, int(res.get("mp_max", 47)))
    bmp_c, bmp_m = int(res.get("ormundr_blood_mp_current", 22)), max(1, int(res.get("ormundr_blood_mp_max", 22)))
    strain_pct = int(res.get("metabolic_strain_pct", 4))

    st.progress(min(1.0, max(0.0, hp_c / hp_m)), text=f"❤️ HP: {hp_c}/{hp_m} ({round(hp_c/hp_m*100)}%)")
    st.progress(min(1.0, max(0.0, sta_c / sta_m)), text=f"⚡ Stamina: {sta_c}/{sta_m} ({round(sta_c/sta_m*100)}%)")
    st.progress(min(1.0, max(0.0, mp_c / mp_m)), text=f"💧 Mana: {mp_c}/{mp_m} ({round(mp_c/mp_m*100)}%)")
    st.progress(min(1.0, max(0.0, bmp_c / bmp_m)), text=f"🐍 Ormundr Blood-MP: {bmp_c}/{bmp_m} (0% Strain)")
    st.progress(min(1.0, max(0.0, strain_pct / 100.0)), text=f"☣️ Runic Metabolic Strain: {strain_pct}%")

    with st.expander("💧 Baseline Mana & Blood-Siphon Arts", expanded=True):
        c_m1, c_m2 = st.columns(2)
        with c_m1:
            if st.button("⚡ Mana Surge (-12 MP)", use_container_width=True, disabled=(mp_c < 12 and not override_val), key="btn_mana_surge", help="+25 STA, -3% Strain"):
                res_ab = execute_unified_magic_ability(character, "mana_surge", world_state, karrick_override=override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(res_ab["msg"], icon="⚡")
                st.rerun()
            if st.button("🛡️ Mana Shield (-15 MP)", use_container_width=True, disabled=(mp_c < 15 and not override_val), key="btn_mana_shield", help="+4 DT Ward on Next Turn"):
                res_ab = execute_unified_magic_ability(character, "mana_shield", world_state, karrick_override=override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(res_ab["msg"], icon="🛡️")
                st.rerun()
        with c_m2:
            if st.button("🗡️ Arcane Infuse (-10 MP)", use_container_width=True, disabled=(mp_c < 10 and not override_val), key="btn_arcane_infuse", help="+2 Roll, +1d6 Force Dmg"):
                res_ab = execute_unified_magic_ability(character, "arcane_infusion", world_state, karrick_override=override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(res_ab["msg"], icon="🗡️")
                st.rerun()
            if st.button("🩸 Blood Siphon (-6 BMP)", use_container_width=True, disabled=(bmp_c < 6 and not override_val), key="btn_blood_siphon", help="Convert 6 Blood-MP to +10 regular MP (0% Strain)"):
                res_ab = execute_unified_magic_ability(character, "blood_siphon", world_state, karrick_override=override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(res_ab["msg"], icon="🩸")
                st.rerun()

    cur_rating_val = float(bcast.get("viewership_multiplier", 50.0))
    cur_royalty_val = int(bcast.get("ppv_royalty_pct", 85))
    viewer_perks = compute_viewer_rating_perks(cur_rating_val, cur_royalty_val)

    m1, m2 = st.columns(2)
    m1.metric("📺 Viewer Rating", f"{cur_rating_val:.2f}x", f"+{viewer_perks['roll_bonus']} Roll / {viewer_perks['xp_mult']}x XP")
    m2.metric("💰 BC Wallet", f"{int(bcast.get('bc_wallet', 12510)):,} BC", f"+{viewer_perks['passive_bc_per_turn']:,}/turn")
    st.caption(f"🌟 **{viewer_perks['tier_name']}**: `{viewer_perks['summary']}`")

    # 0. Merged 3-Pillar Magic Reserves: Arcane, Divine, Psionic
    u_magic = ensure_unified_magic_ledgers(character)
    with st.expander("🔮 3-Pillar Magic Reserves (Arcane, Divine, Psionic)", expanded=True):
        # Active Primed Buffs Banner
        active_m_buffs = character.get("active_magic_buffs", [])
        if active_m_buffs:
            buff_labels = [b.get("name", "Magic Buff") for b in active_m_buffs]
            st.info(f"✨ **Armed Combat Buffs for Next Turn**: `{', '.join(buff_labels)}`")

        arc = u_magic.get("arcane", {})
        div = u_magic.get("divine", {})
        psi = u_magic.get("psionic", {})

        # Arcane
        arc_cur = int(arc.get("aetheric_flux_current", 50))
        arc_max = max(1, int(arc.get("aetheric_flux_max", 50)))
        st.markdown(f"**✨ Arcane Aether-Geometry** (`INT`)")
        st.progress(min(1.0, max(0.0, arc_cur / arc_max)), text=f"Flux: {arc_cur}/{arc_max} MP (ASF: {arc.get('asf_pct', 0)}%)")
        st.caption(f"Ley-Capacitors: `{arc.get('leyline_harmonized_grafts', 2)} Harmonized Grafts` | Mana Forking: `35%`")
        c_arc1, c_arc2 = st.columns(2)
        with c_arc1:
            if st.button("✨ Overcharge (-15 Flux)", use_container_width=True, disabled=(arc_cur < 15 and not override_val), key="btn_arc_overcharge", help="+3 Roll, +1d8 Force Dmg, 35% Forking"):
                r = execute_unified_magic_ability(character, "arc_overcharge", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="✨")
                st.rerun()
            if st.button("🌀 Phase-Blink (-10 Flux)", use_container_width=True, disabled=(arc_cur < 10 and not override_val), key="btn_arc_blink", help="+4 AC Reaction / Halves Dmg"):
                r = execute_unified_magic_ability(character, "arc_phase_blink", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🌀")
                st.rerun()
        with c_arc2:
            if st.button("⚡ Discharge (-20 Flux)", use_container_width=True, disabled=(arc_cur < 20 and not override_val), key="btn_arc_discharge", help="Shreds 4 Enemy DT, 15 Force Dmg"):
                r = execute_unified_magic_ability(character, "arc_discharge", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="⚡")
                st.rerun()
            if st.button("⚙️ Harmonize (-5 Flux)", use_container_width=True, disabled=(arc_cur < 5 and not override_val), key="btn_arc_harmonize", help="-15% ASF, -5% Strain"):
                r = execute_unified_magic_ability(character, "arc_harmonize", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="⚙️")
                st.rerun()

        st.divider()
        # Divine
        div_cur = int(div.get("devotion_zeal_current", 65))
        div_max = max(1, int(div.get("devotion_zeal_max", 100)))
        guidance_left = int(div.get("divine_guidance_charges", 3))
        st.markdown(f"**🕊️ Divine Covenant Grace & Zeal** (`WIS/CHA`)")
        st.progress(min(1.0, max(0.0, div_cur / div_max)), text=f"Zeal: {div_cur}/{div_max} (Guidance: {guidance_left}x)")
        st.caption(f"Covenant: `{div.get('active_covenant', 'Sanctuary Oath')}`")
        c_div1, c_div2 = st.columns(2)
        with c_div1:
            if st.button(f"🕊️ Guidance [{guidance_left}x]", use_container_width=True, disabled=(guidance_left < 1 and not override_val), key="btn_div_guidance", help="Locks next d20 roll to at least 15 / Advantage, +3 Roll"):
                r = execute_unified_magic_ability(character, "div_guidance", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🕊️")
                st.rerun()
            if st.button("🌿 Holy Grace (-25 Zeal)", use_container_width=True, disabled=(div_cur < 25 and not override_val), key="btn_div_heal", help="Restores +18 HP, -5% Strain, cleanses injury"):
                r = execute_unified_magic_ability(character, "div_heal_ward", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🌿")
                st.rerun()
        with c_div2:
            if st.button("☀️ Zeal Smite (-20 Zeal)", use_container_width=True, disabled=(div_cur < 20 and not override_val), key="btn_div_smite", help="+2 Roll, +1d10 Radiant Dmg, -2 DT"):
                r = execute_unified_magic_ability(character, "div_smite", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="☀️")
                st.rerun()
            if st.button("🛡️ Sanctuary (-30 Zeal)", use_container_width=True, disabled=(div_cur < 30 and not override_val), key="btn_div_bastion", help="+3 DT/AC Aura to Avatar & Squad"):
                r = execute_unified_magic_ability(character, "div_bastion", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🛡️")
                st.rerun()

        st.divider()
        # Psionic
        psi_cur = int(psi.get("power_points_current", 24))
        psi_max = max(1, int(psi.get("power_points_max", 24)))
        psi_strain = int(psi.get("psi_strain_pct", 0))
        focus_is_active = bool(psi.get("psionic_focus_active", True))
        focus_str = "Active 🧘" if focus_is_active else "Expended ⚠️"
        st.markdown(f"**🧠 Psionic Phrenic Manifestation** (`INT/WIS`)")
        st.progress(min(1.0, max(0.0, psi_cur / psi_max)), text=f"Power Points: {psi_cur}/{psi_max} PP ({focus_str})")
        st.progress(min(1.0, max(0.0, psi_strain / 100.0)), text=f"Psi-Strain: {psi_strain}% (Surge Ready)")
        col_allies = psi.get("collective_linked_allies", [])
        if col_allies:
            st.caption(f"The Collective Mesh: `{', '.join(col_allies[:4])}`")
        c_psi1, c_psi2 = st.columns(2)
        with c_psi1:
            if st.button("🧘 Surge Focus", use_container_width=True, disabled=(not focus_is_active and not override_val), key="btn_psi_surge", help="Expends Focus: +4 Roll Bonus & Max Damage"):
                r = execute_unified_magic_ability(character, "psi_surge_focus", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🧘")
                st.rerun()
            if st.button("⚡ Mind Thrust (-6 PP)", use_container_width=True, disabled=(psi_cur < 6 and not override_val), key="btn_psi_thrust", help="14 Psychic Dmg completely bypassing DT (+10% Strain)"):
                r = execute_unified_magic_ability(character, "psi_mind_thrust", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="⚡")
                st.rerun()
        with c_psi2:
            can_meditate = (not focus_is_active or psi_strain > 0 or override_val)
            meditate_disabled = (not can_meditate and not override_val) or (psi_cur < 3 and not override_val)
            if st.button("🧠 Meditate (-3 PP)", use_container_width=True, disabled=meditate_disabled, key="btn_psi_meditate", help="Re-centers Focus to Active (+5% Strain)"):
                r = execute_unified_magic_ability(character, "psi_meditate", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🧠")
                st.rerun()
            if st.button("🌐 Collective (-8 PP)", use_container_width=True, disabled=(psi_cur < 8 and not override_val), key="btn_psi_mesh", help="+2 to all squad rolls & defense (+15% Strain)"):
                r = execute_unified_magic_ability(character, "psi_collective", world_state, override_val)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(r["msg"], icon="🌐")
                st.rerun()

    # 1. Attributes, Skills & Unspent Upgrades
    with st.expander("📊 Attributes, Skills & Upgrades", expanded=False):
        unspent_pts = int(character.get("unspent_upgrades", {}).get("attribute_points", 0))
        if unspent_pts > 0:
            st.info(f"✨ **+{unspent_pts} Unspent Attribute Points Available!**")
        a_cols = st.columns(3)
        for idx, ak in enumerate(ATTRIBUTE_KEYS):
            score = int(attrs.get(ak, 10))
            mod = compute_attribute_modifier(score)
            with a_cols[idx % 3]:
                st.markdown(f"**{ak}** *(Mod: `{mod:+d}`)*")
                c_btn1, c_in, c_btn2 = st.columns([0.7, 1.4, 0.7])
                with c_btn1:
                    if st.button("−", key=f"dec_stat_{ak}", use_container_width=True, help=f"Decrease {ak}"):
                        character["attributes"][ak] = max(1, score - 1)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.rerun()
                with c_in:
                    new_val_str = st.text_input(
                        f"{ak}",
                        value=str(score),
                        key=f"txt_stat_{ak}",
                        label_visibility="collapsed"
                    )
                    if new_val_str.strip().isdigit() and int(new_val_str.strip()) != score:
                        character["attributes"][ak] = max(1, min(99, int(new_val_str.strip())))
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.rerun()
                with c_btn2:
                    if st.button("+", key=f"inc_stat_{ak}", use_container_width=True, help=f"Increase {ak}"):
                        character["attributes"][ak] = min(99, score + 1)
                        if unspent_pts > 0:
                            character["unspent_upgrades"]["attribute_points"] = max(0, unspent_pts - 1)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.rerun()
        st.divider()
        all_u_tags = load_universal_skill_tag_matrix()
        total_u_verbs = sum(len(t.get("grouped_actions", [])) for t in all_u_tags)
        st.markdown(f"**Combat, Runic & Universal `[Skill Tags]` ({len(all_u_tags)} Tags // {total_u_verbs} Actions):**")
        sk_cds = character.get("skill_cooldowns", {})
        mastery_ledger = character.setdefault("skill_mastery_1000", {})
        for sk in character.get("skills", []):
            sk_n = sk.get("name", "")
            s_tag = sk.get("short_tag") or sk.get("skill_tag") or ""
            g_cnt = len(sk.get("grouped_actions") or sk.get("keywords") or [])
            cd_rem = next((v for k, v in sk_cds.items() if k in sk_n and v > 0), 0)
            cd_badge = f" ⏳ `(CD: {cd_rem}t)`" if cd_rem > 0 else " ✅"
            tag_prefix = f"**`{s_tag}`** → " if s_tag else ""
            cur_m = int(mastery_ledger.get(sk_n, 500))
            st.caption(f"• {tag_prefix}**{sk_n}** ({sk.get('rank')}, `+{sk.get('rank_bonus')}` | `{g_cnt} actions`){cd_badge}")
            st.progress(min(1.0, max(0.0, cur_m / 1000.0)), text=f"Mastery: {cur_m}/1000")
        if st.button("🏷️ View All 30 [Skill Tags] (805 Grouped Actions)", key="btn_sidebar_all_skill_tags", use_container_width=True):
            handle_system_query(
                "[System: Query - Show all 30 Universal [Skill Tags] and Grouped Actions]",
                character,
                world_state,
                worldbook,
                api_key,
                ai_cfg,
            )
            st.rerun()

    # 2. Equipped Arsenal & Backpack Inventory (Quick Sidebar Panoply)
    sb_eq = character.get("equipment", [])
    sb_inv = character.get("inventory", [])
    with st.expander(f"🎒 Inventory & Gear ({len(sb_eq)} Eq / {len(sb_inv)} Bag)", expanded=False):
        st.markdown("**⚔️ Equipped Panoply:**")
        if not sb_eq:
            st.caption("*(No items equipped)*")
        else:
            for s_idx, eq_it in enumerate(sb_eq):
                eq_name = eq_it.get("name", "Unknown Item")
                eq_slot = eq_it.get("slot", "Gear")
                eq_tier = eq_it.get("tier", "Mortal")
                c_eq1, c_eq2 = st.columns([2.2, 0.8])
                with c_eq1:
                    st.caption(f"• **[{eq_slot}]** `{eq_name}` *({eq_tier})*")
                with c_eq2:
                    if st.button("Unequip", key=f"sb_btn_unequip_{s_idx}", use_container_width=True):
                        manual_unequip_item(character, s_idx)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(f"Unequipped {eq_name} to backpack!", icon="🎒")
                        st.rerun()

        st.divider()
        st.markdown("**📦 Backpack Storage:**")
        if not sb_inv:
            st.caption("*(Backpack is empty)*")
        else:
            for b_idx, b_it in enumerate(sb_inv):
                b_name = b_it.get("name", b_it) if isinstance(b_it, dict) else str(b_it)
                b_slot = b_it.get("slot", b_it.get("type", "Item")) if isinstance(b_it, dict) else "Loot"
                c_inv1, c_inv2 = st.columns([2.2, 0.8])
                with c_inv1:
                    st.caption(f"{b_idx+1}. **{b_name}** (`{b_slot}`)")
                with c_inv2:
                    if st.button("Equip", key=f"sb_btn_equip_{b_idx}", use_container_width=True):
                        manual_equip_item(character, b_idx)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(f"Equipped {b_name}!", icon="⚔️")
                        st.rerun()
        st.caption("💡 *Open Tab 4: Citadel & Panoply for the visual 5-slot paper-doll & calibration forge.*")

    # 2. Equipped Arsenal, Bindrunes, Backpack & Modular Forge
    # 2. Field Medic & Ammo Belt (Quick Emergency Actions)
    with st.expander("🧪 Field Medic & Ammo Belt", expanded=True):
        cons = character.get("consumables", {})
        ammo = character.get("hel_typer_ammo", {})
        salves_left = int(cons.get("hemostatic_salves", 2))
        panacea_left = int(cons.get("panacea_injectors", 1))
        smelling_left = int(cons.get("smelling_salts", 2))
        st.caption(
            f"• 🩹 Hemostatic Salves: `{salves_left}` | 💉 Panacea: `{panacea_left}` | 🧂 Salts: `{smelling_left}`\n"
            f"• 🔫 Hel-Typer Drum: `{ammo.get('current_drum', 50)}/{ammo.get('max_drum', 50)}` (Spare: `{ammo.get('spare_drums', 10)}`)"
        )
        if st.button(f"🧪 Apply Salve (+16 HP, -2% Strain) [{salves_left} Left]", use_container_width=True, disabled=(salves_left <= 0), key="sb_btn_salve"):
            character["consumables"]["hemostatic_salves"] = max(0, salves_left - 1)
            character = apply_telemetry_deltas_to_character(character, {"hp_delta": 16, "strain_delta": -2})
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast(f"Applied Herbalist Hemostatic Salve (+16 HP)! ({salves_left - 1} left)", icon="🧪")
            st.rerun()
        if int(ammo.get("current_drum", 50)) < int(ammo.get("max_drum", 50)) and int(ammo.get("spare_drums", 0)) > 0:
            if st.button("🔄 Reload Hel-Typer Drum (-1 Spare)", use_container_width=True, key="sb_btn_reload"):
                character["hel_typer_ammo"]["current_drum"] = int(ammo.get("max_drum", 50))
                character["hel_typer_ammo"]["spare_drums"] = max(0, int(ammo.get("spare_drums", 10)) - 1)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast("Reloaded Hel-Typer 50-Round Drum!", icon="🔫")
                st.rerun()
    with st.expander("⚡ [System] vs [System] vs [System] War", expanded=True):
        jur = tri_state.get("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22})
        s_pct, y_pct, g_pct = jur.get("SYNDICATE", 30), jur.get("YGGDRASIL", 48), jur.get("GLITCH_3R0R", 22)
        st.markdown(
            f"""
            <div style="display:flex;height:14px;border-radius:7px;overflow:hidden;border:1px solid #334155;margin-bottom:6px;">
              <div style="width:{s_pct}%;background:#f59e0b;" title="Syndicate Broadcast {s_pct}%"></div>
              <div style="width:{y_pct}%;background:#38bdf8;" title="Yggdrasil Runic Root {y_pct}%"></div>
              <div style="width:{g_pct}%;background:#ef4444;" title="<3R0R1010> Glitch {g_pct}%"></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(
            f"🟧 **Syndicate**: `{s_pct}%` | 🟦 **Yggdrasil**: `{y_pct}%` | 🟥 **`<3R0R1010>`**: `{g_pct}%`\n\n"
            f"🔥 **Systemic Friction**: `{tri_state.get('friction_index', 62)}%` — *{tri_state.get('active_clash_condition', '')}*"
        )
        for sys_id, sys_meta in COMPETING_SYSTEMS_CATALOG.items():
            st.caption(f"• **{sys_meta['short_label']}**: {sys_meta['boon']}")

    # 4. Sector-07882 Geospatial Atlas, 44 USGS Map Plates & Scene-Gate
    with st.expander("🎛️ Executive Producer & Viewer Rating Engine", expanded=True):
        st.markdown(f"**{viewer_perks['tier_name']}**")
        st.caption(
            f"• **Passive Turn Perks**: `{viewer_perks['summary']}`\n"
            f"• **Red-Phone Tokens**: `{bcast.get('red_phone_tokens', 9)}/{bcast.get('red_phone_max', 10)}` | "
            f"**Plot-Hole Vouchers**: `{bcast.get('plot_hole_vouchers', 1)}` | "
            f"**Temporal Stasis**: `{'READY' if bcast.get('temporal_stasis_available', True) else 'COOLDOWN'}`"
        )
        st.markdown("**🔥 Active Viewer Rating Burn Powers (Spend Rating for Instant Interventions):**")
        if st.button("⚡ Burn -5.00x Rating: Prime-Time Ad-Break Surge (+20 HP, +40 STA, +15 MP, +8 Blood-MP, -10% Strain)", use_container_width=True, disabled=(cur_rating_val < 6.0)):
            character = apply_telemetry_deltas_to_character(
                character,
                {"hp_delta": 20, "sta_delta": 40, "mp_delta": 15, "blood_mp_delta": 8, "strain_delta": -10, "rating_delta": -5.0},
            )
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast("Prime-Time Ad-Break Surge! (+20 HP, +40 STA, +15 MP, +8 Blood-MP, -10% Strain for -5.00x Rating)", icon="📺")
            st.rerun()

        if st.button("🎯 Burn -10.00x Rating: Orbital Sponsor Care-Package (+3,500 BC, Full 40mm & SMG Ammo Refill)", use_container_width=True, disabled=(cur_rating_val < 11.0)):
            character = apply_telemetry_deltas_to_character(
                character,
                {"bc_delta": 3500, "sta_delta": 15, "rating_delta": -10.0},
            )
            for s_unit in squad:
                if "Julian" in s_unit.get("name", ""):
                    s_unit["loadout"] = s_unit.get("loadout", "").replace("3/6 Thermobaric", "6/6 FULL Thermobaric")
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast("Orbital Sponsor Care-Package Landed! (+3,500 BC & Full 6/6 40mm Grenade Refill for -10.00x Rating)", icon="🎯")
            st.rerun()

        if st.button("🎲 Burn -12.00x Rating: Director's Cut Guaranteed Nat-20 Crit Override (Next Turn = d20[20]!)", use_container_width=True, disabled=(cur_rating_val < 13.0)):
            character = apply_telemetry_deltas_to_character(character, {"rating_delta": -12.0})
            st.session_state.forced_d20_val = 20
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast("Director's Cut Armed! Your next turn is locked to a Natural 20 [CRITICAL EXECUTION]!", icon="🎲")
            st.rerun()

        active_enemies = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
        if active_enemies:
            smite_target = st.selectbox(
                "Target Individual Enemy SubAgent for Syndicate Smite:",
                options=[e["name"] for e in active_enemies],
                key="smite_target_select",
            )
            if st.button("🎯 Burn -12.00x Rating: Tactical Orbital Target-Painter (-18 Kinetic Dmg & Strips 3 DT!)", use_container_width=True, disabled=(cur_rating_val < 13.0)):
                character = apply_telemetry_deltas_to_character(character, {"rating_delta": -12.0})
                for e_obj in world_state.get("enemy_subagents", []):
                    if e_obj.get("name") == smite_target:
                        hp_raw = str(e_obj.get("hp", "90/90"))
                        m_hp = re.match(r"(\d+)\s*/\s*(\d+)", hp_raw)
                        if m_hp:
                            cur_ehp = max(0, int(m_hp.group(1)) - 18)
                            max_ehp = int(m_hp.group(2))
                            cur_dt = max(0, int(e_obj.get("dt", 3)) - 3)
                            e_obj["dt"] = cur_dt
                            e_obj["hp"] = f"{cur_ehp}/{max_ehp} (TARGET-PAINTED -18 Dmg, DT->{cur_dt})"
                            if cur_ehp == 0:
                                e_obj["active"] = False
                                e_obj["telegraph"] = "ELIMINATED BY TACTICAL ORBITAL STRIKE!"
                            else:
                                e_obj["telegraph"] = f"TARGET-LOCKED: Armor shredded (-3 DT). -18 Kinetic Dmg taken."
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(f"Tactical Orbital Target-Painter struck {smite_target} for -18 Kinetic Damage and stripped 3 DT!", icon="🎯")
                st.rerun()

        st.divider()
        for sp in bcast.get("sponsors", []):
            st.markdown(f"**{sp.get('name')}** (*{sp.get('disposition')}*)")
            st.caption(f"🎯 Wager: {sp.get('active_wager')}")
        if st.button("📞 Spend 1 Red-Phone Token (+1,000 BC Sponsor Drop, +3.00x Rating & +25 STA)", use_container_width=True):
            if int(bcast.get("red_phone_tokens", 0)) > 0:
                character["broadcast"]["red_phone_tokens"] = int(bcast["red_phone_tokens"]) - 1
                character = apply_telemetry_deltas_to_character(character, {"bc_delta": 1000, "sta_delta": 25, "rating_delta": 3.0})
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast("Red-Phone Sponsor Supply Drop Activated! (+1,000 BC, +25 STA, +3.00x Rating)", icon="📞")
                st.rerun()

        st.divider()
        st.markdown("##### 🤝 Paid Assistance Engine vs. 💀 Hostile Sabotage Engine")
        v_events = world_state.get("viewer_intervention_ledger", {})
        h_pool = int(v_events.get("hostile_sabotage_pool_pct", 65))
        f_pool = int(v_events.get("friendly_fan_pool_pct", 70))
        st.progress(min(1.0, max(0.0, f_pool / 100.0)), text=f"🌟 Paid Assistance Pool: {f_pool}% (Spawns Tactical Resupply Pod / Target Painter / Cryo Coolant at 100%)")
        st.progress(min(1.0, max(0.0, h_pool / 100.0)), text=f"💀 Hostile Sabotage Pool: {h_pool}% (Spawns Spotter Hound / EMP Jammer / Paradox Hazard at 100%)")
        st.caption(
            f"**Paid Assistance Drops**: `{v_events.get('total_fan_drops_triggered', 1)}` (*{v_events.get('last_assistance_tier', 'Ready')}*) | "
            f"**Paid Sabotages**: `{v_events.get('total_sabotage_events_triggered', 0)}` (*{v_events.get('last_sabotage_tier', 'Pending')}*)"
        )
        if v_events.get("last_viewer_ticker"):
            st.caption(f"📡 `{v_events.get('last_viewer_ticker')}`")
        intrigue_logs = world_state.get("off_scenario_intrigue_log", [])
        if intrigue_logs:
            st.caption(f"🕵️ `{intrigue_logs[0]}`")

    # 5B. Dynamic [NEW ACHIEVEMENT!] & Tiered Sponsor Loot Boxes
    with st.expander("🏆 [NEW ACHIEVEMENT!] & Sponsor Loot Boxes", expanded=False):
        boxes = character.get("loot_boxes", {"Bronze": 1, "Silver": 1, "Gold": 1, "Mythic": 0})
        b_cols = st.columns(4)
        for idx_tier, tier_name in enumerate(["Bronze", "Silver", "Gold", "Mythic"]):
            cnt = int(boxes.get(tier_name, 0))
            with b_cols[idx_tier]:
                if st.button(f"🎁 {tier_name} ({cnt})", key=f"open_box_{tier_name}", use_container_width=True, disabled=(cnt <= 0)):
                    ok_b, msg_b = open_sponsor_loot_box(tier_name, character, world_state)
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    st.toast(msg_b, icon="🎁" if ok_b else "⚠️")
                    st.rerun()
        st.divider()
        st.markdown("##### 🎖️ Unlocked `[NEW ACHIEVEMENT!]` Perks")
        for ach in character.get("achievements", []):
            st.markdown(f"- **{ach.get('title')}** (`{ach.get('reward_box')} Box`)\n  - *{ach.get('perk')}*")

    # 5D. Worldwide Detangling Wave Event Master Switch
    with st.expander("🌌 Worldwide Detangling Wave Event Controls", expanded=False):
        if not world_state.get("event_active"):
            st.markdown("Trigger the planetary degaussing pulse, resetting level bloat to Level 1, injecting 3,100 XP, unlocking Unrestricted Base Classes, and initiating the 3-hour Fort preparation countdown.")
            if st.button("🌌 Trigger Worldwide Detangling Wave", type="primary", use_container_width=True, key="btn_trigger_event_sidebar"):
                rst_char, upd_ws, ev_summary = trigger_worldwide_detangling_wave(character, world_state)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, rst_char, upd_ws, squad)
                st.toast("Worldwide Detangling Wave triggered! Reseed confirmed.", icon="🌌")
                st.rerun()
        else:
            st.markdown(f"**Event Status**: `ACTIVE`\n- Phase: `{world_state.get('event_phase')}`\n- Wave: `{world_state.get('current_wave')}/5`")
            if st.button("🔄 Reset Event to Pre-Event State", use_container_width=True, key="btn_reset_event_sidebar"):
                world_state["event_active"] = False
                world_state["event_phase"] = "PRE_EVENT"
                world_state["prep_time_remaining_seconds"] = 0
                world_state["current_wave"] = 0
                world_state["detangling_reset_notified"] = False
                character["unrestricted_base_class_pending"] = False
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast("Detangling event state cleared.", icon="🔄")
                st.rerun()

# =====================================================================
# MAIN WINDOW: FRACTURED REALITY GUI FOR [CARDINAL SYSTEM WAR]
# =====================================================================
st.title("🗡️ [System RPG] — The Third System")
st.caption(
    "⚡ **[System] vs [System] vs [System] Earth Initialization** — "
    "**Cardinal/Syndicate Broadcast** vs. **Yggdrasil Elder Futhark Root** vs. **`<Sy-ERR0R! 3R0R1010!!!!>` Glitch-Hive** "
    "// Hosted on Dedicated IP `136.117.249.130` (`fractured-reality-host` NVIDIA L4 24GB GPU + Gemini 3.8/4.0)"
)

# --- UNRESTRICTED BASE CLASS & PAST LIFE SELECTION MODAL ---
if hasattr(st, "dialog"):
    @st.dialog("🔓 Detangling Wave: Soul-Core Alignment & Past Life Awakening", width="large")
    def render_unrestricted_base_class_dialog(char: Dict[str, Any], ws: Dict[str, Any], sq: List[Dict[str, Any]]) -> None:
        st.markdown(
            """
            ### 🌌 The Cardinal Syndicate's Cognitive DRM Has Collapsed!
            The **Worldwide Detangling Wave** has permanently dissolved synthetic class locks.  
            Configure your awakened **Level 5 Defender**: select your foundational Base Class doctrine, choose your specialized Archetype, and recover your pre-collapse **Past Life** background.
            """
        )
        
        tab_doctrine, tab_past_life = st.tabs(["⚔️ 1. Base Class & Archetype", "🕰️ 2. Past Life (Pre-Collapse Earth)"])
        
        with tab_doctrine:
            selected_cls_key = st.radio(
                "Select Your Base Class Doctrine:",
                options=STANDARD_BASE_CLASSES,
                format_func=lambda k: f"🛡️ {AVAILABLE_BASE_CLASSES[k]['full_title']}",
                index=0,
                key="dlg_radio_base_class",
            )
            cls_data = AVAILABLE_BASE_CLASSES[selected_cls_key]

            c_info1, c_info2 = st.columns([1.6, 1.4])
            with c_info1:
                st.markdown(f"**Doctrine & Role**: *{cls_data['thematic_role']}*")
                st.markdown(f"• **Primary Attributes**: `{' / '.join(cls_data['primary_attrs'])}`")
                st.markdown(f"• **Base Passive**: **{cls_data['passive']}**")
                st.caption(cls_data['passive_detail'])
                st.markdown(f"• **Active Ability**: **{cls_data['active_ability']}**")
                act_info = cls_data.get('ability_details', {}).get(cls_data['active_ability'], {})
                st.caption(f"Cost: {act_info.get('cost', {})} | Range: {act_info.get('range', 'N/A')} | Damage: {act_info.get('damage', 'N/A')} — *{act_info.get('effect', '')}*")
                st.markdown(f"• **Defensive Reaction**: **{cls_data['defensive_reaction']}**")
                def_info = cls_data.get('ability_details', {}).get(cls_data['defensive_reaction'], {})
                st.caption(f"Cost: {def_info.get('cost', {})} | Effect: *{def_info.get('effect', '')}*")
            with c_info2:
                st.markdown("**Vitals Multipliers (Idempotent Level 5 Base: 60 HP / 140 STA / 49 MP)**:")
                st.markdown(f"- ❤️ **Max HP Multiplier**: `x{cls_data['hp_mod']:.2f}` ({round(60 * cls_data['hp_mod'])} HP)")
                st.markdown(f"- ⚡ **Max STA Multiplier**: `x{cls_data['sta_mod']:.2f}` ({round(140 * cls_data['sta_mod'])} STA)")
                st.markdown(f"- 💧 **Max MP Multiplier**: `x{cls_data['mp_mod']:.2f}` ({round(49 * cls_data['mp_mod'])} MP)")
                st.markdown(f"- 🎒 **Synergistic Panoplies**: `{', '.join(cls_data['synergies'])}`")

            st.divider()
            # Archetype Selection
            arch_options = BASE_CLASS_ARCHETYPES.get(selected_cls_key, {})
            arch_keys = list(arch_options.keys())
            st.markdown(f"#### 🧬 Select Archetype Specialization for {cls_data['title']}")
            if selected_cls_key == "CLERIC":
                st.info("ℹ️ **Runesmithing** has been integrated into the Cleric doctrine as the **Runesmith Theurge** archetype!")
                
            selected_arch_key = st.radio(
                "Archetype Specialization:",
                options=arch_keys,
                format_func=lambda ak: f"⭐ {arch_options[ak]['name']} — {arch_options[ak]['perk']}",
                index=0,
                key=f"dlg_radio_archetype_{selected_cls_key}",
            )
            arch_data = arch_options[selected_arch_key]
            st.markdown(f"**Archetype Lore**: *{arch_data['description']}*")
            st.markdown(f"**Archetype Passive**: `{arch_data['passive']}`")
            st.markdown(f"**Attribute Bias**: `{arch_data['stat_bias']}`")

            from backend.class_progression_trees import format_class_progression_markdown
            with st.expander(f"📜 View Full 20-Level Progression Tree ({cls_data['title']})", expanded=False):
                st.markdown(format_class_progression_markdown(selected_cls_key, char.get("level", 5)))

        with tab_past_life:
            st.markdown("#### 🌍 Pre-Collapse Earth Background")
            st.caption("Before the Cardinal System swallowed Earth, who were you? Reclaim your forgotten trade and innate survival boons.")
            past_life_keys = list(PAST_LIVES_CATALOG.keys())
            selected_pl_key = st.radio(
                "Choose Your Past Life:",
                options=past_life_keys,
                format_func=lambda plk: f"📜 {PAST_LIVES_CATALOG[plk]['title']}",
                index=0,
                key="dlg_radio_past_life",
            )
            pl_data = PAST_LIVES_CATALOG[selected_pl_key]
            st.markdown(f"*{pl_data['lore']}*")
            
            pl_c1, pl_c2 = st.columns([1.5, 1.5])
            with pl_c1:
                st.markdown(f"• **Attribute Boons**: `{pl_data['stat_bonuses']}`")
                st.markdown(f"• **Vitals Boons**: `+{pl_data['resource_bonuses']['hp']} HP, +{pl_data['resource_bonuses']['sta']} STA, +{pl_data['resource_bonuses']['mp']} MP`")
                st.markdown(f"• **Starting Relic**: `{pl_data['starting_item']}`")
            with pl_c2:
                st.markdown(f"• **Passive Perk**: **{pl_data['passive']}**")
                st.markdown(f"• **System Boon**: *{pl_data['system_boon']}*")

        st.divider()
        if st.button(f"✨ Awaken Soul-Core: {cls_data['title']} ({arch_data['name']}) + {pl_data['name']}", type="primary", use_container_width=True, key="btn_confirm_dialog_class"):
            upd_char = select_unrestricted_base_class(char, selected_cls_key, selected_arch_key)
            upd_char = select_past_life(upd_char, selected_pl_key)
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, ws, sq)
            st.toast(f"Soul-Core Matrix Awakened! You are now {arch_data['name']} ({pl_data['name']}).", icon="🔓")
            st.rerun()
else:
    def render_unrestricted_base_class_dialog(char: Dict[str, Any], ws: Dict[str, Any], sq: List[Dict[str, Any]]) -> None:
        pass

# =====================================================================
# WORLDWIDE DETANGLING WAVE HUD & COUNTDOWN WIDGETS
# =====================================================================
event_active = bool(world_state.get("event_active", False))

if not event_active:
    st.markdown(
        """
        <div style="background: linear-gradient(135deg, #130a24 0%, #261042 50%, #0b1120 100%); border: 1px solid #c084fc; border-left: 6px solid #a855f7; border-radius: 8px; padding: 12px 18px; margin-bottom: 12px; box-shadow: 0 4px 15px rgba(168, 85, 247, 0.22); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;">
          <div>
            <div style="font-weight: 800; color: #f3e8ff; font-size: 1.05rem; letter-spacing: 0.04em;">🌌 WORLDWIDE DETANGLING WAVE // READY FOR IGNITION</div>
            <div style="color: #d8b4fe; font-size: 0.82rem; margin-top: 3px;">
              Detangle the Cardinal System's grip on Earth: collapse level bloat to Level 1, instantly unlock Level 5 with 3,100 XP, retain 100% gear & masteries, and begin the 3-hour Fort preparation countdown.
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    col_w1, col_w2 = st.columns([1.5, 3.5])
    with col_w1:
        if st.button("⚡ Trigger Worldwide Detangling Wave", type="primary", use_container_width=True, key="btn_trigger_event_main_window"):
            rst_char, upd_ws, ev_summary = trigger_worldwide_detangling_wave(character, world_state)
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, rst_char, upd_ws, squad)
            st.toast("Worldwide Detangling Wave triggered! Reseed confirmed.", icon="🌌")
            st.rerun()

# 1. Unrestricted Base Class Pending Alert / Trigger
if character.get("unrestricted_base_class_pending"):
    st.markdown(
        """
        <div style="background:linear-gradient(90deg, #1e1b4b, #31104b); border:1px solid #a855f7; border-left:6px solid #c084fc; border-radius:8px; padding:10px 14px; margin-bottom:10px; display:flex; justify-content:space-between; align-items:center;">
          <div>
            <div style="font-weight:bold; color:#f3e8ff; font-size:0.95rem;">🔓 [UNRESTRICTED BASE CLASS SELECTION PENDING]</div>
            <div style="color:#d8b4fe; font-size:0.80rem;">The Detangling Wave has freed your soul-core from Syndicate archetype DRM. Select your Level 5 doctrine!</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    with st.expander("🔓 Select Unrestricted Base Class & Past Life (Level 5 Doctrine)", expanded=True):
        st.markdown("The Cardinal Syndicate's licensing DRM has dissolved. Open the full configuration modal or select a doctrine below:")
        if st.button("🌟 Open Full Class, Archetype & Past Life Alignment Modal", type="primary", use_container_width=True, key="btn_open_class_modal_main"):
            if hasattr(st, "dialog"):
                render_unrestricted_base_class_dialog(character, world_state, squad)
            else:
                st.session_state.detangling_modal_open = True
                st.rerun()

        st.caption("Quick-Doctrine Alignment (Standard Base Classes):")
        c_cols = st.columns(len(STANDARD_BASE_CLASSES))
        for idx, ckey in enumerate(STANDARD_BASE_CLASSES):
            cdata = AVAILABLE_BASE_CLASSES[ckey]
            with c_cols[idx]:
                st.markdown(f"**{cdata['title']}**")
                st.caption(f"Attrs: `{', '.join(cdata['primary_attrs'])}`\n\nPassive: *{cdata['passive']}*")
                if st.button(f"Choose {ckey}", key=f"btn_pick_class_{ckey}", use_container_width=True):
                    upd_char = select_unrestricted_base_class(character, ckey)
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, world_state, squad)
                    st.toast(f"Soul-Core Matrix Awakened! You are now {cdata['title']}.", icon="🔓")
                    st.rerun()

# 2. Detangling Wave Reset Notification Card
if event_active and not world_state.get("detangling_reset_notified"):
    with st.expander("🌌 WORLDWIDE DETANGLING WAVE // METAPHYSICAL SEPARATION COMPLETE", expanded=True):
        st.markdown(
            """
            <div class="reset-notice-card">
              <div style="font-weight:bold; color:#fef3c7; font-size:1.05rem; margin-bottom:6px;">
                ⚡ THE CARDINAL SYNDICATE'S GRIP HAS DISSOLVED // LEVEL 5 RESEED CONFIRMED
              </div>
              <div style="color:#cbd5e1; font-size:0.85rem; line-height:1.45;">
                An ultra-dimensional degaussing harmonic pulse has swept across Earth, obliterating artificial commercial level scaling.<br>
                • <b>Level Reset & XP Grant</b>: Artificial level bloat collapsed to Level 1, then infused with <b>3,100 cumulative XP</b>, instantly unlocking <b>Level 5</b>!<br>
                • <b>Attribute Points & Tokens</b>: <b>+8 Attribute Points</b> and <b>+4 Skill Tokens</b> granted for free customization.<br>
                • <b>Discrete Skills</b>: Discrete skill increases reset to <b>Rank I</b> for post-detangling planetary balance.<br>
                • <b>Gear Re-Fit & Restructuring</b>: <b>100% item retention (NO WIPE!)</b>. Artifacts remain authentic Artifacts with their unique lore, traits, and passives; synthetic 'godly' vanity bloat is restructured to mortal masterwork calibration (Gods have godly items; mortals wield masterworks).<br>
                • <b>100% Asset & Mastery Retention</b>: All equipped weapons, armor, accessories, backpack inventory, and continuous masteries (<code>skill_mastery_1000</code>) remain <b>100% intact</b>!<br>
                • <b>3-Hour Preparation Phase Initiated</b>: 180 minutes until the 5-Wave monster assault converges on 100 Belvidere Ave Slag-Citadel!
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("✔️ Acknowledge Detangling Reseed & Enter 3-Hour Preparation Phase", key="btn_ack_reset", use_container_width=True):
            world_state["detangling_reset_notified"] = True
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.rerun()

# 3. Persistent 3-Hour Countdown Banner
if event_active:
    prep_status = get_prep_countdown_status(world_state)
    proto_class = {
        "PROTOCOL_ALPHA": "protocol-alpha",
        "PROTOCOL_BETA": "protocol-beta",
        "PROTOCOL_GAMMA": "protocol-gamma",
        "PROTOCOL_DELTA": "protocol-delta",
    }.get(prep_status.get("current_protocol", ""), "protocol-assault")

    b_col1, b_col2, b_col3 = st.columns([1.8, 1.2, 1.0])
    with b_col1:
        st.markdown(
            f"""
            <div style="display:flex; flex-direction:column; gap:4px;">
              <div style="display:flex; align-items:center; gap:8px;">
                <span style="font-weight:bold; color:#e9d5ff; font-size:0.95rem;">🌌 WORLDWIDE DETANGLING WAVE</span>
                <span class="protocol-badge {proto_class}">{prep_status.get('current_protocol', '').replace('_', ' ')}</span>
              </div>
              <div style="color:#c084fc; font-size:0.80rem; font-weight:600;">{prep_status.get('protocol_title', '')} ({prep_status.get('protocol_time_window', '')})</div>
              <div style="color:#94a3b8; font-size:0.75rem;">{prep_status.get('protocol_description', '')}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with b_col2:
        st.markdown(
            f"""
            <div style="text-align:center;">
              <div class="detangling-clock">{prep_status.get('prep_time_formatted', '00:00:00')}</div>
              <div style="color:#94a3b8; font-size:0.72rem; text-transform:uppercase; letter-spacing:0.05em;">
                {'Prep Countdown Remaining' if prep_status.get('prep_time_remaining_seconds', 0) > 0 else 'Assault Active at Perimeter'}
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with b_col3:
        if prep_status.get("prep_time_remaining_seconds", 0) > 0:
            if st.button("⏩ Advance Prep (+30m)", key="btn_adv_prep_30m", use_container_width=True):
                upd_ws, notifs = advance_event_timer(world_state, 1800.0)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, upd_ws, squad)
                st.toast("Advanced 30 minutes in Preparation Phase!", icon="⏱️")
                st.rerun()
            if st.button("⚔️ Trigger Wave 1 Assault", key="btn_skip_to_wave1", use_container_width=True):
                rem_sec = prep_status.get("prep_time_remaining_seconds", 10800.0)
                upd_ws, notifs = advance_event_timer(world_state, rem_sec)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, upd_ws, squad)
                st.toast("Preparation period ended! Wave 1 scouting swarms impacting culverts!", icon="⚔️")
                st.rerun()
        else:
            cur_w = world_state.get("current_wave", 1)
            st.info(f"🌊 **Wave {cur_w}/5 Active**")

    st.progress(
        max(0.0, min(1.0, prep_status.get("total_prep_progress_pct", 0.0) / 100.0)),
        text=f"Tactical Preparation Progress: {prep_status.get('total_prep_progress_pct', 0.0)}% | Active Window: {prep_status.get('protocol_time_window', '')}",
    )


# =====================================================================
# TOP-LEVEL 5-TAB COMMAND CENTER (PROPOSAL UI-1)
# =====================================================================
tab_tactical, tab_geospatial, tab_forge, tab_pathless, tab_subagents, tab_system = st.tabs([
    "⚔️ Tactical Action Stream",
    "🗺️ Geospatial Command & Atlas",
    "⚒️ Runic Forge, Arsenal & Citadel",
    "🌌 Pathless Sovereign & Fusion Forge",
    "🛡️ SubAgent War Room & Grand Strategy",
    "⚙️ System Matrix, Compendium & Multi-AI Switch",
])

with tab_tactical:
    # ITEM 3: Active Weather & Atmospheric Conditions
    cur_weather = get_current_weather(world_state)
    st.markdown(
        f"""
        <div class="threat-alert" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
          <div>⚠️ <b>ACTIVE 1-TURN THREAT TELEGRAPH:</b> {world_state.get("active_threat", "Hostiles advancing.")}</div>
          <div style="background:{cur_weather['color']}22;border:1px solid {cur_weather['color']};padding:3px 10px;border-radius:5px;font-size:0.80rem;color:{cur_weather['color']};font-weight:bold;">
            {cur_weather['icon']} {cur_weather['name']} <span style="font-weight:normal;opacity:0.85;">({cur_weather['roll_mod']:+d} Roll Mod | {cur_weather['radar_range_miles']} mi Radar)</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Worldwide Detangling Wave Fort Defense Status Card & Threat Tracker
    if event_active:
        fort_data = get_prep_countdown_status(world_state).get("fort_defense", {})
        f_int = float(fort_data.get("structural_integrity", 88.0))
        f_wrd = float(fort_data.get("ward_capacitor", 94.0))
        f_mor = int(fort_data.get("garrison_morale", 94))
        f_civ = int(fort_data.get("protected_civilians", 110))
        cur_w = int(world_state.get("current_wave", 0))

        st.markdown(
            f"""
            <div class="fort-defense-card">
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px; flex-wrap:wrap; gap:6px;">
                <div style="font-weight:bold; color:#f8fafc; font-size:0.90rem;">
                  🏰 100 Belvidere Ave Slag-Citadel Defense Gauges // Sector 0 Core
                </div>
                <div style="font-size:0.80rem; color:#38bdf8; font-weight:bold;">
                  {f'🛡️ Three-Hour Preparation Window' if cur_w == 0 else f'🌊 Wave {cur_w} of 5 Assault In Progress'}
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        fd_col1, fd_col2, fd_col3, fd_col4 = st.columns(4)
        with fd_col1:
            st.metric("🛡️ Structural Integrity", f"{f_int:.1f}%", f"{'-' if f_int < 88.0 else '+'}0% Cascade")
            st.progress(max(0.0, min(1.0, f_int / 100.0)))
        with fd_col2:
            st.metric("🔮 Ley-Ward Barrier", f"{f_wrd:.1f}%", "75% Absorb Ratio")
            st.progress(max(0.0, min(1.0, f_wrd / 100.0)))
        with fd_col3:
            st.metric("🔥 Garrison Morale", f"{f_mor}%", "+2 vs Fear/Panic")
            st.progress(max(0.0, min(1.0, f_mor / 100.0)))
        with fd_col4:
            st.metric("👥 Protected Civilians", f"{f_civ} Souls", "Vaults Sealed")
            st.caption("Subterranean Civil-Defense Shelters")

        # Preparation Phase Action Quick-Bar
        if world_state.get("event_phase") == "THREE_HOUR_PREP" and world_state.get("prep_time_remaining_seconds", 0) > 0:
            with st.expander("⚒️ Tactical Fort Preparation Quick-Bar (180-Minute Countdown)", expanded=True):
                prep_cols = st.columns(5)
                prep_acts = [
                    ("SCAVENGE_PERIMETER", "Scavenge Perimeter", "30m", "15 STA", "+30 Scrap, +12 Flux"),
                    ("TUNE_WARD", "Tune Ley-Ward", "30m", "12 MP, 15 Flux", "+6% Ward, +2 Def"),
                    ("REINFORCE_SLAG_WALL", "Reinforce Wall", "45m", "20 STA, 25 Scrap", "+6% Integrity, +3 Def"),
                    ("SCOUT_APPROACHES", "Scout Approaches", "30m", "10 STA", "Seismic Grid (+2 Init)"),
                    ("EQUIP_TUNE_GEAR", "Tune Gear & Ormundr", "45m", "10 STA, 8 MP, 10 Scrap/Flux", "Ormundr 22/22, +1 Temp DT"),
                ]
                for idx, (act_key, act_name, dur, cost, yields) in enumerate(prep_acts):
                    with prep_cols[idx]:
                        st.caption(f"**{act_name}** ({dur})\n\nCost: `{cost}`\n\nYield: `{yields}`")
                        if st.button(f"⚡ Execute", key=f"btn_prep_{act_key}_tab1", use_container_width=True):
                            try:
                                upd_char, upd_ws, act_res = execute_fort_preparation_activity(character, world_state, act_key)
                                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, upd_ws, squad)
                                st.toast(f"✅ {act_res['title']} Complete! {act_res.get('next_threat_telegraph', '')}", icon="🏰")
                                st.rerun()
                            except Exception as e:
                                st.warning(str(e))


    # ITEM 1: In-Browser Procedural Web Audio API SFX Engine ($0.00)
    st.markdown(
        """
        <script>
        window.playTacticalSfx = function(type) {
          try {
            const AudioCtx = window.AudioContext || window.webkitAudioContext;
            if (!AudioCtx) return;
            if (!window._tacticalAudioCtx) {
              window._tacticalAudioCtx = new AudioCtx();
            }
            const ctx = window._tacticalAudioCtx;
            if (ctx.state === 'suspended') {
              ctx.resume();
            }
            const now = ctx.currentTime;
            
            if (type === 'strike') {
              const osc = ctx.createOscillator();
              const gain = ctx.createGain();
              osc.type = 'sawtooth';
              osc.frequency.setValueAtTime(740, now);
              osc.frequency.exponentialRampToValueAtTime(140, now + 0.12);
              gain.gain.setValueAtTime(0.35, now);
              gain.gain.exponentialRampToValueAtTime(0.001, now + 0.14);
              osc.connect(gain);
              gain.connect(ctx.destination);
              osc.start(now);
              osc.stop(now + 0.15);
            } else if (type === 'parry') {
              [1800, 2400].forEach((freq) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'sine';
                osc.frequency.setValueAtTime(freq, now);
                osc.frequency.exponentialRampToValueAtTime(freq * 0.9, now + 0.22);
                gain.gain.setValueAtTime(0.2, now);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.22);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(now);
                osc.stop(now + 0.23);
              });
            } else if (type === 'arcane') {
              const notes = [1046.5, 1318.5, 1567.9, 1975.5];
              notes.forEach((freq, idx) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'sine';
                const noteStart = now + (idx * 0.05);
                osc.frequency.setValueAtTime(freq, noteStart);
                gain.gain.setValueAtTime(0.18, noteStart);
                gain.gain.exponentialRampToValueAtTime(0.001, noteStart + 0.32);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(noteStart);
                osc.stop(noteStart + 0.34);
              });
            } else if (type === 'divine') {
              [220, 330, 440].forEach((freq) => {
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'triangle';
                osc.frequency.setValueAtTime(freq, now);
                gain.gain.setValueAtTime(0.01, now);
                gain.gain.linearRampToValueAtTime(0.18, now + 0.1);
                gain.gain.exponentialRampToValueAtTime(0.001, now + 0.55);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start(now);
                osc.stop(now + 0.6);
              });
            } else if (type === 'psionic') {
              const osc = ctx.createOscillator();
              const gain = ctx.createGain();
              osc.type = 'sine';
              osc.frequency.setValueAtTime(432, now);
              gain.gain.setValueAtTime(0.25, now);
              gain.gain.exponentialRampToValueAtTime(0.001, now + 0.45);
              osc.connect(gain);
              gain.connect(ctx.destination);
              osc.start(now);
              osc.stop(now + 0.48);
            } else if (type === 'stagger') {
              const osc = ctx.createOscillator();
              const gain = ctx.createGain();
              osc.type = 'sawtooth';
              osc.frequency.setValueAtTime(2600, now);
              osc.frequency.exponentialRampToValueAtTime(80, now + 0.35);
              gain.gain.setValueAtTime(0.35, now);
              gain.gain.exponentialRampToValueAtTime(0.001, now + 0.38);
              osc.connect(gain);
              gain.connect(ctx.destination);
              osc.start(now);
              osc.stop(now + 0.4);
            } else if (type === 'karrick') {
              const osc = ctx.createOscillator();
              const gain = ctx.createGain();
              osc.type = 'square';
              osc.frequency.setValueAtTime(110, now);
              osc.frequency.exponentialRampToValueAtTime(38, now + 0.42);
              gain.gain.setValueAtTime(0.3, now);
              gain.gain.exponentialRampToValueAtTime(0.001, now + 0.45);
              osc.connect(gain);
              gain.connect(ctx.destination);
              osc.start(now);
              osc.stop(now + 0.48);
            }
          } catch(e) {
            console.warn('Tactical audio error:', e);
          }
        };
        </script>
        <div style="background:rgba(15,23,42,0.7);border:1px solid #1e293b;border-radius:8px;padding:6px 12px;margin-bottom:10px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:6px;">
          <div style="font-size:0.80rem;color:#94a3b8;display:flex;align-items:center;gap:6px;">
            <span>🔊 <b>Tactical Audio Deck ($0.00 Web Audio Synthesis)</b></span>
          </div>
          <div style="display:flex;gap:5px;flex-wrap:wrap;">
            <button onclick="window.playTacticalSfx('strike')" style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">⚔️ Strike</button>
            <button onclick="window.playTacticalSfx('parry')" style="background:#1e293b;color:#f8fafc;border:1px solid #475569;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">🛡️ Parry</button>
            <button onclick="window.playTacticalSfx('arcane')" style="background:#1e293b;color:#38bdf8;border:1px solid #0284c7;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">✨ Arcane</button>
            <button onclick="window.playTacticalSfx('divine')" style="background:#1e293b;color:#fbbf24;border:1px solid #d97706;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">☀️ Divine</button>
            <button onclick="window.playTacticalSfx('psionic')" style="background:#1e293b;color:#c084fc;border:1px solid #9333ea;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">🧠 Psionic</button>
            <button onclick="window.playTacticalSfx('stagger')" style="background:#1e293b;color:#f87171;border:1px solid #dc2626;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">💥 Stagger</button>
            <button onclick="window.playTacticalSfx('karrick')" style="background:#1e293b;color:#facc15;border:1px solid #ca8a04;border-radius:4px;padding:3px 8px;font-size:0.75rem;cursor:pointer;">⚡ Karrick</button>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # --- 1. VISUAL NOVEL (VN) LIVE PARTY STAGE & DYNAMIC EXPRESSIONS (ITEM 4) ---
    with st.expander("🎭 Live Party Stage & Reactive Banter Engine (Fractured Reality VN Overlay)", expanded=True):
        party_banter = generate_party_banter(character, world_state, squad)
        stage_cols = st.columns(6)
        # Slot 1: Jarl Banki
        with stage_cols[0]:
            hp_pct = round((int(res.get("hp_current", 25)) / max(1, int(res.get("hp_max", 62)))) * 100)
            banki_b = party_banter.get("banki", {})
            expr = banki_b.get("mood", "⚔️ Sovereign")
            st.markdown(
                f"""
                <div class="vn-stage-card">
                  <div style="font-size:1.45rem;">👑⚡</div>
                  <div style="font-weight:bold;color:#f8fafc;font-size:0.88rem;">{character.get('name', 'Jarl Banki')}</div>
                  <div style="color:#38bdf8;font-size:0.75rem;">Lv.{character.get('level', 6)} Executive Producer</div>
                  <div style="color:#fbbf24;font-size:0.74rem;margin-top:2px;">{expr}</div>
                  <div style="color:#94a3b8;font-size:0.71rem;">HP {res.get('hp_current')}/{res.get('hp_max')} | BC {bcast.get('bc_wallet', 12510):,}</div>
                  <div class="vn-banter-bubble">“{banki_b.get('dialogue', 'Focus the firing solution.')}”</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        # Slots 2–5: Core Crossroads Assault Strike Force
        active_companions = [s for s in squad if s.get("active", True)][:4]
        icons = {
            "Ormundr": "🐉❄️",
            "Officer Miller": "🛡️🚓",
            "Julian Karrick": "💥🦎",
            "Maya Lin-Vance": "🗡️🐍",
            "Big Mike": "🚛⚡",
        }
        for idx, comp in enumerate(active_companions):
            with stage_cols[idx + 1]:
                c_name = comp.get("name", "Companion")
                c_icon = next((v for k, v in icons.items() if k in c_name), "⚔️🛡️")
                c_b = next((v for k, v in party_banter.items() if k in c_name), {"dialogue": "Holding the line.", "mood": comp.get("stance", "Vanguard")})
                st.markdown(
                    f"""
                    <div class="vn-stage-card">
                      <div style="font-size:1.45rem;">{c_icon}</div>
                      <div style="font-weight:bold;color:#f8fafc;font-size:0.85rem;">{c_name[:34]}</div>
                      <div style="color:#94a3b8;font-size:0.72rem;">Lv.{comp.get('level', 5)} {comp.get('role', '')[:24]}</div>
                      <div style="color:#10b981;font-size:0.74rem;margin-top:2px;">{c_b.get('mood', 'Vanguard')}</div>
                      <div style="color:#cbd5e1;font-size:0.71rem;">HP: {comp.get('hp', '100%')}</div>
                      <div class="vn-banter-bubble">“{c_b.get('dialogue', 'Perimeter secure.')}”</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        # Slot 6: Dynamic Active Hostile Boss / Threat Telegraph
        with stage_cols[5]:
            live_enemies = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
            if live_enemies:
                primary_boss = live_enemies[0]
                b_name = primary_boss.get("name", "Hostile Boss").replace("<", "&lt;").replace(">", "&gt;")
                b_hp = str(primary_boss.get("hp", "100%")).split(" (")[0]
                enc_rating = primary_boss.get("encounter_rating") or world_state.get("encounter_rating", "Level 3 Equivalent")
                boss_b = party_banter.get("boss", {"dialogue": primary_boss.get("telegraph", "Anchoring hostile node.")[:55], "mood": "Hostile Node"})
                other_cnt = len(live_enemies) - 1
                other_txt = (
                    f"+{other_cnt} Active Vanguard Unit(s) ({', '.join(e.get('name', '').split('—')[0].strip('[] ')[:20] for e in live_enemies[1:3])})"
                    if other_cnt > 0
                    else str(primary_boss.get("telegraph", ""))[:58]
                )
                st.markdown(
                    f"""
                    <div class="vn-stage-card-boss">
                      <div style="font-size:1.45rem;">🗼⚡</div>
                      <div style="font-weight:bold;color:#fecaca;font-size:0.84rem;">{b_name[:34]}</div>
                      <div style="color:#fca5a5;font-size:0.72rem;">{primary_boss.get('tier', 'Boss')} (HP {b_hp})</div>
                      <div style="color:#38bdf8;font-size:0.69rem;font-weight:600;margin-top:2px;">⚠️ {enc_rating}</div>
                      <div style="color:#fde047;font-size:0.72rem;margin-top:2px;">{other_txt}</div>
                      <div class="vn-banter-bubble" style="border-color:rgba(239,68,68,0.5);color:#fca5a5;">“{boss_b.get('dialogue', '')}”</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    """
                    <div class="vn-stage-card">
                      <div style="font-size:1.45rem;">🏆✨</div>
                      <div style="font-weight:bold;color:#10b981;font-size:0.86rem;">Sector Kill-Box Cleared</div>
                      <div style="color:#94a3b8;font-size:0.72rem;">0 Active Hostiles in Range</div>
                      <div style="color:#38bdf8;font-size:0.72rem;margin-top:4px;">Ready for Loot Harvest / Fast-Travel</div>
                      <div class="vn-banter-bubble">“Area secure. Sweep for salvage.”</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                # Automated Corpse Looting & Ley-Core Harvest Action (Suggestion 3)
                unlooted = [
                    e for e in world_state.get("enemy_subagents", [])
                    if (not e.get("active", True) or str(e.get("hp", "")).startswith("0/")) and not e.get("harvested", False)
                ]
                if unlooted:
                    if st.button(
                        f"🔪 Harvest All {len(unlooted)} Ley-Cores & Monster Chitin (0-Turn Post-Combat)",
                        key="btn_harvest_defeated_all",
                        use_container_width=True,
                    ):
                        h_res = harvest_all_defeated_hostiles(character, world_state)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(h_res["msg"], icon="🔪")
                        st.rerun()
    
    # --- 2. TACTICAL PRE-FLIGHT, 3-ACTION ECONOMY, BOSS STAGGER QTE & TRI-SYSTEM WAR-TITHE ---
    with st.expander("🎲 Tactical Combat Arena: 3-Action Economy (3/3 AP), Boss Stagger QTE & Tri-System War-Tithe", expanded=True):
        ensure_sponsor_bounties_and_polls(character, world_state)
        active_bounties_preview = [b for b in world_state.get("active_sponsor_bounties", []) if not b.get("completed")]
        if active_bounties_preview:
            b_summary = " | ".join(f"🏆 [{b['sponsor']}]: {b['title']} (+{b.get('bc_reward'):,} BC)" for b in active_bounties_preview[:2])
            st.info(f"**Active Cosmic Sponsor Bounties**: {b_summary}")
    
        # Item #3: Dynamic Faction & Syndicate War-Tithe Battlefield Modifiers
        tri_mods_live = evaluate_dynamic_tri_system_battlefield_modifiers(world_state)
        st.caption(
            f"⚖️ **Active Tri-System War-Tithe & Arena Modifiers**: `{tri_mods_live['telemetry_line']}`  \n"
            f"🤖 **Split-Brain Co-Director (Item #7)**: `Non-Blocking Visceral Choreographer + Gemini Showrunner ($0.00 Google AI Ultra)` | "
            f"🎨 **Image Director**: `{ai_cfg.get('image_model', 'flux-pro-direction-free')} ($0.00 Direction-Lock)`"
        )
    
        # Item #1: Tactical Combat Arena & 3-Action Economy (3/3 AP)
        ap_c1, ap_c2, ap_c3 = st.columns(3)
        std_catalog = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["standard_actions"]}
        bon_catalog = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["bonus_familiar_actions"]}
        mov_catalog = {a["id"]: a for a in TACTICAL_ACTION_CATALOG["movement_cover_strides"]}
        with ap_c1:
            st.session_state.sel_std_action = st.selectbox(
                "⚔️ [1/3 AP] Standard Action",
                options=["AUTO"] + list(std_catalog.keys()),
                format_func=lambda k: "AUTO (Infer from Action Prose)" if k == "AUTO" else f"{std_catalog[k]['label']} (+{std_catalog[k]['roll_bonus']} Roll, -{std_catalog[k]['dt_shred']} DT)",
                key="ui_sel_std_action",
            )
        with ap_c2:
            st.session_state.sel_bon_action = st.selectbox(
                "🐉 [2/3 AP] Bonus / Familiar Action",
                options=["AUTO"] + list(bon_catalog.keys()),
                format_func=lambda k: "AUTO (Infer from Action Prose)" if k == "AUTO" else f"{bon_catalog[k]['label']} (+{bon_catalog[k]['roll_bonus']} Roll, -{bon_catalog[k]['dt_shred']} DT)",
                key="ui_sel_bon_action",
            )
        with ap_c3:
            st.session_state.sel_mov_action = st.selectbox(
                "🛡️ [3/3 AP] Movement & Cover Stride",
                options=["AUTO"] + list(mov_catalog.keys()),
                format_func=lambda k: "AUTO (Infer from Action Prose)" if k == "AUTO" else f"{mov_catalog[k]['label']} (+{mov_catalog[k].get('defense_bonus', 2)} AC/DT)",
                key="ui_sel_mov_action",
            )
    
        # Item #2: Boss Stagger & Execution Phase (Visceral QTE Finishers & [LA-Unique] 1-of-1 Sovereign Relic Drop)
        qte_c1, qte_c2 = st.columns([2.4, 1.6])
        with qte_c1:
            selected_finisher = st.selectbox(
                "💥 Boss Stagger QTE Finisher (`0/100 Break Gauge` or `{{System Override: Karrick}}`)",
                options=list(STAGGER_FINISHER_CATALOG.keys()),
                format_func=lambda fk: f"{STAGGER_FINISHER_CATALOG[fk]['name']} ({STAGGER_FINISHER_CATALOG[fk]['pillar']}) — {STAGGER_FINISHER_CATALOG[fk]['visceral_effect']}",
                key="ui_sel_stagger_finisher",
            )
        with qte_c2:
            st.write("")
            if st.button("💥 Execute Stagger Finisher & Claim [LA-Unique] Relic", key="btn_exec_stagger_qte", use_container_width=True):
                fin_res = execute_boss_stagger_finisher_and_la_relic(
                    character=character,
                    world_state=world_state,
                    finisher_key=selected_finisher,
                    karrick_override=detect_karrick_system_override("", character, world_state).get("active", False),
                )
                if fin_res.get("executed"):
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    st.toast(fin_res.get("telemetry_line", "Stagger Finisher Executed!"), icon="💥")
                    if fin_res.get("la_relic_awarded"):
                        st.toast(f"🏆 LA-UNIQUE RELIC MINTED: {fin_res['la_relic_awarded']['name']}!", icon="🏆")
                    st.rerun()
                else:
                    st.warning(fin_res.get("reason", "Target not staggered."))

        # Worldwide Detangling Wave 5 Apex Boss Malakor Visceral QTE Finisher Interface
        is_wave_5 = int(world_state.get("current_wave", 0)) == 5
        malakor_in_enemies = next(
            (e for e in world_state.get("enemy_subagents", []) if "malakor" in str(e.get("id", "")).lower()),
            None,
        )
        if not malakor_in_enemies and world_state.get("malakor_state"):
            malakor_in_enemies = world_state.get("malakor_state")

        if (is_wave_5 or malakor_in_enemies) and malakor_in_enemies:
            m_hp = int(malakor_in_enemies.get("hp_current", malakor_in_enemies.get("hp", 300)))
            m_break = int(malakor_in_enemies.get("break_gauge", 100))
            m_staggered = bool(malakor_in_enemies.get("is_staggered", False)) or (m_break <= 0)
            in_qte_window = (m_hp <= 15) or (m_hp <= 30) or m_staggered

            if in_qte_window and malakor_in_enemies.get("active", True) and malakor_in_enemies.get("is_alive", True):
                st.markdown(
                    f"""
                    <div class="qte-finisher-card">
                      <div style="font-weight:bold; color:#fecaca; font-size:1.1rem; margin-bottom:4px;">
                        💥 [CRITICAL LAST ATTACK WINDOW // VISCERAL QTE FINISHER ACTIVE]
                      </div>
                      <div style="color:#fed7aa; font-size:0.85rem; margin-bottom:8px;">
                        Malakor HP: <b>{m_hp}/300</b> | Break Gauge: <b>{m_break}/100</b> | Phase: <b>Phase 3: Desperation Meltdown</b>
                      </div>
                      <div class="hud-code-box" style="border-left-color:#ef4444; color:#fca5a5; margin-bottom:10px;">
⚡ [TELEGRAPH // DETANGLED EXTINCTION SINGULARITY]: Malakor collapses inward into a swirling vortex of black-and-gold code; 1 turn until total gravitational detonation (4d10 True Damage to Fort and all defenders)! FINISH HIM NOW!
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                qte_options = [
                    ("DETANGLED_SEVERANCE_STRIKE", "Horizontal Square — Four-Fold Starmetal Severance (+45-100 True Dmg)"),
                    ("SAVAGE_FULCRUM", "Savage Fulcrum — Hydraulic Spine-Breaker (+50 True Dmg)"),
                    ("OVERCHARGE_SINGULARITY", "Overcharge Singularity Rail-Lance (+55 True Dmg)"),
                    ("GINNUNGAGAP_JAW", "Ormundr & Banki — Ginnungagap Extinction Jaw (+60 True Dmg)"),
                ]
                sel_qte = st.selectbox(
                    "Choose Visceral QTE Finisher:",
                    options=[o[0] for o in qte_options],
                    format_func=lambda k: next(o[1] for o in qte_options if o[0] == k),
                    key="sb_malakor_qte_choice",
                )
                if st.button("💥 UNLEASH VISCERAL FINISHER & CLAIM [LA-01] RELIC", type="primary", use_container_width=True, key="btn_exec_malakor_qte"):
                    fd20 = int(st.session_state.forced_d20_val) if int(st.session_state.get("forced_d20_val", 0)) > 0 else None
                    upd_char, upd_boss, qte_summary = execute_malakor_qte_finisher(
                        character=character,
                        boss_state=malakor_in_enemies,
                        action_choice=sel_qte,
                        forced_d20=fd20,
                    )
                    # Update world state enemies
                    world_state["enemy_subagents"] = [e for e in world_state.get("enemy_subagents", []) if str(e.get("id")) != str(upd_boss.get("id"))]
                    world_state["malakor_state"] = upd_boss
                    world_state["current_wave"] = 5
                    world_state["wave_active"] = False
                    world_state["event_phase"] = "COMPLETED"
                    world_state["active_threat"] = qte_summary.get("next_threat_telegraph", "Malakor vanquished! Sector 0 secured.")
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, world_state, squad)
                    st.toast(f"💥 {qte_summary['finisher_name']} EXECUTED! [LA-01] Aegis of the Detangled Archon CLAIMED!", icon="🏆")
                    st.rerun()
    
        st.divider()
        pf1, pf2, pf3, pf4 = st.columns([1.3, 2.2, 1.3, 1.2])
        with pf1:
            st.session_state.roll_attr_choice = st.selectbox(
                "Governing Attribute",
                options=["AUTO"] + list(ATTRIBUTE_KEYS),
                index=0,
            )
        with pf2:
            proto_keys = list(EXECUTION_PROTOCOLS.keys())
            st.session_state.roll_protocol_choice = st.selectbox(
                "Tri-System Execution Protocol",
                options=proto_keys,
                format_func=lambda k: EXECUTION_PROTOCOLS[k]["label"],
            )
        with pf3:
            st.session_state.tap_ormundr_blood_mp = st.checkbox(
                "🐍 Tap Ormundr Blood-MP (0% Strain)",
                value=st.session_state.tap_ormundr_blood_mp,
            )
            st.session_state.auto_render_scene = st.checkbox(
                "🎨 Auto-Render Scene Art",
                value=st.session_state.auto_render_scene,
            )
        with pf4:
            st.session_state.dc_override_val = st.number_input("DC Override (0=Auto)", 0, 30, int(st.session_state.dc_override_val))
            st.session_state.forced_d20_val = st.number_input("Force d20 (0=Live)", 0, 20, int(st.session_state.forced_d20_val))
    
        if st.session_state.last_compiled_context:
            ctx_info = st.session_state.last_compiled_context
            st.caption(
                f"📊 **Last Turn Context Budget**: `{ctx_info['total_tokens']:,} / {ctx_info['max_budget']:,} tokens` "
                f"(`{ctx_info['utilization_pct']}%`) | **0-Token Dormant Worldbook Entries Saved**: `{ctx_info['dormant_entries_saved']}`"
            )
    
    # --- 3. FRACTURED REALITY CHAT HISTORY (WINDOWED PAGING — UI-5) ---
    if "turns_to_show" not in st.session_state:
        st.session_state.turns_to_show = 5
    total_turns = len(turns)
    turns_to_show = st.session_state.turns_to_show
    if total_turns > turns_to_show:
        earlier_count = total_turns - turns_to_show
        c_btn1, c_btn2 = st.columns([2, 3])
        with c_btn1:
            if st.button(f"📜 Load Earlier Turns (+5) — [{earlier_count} earlier turns hidden]", key="btn_load_earlier_turns"):
                st.session_state.turns_to_show += 5
                st.rerun()
        with c_btn2:
            if st.button("📜 Show All Turns", key="btn_show_all_turns"):
                st.session_state.turns_to_show = total_turns
                st.rerun()
        for idx in range(earlier_count):
            old_turn = turns[idx]
            t_idx = int(old_turn.get("turn_index", idx + 1))
            with st.expander(f"📜 Turn #{t_idx}: {str(old_turn.get('player_action', ''))[:65]}... ({old_turn.get('model_used', 'AI')})", expanded=False):
                st.markdown(f"**Player Action**: {old_turn.get('player_action')}")
                st.markdown(f"**Narrative**: {str(old_turn.get('narrative_block', ''))[:350]}...")
                if old_turn.get("image_path") and os.path.exists(old_turn.get("image_path")):
                    st.image(old_turn.get("image_path"), width=400)

    visible_turns = turns[max(0, total_turns - turns_to_show):]
    for idx_rel, turn in enumerate(visible_turns):
        idx = max(0, total_turns - turns_to_show) + idx_rel
        t_id = int(turn.get("id", idx + 1))
        t_idx = int(turn.get("turn_index", idx + 1))
    
        # User Message Bubble
        with st.chat_message("user", avatar="🗡️"):
            st.markdown(f"**Turn #{t_idx}** — `{turn.get('timestamp', '')}`")
            st.markdown(turn.get("player_action", ""))
            u_c1, u_c2, u_c3 = st.columns([1, 1, 4])
            with u_c1:
                if st.button("⏪ Rewind Here", key=f"rewind_{t_id}"):
                    rw_res = rewind_turns_to_index(BASE_DIR, st.session_state.active_campaign_id, t_idx)
                    st.session_state.turn_swipes = {}
                    bk_file = rw_res.get("backup_filename", "pre_rewind.json")
                    st.toast(
                        f"Rewound to Turn #{t_idx} (State Restored: {rw_res.get('state_restored')})! "
                        f"Pre-rewind backup saved to backups/{bk_file}",
                        icon="⏪",
                    )
                    st.rerun()
            with u_c2:
                if st.button("🌿 Branch Timeline", key=f"branch_{t_id}"):
                    create_snapshot(BASE_DIR, st.session_state.active_campaign_id, f"Branch @ Turn #{t_idx}")
                    st.toast(f"Created Timeline Branch Snapshot at Turn #{t_idx}!", icon="🌿")
    
        # Assistant / Arbiter Maestro Bubble
        with st.chat_message("assistant", avatar="📺"):
            # Hydrate swipe variants from SQLite `swipes_json` or session_state
            db_swipes = turn.get("swipes")
            default_swipes = (
                db_swipes
                if isinstance(db_swipes, dict) and db_swipes.get("variants")
                else {
                    "variants": [
                        {
                            "announcer_block": turn.get("announcer_block", ""),
                            "narrative_block": turn.get("narrative_block", ""),
                            "model_used": turn.get("model_used", "seed"),
                        }
                    ],
                    "active_idx": 0,
                }
            )
            cached_sw = st.session_state.turn_swipes.get(t_id)
            if not cached_sw or cached_sw.get("variants") != default_swipes.get("variants"):
                st.session_state.turn_swipes[t_id] = default_swipes
            swipe_state = st.session_state.turn_swipes[t_id]
            variants = swipe_state["variants"]
            active_v_idx = min(len(variants) - 1, max(0, int(swipe_state.get("active_idx", 0))))
            active_variant = variants[active_v_idx]
    
            # Streamlined Unified Cognitive Reasoning & Autonomous World Simulation ("Thinking" Block)
            thinking_data = turn.get("thinking_process")
            with st.expander("🧠 System Cognitive Reasoning & World Simulation", expanded=False):
                if thinking_data:
                    th_tab1, th_tab2, th_tab3, th_tab4 = st.tabs([
                        "🎯 Tactical Roll & Intent",
                        "⚡ Tri-System Friction",
                        "🎙️ Desk & Audience Deliberations",
                        "🏰 Autonomous World Logistics",
                    ])
                    with th_tab1:
                        ti = thinking_data.get("tactical_intent", {})
                        st.markdown(
                            f"**Interpreted Action**: `{ti.get('player_action')}`\n\n"
                            f"- **Outcome Tier**: `{ti.get('tier_key')}` | **Protocol**: `{ti.get('protocol')}`\n"
                            f"- **Combat Impact**: `-{ti.get('damage_dealt')} HP` to `{ti.get('target')}` (Stagger Break: `{ti.get('stagger_break_gauge', '0%')}`)\n"
                            f"- **Ormundr Symbiotic Co-Action**: `{'Active (Breath & Flank)' if ti.get('ormundr_co_action') else 'Idle'}`\n"
                            f"- **Enemies Slain**: `{', '.join(ti.get('enemies_defeated')) if ti.get('enemies_defeated') else 'None'}`"
                        )
                    with th_tab2:
                        tc = thinking_data.get("tri_system_cognition", {})
                        st.markdown(
                            f"**Dominant Jurisdiction**: `{tc.get('dominant_system')}` | **Friction Index**: `{tc.get('friction_index')}%`\n"
                        )
                        for dec in tc.get("decrees", []):
                            st.markdown(f"- ⚡ **{dec.get('header', dec.get('system', 'SYSTEM'))}**: {dec.get('decree')}")
                    with th_tab3:
                        ba = thinking_data.get("broadcast_and_audience", {})
                        desk_info = ba.get("desk", {})
                        if desk_info:
                            st.markdown(
                                f"**🎙️ Studio Desk Deliberation**:\n"
                                f"- **{desk_info.get('host_lead', 'Maestro Vox-9')}**: *\"{desk_info.get('host_lead_text', '')}\"*\n"
                                f"- **{desk_info.get('host_rival', 'Executive Vex')}**: *\"{desk_info.get('host_rival_text', '')}\"*\n\n"
                                f"**Audience Tug-of-War**: 🌟 Fan Pool: `{ba.get('fan_pool_pct')}%` | 💀 Sabotage Pool: `{ba.get('sabotage_pool_pct')}%`\n\n"
                                f"**Latest Market Intervention**: *{ba.get('recent_intervention')}*"
                            )
                    with th_tab4:
                        ws_info = thinking_data.get("autonomous_world_simulation", {})
                        st.markdown(
                            f"**🏰 Citadel Garrison Operations**: {ws_info.get('citadel_log')}\n\n"
                            f"**🌍 Off-Scenario Movements**: `{ws_info.get('off_scenario_flashes', ['Factions scheming quietly'])[0]}`"
                        )
                        if ws_info.get("auto_loot_decrypted"):
                            st.markdown("**🎁 Autonomous Loot Decryption**:\n" + "\n".join([f"- {l}" for l in ws_info.get("auto_loot_decrypted")]))
                        if ws_info.get("new_achievements"):
                            st.markdown(f"**🏆 Unlocked Achievements**: `{', '.join(ws_info.get('new_achievements'))}`")
                        if ws_info.get("bounties_claimed"):
                            st.markdown(f"**🎯 Claimed Bounties**: `{', '.join(ws_info.get('bounties_claimed'))}`")
                else:
                    st.code(turn.get("kernel_block", ""), language="yaml")
                    if idx == len(turns) - 1 and st.session_state.last_subagent_intents:
                        for s_int in st.session_state.last_subagent_intents:
                            st.markdown(f"- 🛡️ **{s_int.get('name')}** (*{s_int.get('role')}*): {s_int.get('intent')}")
    
            # Block 2: [THE ANNOUNCER] Broadcast Overlay (HTML-safe with Markdown bold/italic & line-break support)
            import html as _html
            raw_announcer = str(active_variant.get("announcer_block", ""))
            safe_announcer = _html.escape(raw_announcer)
            safe_announcer = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", safe_announcer)
            safe_announcer = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", safe_announcer)
            safe_announcer = safe_announcer.replace("\n\n", "<br><br>").replace("\n", "<br>")
            st.markdown(
                f'<div class="announcer-callout">📺 {safe_announcer}</div>',
                unsafe_allow_html=True,
            )

            # Live Studio Desk & Audience Chat Ticker (shown on latest turn)
            if idx == len(turns) - 1:
                desk = world_state.get("showrunner_desk_dialogue", {})
                chat_feed = world_state.get("live_stream_chat", [])
                if desk or chat_feed:
                    desk_html = ""
                    if desk:
                        desk_html = (
                            f'<div style="background:#0f172a;border-left:4px solid #f59e0b;padding:6px 12px;margin:4px 0 6px 0;border-radius:4px;font-size:0.83rem;color:#cbd5e1;">'
                            f'🎙️ <strong>STUDIO DESK</strong> — <span style="color:#f59e0b;">{_html.escape(desk.get("host_lead", ""))}</span>: "{_html.escape(desk.get("host_lead_text", ""))}"<br>'
                            f'⚡ <span style="color:#94a3b8;">{_html.escape(desk.get("host_rival", ""))}</span>: "{_html.escape(desk.get("host_rival_text", ""))}"'
                            f'</div>'
                        )
                    chat_html = ""
                    if chat_feed:
                        recent_3 = chat_feed[-3:]
                        chips = []
                        for c in recent_3:
                            c_type = c.get("type", "NEUTRAL_OPPORTUNIST")
                            c_col = "#22c55e" if ("LOYALIST" in c_type or "FAN" in c_type) else ("#ef4444" if ("HOSTILE" in c_type or "HATER" in c_type) else "#38bdf8")
                            chips.append(f'<span style="color:{c_col};font-weight:600;">{_html.escape(c.get("handle", "@Viewer"))}</span>: "{_html.escape(c.get("text", ""))}"')
                        chat_html = (
                            f'<div style="background:#090d16;border:1px solid #1e293b;padding:5px 10px;margin-bottom:8px;border-radius:4px;font-size:0.78rem;font-family:monospace;color:#94a3b8;">'
                            f'💬 <strong>LIVE CHAT:</strong> {" &nbsp;|&nbsp; ".join(chips)}'
                            f'</div>'
                        )
                    st.markdown(desk_html + chat_html, unsafe_allow_html=True)
    
            # Block 3: NARRATIVE EXECUTION (or Inline Editor)
            if st.session_state.editing_turn_id == t_id:
                edited_nar = st.text_area("Edit Narrative Execution:", value=active_variant.get("narrative_block", ""), height=180, key=f"edit_area_{t_id}")
                ec1, ec2 = st.columns(2)
                with ec1:
                    if st.button("💾 Save Narrative Edit", key=f"save_edit_{t_id}", type="primary"):
                        active_variant["narrative_block"] = edited_nar
                        update_turn_log_entry(BASE_DIR, t_id, narrative_block=edited_nar, swipes_state=swipe_state)
                        st.session_state.editing_turn_id = None
                        st.rerun()
                with ec2:
                    if st.button("✖ Cancel", key=f"cancel_edit_{t_id}"):
                        st.session_state.editing_turn_id = None
                        st.rerun()
            else:
                raw_nar = str(active_variant.get("narrative_block", ""))
                # Protect any un-backticked <Skill Name> or <Sy-ERR0R!> angle brackets from being swallowed as raw HTML tags
                safe_nar = re.sub(r"(?<!`)(<[^`\n<>]+>)(?!`)", r"`\1`", raw_nar)
                st.markdown(safe_nar)
    
            # Optional Scene Image
            img_p = turn.get("image_path")
            if img_p and os.path.exists(img_p):
                st.image(img_p, caption=f"Sector-07882 Broadcast Feed — Turn #{t_idx}", use_container_width=True)
    
            # Block 4: [SYSTEM HUD] (HTML-escaped so <Sy-ERR0R!> and <3R0R1010> render visibly)
            safe_hud = _html.escape(str(turn.get("hud_block", "")))
            st.markdown(
                f'<div class="hud-code-box">{safe_hud}</div>',
                unsafe_allow_html=True,
            )
            st.caption(
                f"🤖 **Model**: `{active_variant.get('model_used', turn.get('model_used', 'seed'))}` | "
                f"🧮 **Prompt Tokens**: `{turn.get('tokens_used', 0):,}`"
            )
    
            # Fractured Reality / SillyTavern Action & Swipe Bar
            b_col1, b_col2, b_col3, b_col4, b_col5 = st.columns([0.8, 1.1, 0.8, 1.5, 1.8])
            with b_col1:
                if st.button("◀", key=f"swipe_prev_{t_id}", disabled=(active_v_idx <= 0)):
                    swipe_state["active_idx"] = max(0, active_v_idx - 1)
                    st.session_state.turn_swipes[t_id] = swipe_state
                    sel_v = variants[swipe_state["active_idx"]]
                    update_turn_log_entry(
                        BASE_DIR,
                        t_id,
                        announcer_block=sel_v.get("announcer_block"),
                        narrative_block=sel_v.get("narrative_block"),
                        model_used=sel_v.get("model_used"),
                        swipes_state=swipe_state,
                    )
                    st.rerun()
            with b_col2:
                st.caption(f"Swipe `{active_v_idx + 1}/{len(variants)}`")
            with b_col3:
                if st.button("▶", key=f"swipe_next_{t_id}", disabled=(active_v_idx >= len(variants) - 1)):
                    swipe_state["active_idx"] = min(len(variants) - 1, active_v_idx + 1)
                    st.session_state.turn_swipes[t_id] = swipe_state
                    sel_v = variants[swipe_state["active_idx"]]
                    update_turn_log_entry(
                        BASE_DIR,
                        t_id,
                        announcer_block=sel_v.get("announcer_block"),
                        narrative_block=sel_v.get("narrative_block"),
                        model_used=sel_v.get("model_used"),
                        swipes_state=swipe_state,
                    )
                    st.rerun()
            with b_col4:
                if st.button("🔄 Swipe / Regenerate", key=f"regen_{t_id}"):
                    with st.spinner("Regenerating alternative narrative swipe via Multi-AI Switch..."):
                        k_tel = roll_kernel_telemetry(
                            action_text=turn.get("player_action", "Execute tactical maneuver"),
                            character=character,
                            explicit_attr=st.session_state.roll_attr_choice,
                            use_ormundr_blood_mp=st.session_state.tap_ormundr_blood_mp,
                            protocol_key=st.session_state.roll_protocol_choice,
                            world_state=world_state,
                        )
                        c_ctx = compile_master_turn_prompt(
                            character, world_state, squad, turns[:idx], k_tel, [], worldbook, context_cfg
                        )
                        alt_res = execute_master_turn_resolution(c_ctx, k_tel, character, world_state, api_key, ai_cfg)
                        variants.append(
                            {
                                "announcer_block": alt_res["announcer_block"],
                                "narrative_block": alt_res["narrative_block"],
                                "model_used": f"{alt_res['model_used']} (Swipe #{len(variants)+1})",
                            }
                        )
                        swipe_state["variants"] = variants
                        swipe_state["active_idx"] = len(variants) - 1
                        st.session_state.turn_swipes[t_id] = swipe_state
                        update_turn_log_entry(
                            BASE_DIR,
                            t_id,
                            announcer_block=alt_res["announcer_block"],
                            narrative_block=alt_res["narrative_block"],
                            model_used=f"{alt_res['model_used']} (Swipe #{len(variants)})",
                            swipes_state=swipe_state,
                        )
                        st.rerun()
            with b_col5:
                sub_b1, sub_b2 = st.columns(2)
                with sub_b1:
                    if st.button("✏️ Edit", key=f"btn_edit_{t_id}"):
                        st.session_state.editing_turn_id = t_id
                        st.rerun()
                with sub_b2:
                    if st.button("🎨 Render", key=f"btn_art_{t_id}"):
                        with st.spinner("Generating scene render..."):
                            new_img, msg = generate_tactical_scene_image(
                                active_variant.get("narrative_block", ""), BASE_DIR, api_key, ai_cfg
                            )
                            if new_img:
                                attach_image_to_latest_turn(BASE_DIR, st.session_state.active_campaign_id, new_img)
                                st.toast(msg, icon="🎨")
                                st.rerun()
                            else:
                                st.warning(msg)
    
    active_qr_enemies = [e for e in world_state.get("enemy_subagents", []) if e.get("active", True)]
    lead_target_name = active_qr_enemies[0]["name"] if active_qr_enemies else "the <Sy-ERR0R!> Relay Spire"
    sec_target_name = active_qr_enemies[1]["name"] if len(active_qr_enemies) > 1 else lead_target_name
    cur_loc_short = str(world_state.get("current_location", "Route 31/57 Crossroads"))[:48]
    st.markdown(f"##### ⚡ Tactical Quick-Reply (QR) Macros — `{cur_loc_short}`")
    qr_cols = st.columns(5)
    qr_macros = [
        (
            "🐉 Ginnungagap Breath + Web-Yank",
            f"Unleash Ormundr's [Ginnungagap Thermal-Shock Breath] (4d8+6 Fire/Cold + 3d6 Structural Shatter) into {lead_target_name}, then fire a Weaver-Silk Grapple from the Left Bracer to yank {sec_target_name} off-balance!",
        ),
        (
            "🔨 Weaver-Breaker + Hel-Typer",
            f"Fire a Raidho+Kenaz+Thurisaz .45 ACP burst from 'Hel-Typer' into {sec_target_name}, then leap forward with 'Weaver-Breaker' (40,000V Mjölnir Grounding) and trigger [Kinetic Fulcrum Rip] to crush its armor into the asphalt!",
        ),
        (
            "🚛 Big Mike 60-MPH Mack Ram",
            f"Signal Big Mike over the Bindrune #4 Galdr Link to floor Mack Anthem #1 ('The Iron Chariot') at 60 MPH with the 50,000V 12-Point Stag Antler Bull-Bar into {lead_target_name} while Julian fires a 40mm Thermobaric Shell!",
        ),
        (
            "🛡️ Officer Miller & Maya Pincer",
            f"Have Officer Miller ('The Wall') slam his Bear-Claw Tower Shield (DT 9, 2d8+4 Seismic Bash) into {sec_target_name}, while Maya injects me with a Panacea Auto-Injector (+25 HP) and flanks with her Shadow-Viper!",
        ),
        (
            "⚡ Spend +4 Points & Lv.6 Token" if int(character.get("unspent_upgrades", {}).get("attribute_points", 0)) > 0 else "🔪 Harvest Cores & Recon Sector",
            (
                f"Spend my +4 Unspent Attribute Points (+2 CON, +2 DEX) and use my Lv.6 Skill Evolution Token right now as Ormundr's 6-ft wings launch us straight onto {lead_target_name}!"
                if int(character.get("unspent_upgrades", {}).get("attribute_points", 0)) > 0
                else f"Use 'Fafnir's Tooth' to harvest all remaining Monster Ley-Cores and Copper-Chitin plates at {cur_loc_short}, then recon the next Sector-07882 Quarantine Vector!"
            ),
        ),
    ]
    for i, (label, macro_prompt) in enumerate(qr_macros):
        with qr_cols[i]:
            if st.button(label, key=f"qr_btn_{i}", use_container_width=True):
                execute_and_commit_turn(
                    macro_prompt,
                    character,
                    world_state,
                    squad,
                    turns,
                    st.session_state.active_campaign_id,
                )
                st.rerun()
    
    # --- 4. SYSTEM QUERY ARCHIVE DISPLAY & ZERO-TURN SKILL LOOKUP ---
    if st.session_state.last_system_query_result:
        q_res = st.session_state.last_system_query_result
        with st.container():
            st.markdown(
                f"""
                <div style="border: 2px solid #38bdf8; background: linear-gradient(135deg, #091224 0%, #0f1d3a 100%); border-radius: 10px; padding: 16px; margin-bottom: 16px; box-shadow: 0 4px 16px rgba(56, 189, 248, 0.25);">
                    <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 8px; margin-bottom: 12px;">
                        <span style="color: #38bdf8; font-weight: bold; font-size: 1.15rem;">📜 [SYSTEM KERNEL // ARCHIVE DATABASE ENTRY]</span>
                        <span style="color: #94a3b8; font-size: 0.85rem;">Engine: <code>{q_res.get('model_used')}</code> ({q_res.get('latency_ms', 0)}ms) | <em>Zero-Turn (0 HP / 0 STA Cost)</em></span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(q_res.get("response_text", ""))
            c_dis, _ = st.columns([1, 5])
            with c_dis:
                if st.button("❌ Dismiss System Card", key="btn_dismiss_sys_archive"):
                    st.session_state.last_system_query_result = None
                    st.rerun()
            st.divider()
    
    with st.expander("🔍 [System] Archive, Core 3-Action Economy & 30 Umbrella [Skill Tags] (Instant Zero-Turn Inquiry)", expanded=False):
        st.caption(
            "Ask rules, inspect known skills, browse the **Core 3-Action Economy (3/3 AP)** and **30 Umbrella `[Skill Tags]`** "
            "(pruned from 805 grouped verbs for fast tactical selection), or unlock new skills without advancing combat turns."
        )
        char_skills = [sk.get("name", "") for sk in character.get("skills", []) if sk.get("name")]
        known_low = {s.lower() for s in char_skills}
        unlearned_skills = [
            u["name"] for u in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.values() if u["name"].lower() not in known_low
        ]
        all_u_tags_exp = load_universal_skill_tag_matrix()
    
        # Pruned down from 805 verbs to snappy Core 3-Action Economy & clean Umbrella Tags
        core_3ap_entries = [
            f"[3/3 AP STANDARD] {std['label']}" for std in TACTICAL_ACTION_CATALOG["standard_actions"]
        ] + [
            f"[3/3 AP BONUS] {bon['label']}" for bon in TACTICAL_ACTION_CATALOG["bonus_familiar_actions"]
        ] + [
            f"[3/3 AP STRIDE] {mov['label']}" for mov in TACTICAL_ACTION_CATALOG["movement_cover_strides"]
        ]
        clean_umbrella_tags = []
        seen_ut = set()
        for t in all_u_tags_exp:
            ut_name = t.get("tag_name", "").strip()
            if ut_name and ut_name not in seen_ut:
                seen_ut.add(ut_name)
                clean_umbrella_tags.append(f"[UMBRELLA TAG] {ut_name} ({t.get('pillar', 'Universal')})")
    
        dropdown_options = (
            ["-- Select a Known Skill, 3/3 AP Action, or Umbrella [Skill Tag] --"]
            + [f"[KNOWN] {s}" for s in char_skills]
            + core_3ap_entries
            + clean_umbrella_tags[:30]
            + [f"[UNLOCKABLE] {u}" for u in unlearned_skills]
        )
        q_s1, q_s2, q_s3, q_s4, q_s5 = st.columns([2.2, 0.95, 1.05, 1.15, 1.25])
        with q_s1:
            selected_lookup_skill = st.selectbox(
                "Select Known Skill, Unlearned Skill, or Universal [Skill Tag]:",
                options=dropdown_options,
                index=1 if len(dropdown_options) > 1 else 0,
                key="sb_lookup_skill",
            )
        raw_sel_skill = re.sub(r"^\[(?:KNOWN|UNLOCKABLE|UNIVERSAL TAG)\]\s*", "", str(selected_lookup_skill or "")).strip()
        clean_sel_skill = raw_sel_skill.split("->")[-1].strip() if "->" in raw_sel_skill else raw_sel_skill
        is_sel_unlockable = str(selected_lookup_skill or "").startswith(("[UNLOCKABLE]", "[UNIVERSAL TAG]"))
        with q_s2:
            st.write("")
            st.write("")
            if st.button("📜 Inspect", key="btn_inspect_skill", use_container_width=True):
                if clean_sel_skill and not clean_sel_skill.startswith("--"):
                    with st.spinner(f"Accessing System matrix for {clean_sel_skill}..."):
                        handle_system_query(
                            f"[System: Query - What is the skill {clean_sel_skill}?]",
                            character,
                            world_state,
                            worldbook,
                            api_key,
                            ai_cfg,
                        )
                    st.rerun()
            if is_sel_unlockable and st.button("⚡ Unlock (BC)", key="btn_unlock_sel_skill", use_container_width=True):
                with st.spinner(f"Unlocking {clean_sel_skill} onto Soul-Core Matrix..."):
                    handle_system_query(
                        f"[System: Unlock Skill <{clean_sel_skill}>]",
                        character,
                        world_state,
                        worldbook,
                        api_key,
                        ai_cfg,
                    )
                st.rerun()
        with q_s3:
            st.write("")
            st.write("")
            if st.button("📋 Known Skills", key="btn_inspect_all_skills", use_container_width=True):
                handle_system_query(
                    "{OOC: [System] Display each of my skills and their Rank and what that allows me to do. Also briefly list what is new in higher ranks for each skill}",
                    character,
                    world_state,
                    worldbook,
                    api_key,
                    ai_cfg,
                )
                st.rerun()
        with q_s4:
            st.write("")
            st.write("")
            if st.button("🔓 Unlearned Skills", key="btn_inspect_unlearned_skills", use_container_width=True):
                handle_system_query(
                    "[System: What about [Skills] I do not currently know? How do I learn them?]",
                    character,
                    world_state,
                    worldbook,
                    api_key,
                    ai_cfg,
                )
                st.rerun()
        with q_s5:
            st.write("")
            st.write("")
            if st.button("🏷️ All 30 [Skill Tags]", key="btn_inspect_all_skill_tags", use_container_width=True):
                handle_system_query(
                    "[System: Query - Show all 30 Universal [Skill Tags] and Grouped Actions]",
                    character,
                    world_state,
                    worldbook,
                    api_key,
                    ai_cfg,
                )
                st.rerun()
    
    # --- 5. FRACTURED REALITY CONTEXT-AWARE QUICK-REPLY (QR) MACRO BAR ---

with tab_geospatial:
    st.markdown("### 🗺️ Full-Width Geospatial Tactical Command & 44 USGS Map Plates")
    vis_snap = write_sanitized_visible_room_snapshot(world_state, character)
    karrick_check = detect_karrick_system_override("", character, world_state)
    is_override = karrick_check.get("active", False)
    if vis_snap.get("scene_gate_locked", False):
        if is_override:
            st.success("⚡ **[SCENE-GATE BYPASSED VIA {{System Override: Karrick}}]** Root clearance active — all zonal transit unsealed.")
        else:
            st.error("⛔ **[SCENE-GATE LOCKOUT ACTIVE]** Combat encounter in progress. Fast-travel and room transitions are sealed until resolved, or overridden via `{{System Override: Karrick}}`.")

    col_map_plates, col_map_svg = st.columns([1.1, 1.0])
    with col_map_plates:
        st.markdown("##### 🗺️ 44 USGS Topo & LiDAR Plates (Sector-07882)")
        m_sec_col, m_lay_col = st.columns(2)
        with m_sec_col:
            selected_sector = st.selectbox("Atlas Sector", options=list(SECTORS.keys()), index=0, format_func=lambda s: SECTORS[s]["name"], key="tab_atlas_sector_select")
        with m_lay_col:
            selected_layer = st.selectbox("Map Layer", options=list(LAYERS.keys()), index=0, format_func=lambda l: LAYERS[l]["label"], key="tab_atlas_layer_select")
        try:
            img_path, telem = render_sector_layer(sector_id=selected_sector, layer_id=selected_layer, player_state=character)
            if os.path.exists(img_path):
                st.image(img_path, caption=f"{SECTORS[selected_sector]['name']} — {LAYERS[selected_layer]['label']}", use_container_width=True)
            st.caption(f"📍 **Center GPS**: `{SECTORS[selected_sector]['center_gps']}` | **Elevation**: `{telem.get('collar_asl_ft', 460)} ft ASL` | **Radius**: `{SECTORS[selected_sector]['radius_miles']} mi`")
            
            # ITEM 2: Interactive Tactical GIS Radar HUD Overlay
            st.markdown("###### 🛰️ Interactive Tactical LiDAR Radar HUD")
            sel_wp = st.selectbox(
                "Target Landmark Waypoint Vector",
                options=list(WAYPOINT_LANDMARKS.keys()),
                index=0,
                format_func=lambda k: f"{WAYPOINT_LANDMARKS[k]['icon']} {WAYPOINT_LANDMARKS[k]['name']} ({WAYPOINT_LANDMARKS[k]['asl_ft']} ft ASL)",
                key="sb_target_radar_wp",
            )
            st.components.v1.html(render_tactical_radar_svg(character, world_state, sel_wp), height=300)
        except Exception as e:
            st.warning(f"Could not render map plate: {e}")
    with col_map_svg:
        st.markdown("##### 📍 Tri-System Tactical Vector Map (SVG)")
        st.components.v1.html(render_sector_07882_svg_map(world_state), height=300)
        for z in world_state.get("zones", []):
            st.caption(f"• **{z.get('id')}**: {z.get('name')} — `{z.get('status')}`")

with tab_forge:
    st.markdown("### ⚒️ Runic Forge, Panoply & Slag-Citadel")
    # MECH-3: Jarl Banki Shapeshift Form Selector
    cur_form_key = character.get("active_form", "HUMANOID_TECH_JARL")
    if cur_form_key not in SHAPESHIFTING_FORMS:
        cur_form_key = "HUMANOID_TECH_JARL"
    cur_form_meta = SHAPESHIFTING_FORMS[cur_form_key]
    st.markdown("##### 🐺 Jarl Banki Shapeshifting Sovereignty (Active Physical Form)")
    form_col1, form_col2 = st.columns([1.5, 2.5])
    with form_col1:
        sel_form = st.selectbox(
            "Active Biological / Runic Form",
            options=list(SHAPESHIFTING_FORMS.keys()),
            index=list(SHAPESHIFTING_FORMS.keys()).index(cur_form_key),
            format_func=lambda k: f"{SHAPESHIFTING_FORMS[k]['name']} (+{SHAPESHIFTING_FORMS[k]['natural_dt_bonus']} DT)",
            key="sb_shapeshift_form_select",
        )
        if sel_form != cur_form_key:
            shift_res = set_character_shapeshift_form(character, sel_form)
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast(shift_res["log"], icon="🐺")
            st.rerun()
    with form_col2:
        st.info(f"**{cur_form_meta['name']}**: {cur_form_meta['description']}\n\n• **Natural DT**: `+{cur_form_meta['natural_dt_bonus']}` | **Attack**: `{cur_form_meta['attack_profile']}` | **Perks**: `{cur_form_meta['perks']}`")

    # UI-4: Visual 5-Slot Tactical Equipment Paper-Doll
    st.markdown("##### 🪓 Jarl Banki Equipped Panoply (5 Visual Slots — Strictly Manual)")
    st.caption("Banki's active form is sovereign. Automated turns cannot swap equipment; gear changes require manual player action.")
    eq_items = character.setdefault("equipment", [])
    p_cols = st.columns(5)
    slot_labels = [
        ("Primary Melee", "⚔️", 0),
        ("Secondary / Ballistics", "🔫", 1),
        ("Body Armor", "🛡️", 2),
        ("Relic Accessory", "💍", 3),
        ("Ormundr Link", "🐉", 4),
    ]
    for col, (slot_title, icon, s_idx) in zip(p_cols, slot_labels):
        with col:
            if s_idx < len(eq_items):
                eq_entry = eq_items[s_idx]
                st.markdown(
                    f"""<div style="background:rgba(30,41,59,0.9);border:2px solid #38bdf8;border-radius:8px;padding:8px;min-height:165px;text-align:center;">
                      <div style="font-size:1.6rem;">{icon}</div>
                      <div style="font-size:0.72rem;color:#94a3b8;font-weight:bold;text-transform:uppercase;">{slot_title}</div>
                      <div style="font-size:0.82rem;color:#f8fafc;font-weight:bold;margin-top:2px;">{eq_entry.get('name', 'Equipped')[:30]}</div>
                      <div style="font-size:0.69rem;color:#38bdf8;margin-top:2px;">{eq_entry.get('stats', '')[:40]}</div>
                      <div style="font-size:0.68rem;color:#cbd5e1;margin-top:2px;">Durability: {eq_entry.get('durability', '100%')[:20]}</div>
                    </div>""",
                    unsafe_allow_html=True,
                )
                if st.button("🎒 Unequip", key=f"btn_unequip_slot_{s_idx}", use_container_width=True):
                    manual_unequip_item(character, s_idx)
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    st.toast(f"Unequipped {eq_entry.get('name')} to backpack!", icon="🎒")
                    st.rerun()
            else:
                st.markdown(
                    f"""<div style="background:rgba(15,23,42,0.6);border:1px dashed #475569;border-radius:8px;padding:8px;min-height:165px;text-align:center;">
                      <div style="font-size:1.6rem;opacity:0.4;">{icon}</div>
                      <div style="font-size:0.72rem;color:#64748b;font-weight:bold;text-transform:uppercase;">{slot_title}</div>
                      <div style="font-size:0.80rem;color:#64748b;margin-top:16px;">[Empty Slot]</div>
                    </div>""",
                    unsafe_allow_html=True,
                )

    # UI-4: Backpack Inventory Grid
    st.markdown("##### 🎒 Backpack & Staged Storage (Crafted & Discovered Loot)")
    inv_items = character.setdefault("inventory", [])
    if not inv_items:
        st.info("Backpack is currently empty. Items crafted in the Modular Forge or harvested from enemies land here.")
    else:
        inv_cols = st.columns(min(3, max(1, len(inv_items))))
        for i_idx, item_entry in enumerate(inv_items):
            with inv_cols[i_idx % len(inv_cols)]:
                st.markdown(
                    f"""<div style="background:#0f172a;border:1px solid #334155;border-radius:6px;padding:8px;margin-bottom:6px;">
                      <div style="font-weight:bold;color:#fde047;font-size:0.84rem;">📦 {item_entry.get('name', 'Item')[:32]}</div>
                      <div style="font-size:0.72rem;color:#94a3b8;">Slot: {item_entry.get('slot', item_entry.get('type', 'General'))}</div>
                      <div style="font-size:0.70rem;color:#38bdf8;">Stats: {item_entry.get('stats', 'N/A')[:40]}</div>
                    </div>""",
                    unsafe_allow_html=True,
                )
                if st.button("⚔️ Equip to Active Panoply", key=f"btn_equip_inv_{i_idx}", use_container_width=True):
                    manual_equip_item(character, i_idx)
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    st.toast(f"Equipped {item_entry.get('name')}!", icon="⚔️")
                    st.rerun()

    st.divider()
    st.markdown("##### ⚒️ Modular Forge & Lisbeth Calibration Engine (+1 to +10)")
    st.caption("Craft a unified base chassis (Tiers 1–4), calibrate +1 to +10, and imbue with Arcane, Divine, or Psionic magic.")
    f_col1, f_col2 = st.columns(2)
    with f_col1:
        c_item_name = st.text_input("Base Item Name", value="Dvergr Slag-Cleaver", key="tab_forge_item_name")
        c_slot = st.selectbox("Equipment Slot", ["Primary Melee", "Secondary Melee", "Ranged Ballistics", "Body Armor", "Relic Accessory"], key="tab_forge_item_slot")
    with f_col2:
        c_tier = st.selectbox("Material Tier", [1, 2, 3, 4], index=1, format_func=lambda t: f"Tier {t}: {BASE_MATERIAL_TIERS[t]['name'][:28]}... ({BASE_MATERIAL_TIERS[t]['max_imbue_slots']} Slots)", key="tab_forge_material_tier")
        c_plus = st.slider("Lisbeth Calibration (+1 to +10)", 0, 10, 4, key="tab_forge_calibration_slider")
    max_slots_avail = BASE_MATERIAL_TIERS[c_tier]["max_imbue_slots"]
    c_enchants = st.multiselect(f"Magical Imbuements (Max {max_slots_avail} Slots for Tier {c_tier})", ["ARCANE", "DIVINE", "PSIONIC"], default=["ARCANE"] if max_slots_avail >= 1 else [], key="tab_forge_enchant_multiselect")
    if st.button("🔨 Forge & Calibrate Unified Item (Lands in Backpack)", use_container_width=True, type="primary"):
        karrick_check = detect_karrick_system_override("", character, world_state)
        craft_result = craft_and_enchant_unified_item(character=character, base_item_name=c_item_name, slot=c_slot, material_tier=c_tier, smithing_plus=c_plus, enchant_traditions=c_enchants, karrick_override=karrick_check.get("active", False))
        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
        st.toast(f"Forged {craft_result['item']['name']} successfully into backpack!", icon="⚒️")
        st.rerun()

    st.divider()
    st.markdown("##### ᛟ Embedded Historical Elder Futhark Samruner Studio (Proposal UI-3)")
    st.caption("Authentic 2nd–8th century CE shared-stave (samruner) reconstruction: carve staves on polar sun-wheel and orthogonal grids right inside System RPG ($0.00 Cost).")
    forge_html_path = os.path.join(BASE_DIR, "bindrune_forge.html")
    if not os.path.exists(forge_html_path):
        forge_html_path = os.path.join(BASE_DIR, "bindrune_forge", "index.html")
    if os.path.exists(forge_html_path):
        with open(forge_html_path, "r", encoding="utf-8") as f_bf:
            forge_html_raw = f_bf.read()
        st.components.v1.html(forge_html_raw, height=760, scrolling=True)
    else:
        st.warning("bindrune_forge.html not found.")

    st.divider()
    with st.expander("🏰 100 Belvidere Slag-Citadel Core & Garrison Operations", expanded=True):
        cit = world_state.setdefault("citadel", {
            "structural_integrity": 88,
            "ward_capacitor": 94,
            "slag_scrap": 120,
            "runic_flux": 45,
            "active_sorties": [],
        })
        cit_s = world_state.get("citadel_state", {})
        c_core_lvl = cit_s.get('core_level', 2)
        c_def = cit_s.get('defense_rating', 78)
        c_mor = cit_s.get('garrison_morale', 94)
        c_civ = cit_s.get('protected_civilians', 43)

        c_stat_col1, c_stat_col2 = st.columns([1.5, 1.0])
        with c_stat_col1:
            st.markdown(
                f"**Citadel Core Lv.{c_core_lvl}** | "
                f"🛡️ Defense: `{c_def}` | "
                f"🔥 Morale: `{c_mor}%` | "
                f"👥 Civilians Protected: `{c_civ}`"
            )
            st.caption(f"📋 **Last Garrison Intelligence Report**: {cit_s.get('last_garrison_report', 'Perimeter patrols active along Route 57 and Pohatcong Ridge.')}")
        with c_stat_col2:
            st.markdown(
                f"🔋 **Ward Barrier**: `{cit.get('ward_capacitor', 94)}%` | "
                f"⚒️ **Slag Scrap**: `{cit.get('slag_scrap', 120)}` | "
                f"⚡ **Flux**: `{cit.get('runic_flux', 45)}`"
            )

        facs = cit_s.get("facilities", {})
        if facs:
            st.markdown("###### 🏗️ Slag-Citadel Upgrades")
            for f_key, f_data in facs.items():
                f_lvl = int(f_data.get("level", 1))
                f_max = int(f_data.get("max_level", 3))
                f_cost = int(f_data.get("upgrade_bc_cost", 2500)) * f_lvl
                st.markdown(f"• **{f_data.get('name')}** (`Lv.{f_lvl}/{f_max}`) — *{f_data.get('effect_summary')}*")
                if f_lvl < f_max:
                    if st.button(f"⬆️ Upgrade {f_data.get('name')} ({f_cost:,} BC)", key=f"upg_{f_key}", use_container_width=True):
                        ok_u, msg_u = upgrade_citadel_facility(f_key, character, world_state)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(msg_u, icon="🏰" if ok_u else "⚠️")
                        st.rerun()

        # ITEM 5: Garrison Strategic Dispatch Operations
        st.markdown("###### 🚀 Garrison Strategic Dispatch Operations (Sector Sorties)")
        st.caption("Deploy garrison units on autonomous tactical sorties across the Delaware Valley for strategic yields.")
        op_cols = st.columns(2)
        for idx, (op_key, op_data) in enumerate(CITADEL_OPERATIONS.items()):
            with op_cols[idx % 2]:
                st.markdown(
                    f"""<div style="background:rgba(15,23,42,0.7);border:1px solid #334155;border-radius:7px;padding:8px;margin-bottom:8px;">
                      <div style="font-weight:bold;color:#f8fafc;font-size:0.85rem;">{op_data['icon']} {op_data['title']}</div>
                      <div style="color:#94a3b8;font-size:0.75rem;">Assigned: <span style="color:#38bdf8;">{op_data['assigned_unit']}</span> | Duration: {op_data['duration_turns']} Turns</div>
                      <div style="color:#cbd5e1;font-size:0.73rem;margin-top:3px;">{op_data['description']}</div>
                      <div style="color:#10b981;font-size:0.72rem;margin-top:3px;"><b>Yield</b>: {op_data['yield_summary']}</div>
                    </div>""",
                    unsafe_allow_html=True,
                )
                if st.button(f"🚀 Dispatch: {op_data['title'][:28]}", key=f"btn_dispatch_{op_key}", use_container_width=True):
                    dispatch_res = dispatch_citadel_operation(character, world_state, op_key)
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    if dispatch_res["success"]:
                        st.toast(dispatch_res["msg"], icon="🚀")
                    else:
                        st.warning(dispatch_res["msg"])
                    st.rerun()

        # Worldwide Detangling Wave Preparation Operations in Citadel Tab
        if world_state.get("event_phase") == "THREE_HOUR_PREP" and world_state.get("prep_time_remaining_seconds", 0) > 0:
            st.divider()
            st.markdown("##### 🛡️ Worldwide Detangling Wave Preparation Protocols (180-Minute Countdown)")
            prep_cols_tab3 = st.columns(5)
            prep_acts_tab3 = [
                ("SCAVENGE_PERIMETER", "Scavenge Perimeter", "30m", "15 STA", "+30 Scrap, +12 Flux"),
                ("TUNE_WARD", "Tune Ley-Ward", "30m", "12 MP, 15 Flux", "+6% Ward, +2 Def"),
                ("REINFORCE_SLAG_WALL", "Reinforce Wall", "45m", "20 STA, 25 Scrap", "+6% Integrity, +3 Def"),
                ("SCOUT_APPROACHES", "Scout Approaches", "30m", "10 STA", "Seismic Grid (+2 Init)"),
                ("EQUIP_TUNE_GEAR", "Tune Gear & Ormundr", "45m", "10 STA, 8 MP, 10 Scrap/Flux", "Ormundr 22/22, +1 Temp DT"),
            ]
            for p_idx, (p_key, p_name, p_dur, p_cost, p_yields) in enumerate(prep_acts_tab3):
                with prep_cols_tab3[p_idx]:
                    st.caption(f"**{p_name}** ({p_dur})\n\nCost: `{p_cost}`\n\nYield: `{p_yields}`")
                    if st.button(f"⚡ Execute", key=f"btn_prep_{p_key}_tab3", use_container_width=True):
                        try:
                            upd_char, upd_ws, p_res = execute_fort_preparation_activity(character, world_state, p_key)
                            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, upd_ws, squad)
                            st.toast(f"✅ {p_res['title']} Complete! {p_res.get('next_threat_telegraph', '')}", icon="🏰")
                            st.rerun()
                        except Exception as e:
                            st.warning(str(e))

        # Citadel Gear Re-Fit & Mortal Artifact Calibration Bench
        st.divider()
        st.markdown("##### 🛠️ Citadel Gear Re-Fit Bench // Mortal Artifact Calibration")
        st.caption(
            "**Planetary Restructuring Doctrine**: Zero wipes! All weapons, armor, accessories, and backpack items remain 100% in possession. "
            "Artifacts retain their authentic Artifact rarity, unique lore, and signature active/passive traits, while synthetic 'godly' vanity bloat is re-anchored to Level 5 mortal masterwork standards (Gods have godly items; mortals wield masterworks)."
        )
        col_rf1, col_rf2 = st.columns([1.5, 3.5])
        with col_rf1:
            if st.button("🛠️ Execute Gear Re-Fit Calibration", use_container_width=True, key="btn_exec_gear_refit_tab3"):
                upd_char, rf_sum = execute_character_gear_refit(character)
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, upd_char, world_state, squad)
                st.toast(f"Gear Re-Fit Complete! {rf_sum['total_items_processed']} items audited, {rf_sum['artifacts_preserved']} Artifacts preserved.", icon="🛠️")
                st.rerun()
        with col_rf2:
            num_eq = len(character.get("equipment", []))
            num_inv = len(character.get("inventory", []))
            num_arts = sum(1 for it in character.get("equipment", []) + character.get("inventory", []) if is_artifact_gear(it))
            st.markdown(f"**Arsenal Status**: `{num_eq} Equipped` | `{num_inv} Backpack Items` | `✨ {num_arts} Authentic Artifacts Active`")


# =====================================================================
# TAB 4: PATHLESS SOVEREIGN & FUSION FORGE
# =====================================================================
with tab_pathless:
    import backend.pathless_progression_engine as ppe
    
    st.markdown("### 🌌 Pathless Sovereign: Rapid Level-Up & Skill Fusion Matrix")
    st.caption("Null-Doctrine Sovereignty: Shatter Syndicate class locks, draft cross-class abilities from any sphere, and fuse skills together.")

    path_tab_lvl, path_tab_fuse, path_tab_compendium = st.tabs([
        "⚡ Rapid Level-Up Forge",
        "🔮 Probabilistic Skill Fusion",
        "📜 Master Cross-Class Pool"
    ])
    
    with path_tab_lvl:
        cur_lvl = int(character.get("level", 1))
        next_lvl = cur_lvl + 1
        st.markdown(f"#### ⚡ Advance to Level {next_lvl} Pathless Sovereign")
        st.info(f"**Current Status**: Level {cur_lvl} | **HP**: {character.get('hp', 60)}/{character.get('hp_max', 60)} | **STA**: {character.get('sta', 140)}/{character.get('sta_max', 140)} | **MP**: {character.get('mp', 49)}/{character.get('mp_max', 49)}")
        
        col_draft1, col_draft2 = st.columns(2)
        with col_draft1:
            st.markdown("##### 1. Draft Active Technique (Cross-Class)")
            active_options = list(ppe.PATHLESS_ACTIVE_DRAFT_POOL.keys())
            sel_active_id = st.selectbox(
                "Active Technique (Sphere • Cost — Effect):",
                options=active_options,
                format_func=lambda k: f"[{ppe.PATHLESS_ACTIVE_DRAFT_POOL[k]['sphere']}] {ppe.PATHLESS_ACTIVE_DRAFT_POOL[k]['name']} ({ppe.PATHLESS_ACTIVE_DRAFT_POOL[k]['cost']}) — {ppe.PATHLESS_ACTIVE_DRAFT_POOL[k]['brief'].split('—')[-1].strip()}",
                key="sb_pathless_active_choice"
            )
            act_data = ppe.PATHLESS_ACTIVE_DRAFT_POOL[sel_active_id]
            st.caption(f"**Damage / Details**: `{act_data.get('damage', 'N/A')}` — *{act_data['effect']}*")
            
        with col_draft2:
            st.markdown("##### 2. Draft Passive Resonance Node (Cross-Class)")
            passive_options = list(ppe.PATHLESS_PASSIVE_DRAFT_POOL.keys())
            sel_passive_id = st.selectbox(
                "Passive Resonance Node (Sphere — Perk):",
                options=passive_options,
                format_func=lambda k: f"[{ppe.PATHLESS_PASSIVE_DRAFT_POOL[k]['sphere']}] {ppe.PATHLESS_PASSIVE_DRAFT_POOL[k]['name']} — {ppe.PATHLESS_PASSIVE_DRAFT_POOL[k]['brief'].split('—')[-1].strip()}",
                key="sb_pathless_passive_choice"
            )
            pas_data = ppe.PATHLESS_PASSIVE_DRAFT_POOL[sel_passive_id]
            st.caption(f"**Perk Mechanics**: *{pas_data['perk']}*")
            
        st.divider()
        st.markdown("##### 3. Vitals Allocation Budget (10 Points Total)")
        st.caption("Distribute your 10 sovereign growth points: 1 Pt = +10 Max HP | 1 Pt = +5 Max STA | 1 Pt = +5 Max MP/PSI.")
        
        v_col1, v_col2, v_col3, v_col4 = st.columns(4)
        with v_col1:
            hp_pts = st.number_input("HP Points (+10 HP each)", min_value=0, max_value=10, value=4, step=1, key="num_hp_pts")
        with v_col2:
            sta_pts = st.number_input("STA Points (+5 STA each)", min_value=0, max_value=10, value=3, step=1, key="num_sta_pts")
        with v_col3:
            mp_pts = st.number_input("MP Points (+5 MP each)", min_value=0, max_value=10, value=3, step=1, key="num_mp_pts")
        with v_col4:
            pts_used = hp_pts + sta_pts + mp_pts
            pts_rem = 10 - pts_used
            if pts_rem == 0:
                st.success("✅ **Budget: 10/10 Points Used**")
            elif pts_rem > 0:
                st.warning(f"⚠️ **{pts_rem} Points Remaining**")
            else:
                st.error(f"❌ **Over Budget by {-pts_rem} Pts!**")
                
        # 4. Attribute Surge check
        surge_choice = None
        if next_lvl % 4 == 0 or int(character.get("unspent_upgrades", {}).get("attribute_points", 0)) > 0:
            st.markdown(f"##### 4. 🌟 Attribute Surge (Level {next_lvl} Milestone)")
            surge_choice = st.selectbox(
                "Select Attribute to receive +2 Sovereign Surge:",
                options=["STR", "DEX", "CON", "INT", "WIS", "CHA"],
                key="sb_attr_surge_choice"
            )
            
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button(f"⚡ Confirm Level Up to Level {next_lvl}!", type="primary", use_container_width=True, disabled=(pts_rem != 0), key="btn_confirm_pathless_lvlup"):
            adv_res = ppe.execute_pathless_level_up(
                character,
                active_choice_id=sel_active_id,
                passive_choice_id=sel_passive_id,
                hp_points=hp_pts,
                sta_points=sta_pts,
                mp_points=mp_pts,
                attr_surge=surge_choice
            )
            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
            st.toast(f"Level {next_lvl} Reached! {adv_res['active_skill']['name']} unlocked!", icon="🌌")
            st.success(adv_res["log"])
            st.rerun()

    with path_tab_fuse:
        st.markdown("#### 🔮 Probabilistic Skill Fusion Matrix")
        st.caption("Fuse two active skills into an anomalous hybrid technique. Every fusion has a mathematically calculated % chance of success, critical sovereign mutation, or safe glitch recovery.")
        
        avail_skills = [s.get("name") for s in character.get("skills", []) if s.get("name")]
        if len(avail_skills) < 2:
            st.warning("You need at least 2 active skills on your character sheet to initiate fusion.")
        else:
            fc1, fc2 = st.columns(2)
            with fc1:
                fuse_sk_a = st.selectbox("Base Skill A:", options=avail_skills, index=0, key="sb_fuse_sk_a")
            with fc2:
                default_b_idx = 1 if len(avail_skills) > 1 else 0
                fuse_sk_b = st.selectbox("Base Skill B:", options=avail_skills, index=default_b_idx, key="sb_fuse_sk_b")
                
            if fuse_sk_a == fuse_sk_b:
                st.error("Please select two distinct skills for fusion.")
            else:
                chance_info = ppe.calculate_fusion_chance(character, fuse_sk_a, fuse_sk_b)
                pct = chance_info["final_chance"]
                
                st.markdown(f"##### 🎯 Fusion Success Probability: `{pct}%`")
                bar_color = "#3fb950" if pct >= 70 else ("#f59e0b" if pct >= 40 else "#ef4444")
                st.progress(pct / 100.0)
                
                # Breakdown
                b_cols = st.columns(5)
                b_cols[0].metric("Base Chance", f"{chance_info['base_chance']}%")
                b_cols[1].metric("Mastery Bonus", f"+{chance_info['mastery_bonus']}%")
                b_cols[2].metric("Synergy Tag", f"+{chance_info['synergy_bonus']}%", delta="Resonance Active" if chance_info["has_synergy"] else "None")
                b_cols[3].metric("Glitch Pity", f"+{chance_info['pity_bonus']}%")
                b_cols[4].metric("Complexity Penalty", f"-{chance_info['complexity_penalty']}%")
                
                default_name = f"{fuse_sk_a.split()[0]}-{fuse_sk_b.split()[-1]} Convergence"
                custom_name_input = st.text_input("Fused Skill Name (Optional):", value=default_name, key="txt_fused_name")
                
                override_karrick = st.checkbox("Priority #2 {{System Override: Karrick}} (Forces 100% Critical Success)", key="chk_karrick_override")
                
                if st.button("🔮 Initiate Skill Fusion Matrix!", type="primary", use_container_width=True, key="btn_run_fusion"):
                    f_res = ppe.execute_skill_fusion(
                        character,
                        skill_a_name=fuse_sk_a,
                        skill_b_name=fuse_sk_b,
                        custom_fused_name=custom_name_input,
                        karrick_override=override_karrick
                    )
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    if f_res["success"]:
                        if f_res["is_critical"]:
                            st.balloons()
                            st.success(f_res["log"])
                        else:
                            st.success(f_res["log"])
                    else:
                        st.warning(f_res["log"])
                    st.rerun()

    with path_tab_compendium:
        st.markdown("#### 📜 Master Cross-Class Extraction Pool")
        st.caption("All 8 spheres currently available for unrestricted Pathless drafting:")
        
        comp_spheres = sorted(list(set(v["sphere"] for v in ppe.PATHLESS_ACTIVE_DRAFT_POOL.values())))
        for sph in comp_spheres:
            with st.expander(f"⚔️ Sphere: {sph}", expanded=False):
                st.markdown(f"**⚡ Active Techniques ({sph}):**")
                for aid, adata in ppe.PATHLESS_ACTIVE_DRAFT_POOL.items():
                    if adata["sphere"] == sph:
                        st.markdown(f"• **{adata['name']}** (`{adata['cost']}`) — *{adata['brief'].split('—')[-1].strip()}*")
                st.markdown(f"<br>**🛡️ Passive Nodes ({sph}):**", unsafe_allow_html=True)
                for pid, pdata in ppe.PATHLESS_PASSIVE_DRAFT_POOL.items():
                    if pdata["sphere"] == sph:
                        st.markdown(f"• **{pdata['name']}** — *{pdata['perk']}*")

with tab_subagents:
    # --- 1B. FULL HYBRID SUBAGENT ROSTER, ENEMY SUBAGENTS, TIER DIRECTORS & DYNAMIC SPAWNER ---
    npc_sponsors = world_state.get("npc_and_sponsor_subagents", [])
    viewer_agents = world_state.get("viewer_subagents", [])
    off_plots = world_state.get("off_scenario_plots", [])
    with st.expander(
        f"🛡️ Hybrid SubAgent Matrix: {len(squad)} Allied + {len(world_state.get('enemy_subagents', []))} Enemy + {len(npc_sponsors)} Cosmic VIPs + {len(viewer_agents)} Viewers + {len(off_plots)} Earth/Galactic Plots",
        expanded=False,
    ):
        st.caption(
            "**Full Individual SubAgent Ecosystem & Off-Scenario Grand Strategy**: **100% Dynamic Individual SubAgents** for every encountered NPC (`Nathaniel`, `Alarah`, `Marcus Vance`, `Master Chen`, `Arthur Pendelton`), "
            "Vanguard Raider (`#1–#12`), Tamed Beast (`Bjorn`, `Ursa`, `Spark-Fang`, `Nyx`), Cosmic Sponsor (`Warlord Skarl`, `Aethelgard`, `Executive Vex`, `Maestro Vox-9`), "
            "and Galactic Viewer (`@Baron_Krax_Vul`, `@Matriarch_Xylar_Hive09`, `@Null_Pointer_99`, `@Lady_Seraphina_Vane`, `@Iron_Axle_Union_800K`, `@Odds_Maker_Zee`) "
            "— **featuring a symmetrical Paid Assistance Engine vs. Hostile Sabotage Engine AND autonomous off-scenario scheming across Earth and the Galaxy!**"
        )
        tab_combat, tab_allies, tab_broadcast, tab_plots, tab_radio, tab_bounties, tab_spawner = st.tabs([
            "⚔️ Frontline & Active Enemies",
            "👥 Citadel Garrison & Tamed Beasts",
            "🎙️ Galactic Studio & Audience Stream",
            "🌍 Off-Scenario Plots & Global Factions",
            "📻 CB Radio Scanner (Audio)",
            "🏆 Bounties & 🗳️ Crowd Poll",
            "🧬 Tier-Directors & Custom Spawner",
        ])
        with tab_combat:
            col_st, col_en = st.columns([1, 1])
            with col_st:
                st.markdown("##### ⚡ Crossroads Assault Strike Force")
                for s in [m for m in squad if m.get("unit_group") == "Crossroads Assault Strike Force"]:
                    st.markdown(f"- **{s['name']}** (`Lv.{s['level']}` | `HP: {s['hp']}` | Stance: `{s['stance']}`) — *{s['role']}*\n  - **Loadout**: `{s['loadout']}`")
            with col_en:
                st.markdown("##### 🎯 Active Hostiles & 1-Turn Telegraphs")
                vis_snap = write_sanitized_visible_room_snapshot(world_state, character)
                vis_hostiles_map = {vh["name"]: vh for vh in vis_snap.get("visible_hostiles", [])}
                karrick_check = detect_karrick_system_override("", character, world_state)
                is_override = karrick_check.get("active", False)

                for enm in world_state.get("enemy_subagents", []):
                    enm_name = enm.get("name")
                    vis_info = vis_hostiles_map.get(enm_name)

                    if is_override:
                        hp_display = f"HP: `{enm.get('hp')}` | Eff DT: `0` (Bypassed) | Break: `0% [STAGGERED]`"
                        phase_badge = f" [Phase: {enm.get('boss_phase', 'Phase 1')} - OVERRIDDEN]"
                    elif vis_info:
                        hp_display = f"Status: `{vis_info.get('qualitative_health')}` | Break Gauge: `{vis_info.get('break_gauge_pct')}`"
                        phase_badge = f" [{vis_info.get('boss_phase', 'Phase 1')}]"
                    else:
                        hp_display = "🌫️ [FOG-OF-WAR: Peripheral silhouette detected]"
                        phase_badge = ""

                    st.markdown(
                        f"- 🎯 **{enm.get('name')}** (`{enm.get('tier')}` | {hp_display}{phase_badge}) — *{enm.get('role')}*\n"
                        f"  - **1-Turn Telegraph**: ⚠️ {enm.get('telegraph')}\n"
                        f"  - **Harvestable Core**: `{enm.get('harvestable_loot')}`"
                    )

        with tab_allies:
            col_al1, col_al2 = st.columns([1, 1])
            with col_al1:
                st.markdown("##### 🐻 Tamed Beasts & Bonded Familiars")
                for s in [m for m in squad if m.get("unit_group") == "Tamed Beasts & Bonded Familiars (Individual Beast SubAgents)"]:
                    st.markdown(f"- **{s['name']}** (`Lv.{s['level']}` | `HP: {s['hp']}` | Stance: `{s['stance']}`) — *{s['role']}*\n  - **Loadout**: `{s['loadout']}`")
                st.divider()
                st.markdown("##### 🏰 Citadel Garrison & Named NPCs")
                for s in [
                    m
                    for m in squad
                    if m.get("unit_group")
                    in (
                        "Rescued Truckers & Citadel Garrison",
                        "Named Sanctuary & Outpost NPCs (Individual SubAgents)",
                        "Dynamically Encountered NPCs & Tamed Beasts",
                    )
                ]:
                    st.markdown(f"- **{s['name']}** (`Lv.{s['level']}` | `HP: {s['hp']}` | Stance: `{s['stance']}`) — *{s['role']}*\n  - **Loadout**: `{s['loadout']}`")
            with col_al2:
                st.markdown("##### 🪓 Veteran Raider Vanguard (#2–#12)")
                for s in [m for m in squad if m.get("unit_group") == "Veteran Raider Vanguard (Individual Panoply #2–#12)"]:
                    st.markdown(f"- **{s['name']}** (`Lv.{s['level']}` | `HP: {s['hp']}` | Stance: `{s['stance']}`) — *{s['role']}*\n  - **Loadout**: `{s['loadout']}`")

        with tab_broadcast:
            st.markdown("##### 🎙️ Studio Broadcast Heads (The Desk)")
            b_heads = world_state.get("broadcast_heads", [])
            if b_heads:
                bh_cols = st.columns(len(b_heads))
                for b_idx, b_head in enumerate(b_heads):
                    with bh_cols[b_idx]:
                        st.markdown(
                            f"**{b_head.get('title', 'Studio Head')}**\n\n"
                            f"**{b_head.get('name')}**\n\n"
                            f"*Stance*: `{b_head.get('stance')}`\n\n"
                            f"> {b_head.get('signature_line', '')}"
                        )
            st.divider()
            st.markdown("##### 💬 Real-Time Galactic Stream Chat Feed")
            chat_stream = world_state.get("live_stream_chat", [])
            if chat_stream:
                chat_box_html = '<div style="background:#090d16;border:1px solid #334155;border-radius:6px;padding:10px 14px;max-height:200px;overflow-y:auto;font-family:monospace;font-size:0.85rem;">'
                for msg in chat_stream:
                    m_type = msg.get("type", "NEUTRAL_OPPORTUNIST")
                    m_col = "#22c55e" if ("LOYALIST" in m_type or "FAN" in m_type) else ("#ef4444" if ("HOSTILE" in m_type or "HATER" in m_type) else "#38bdf8")
                    badge = msg.get("badge", "VIEWER")
                    chat_box_html += f'<div style="margin-bottom:6px;"><span style="background:#1e293b;color:{m_col};padding:2px 6px;border-radius:3px;font-size:0.75rem;font-weight:bold;">{badge}</span> <strong style="color:{m_col};">{_html.escape(msg.get("handle", "@Viewer"))}</strong>: <span style="color:#e2e8f0;">{_html.escape(msg.get("text", ""))}</span></div>'
                chat_box_html += '</div>'
                st.markdown(chat_box_html, unsafe_allow_html=True)

            st.divider()
            st.markdown("##### 🛡️ Syndicate Countermeasures (Anti-Inflation BC Sinks)")
            cm_c1, cm_c2, cm_c3 = st.columns(3)
            cm_cols = [cm_c1, cm_c2, cm_c3]
            for idx_cm, cm_obj in enumerate(SYNDICATE_DEFENSE_COUNTERMEASURES):
                with cm_cols[idx_cm % 3]:
                    st.markdown(f"**{cm_obj['title']}**\n- *Cost*: `{cm_obj['cost_bc']:,} BC`\n- *Effect*: {cm_obj['effect']}")
                    if st.button(f"⚡ Activate ({cm_obj['cost_bc']:,} BC)", key=f"btn_cm_sub_{cm_obj['id']}", use_container_width=True):
                        ok_cm, msg_cm = buy_syndicate_countermeasure(cm_obj["id"], character, world_state)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        if ok_cm:
                            st.toast(msg_cm, icon="🛡️")
                        else:
                            st.warning(msg_cm)
                        st.rerun()

            st.divider()
            st.markdown("##### ⚖️ Symmetrical Audience Switchboard (Paid Assistance vs. Hostile Sabotage)")
            vc1, vc2 = st.columns(2)
            with vc1:
                st.markdown("###### 🌟 Paid Assistance Engine")
                for ast_item in PAID_ASSISTANCE_CATALOG:
                    ast_cost = ast_item.get("cost_bc", ast_item.get("bc_spent", 0))
                    ast_sp = ast_item.get("sponsor", "Syndicate")
                    st.markdown(f"**{ast_item['title']}** (`{ast_cost:,} BC` | Sponsor: `{ast_sp}`)")
                    if st.button(f"\U0001f31f Trigger {ast_item['title'][:32]}...", key=f"btn_ast_s_{ast_item['id']}", use_container_width=True):
                        ok_a, msg_a = trigger_specific_audience_intervention("ASSISTANCE", ast_item["id"], character, world_state, squad=squad)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(msg_a, icon="\U0001f31f")
                        st.rerun()
            with vc2:
                st.markdown("###### \U0001f480 Hostile Sabotage Engine")
                for sab_item in HOSTILE_SABOTAGE_CATALOG:
                    sab_cost = sab_item.get("cost_bc", sab_item.get("bc_spent", 0))
                    sab_sp = sab_item.get("sponsor", "Hostile Whale")
                    st.markdown(f"**{sab_item['title']}** (`{sab_cost:,} BC` | Sponsor: `{sab_sp}`)")
                    if st.button(f"💀 Trigger {sab_item['title'][:32]}...", key=f"btn_sab_s_{sab_item['id']}", use_container_width=True):
                        ok_s, msg_s = trigger_specific_audience_intervention("SABOTAGE", sab_item["id"], character, world_state, squad=squad)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(msg_s, icon="💀")
                        st.rerun()
        with tab_plots:
            st.markdown(
                "##### 🌍🌌 Off-Scenario Grand Strategy: SubAgents Scheming Across Earth & The Galaxy (*'It's All Perspective'*)"
            )
            st.caption(
                "Both **Hostile Antagonists** and **Allied / Grey-Perspective Patrons & Commanders** actively scheme outside the immediate Crossroads scenario. "
                "Every 5 turns, the **Autonomous Off-Scenario SubAgent Dispatcher** advances Allied & Hostile plots in 0ms without interrupting GPU background tasks and emits **Episodic Radio / Galactic Wire Flashes**."
            )
            disp_c1, disp_c2 = st.columns([1.4, 2.6])
            with disp_c1:
                if st.button("📡 Trigger 5-Turn Autonomous Scheming Tick Now (0ms)", key="btn_force_off_tick", use_container_width=True):
                    tick_now = dispatch_autonomous_off_scenario_tick(
                        world_state=world_state,
                        character=character,
                        turn_index=max(1, len(turns)),
                        force_tick=True,
                    )
                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                    st.toast(tick_now.get("telemetry_line", "Off-Scenario Tick Dispatched!"), icon="📡")
                    st.rerun()
            with disp_c2:
                recent_flashes = world_state.get("episodic_radio_flashes", [])
                if recent_flashes:
                    st.info(f"**Latest Episodic Wire Flash**: {recent_flashes[-1]}")
            st.divider()
            for p_item in off_plots:
                pid = p_item.get("plot_id", "")
                seg_c = int(p_item.get("segments_current", 3))
                seg_m = int(p_item.get("segments_max", 6))
                is_allied = "Allied" in p_item.get("perspective", "")
                badge_icon = "🤝" if is_allied else "🕵️"
                t_icon = "🌌" if "Galactic" in p_item.get("theater", "") else "🌍"
                st.markdown(
                    f"{t_icon} {badge_icon} **{p_item.get('title')}** (`Stage {p_item.get('stage', 1)}` | `{p_item.get('theater')}` | `{p_item.get('perspective')}`)\n"
                    f"- **Conspirators (SubAgents)**: `{', '.join(p_item.get('conspirators', []))}`\n"
                    f"- **Perspective & Hidden Motive**: *{p_item.get('motive_perspective')}*\n"
                    f"- **Active Off-Scenario Maneuver**: {p_item.get('active_maneuver')}\n"
                    f"- **6-Segment Payoff**: `{p_item.get('payoff_summary')}`\n"
                    f"- **Latest Intelligence**: *{p_item.get('last_log', '')}*"
                )
                st.progress(min(1.0, max(0.0, seg_c / max(1, seg_m))), text=f"Plot Clock: {seg_c}/{seg_m} Segments ({round(seg_c/max(1, seg_m)*100)}%)")
                pc1, pc2 = st.columns(2)
                with pc1:
                    if is_allied:
                        if st.button(f"⚡ Accelerate Plot (+2 Segs | 500 BC)", key=f"plot_acc_{pid}", use_container_width=True):
                            ok_p, msg_p = intervene_in_off_scenario_plot(pid, "ACCELERATE", character, world_state)
                            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                            st.toast(msg_p, icon="⚡" if ok_p else "⚠️")
                            st.rerun()
                    else:
                        if st.button(f"🗡️ Counter-Sabotage Plot (-2 Segs & +400 Net BC)", key=f"plot_sab_{pid}", use_container_width=True):
                            ok_p, msg_p = intervene_in_off_scenario_plot(pid, "SABOTAGE", character, world_state)
                            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                            st.toast(msg_p, icon="🗡️" if ok_p else "⚠️")
                            st.rerun()
                with pc2:
                    if st.button(f"🎬 Generate Live SubAgent Cutaway (Multi-AI Switch)", key=f"plot_cut_{pid}", use_container_width=True):
                        with st.spinner(f"Generating off-scenario cutaway for {p_item.get('title')} via Multi-AI Switch..."):
                            cut_res = generate_off_scenario_subagent_cutaway(pid, character, world_state, api_key=api_key, ai_cfg=ai_cfg)
                            save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                            st.toast(f"Generated Cutaway via {cut_res.get('model_used')}!", icon="🎬")
                            st.rerun()
                if p_item.get("last_cutaway"):
                    with st.expander(f"🎬 Latest Off-Scenario Cutaway: {p_item.get('title')} ({p_item.get('last_cutaway_model', 'Engine')})", expanded=True):
                        st.markdown(p_item.get("last_cutaway"))
                st.divider()
    
        # --- ITEM #4: EPISODIC RADIO INTERCEPT & AUDIO DISPATCH ---
        with tab_radio:
            st.markdown("##### 📻 Sector-07882 Tactical CB, Police Scanner & Galactic Wire Intercept Deck")
            st.caption(
                "Live emergency comms intercepted across Route 57, Washington Borough, Pohatcong Ridge, and the Galactic Broadcast sub-ether. "
                "Click **🔊 Play Radio Dispatch** to synthesize an authentic scanner squelch chirp (`880/1240 Hz`), RF static burst, and radio-filtered voice transmission at $0.00 cost!"
            )
            scanner_signals = world_state.get("radio_scanner_signals", [])
            if not scanner_signals:
                # Fallback to current templates if not populated yet
                scanner_signals = [
                    {
                        "turn": len(turns),
                        "channel": "CB Ch. 19 (Logistics)",
                        "frequency": "27.185 MHz AM",
                        "callsign": "ROAD-DOG-1 (Marcus Vance)",
                        "headline": "📻 [RADIO FLASH — MARCUS VANCE]: Armored loader convoy secured 14 crates at ShopRite Bastion.",
                        "transcript": "Break one-nine, this is Marcus at ShopRite Bastion. Convoy Bravo locked in fourteen crates of capacitors and salves. Watch the Route 57 culvert, folks. Static is crawling along the high-tension lines.",
                        "rssi": "-68 dBm [STRONG]",
                        "timestamp": time.strftime("%H:%M:%S EST"),
                    },
                    {
                        "turn": len(turns),
                        "channel": "Pohatcong Martial Net",
                        "frequency": "146.520 MHz VHF",
                        "callsign": "RIDGE-WATCH-CORE (Master Chen)",
                        "headline": "📻 [RADIO FLASH — MASTER CHEN]: Disciples severed glitch-root at -420ft in Oxford Mine.",
                        "transcript": "Pohatcong command to Citadel outpost. Disciples have severed the subterranean glitch-root at minus four-twenty feet in the Oxford adit. Runic frequency stable. Hold the line at Belvidere.",
                        "rssi": "-74 dBm [STRONG]",
                        "timestamp": time.strftime("%H:%M:%S EST"),
                    },
                    {
                        "turn": len(turns),
                        "channel": "Galactic Sub-Ether Feed",
                        "frequency": "909.4 GHz Grav-Band",
                        "callsign": "SYNDICATE-PPV-OVERLORD",
                        "headline": "📡 [GALACTIC WIRE — BARON KRAX VUL]: Wager pool on Jarl Banki surged by +180,000 BC.",
                        "transcript": "Attention galactic high-rollers! Wagers on Sector zero-seven-eight-eight-two are spiking. Current odds on Jarl Banki surviving Phase Two: three-to-one. Double payouts locked on heavy kinetic executions!",
                        "rssi": "-82 dBm [MODERATE]",
                        "timestamp": time.strftime("%H:%M:%S EST"),
                    },
                ]
    
            # Top interactive scanner frequency selector
            sel_sig_idx = st.selectbox(
                "Select Monitored Frequency / Transceiver Channel:",
                options=range(len(scanner_signals)),
                format_func=lambda i: f"[{scanner_signals[i].get('channel', 'Channel')}] {scanner_signals[i].get('callsign', 'Callsign')} — {scanner_signals[i].get('frequency', '')} ({scanner_signals[i].get('rssi', '')})",
                key="sb_radio_scanner_freq",
            )
            active_sig = scanner_signals[sel_sig_idx]
    
            # Stylized CB Radio / Police Scanner Console with Web Audio Synthesizer
            raw_tr = str(active_sig.get("transcript", active_sig.get("headline", "")))
            clean_tr = re.sub(r'["\'\\]', '', raw_tr).strip()
            callsign_clean = re.sub(r'["\'\\]', '', str(active_sig.get("callsign", "DISPATCH")))
            chan_clean = re.sub(r'["\'\\]', '', str(active_sig.get("channel", "FREQ")))
            freq_clean = re.sub(r'["\'\\]', '', str(active_sig.get("frequency", "27.185 MHz")))
            rssi_clean = re.sub(r'["\'\\]', '', str(active_sig.get("rssi", "-70 dBm")))
    
            html_radio_console = f"""
            <div style="background: radial-gradient(circle at top left, #111e38 0%, #080d1a 100%); border: 2px solid #38bdf8; border-radius: 10px; padding: 16px; margin-bottom: 12px; box-shadow: 0 4px 20px rgba(56, 189, 248, 0.25); font-family: monospace;">
              <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #1e293b; padding-bottom: 8px; margin-bottom: 12px;">
                <div style="color: #38bdf8; font-weight: bold; font-size: 1.05rem;">
                  📻 SCANNER: <span style="color:#fde047;">{chan_clean}</span>
                </div>
                <div style="background: #0284c7; color: white; padding: 2px 10px; border-radius: 4px; font-size: 0.85rem; font-weight: bold;">
                  FREQ: {freq_clean} | RSSI: {rssi_clean}
                </div>
              </div>
              <div style="background: #040812; border: 1px solid #1e293b; border-radius: 6px; padding: 12px; color: #f8fafc; font-size: 0.92rem; line-height: 1.5; margin-bottom: 14px;">
                <span style="color: #38bdf8; font-weight: bold;">[{callsign_clean}]:</span> "{clean_tr}"
              </div>
              <div style="display: flex; gap: 10px; align-items: center;">
                <button id="radioPlayBtn" onclick="transmitSquelchAndVoice()" style="background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%); color: white; border: 1px solid #38bdf8; padding: 8px 18px; border-radius: 6px; font-weight: bold; font-size: 0.9rem; cursor: pointer; display: flex; align-items: center; gap: 8px;">
                  🔊 Play Squelch & Radio Dispatch Voice ($0.00)
                </button>
                <span id="radioStatusTxt" style="color: #94a3b8; font-size: 0.82rem;">Status: Standby (Click to transmit audio squelch)</span>
              </div>
            </div>
    
            <script>
            function transmitSquelchAndVoice() {{
              const statusEl = document.getElementById('radioStatusTxt');
              try {{
                const AudioCtx = window.AudioContext || window.webkitAudioContext;
                if (!AudioCtx) {{
                  if (statusEl) statusEl.innerText = 'AudioContext not supported in this browser.';
                  return;
                }}
                const ctx = new AudioCtx();
                if (statusEl) statusEl.innerText = '⚡ Transmitting RF squelch chirp...';
    
                // 1. Dual-tone scanner chirp (880 Hz -> 1240 Hz)
                const osc = ctx.createOscillator();
                const gain = ctx.createGain();
                osc.type = 'sine';
                osc.frequency.setValueAtTime(880, ctx.currentTime);
                osc.frequency.setValueAtTime(1240, ctx.currentTime + 0.08);
                gain.gain.setValueAtTime(0.15, ctx.currentTime);
                gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.18);
                osc.connect(gain);
                gain.connect(ctx.destination);
                osc.start();
                osc.stop(ctx.currentTime + 0.18);
    
                // 2. White noise RF static burst
                const bufSize = Math.floor(ctx.sampleRate * 0.14);
                const noiseBuf = ctx.createBuffer(1, bufSize, ctx.sampleRate);
                const out = noiseBuf.getChannelData(0);
                for (let i = 0; i < bufSize; i++) {{
                  out[i] = Math.random() * 2 - 1;
                }}
                const noiseNode = ctx.createBufferSource();
                noiseNode.buffer = noiseBuf;
                const noiseGain = ctx.createGain();
                noiseGain.gain.setValueAtTime(0.12, ctx.currentTime + 0.18);
                noiseGain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.32);
                noiseNode.connect(noiseGain);
                noiseGain.connect(ctx.destination);
                noiseNode.start(ctx.currentTime + 0.18);
    
                // 3. Modulated Radio Voice Dispatch via SpeechSynthesis
                setTimeout(() => {{
                  if (statusEl) statusEl.innerText = '🎙️ Transmitting radio voice broadcast...';
                  if ('speechSynthesis' in window) {{
                    window.speechSynthesis.cancel();
                    const utter = new SpeechSynthesisUtterance("{clean_tr}");
                    utter.pitch = 0.95;
                    utter.rate = 1.05;
                    utter.onend = () => {{
                      if (statusEl) statusEl.innerText = '✅ Transmission complete. Channel cleared.';
                    }};
                    window.speechSynthesis.speak(utter);
                  }} else {{
                    if (statusEl) statusEl.innerText = '✅ Audio squelch played (SpeechSynthesis unavailable).';
                  }}
                }}, 330);
              }} catch(err) {{
                if (statusEl) statusEl.innerText = 'Audio error: ' + err.message;
              }}
            }}
            </script>
            """
            st.components.v1.html(html_radio_console, height=195)
            st.divider()
    
            # Archive log of recent intercepted signals
            st.markdown("###### 📜 Intercepted Radio Signals Log (Sector-07882 Scan Buffer)")
            for sig in reversed(scanner_signals[-6:]):
                st.markdown(
                    f"- 📻 **[{sig.get('channel', 'Channel')}]** `{sig.get('callsign', 'Callsign')}` (`{sig.get('frequency', '')}` | `{sig.get('rssi', '')}`)\n"
                    f"  - *{sig.get('headline', '')}*"
                )
    
        # --- ITEM #5: COSMIC SPONSOR BOUNTY BOARD & DYNAMIC CROWD VOTING ---
        with tab_bounties:
            ensure_sponsor_bounties_and_polls(character, world_state)
            st.markdown("##### 🏆 Cosmic Sponsor Bounty Board & 🗳️ Live Galactic Crowd Polling")
            st.caption(
                "Cosmic Sponsors (`Warlord Skarl`, `Executive Vex`, `Maestro Vox-9`, `Lady Seraphina Vane`, `@Baron_Krax_Vul`) "
                "offer high-stakes situational contracts each encounter. Complete their tactical conditions to earn **Broadcast Credits (BC)**, "
                "**Sponsor Faction Standing**, and **Tiered Sponsor Loot Boxes**!"
            )
            b_c1, b_c2 = st.columns([1.5, 1.3])
            with b_c1:
                st.markdown("###### 🎯 Active Cosmic Sponsor Bounties")
                active_bounties = world_state.get("active_sponsor_bounties", [])
                for b_idx, b_item in enumerate(active_bounties):
                    b_status = b_item.get("status", "ACTIVE")
                    b_icon = "✅" if b_item.get("completed") else "🎯"
                    st.markdown(
                        f"{b_icon} **{b_item.get('title')}** (`{b_status}`)\n"
                        f"- **Sponsor**: `{b_item.get('sponsor')}` (*{b_item.get('sponsor_title')}*)\n"
                        f"- **Objective**: *{b_item.get('objective')}*\n"
                        f"- **Reward**: `+{b_item.get('bc_reward', 0):,} BC` | `+{b_item.get('standing_bonus', 0)} Standing` | `1x {b_item.get('loot_box', 'Silver')} Box`\n"
                        f"- *Quote*: {b_item.get('flavor', '')}"
                    )
                    if not b_item.get("completed"):
                        st.caption("⚡ *Condition evaluated automatically every combat turn!*")
                    st.divider()
    
            with b_c2:
                st.markdown("###### 🗳️ Live Galactic Stream Crowd Poll")
                curr_poll = world_state.get("active_crowd_poll", DYNAMIC_CROWD_POLL_TEMPLATES[0])
                st.info(f"**{curr_poll.get('title')}**\n\n*{curr_poll.get('question')}*")
                opts = curr_poll.get("options", [])
                for opt in opts:
                    st.markdown(f"**Option {opt['key']}**: {opt['label']}")
                    st.progress(opt.get("votes_pct", 50) / 100.0, text=f"{opt.get('votes_pct', 50)}% Audience Share ({opt.get('bc_pool', 0):,} BC Wagered)")
                
                p_vote = curr_poll.get("player_voted")
                if p_vote:
                    st.success(f"✅ Your vote is locked on **Option {p_vote}**!")
                else:
                    st.markdown("**Cast High-Roller Vote (Inject +500 BC Influence):**")
                    v_btn_cols = st.columns(len(opts))
                    for idx_opt, opt in enumerate(opts):
                        with v_btn_cols[idx_opt]:
                            if st.button(f"🗳️ Vote [{opt['key']}] (+500 BC)", key=f"btn_vote_opt_{opt['key']}", use_container_width=True):
                                vote_res = cast_crowd_vote(world_state, character, opt["key"], voter_bc_tip=500)
                                if vote_res["success"]:
                                    save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                                    st.toast(vote_res["msg"], icon="🗳️")
                                    st.rerun()
                                else:
                                    st.warning(vote_res["msg"])
    
                st.divider()
                st.markdown("###### 👑 Cosmic Sponsor Faction Standing")
                standing_map = character.get("sponsor_standing", {})
                for sp_name, st_val in standing_map.items():
                    st.markdown(f"**{sp_name}**: `{st_val}/100 Standing`")
                    st.progress(min(1.0, max(0.0, st_val / 100.0)))
    
        with tab_spawner:
            st.markdown("##### 🧠 Active Tier-Based Enemy & Beast Director SubAgents (Swarm & Pack Overminds)")
            for td in world_state.get("tier_directors", []):
                st.markdown(
                    f"- ⚡ **{td['name']}** (`{td['tier']}` | Model: `{td['ai_model_preference']}` | Footprint: `{td['token_footprint']}`): {td['behavior_protocol']}"
                )
            st.divider()
            st.markdown("##### ➕ Spawn / Spotlight-Fork a Unique Individual SubAgent (NPC, Beast, Enemy, or Galactic Viewer)")
            sp_c1, sp_c2, sp_c3 = st.columns(3)
            with sp_c1:
                sp_type = st.selectbox(
                    "SubAgent Category",
                    [
                        "NPC / Survivor (Allied Individual SubAgent)",
                        "Tamed Beast / Familiar (Allied Individual SubAgent)",
                        "Spotlight Enemy / Boss (Hostile Individual SubAgent)",
                    ],
                )
                sp_name = st.text_input("Individual Designation / Name", value="Route 57 State Trooper // 'Sgt. Vance'")
            with sp_c2:
                sp_role = st.text_input("Role / Species / Archetype", value="NJ State Police Marksman (Encountered on Rt 31)")
                sp_lvl = st.number_input("Level / Tier", 1, 10, 4)
            with sp_c3:
                sp_hp = st.text_input("HP Pool", value="52/52")
                sp_dt = st.text_input("Armor / Chitin DT", value="DT 5")
            sp_loadout = st.text_input(
                "Loadout / Anatomical Parts / 1-Turn Telegraph",
                value="Remington 700 Police Sniper (.308 Win) | Scavenged Chitin Pauldrons | Spotted near Route 31 Overpass",
            )
            if st.button("🧬 Spawn Unique Individual SubAgent Now", use_container_width=True):
                msg = spawn_custom_individual_subagent(
                    sp_type, sp_name, sp_role, int(sp_lvl), sp_hp, sp_dt, sp_loadout, squad, world_state
                )
                save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                st.toast(msg, icon="🧬")
                st.rerun()
    

with tab_system:
    st.markdown("### ⚙️ System Matrix, Compendium & Hardware Telemetry")
    from backend.class_progression_trees import format_class_progression_markdown
    sys_base_cls = character.get("base_class")
    if not sys_base_cls:
        sys_arch = str(character.get("archetype", "WARRIOR")).upper()
        for k in ["WARRIOR", "MAGE", "ROGUE", "CLERIC", "RUNESMITH", "RANGER", "PALADIN", "PSIONIC", "PATHLESS"]:
            if k in sys_arch:
                sys_base_cls = k
                break
    sys_base_cls = sys_base_cls or "WARRIOR"
    with st.expander(f"🛡️ 20-Level Class Progression Tree & Ability Choices ({sys_base_cls})", expanded=False):
        st.markdown(format_class_progression_markdown(sys_base_cls, character.get("level", 6)))
    # BACK-1: L4 GPU Air-Gap Interlock Status
    interlock_info = check_l4_gpu_airgap_interlock()
    if interlock_info.get("interlock_active"):
        st.warning(f"🔒 **[NVIDIA L4 GPU AIR-GAP INTERLOCK ACTIVE]**: {interlock_info.get('reason')} — System RPG LLM traffic 100% routed to Google AI Ultra (Zero GPU compute/VRAM contention).")
    else:
        st.success("🟢 **[NVIDIA L4 GPU AVAILABLE]**: GPU idle — Local GGUF models available for auxiliary offline inference.")

        with st.expander("📦 Fractured Reality Compendium (Slow-Drip Feed)", expanded=False):
            cur_turn_cnt = max([int(t.get("turn_index", 0)) for t in turns]) if turns else 1
            drip_status = get_slow_drip_status(world_state, character, cur_turn_cnt)
            ext_probe = drip_status["host_bridge"]
            st.caption(
                f"**Slow-Drip Pacing Gate**: Max **1 unlock per 3 turns** (Tier 1–2.5 Level-Gated, 0 Dormant Tokens).\n\n"
                f"• **Webserver Compendium Source**: `{'LINKED' if ext_probe['mounted_on_host'] else 'LOCAL VAULT'}` "
                f"(`{len(ext_probe.get('modules_detected', []))}` External Modules)\n"
                f"• **Synchronized Entries**: `{drip_status['unlocked_count']} / {drip_status['total_vault_size']}`"
            )
            if drip_status["can_unlock_now"]:
                st.success("🟢 **Slow-Drip Gate READY** — You may synchronize 1 new Compendium entry now.")
            else:
                st.warning(
                    f"⏳ **Slow-Drip Cooldown Active** — Advance **{drip_status['turns_until_next_drip']} more turn(s)** "
                    "before unlocking the next Fractured Reality entry."
                )
            next_cands = drip_status["eligible_entries"]
            if next_cands:
                cand_map = {c["drip_id"]: f"[{c['category']}] {c['title']}" for c in next_cands}
                chosen_drip_id = st.selectbox(
                    "Next Available Compendium Entry:",
                    options=list(cand_map.keys()),
                    format_func=lambda cid: cand_map.get(cid, cid),
                    key="slow_drip_select",
                )
                sel_cand = next((c for c in next_cands if c["drip_id"] == chosen_drip_id), next_cands[0])
                st.caption(f"*{sel_cand.get('lore', '')}*")
                if st.button(
                    "🔓 Synchronize 1 Entry (Slow-Drip Gate)",
                    use_container_width=True,
                    disabled=(not drip_status["can_unlock_now"]),
                ):
                    ok_drip, msg_drip = unlock_slow_drip_entry(
                        drip_id=chosen_drip_id,
                        character=character,
                        world_state=world_state,
                        squad=squad,
                        worldbook=worldbook,
                        turns_count=cur_turn_cnt,
                        trade_discount_pct=int(viewer_perks.get("trade_discount_pct", 25)),
                    )
                    if ok_drip:
                        save_worldbook(BASE_DIR, worldbook)
                        save_campaign_state(BASE_DIR, st.session_state.active_campaign_id, character, world_state, squad)
                        st.toast(msg_drip, icon="📦")
                        st.rerun()
                    else:
                        st.warning(msg_drip)
            if drip_status["unlocked_entries"]:
                st.divider()
                st.markdown("**Synchronized Compendium Entries:**")
                for ue in drip_status["unlocked_entries"]:
                    st.caption(f"• **{ue['title']}** (*{ue['category']}*)")
    
        with st.expander("🧠 Multi-AI Switch, L4 GPU & Context", expanded=False):
            st.caption(
                f"**Host**: `{hw_telemetry['host_model']}`\n\n"
                f"**GPU**: `{hw_telemetry['gpu']}` (`{hw_telemetry['vram_used_gb']}/{hw_telemetry['vram_total_gb']} GB VRAM`)\n\n"
                f"**L4 64K Engine**: `{'ONLINE' if hw_telemetry['kobold_online'] else 'STANDBY'}` (`{hw_telemetry['kobold_active_model']}` @ `{hw_telemetry['kobold_max_context']:,}` ctx)\n\n"
                f"**RAM**: `{hw_telemetry['ram_used_gb']}/{hw_telemetry['ram_total_gb']} GB` (`{hw_telemetry['ram_percent']}%`)"
            )
    
            mode_labels = {
                "narrative_core_uncensored_prose": "Gemini Narrative Core -> Local Uncensored Prose Finisher (Recommended)",
                "dual_model_split_brain": "Dual-Model Split-Brain (Gemini Blueprint + L4 Uncensored)",
                "hybrid_l4_cloud": "Hybrid Auto-Tiered (Gemini Cloud + L4 Failover)",
                "webserver_l4_gguf": "Dedicated Local L4 GPU Only (Port 5001 GGUF)",
                "cloud_burst_funnel": "Cloud Burst Funnel (1M Wide-Mouth -> 64K L4)",
                "auto_tiered": "Gemini Cloud Auto-Tiered (Pro / Flash)",
                "gemini_manual": "Manual Gemini Model Pin",
                "openai_compatible": "OpenAI-Compatible Endpoint",
            }
            mode_options = list(mode_labels.keys())
            cur_mode = ai_cfg.get("switch_mode", "narrative_core_uncensored_prose")
            new_mode = st.selectbox(
                "Multi-AI Switch Routing Mode",
                options=mode_options,
                index=mode_options.index(cur_mode) if cur_mode in mode_options else 0,
                format_func=lambda k: mode_labels.get(k, k),
            )
            new_pro = st.selectbox(
                "Primary Cloud Narrative Core & Showrunner Model",
                options=AVAILABLE_GEMINI_TEXT_MODELS,
                index=AVAILABLE_GEMINI_TEXT_MODELS.index(ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview"))
                if ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview") in AVAILABLE_GEMINI_TEXT_MODELS
                else 0,
            )
            new_flash = st.selectbox(
                "Fast SubAgent & Telemetry Model",
                options=AVAILABLE_GEMINI_TEXT_MODELS,
                index=AVAILABLE_GEMINI_TEXT_MODELS.index(ai_cfg.get("flash_tier_model", "gemini-3.8-flash"))
                if ai_cfg.get("flash_tier_model", "gemini-3.8-flash") in AVAILABLE_GEMINI_TEXT_MODELS
                else 2,
            )
            new_img_model = st.selectbox(
                "Tactical Scene Visualizer Model",
                options=AVAILABLE_GEMINI_IMAGE_MODELS,
                index=AVAILABLE_GEMINI_IMAGE_MODELS.index(ai_cfg.get("image_model", "gemini-3.1-flash-image"))
                if ai_cfg.get("image_model", "gemini-3.1-flash-image") in AVAILABLE_GEMINI_IMAGE_MODELS
                else 0,
            )
    
            # Hot-Swap Webserver NVIDIA L4 24GB GGUF Model
            st.markdown("**🔥 Webserver NVIDIA L4 24GB GGUF Hot-Swap:**")
            gguf_list = list(WEBSERVER_L4_GGUF_CATALOG.keys())
            cur_gguf = ai_cfg.get("openai_model", gguf_list[0])
            chosen_gguf = st.selectbox(
                "Active Local L4 GGUF Model (Port 5001 // 64K Context)",
                options=gguf_list,
                index=gguf_list.index(cur_gguf) if cur_gguf in gguf_list else 0,
                format_func=lambda k: WEBSERVER_L4_GGUF_CATALOG.get(k, k),
            )
            if st.button("🔄 Hot-Swap NVIDIA L4 GPU Model (64K Context)", use_container_width=True):
                with st.spinner(f"Swapping NVIDIA L4 GPU to {chosen_gguf}..."):
                    ok, msg = switch_webserver_l4_model(chosen_gguf, context_size=16384)
                    if ok:
                        ai_cfg["openai_model"] = chosen_gguf
                        save_setting(BASE_DIR, "ai_config", ai_cfg)
                        st.success(msg)
                    else:
                        st.warning(msg)
    
            new_max_ctx = st.slider(
                "Prompt Compiler Token Budget (Up to 65,536 on L4 / 1M Cloud)",
                min_value=3000,
                max_value=65536,
                value=int(context_cfg.get("max_context_tokens", 16384)),
                step=1024,
            )
            new_wb_budget = st.slider(
                "0-Token Dormant Worldbook Injection Cap",
                min_value=600,
                max_value=8000,
                value=int(context_cfg.get("worldbook_token_budget", 2400)),
                step=200,
            )
            if st.button("💾 Save Multi-AI & Context Settings", use_container_width=True):
                ai_cfg.update(
                    {
                        "switch_mode": new_mode,
                        "pro_tier_model": new_pro,
                        "flash_tier_model": new_flash,
                        "image_model": new_img_model,
                        "openai_model": chosen_gguf,
                    }
                )
                context_cfg.update({"max_context_tokens": new_max_ctx, "worldbook_token_budget": new_wb_budget})
                save_setting(BASE_DIR, "ai_config", ai_cfg)
                save_setting(BASE_DIR, "context_config", context_cfg)
                st.toast("Saved Multi-AI Switch & Context settings!", icon="🧠")
                st.rerun()
    
    # --- 1C. MULTI-MODEL SCENE SHOOTOUT (ABLITERATED L4 GGUF VS. GEMINI) ---
    shootout_path = os.path.join(BASE_DIR, "presets", "model_shootout_results.json")
    if os.path.exists(shootout_path):
        try:
            with open(shootout_path, "r", encoding="utf-8") as f_sh:
                shootout_data = json.load(f_sh)
            shootout_results = shootout_data.get("results", [])
            if shootout_results:
                with st.expander(
                    f"🔬 Multi-Model Scene Shootout: {len(shootout_results)} Models Compared ('Hidden (V)alues' -> '10,000 BC Rodeo Lineman Bomb')",
                    expanded=False,
                ):
                    st.caption(
                        f"Side-by-side comparison generated at `{shootout_data.get('generated_at', '')}` on `fractured-reality-host` "
                        "(NVIDIA L4 24GB GPU 64K Context vs. Gemini Cloud)."
                    )
                    sh_tabs = st.tabs([f"🤖 {r.get('model', 'Model')[:34]}" for r in shootout_results])
                    for s_idx, sh_tab in enumerate(sh_tabs):
                        r_item = shootout_results[s_idx]
                        with sh_tab:
                            extra_meta = ""
                            if "mechanics_sec" in r_item and "narrative_sec" in r_item:
                                extra_meta = (
                                    f" | **Mechanics Model**: `{r_item.get('mechanics_model')}` (`{r_item.get('mechanics_sec')}s`)"
                                    f" + **Narrative Model**: `{r_item.get('narrative_model')}` (`{r_item.get('narrative_sec')}s`)"
                                )
                            st.markdown(
                                f"**Model / Pipeline**: `{r_item.get('model')}` | **Engine**: `{r_item.get('engine')}` | "
                                f"**Generation Time**: `{r_item.get('elapsed_sec')}s` (`{r_item.get('chars'):,} chars`){extra_meta}"
                            )
                            st.markdown(r_item.get("output", ""))
        except Exception:
            pass
    
        with st.expander("💾 Snapshots, Backup & Root Console", expanded=False):
            snap_label = st.text_input("Snapshot Label", value=f"Turn {len(turns)} Checkpoint")
            if st.button("📸 Save 1-Click Snapshot", use_container_width=True):
                create_snapshot(BASE_DIR, st.session_state.active_campaign_id, snap_label)
                st.toast(f"Snapshot '{snap_label}' saved!", icon="📸")
                st.rerun()
    
            snaps = list_snapshots(BASE_DIR, st.session_state.active_campaign_id)
            if snaps:
                chosen_snap = st.selectbox(
                    "Restore Snapshot",
                    options=snaps,
                    format_func=lambda s: f"#{s['snapshot_id']} — {s['label']}",
                )
                if st.button("⏪ Restore Selected Snapshot", use_container_width=True):
                    restore_snapshot(BASE_DIR, int(chosen_snap["snapshot_id"]))
                    st.rerun()
    
            json_backups = list_json_backups(BASE_DIR, st.session_state.active_campaign_id)
            if json_backups:
                st.caption(f"🗂️ **Auto Pre-Rewind JSON Backups (`backups/`)**: `{len(json_backups)}` saved")
                latest_bk = json_backups[0]
                try:
                    with open(latest_bk["path"], "r", encoding="utf-8") as f_bk:
                        bk_data_raw = f_bk.read()
                    st.download_button(
                        f"📥 Download Latest Pre-Rewind JSON ({latest_bk['filename'][:28]}...)",
                        data=bk_data_raw,
                        file_name=latest_bk["filename"],
                        mime="application/json",
                        use_container_width=True,
                    )
                except Exception:
                    pass
    
            st.download_button(
                "📥 Export Full Campaign JSON Backup",
                data=json.dumps(bundle, indent=2, ensure_ascii=False),
                file_name=f"cardinal_system_war_{st.session_state.active_campaign_id}.json",
                mime="application/json",
                use_container_width=True,
            )
    
            c_r1, c_r2 = st.columns(2)
            with c_r1:
                if st.button("🧹 Purge RAM/WAL", use_container_width=True):
                    purge_memory_and_checkpoint_wal(get_db_path(BASE_DIR))
                    st.toast("RAM GC & SQLite WAL Checkpointed!", icon="🧹")
            with c_r2:
                if st.button("🔄 Reset Seed", use_container_width=True):
                    reset_campaign_to_canonical_seed(BASE_DIR, st.session_state.active_campaign_id)
                    st.rerun()
    
            if st.button("🩹 Restitution: Revert Erroneous Query Damage (+HP / +Blood-MP)", use_container_width=True):
                rep_res = repair_erroneous_query_damage(BASE_DIR, st.session_state.active_campaign_id)
                if rep_res.get("status") == "success":
                    st.toast(rep_res.get("message"), icon="🩹")
                    st.rerun()
                else:
                    st.error(rep_res.get("message"))
    

# =====================================================================
# CHAT INPUT & TURN EXECUTION DISPATCH
# =====================================================================
# --- 6. CHAT INPUT BAR ---
user_action = st.chat_input(
    "🗡️ Declare tactical action OR ask System query (e.g. '[System: Query - What is Kinetic Fulcrum Rip?'])..."
)
if user_action:
    if is_system_query(user_action):
        with st.spinner("📜 Accessing [System] Archive & Skill Database..."):
            handle_system_query(
                user_action,
                character,
                world_state,
                worldbook,
                api_key,
                ai_cfg,
            )
        st.rerun()
    else:
        execute_and_commit_turn(
            user_action,
            character,
            world_state,
            squad,
            turns,
            st.session_state.active_campaign_id,
        )
        st.rerun()


# --- CLOUD SAVE BACKUP & RESTORE (STREAMLIT CLOUD PERSISTENCE) ---
with st.sidebar:
    with st.expander("💾 Cloud Save Backup / Restore", expanded=False):
        _db_file = get_db_path(BASE_DIR)
        if os.path.exists(_db_file):
            with open(_db_file, "rb") as _df:
                st.download_button(
                    "⬇️ Download system_rpg.db",
                    data=_df.read(),
                    file_name="system_rpg.db",
                    mime="application/octet-stream",
                    use_container_width=True,
                )
        _up_db = st.file_uploader("⬆️ Restore system_rpg.db", type=["db"], key="cloud_restore_db")
        if _up_db is not None and st.button("Apply Uploaded DB", use_container_width=True, key="btn_apply_cloud_db"):
            with open(_db_file, "wb") as _df:
                _df.write(_up_db.getvalue())
            st.toast("Restored system_rpg.db! Reloading...", icon="💾")
            st.rerun()
