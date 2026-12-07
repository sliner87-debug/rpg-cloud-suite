"""
Multi-AI Switch & Task-Tiered Model Router for [Cardinal System War] (Sector-07882).
Integrates the GCP Webserver's NVIDIA L4 24GB VRAM GPU (32K/64K Context Window KoboldCpp)
with Google Gemini Cloud:
  - Stage 0 (Proximity-Filtered Squad & Enemy SubAgent Staging): 0ms Deterministic Table + Optional Cloud Flash
  - Stage 1/2 (Master 4-Block Single-Pass or Split-Brain Turn Resolution):
      * narrative_core_uncensored_prose: Gemini Showrunner Core (Capped Thinking) -> Local L4 Qwen3-30B-A3B MoE / Gemma-3-27B Finisher
      * hybrid_l4_cloud: Auto-selects between Webserver NVIDIA L4 and Gemini Cloud with seamless failover
      * webserver_l4_gguf: Dedicated NVIDIA L4 24GB Local Uncensored GGUF (Port 5001)
      * cloud_burst_funnel: Webserver Wide-Mouth 1M-Token Gemini -> L4 Narrow-Spout Funnel
      * auto_tiered: Gemini Reasoning Tier + Low-Latency Flash Tier
  - Stage 3 (Broadcast & Tactical Visualizer): Google AI Ultra Image Cascade -> Local L4 Port 5002 SDXL Turbo Failover
"""

import base64
import io
import json
import os
import time
from typing import Any, Dict, List, Optional, Tuple, Union

import requests
from pydantic import BaseModel, Field

from backend.detangling_event_engine import (
    generate_deterministic_event_fallback,
    EventNarrativeContext,
    EventNarrativeResult,
)

try:
    from google import genai
    from google.genai import types
    HAS_GENAI = True
except Exception:
    HAS_GENAI = False
    genai = None
    types = None

try:
    from PIL import Image
    HAS_PIL = True
except Exception:
    HAS_PIL = False


AVAILABLE_GEMINI_TEXT_MODELS = [
    "gemini-3.1-pro-preview",
    "gemini-2.5-flash",
    "gemini-2.5-pro",
    "gemini-4-argon",
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
]

# Maps UI/Config model aliases to live, zero-404 Google GenAI SDK model identifiers
GEMINI_SDK_MODEL_MAP = {
    "gemini-4-argon": "gemini-3.1-pro-preview",
    "gemini-2.5-pro": "gemini-3.1-pro-preview",
    "gemini-2.5-flash": "gemini-3.8-flash",
    "gemini-3.5-flash-lite": "gemini-3.8-flash",
    "gemini-3.1-flash-lite": "gemini-3.1-flash-lite-preview",
}

AVAILABLE_GEMINI_IMAGE_MODELS = [
    "flux-pro-direction-free",
    "gemini-3.1-flash-image",
    "gemini-3-pro-image",
    "gemini-2.5-flash-image",
    "gemini-3.1-flash-lite-image",
    "local-l4-sdxl-turbo",
]

GEMINI_IMAGE_SDK_MAP = {
    "gemini-3.1-flash-image": "gemini-2.5-flash-image",
    "gemini-3-pro-image": "gemini-2.5-flash-image",
    "gemini-2.5-flash-image": "gemini-2.5-flash-image",
    "gemini-3.1-flash-lite-image": "gemini-2.5-flash-image",
}

WEBSERVER_L4_GGUF_CATALOG = {
    "TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf": "Cydonia-24B v4.3 (16GB VRAM // 64K Context High-Prose TTRPG Maestro — Active)",
    "Huihui-Qwen3.8-27B-abliterated-UD-IQ4_XS.gguf": "Huihui-Qwen3.8-27B Abliterated (14.4GB VRAM // 64K-128K Urban Ops + Vision)",
    "TheDrummer_Artemis-31B-v1.2-Q4_K_S.gguf": "Artemis-31B v1.2 (17.8GB VRAM // Gemma 4 31B Flagship TTRPG Campaign Engine)",
    "TheDrummer_Orion-26B-A4B-v1.1-Q4_K_M.gguf": "Orion-26B-A4B v1.1 (18GB VRAM // Fast 4B-Active Gemma 4 MoE Roleplay)",
    "Harbinger-24B-Q4_K_M.gguf": "Harbinger-24B (14.3GB VRAM // Unforgiving Anti-Plot-Armor Wargame GM)",
    "Hearthfire-24B-Q4_K_M.gguf": "Hearthfire-24B (14.3GB VRAM // Atmospheric Slow-Burn Worldbuilder)",
    "Mistral-Small-24B-Instruct-2501-abliterated.Q4_K_M.gguf": "Mistral-Small-24B Abliterated (14GB VRAM // Mil-Spec Urban Ops & CQB)",
    "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf": "Qwen3-30B-A3B Abliterated (18GB VRAM // Fast 3B-Active MoE Uncensored Co-Director)",
    "gemma-3-27b-it-abliterated-q4_k_m.gguf": "Gemma-3-27B Abliterated (16GB VRAM // Visceral LitRPG Prose & Dialogue)",
    "DeepSeek-R1-Distill-Qwen-32B-abliterated-IQ4_XS.gguf": "DeepSeek-R1-32B Abliterated (17GB VRAM // Deep Combat Math & System Clash)",
}


def get_active_vm_ip() -> str:
    """Dynamically resolves the current external IP of fractured-reality-host."""
    env_ip = os.environ.get("VM_HOST_IP")
    if env_ip and re.match(r"^\d+\.\d+\.\d+\.\d+$", env_ip.strip()):
        return env_ip.strip()
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        remote_vm_path = os.path.join(base_dir, "remote_vm.py")
        if os.path.exists(remote_vm_path):
            with open(remote_vm_path, "r", encoding="utf-8") as f:
                content = f.read()
                m = re.search(r"https?://(\d+\.\d+\.\d+\.\d+)", content)
                if m:
                    return m.group(1)
    except Exception:
        pass
    return "136.87.179.80"


class BaseTurnDeltasSchema(BaseModel):
    hp_delta: int = Field(default=0, description="Exact net HP change for Jarl Banki this turn.")
    sta_delta: int = Field(default=-6, description="Exact net Stamina change for Jarl Banki this turn.")
    mp_delta: int = Field(default=0, description="Exact net personal Mana change for Jarl Banki this turn.")
    blood_mp_delta: int = Field(default=0, description="Exact net change to Ormundr's Blood-MP pool if Bindrune #4 was tapped.")
    strain_delta: int = Field(default=0, description="Exact net change to Runic Metabolic Strain%.")
    bc_delta: int = Field(default=250, description="Exact Broadcast Credits (BC) awarded or spent this turn.")
    xp_delta: int = Field(default=35, description="Exact XP earned this turn.")
    new_injury: Optional[str] = Field(default=None, description="Optional new injury string if Critical Failure or heavy hit occurred.")
    updated_location: Optional[str] = Field(default=None, description="Optional updated location sub-zone if the squad moved.")
    next_threat_telegraph: str = Field(description="1-sentence tactical summary of the immediate enemy state/threat after this action.")


class MechanicsOnlySchema(BaseTurnDeltasSchema):
    mechanics_audit_summary: str = Field(description="Concise mathematical audit of the d20 roll, DT mitigation, damage dealt, and resource deltas for the Narrative Engine to obey.")


class NarrativeCoreBlueprintSchema(BaseTurnDeltasSchema):
    mechanics_audit_summary: str = Field(description="Concise mathematical audit of the d20 roll, DT mitigation, damage dealt, and resource deltas for the Narrative Engine to obey.")
    announcer_draft: str = Field(
        description=(
            "Block 2 ([THE ANNOUNCER] / «BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882»): High-energy, razor-sharp galactic showrunner commentary, sponsor reactions (Warlord Skarl, Lady Vexia), viewership hype, and BC reward callouts. Zero spelling errors."
        )
    )
    narrative_core_blueprint: str = Field(
        description=(
            "Block 3 (NARRATIVE EXECUTION — DIRECT 2ND-PERSON 'TALK-THROUGH-TEXT' TABLETOP GM VOICE): "
            "Speak directly to the player in 2ND-PERSON ('You...', 'Your...') — NEVER distant 3rd-person ('Banki does X... He breathes...'). "
            "Break the turn into 2 to 4 explicit, bold-titled numbered beats ('1. [BEAT TITLE]: ...', '2. [BEAT TITLE]: ...', '3. [BEAT TITLE]: ...') that walk the player step-by-step through every action, skill evolution, weapon/rune activation, and squad combo (Ormundr, Julian, Officer Miller, Maya, Big Mike in Mack Anthem #1), weaving exact inline [System] mechanical callouts (e.g. [Rank II -> Rank III MASTER], (-4 Enemy DT), [4d8+6 Fire/Cold], [Eff DT 3]) right into the prose. "
            "Deliver crisp, grounded, R-rated uncensored tactical realism in Sector-07882 (Washington, NJ). "
            "STRICT ANTI-CLICHÉ BAN: NEVER write repetitive purple-prose similes ('pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons', 'thick as blood', 'sings in resonance', 'every blade of asphalt'). "
            "CRITICAL ROLEPLAY & DIALOGUE PACING DIRECTIVE: NEVER speak for or invent unrequested dialogue/actions for the player. "
            "If on a Red-Phone call, portray the recipient answering directly in full detail and KEEP THE CALL OPEN in zero-time stasis; otherwise end with a structured '⚠️ [1-TURN THREAT TELEGRAPH]:' block listing surviving enemies, their HP/DT, distances, and incoming attacks."
        )
    )
    uncensored_visceral_directives: str = Field(
        description="Explicit sensory, anatomical, and visceral R-rated TTRPG action details (high-voltage arc-flash burns, shattered chitin, arterial mist, unvarnished combat dialogue, psychological weight)."
    )


class TurnResolutionSchema(BaseTurnDeltasSchema):
    announcer_commentary: str = Field(
        description="Block 2 ([THE ANNOUNCER] / «BROADCAST OVERLAY — EARTH: SEASON 1 // SECTOR-07882»): High-energy, witty galactic showrunner commentary, sponsor reactions (Warlord Skarl, Lady Vexia), viewership hype, and BC reward callouts."
    )
    narrative_execution: str = Field(
        description=(
            "Block 3 (NARRATIVE EXECUTION — DIRECT 2ND-PERSON 'TALK-THROUGH-TEXT' TABLETOP GM VOICE): "
            "Speak directly to the player in 2ND-PERSON ('You...', 'Your...') — NEVER distant 3rd-person ('Banki does X... He breathes...'). "
            "Structure into 2 to 4 numbered, bold-titled tactical beats ('1. [BEAT TITLE]: ...', '2. [BEAT TITLE]: ...') with inline [System] mechanical callouts, followed by a structured '⚠️ [1-TURN THREAT TELEGRAPH]:' footer. "
            "Strictly forbid purple-prose clichés ('pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons', 'thick as blood', 'sings in resonance'). "
            "CRITICAL ROLEPLAY RULE: NEVER generate unrequested dialogue or actions for the player, and NEVER invent non-canonical skills or squadmates."
        )
    )


def _resolve_gemini_sdk_model(model_name: str) -> str:
    """Translates UI/config model names to live, zero-404 Gemini SDK model strings."""
    clean = str(model_name or "gemini-3.8-flash").strip()
    return GEMINI_SDK_MODEL_MAP.get(clean, clean)


def _build_genai_config(
    sdk_model: str,
    temperature: float,
    schema_cls: Optional[Any],
    safety_settings: Optional[List[Any]],
) -> Any:
    """Builds GenerateContentConfig with bounded ThinkingConfig on Pro models to prevent 120s+ thinking stalls."""
    kwargs: Dict[str, Any] = {
        "temperature": temperature,
        "automatic_function_calling": types.AutomaticFunctionCallingConfig(disable=True),
    }
    if schema_cls is not None:
        kwargs["response_mime_type"] = "application/json"
        kwargs["response_schema"] = schema_cls
    if safety_settings is not None:
        kwargs["safety_settings"] = safety_settings
    if "pro" in sdk_model.lower() and hasattr(types, "ThinkingConfig"):
        try:
            kwargs["thinking_config"] = types.ThinkingConfig(thinking_budget=1024)
        except Exception:
            pass
    return types.GenerateContentConfig(**kwargs)


def resolve_api_key(explicit_key: str = "") -> str:
    """Resolves GEMINI_API_KEY from explicit arg, st.secrets, environment, or .streamlit/secrets.toml."""
    if explicit_key and explicit_key != "your_api_key_here":
        return explicit_key.strip()

    try:
        import streamlit as _st
        for k in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
            val = _st.secrets.get(k, "")
            if val and str(val).strip() != "your_api_key_here":
                return str(val).strip()
    except Exception:
        pass

    for env_name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        val = os.environ.get(env_name, "").strip()
        if val:
            return val

    try:
        import toml
        secrets_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            ".streamlit",
            "secrets.toml",
        )
        if os.path.exists(secrets_path):
            data = toml.load(secrets_path)
            for k in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
                if data.get(k):
                    return str(data[k]).strip()
    except Exception:
        pass

    return ""


def switch_webserver_l4_model(
    model_filename: str,
    context_size: int = 32768,
    studio_url: str = "http://127.0.0.1:80",
) -> Tuple[bool, str]:
    """
    Calls the Webserver's `/api/switch-model` daemon on `fractured-reality-host` (Port 80 on 127.0.0.1 / 136.117.249.130)
    to hot-swap the NVIDIA L4 24GB GPU between Qwen3-30B-A3B, DeepSeek-R1-32B, and Gemma-3-27B
    while preserving VRAM co-existence with Port 5002 (`DreamShaperXL_Turbo_v2_1`).
    Protected by BACK-1: L4 GPU Air-Gap Interlock Daemon.
    """
    try:
        from backend.hardware_monitor import check_l4_gpu_airgap_interlock
        airgap = check_l4_gpu_airgap_interlock()
        if airgap.get("interlock_active", False):
            return (
                False,
                f"🛡️ [L4 GPU AIR-GAP ENGAGED]: GPU model swapping blocked to protect active novel generation ({airgap.get('reason')}). Forward passes securely routed to Google AI Ultra ($0.00).",
            )
    except Exception:
        pass

    urls = [studio_url.rstrip("/")]
    if "127.0.0.1" in studio_url or "localhost" in studio_url:
        urls.append(f"http://{get_active_vm_ip()}:80")
    for base in urls:
        try:
            r = requests.post(
                f"{base}/api/switch-model",
                json={
                    "model": model_filename,
                    "burst_64k": int(context_size) >= 32768,
                    "evict_others": False,
                },
                timeout=45,
            )
            if r.status_code == 200:
                data = r.json()
                if data.get("status") in ("ok", "success"):
                    msg = data.get("message") or f"Hot-swapped NVIDIA L4 GPU to {model_filename} (Context: {context_size:,} tokens)."
                    return True, msg
                err_detail = data.get("message") or data.get("error") or "Unknown error"
                return False, f"Switch warning: {err_detail}"
        except Exception:
            continue
    return False, f"Could not reach Webserver /api/switch-model daemon on 127.0.0.1:80 or {get_active_vm_ip()}:80."


def select_optimal_model_for_turn(
    action_text: str,
    active_threat: str,
    ai_cfg: Dict[str, Any],
) -> Tuple[str, str]:
    """
    Multi-AI Switch Task-Tiered selector:
    Returns (selected_model, selection_reason).
    Adheres to BACK-1: L4 GPU Air-Gap Interlock to protect novel writing pipelines.
    """
    try:
        from backend.hardware_monitor import check_l4_gpu_airgap_interlock
        airgap = check_l4_gpu_airgap_interlock()
        if airgap.get("interlock_active", False):
            core_m = ai_cfg.get("primary_gemini_model", "gemini-2.5-flash")
            return (
                f"{core_m} [Google AI Ultra / L4 Air-Gap Shield Active]",
                f"Air-Gap Interlock Engaged ({airgap.get('reason')}) -> 100% Cloud Routed ($0.00)",
            )
    except Exception:
        pass

    switch_mode = ai_cfg.get("switch_mode", "narrative_core_uncensored_prose")
    if switch_mode in ("narrative_core_uncensored_prose", "dual_model_split_brain"):
        core_m = ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview")
        narr_m = ai_cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf")
        return (
            f"{core_m} [Narrative Core] -> {narr_m} [Uncensored Prose]",
            "Gemini App-Grade Narrative Core (1M Context + Mechanics) -> Local L4 Uncensored Prose Finisher",
        )
    if switch_mode == "webserver_l4_gguf":
        return (
            ai_cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf"),
            "Webserver NVIDIA L4 24GB GPU (Uncensored GGUF)",
        )
    if switch_mode == "cloud_burst_funnel":
        return (
            "gemini-2.5-flash -> L4-Qwen3-30B-32K",
            "Webserver Cloud Burst Funnel (1M Gemini Wide-Mouth -> 32K L4 Narrow-Spout)",
        )
    if switch_mode == "openai_compatible":
        return ai_cfg.get("openai_model", "local-gguf-model"), "OpenAI-Compatible Endpoint Selected"
    if switch_mode == "gemini_manual":
        return ai_cfg.get("primary_gemini_model", "gemini-2.5-flash"), "Manual Gemini Model Pin"

    combined = f"{action_text} {active_threat}".lower()
    if "system override" in combined or "system_override" in combined or "karrick_override" in combined or "[root override]" in combined:
        return (
            ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview"),
            "Multi-AI Switch -> Priority #2 {{System Override: Karrick}} Root Execution (Primary Pro Reasoning Tier)",
        )
    high_complexity_triggers = (
        "boss", "brood-guard", "weaver", "queen", "bindrune", "carve", "futhark",
        "wager", "skarl", "vexia", "plot-hole", "stasis", "citadel", "spire",
        "evolution", "mythic", "detonate", "simultaneous", "paradox", "glitch",
    )
    if any(t in combined for t in high_complexity_triggers):
        return (
            ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview"),
            "Multi-AI Switch -> High-Complexity Tri-System Clash / Boss Telegraph (Primary Reasoning Tier)",
        )
    return (
        ai_cfg.get("flash_tier_model", "gemini-2.5-flash"),
        "Multi-AI Switch -> Fast Tactical Action & Telemetry Execution (Low-Latency Tier)",
    )


def stage_squad_subagent_intents(
    action_text: str,
    squad: List[Dict[str, Any]],
    active_threat: str,
    api_key: str,
    ai_cfg: Dict[str, Any],
    world_state: Optional[Dict[str, Any]] = None,
) -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """
    Stage 1 of the Multi-AI Switch (Proximity-Filtered 0ms Pipeline):
      - If a Red-Phone / Zero-Time Pause is active, freezes all external squad/enemy intents in 0ms.
      - Filters active squad members by Zone Proximity so only frontline units in Banki's current
        engagement zone (plus any unit explicitly named in `action_text`) emit full intents, while
        distant Citadel Garrison units are rolled into a single compact 1-line summary.
    """
    t0 = time.perf_counter()
    lower_action = (action_text or "").lower()

    if "red-phone" in lower_action or "red phone" in lower_action:
        return (
            [
                {
                    "name": "SELECTIVE TEMPORAL STASIS",
                    "role": "Zero-Time Pause Lock",
                    "intent": "All external squadmates, vehicles, and enemies are 100% frozen solid in zero-time stasis while Jarl Banki conducts his Red-Phone call.",
                }
            ],
            {"staging_model": "zero_time_pause_lock", "latency_ms": 0, "mode": "instant_stasis"},
        )

    active_squad = [s for s in squad if s.get("active", True)]
    cur_loc_low = ""
    if isinstance(world_state, dict):
        cur_loc_low = (str(world_state.get("current_location", "")) + " " + str(world_state.get("current_zone", ""))).lower()
    at_citadel = "100 belvidere" in cur_loc_low or "sally-port" in cur_loc_low or "town hall" in cur_loc_low

    frontline_squad: List[Dict[str, Any]] = []
    garrison_names: List[str] = []

    for member in active_squad:
        name = str(member.get("name", "Companion"))
        grp = str(member.get("unit_group", ""))
        short_tokens = [t.lower() for t in name.replace('"', "").replace(":", "").split() if len(t) >= 4]
        explicitly_called = any(tok in lower_action for tok in short_tokens)

        is_strike_team = (
            grp == "Crossroads Assault Strike Force"
            or any(k in name for k in ("Ormundr", "Officer Miller", "Julian", "Maya", "Big Mike", "Spark-Fang", "Nyx"))
            or grp == "Dynamically Encountered NPCs & Tamed Beasts"
        )
        if at_citadel or is_strike_team or explicitly_called:
            frontline_squad.append(member)
        else:
            garrison_names.append(name.split("(")[0].replace("Veteran Raider ", "").strip())

    if not (world_state and bool(world_state.get("event_active", False))) and ai_cfg.get("enable_cloud_subagent_staging", False) and api_key and HAS_GENAI:
        staging_model = _resolve_gemini_sdk_model(ai_cfg.get("staging_model", "gemini-2.5-flash"))
        for m_try in (staging_model, "gemini-2.5-flash"):
            try:
                client = genai.Client(api_key=api_key)
                roster_txt = "\n".join(
                    f"- {s['name']} ({s['role']}, Stance: {s.get('stance', 'Aggressive Support')}): {s.get('loadout', '')}"
                    for s in frontline_squad
                )
                prompt = (
                    f"Jarl Banki's Action: {action_text}\n"
                    f"Immediate Enemy Threat: {active_threat}\n"
                    f"Frontline Squad Roster:\n{roster_txt}\n\n"
                    "Return a JSON array of objects with keys 'name', 'role', and 'intent' (1 vivid tactical sentence "
                    "describing how each frontline companion supports Banki's action this turn without stealing the kill)."
                )
                resp = client.models.generate_content(
                    model=m_try,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.25,
                        response_mime_type="application/json",
                        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
                    ),
                )
                parsed = json.loads(resp.text or "[]")
                if isinstance(parsed, list) and len(parsed) > 0:
                    if garrison_names:
                        parsed.append(
                            {
                                "name": f"100 Belvidere Ave Citadel Garrison ({len(garrison_names)} Units)",
                                "role": "Citadel Overwatch & Convoy Reserve",
                                "intent": (
                                    f"Sal (Mack #2), Veteran Raiders #3–#12, Chief Rossi (2x Ley-Turrets), Sarah Miller, "
                                    f"and Bear Cubs Bjorn & Ursa hold the 100 Belvidere Ave Slag-Citadel perimeter in Bindrune #4 phalanx."
                                ),
                            }
                        )
                    elapsed_ms = round((time.perf_counter() - t0) * 1000)
                    return parsed, {"staging_model": m_try, "latency_ms": elapsed_ms, "mode": "cloud_flash_proximity"}
            except Exception:
                continue

    # Instant deterministic tactical staging (0ms overhead — Proximity-Filtered)
    staged: List[Dict[str, Any]] = []
    for member in frontline_squad:
        name = member.get("name", "Companion")
        role = member.get("role", "Vanguard")
        stance = member.get("stance", "Aggressive")
        if "Ormundr" in name:
            intent = (
                f"[{stance} // SOUL-LINKED CO-STRIKE ACTIVE] Shares Banki's exact combat initiative via Bindrune #4 & <Pack-Leader & Familiar Synchronization>! "
                "Unfurls his 18-ft frost-and-ember Ginnungagap pinions (+2 DT -> Base DT 10), unleashes a dual-stream [Ginnungagap Thermal-Shock Breath] "
                "(4d8+6 Fire/Cold + 3d6 Shatter) in the exact same heartbeat as Banki's attack, and whips his barbed obsidian tail-spike across the flanking Arc-Stalkers to disrupt their clothesline!"
            )
        elif "Officer Miller" in name:
            intent = (
                f"[{stance}] Braces on Mack Anthem #1's left running board in his 'Jötunn-Breaker Aegis Plate' (DT 8), locking his "
                "indestructible Bear-Claw Tower Shield (DT 9 / 120 HP) and Remington 870 12ga ahead of the 60 MPH charge."
            )
        elif "Julian" in name:
            intent = (
                f"[{stance}] Tracks the Crossroads Relay Spire through his 60-ft Python Thermal Visor in 'Voltaic Vanguard Assault Plate' (DT 8) "
                "and leans out Mack #1's passenger window with the 'Fenrir-Breaker' 40mm Rotary Grenade Launcher (3/6 Thermobaric)."
            )
        elif "Maya" in name:
            intent = (
                f"[{stance}] Crouches low on Mack #1 in her 'Viridian Shadow-Weave Carapace' (DT 7 / +6 Stealth) with her bonded Shadow-Viper, "
                "readying her Serrated Stag-Mandible Cleaver (2d8+3) and a Panacea Auto-Injector for Banki's spatial shear."
            )
        elif "Big Mike" in name:
            intent = (
                f"[{stance}] Floors the 20-ton Mack Anthem #1 ('The Iron Chariot') at 60 MPH up Belvidere Ave in Veteran Raider Panoply #1, "
                "lining up the 50,000V 12-Point Stag Antler Bull-Bar to obliterate the Crossroads Relay Spire base!"
            )
        elif "Spark-Fang" in name or "Voltaic Drake" in name:
            intent = (
                f"[{stance}] Flares his insulated neck-frill on Julian's shoulder pad inside Mack #1, priming a 15-ft [Voltaic Stun-Flash] (DC 14 CON)."
            )
        elif "Nyx" in name or "Shadow-Viper" in name:
            intent = (
                f"[{stance}] Wraps Maya in a [Viridian Shadow-Meld] (+6 Total Stealth) while baring neuro-paralytic fangs for the Crossroads impact."
            )
        elif "Sal" in name:
            intent = (
                f"[{stance}] Holds Mack Anthem #2 ('The Slag-Hauler') and the 53-ft supply trailer in Veteran Raider Panoply #2 at the "
                "Belvidere Ave staging corridor, keeping the diesel turbine spooled for immediate extraction or secondary ramming."
            )
        elif "Bjorn" in name:
            intent = (
                f"[{stance}] Rears up on his slate-crystal hind legs at the 100 Belvidere Ave courtyard gate (+2 Hit/Save from Banki's Pack-Leader Rank I), "
                "ready to maul any infiltrator with 1d8+3 Arcane-Flux claw swipes."
            )
        elif "Ursa" in name:
            intent = (
                f"[{stance}] Sweeps the Town Hall perimeter with 120-ft Ley-Scent tracking, guarding Nathaniel (6) and Alarah (5)."
            )
        elif "Ren" in name:
            intent = (
                f"[{stance} // OUROBOROS KERNEL v3.14] Scans `Staging_Ground/visible_room.json` through his violet Serpent-Script ocular lens, "
                "exposing enemy weak-point hitboxes (-2 Enemy DT) and priming `[Phase-Veil Blink]` (`0.08s` iframe)."
            )
        elif "Gyrus" in name:
            intent = (
                f"[{stance} // 7-DONOR BRAIN JAR] Rotates his stitched donor lobes inside his pressurized brine cylinder, "
                "broadcasting anatomical sever vectors and NAVD88 leyline telemetry."
            )
        elif "Titus" in name:
            intent = (
                f"[{stance} // 1,200-LB FOUNDRY BULWARK] Anchors his 8-ft hydraulic frame ahead of the vanguard (+2 Cover) "
                "and primes `[Foundry Hydraulic Overdrive]` (`-4 Enemy AC/DT`)."
            )
        else:
            intent = f"[{stance}] Holds perimeter overwatch in Bindrune #4 formation (+1 Squad DT) and suppresses hostile movement."
        staged.append({"name": name, "role": role, "intent": intent})

    # Always append the Unified Crucible Specialist Trio summary if not already in frontline_squad
    existing_names_str = " ".join(s.get("name", "") for s in staged)
    if "Ren" not in existing_names_str:
        staged.append(
            {
                "name": "Crucible Specialist Link (Ren Sasaki, Gyrus 7-Donor Brain & Titus 1,200-lb Frame)",
                "role": "Ouroboros Kernel v3.14 / Bio-Archaic Overwatch",
                "intent": (
                    "Ren cross-checks `Staging_Ground/visible_room.json` via Serpent-Script (`Ouroboros Kernel v3.14`), "
                    "Gyrus cycles his 7-donor neural jar (`1-in-10` somatic arc-pulse), and Titus locks his 1,200-lb hydraulic bulwark."
                ),
            }
        )

    if garrison_names:
        staged.append(
            {
                "name": f"100 Belvidere Ave Citadel Garrison ({len(garrison_names)} Units on Overwatch)",
                "role": "Citadel Phalanx & Rooftop Ley-Turrets",
                "intent": (
                    "Sal (Mack #2), Veteran Raiders #3–#12 (Mac, Rey, Torch, Elena, D-Train, Bree, Hector, Hammer, Ironhead, Tara), "
                    "Chief Rossi (2x Automated Ley-Turrets), Sarah Miller (Med-Matrix), and Bear Cubs Bjorn & Ursa secure 100 Belvidere Ave "
                    "and provide long-range plasma overwatch down Belvidere Avenue."
                ),
            }
        )

    elapsed_ms = round((time.perf_counter() - t0) * 1000)
    return staged, {
        "staging_model": "deterministic_proximity_stage",
        "latency_ms": elapsed_ms,
        "mode": "instant_local_proximity",
        "frontline_count": len(frontline_squad),
        "garrison_compressed_count": len(garrison_names),
    }


def _stage_local_l4_uncensored_directives(
    endpoint_url: str,
    api_key_str: str,
    model_name: str,
    action_text: str,
    kernel_telemetry: Dict[str, Any],
    world_state: Dict[str, Any],
) -> str:
    """
    Uses the Webserver's Local L4 24GB Abliterated Model (Port 5001) to generate raw,
    zero-censorship R-rated TTRPG visceral/anatomical/dialogue notes before the
    Antigravity Talk-Through-Text GM Core synthesizes the final structured 2nd-person walkthrough.
    """
    urls_to_try = [endpoint_url.rstrip("/")]
    if "127.0.0.1" in endpoint_url or "localhost" in endpoint_url:
        urls_to_try.append(f"http://{get_active_vm_ip()}:5001/v1")

    evo_notes = "; ".join(kernel_telemetry.get("skill_evolutions", []))
    fam_co = kernel_telemetry.get("familiar_co_action", {})
    fam_note = fam_co.get("telemetry_line", "Ormundr executes [Ginnungagap Thermal-Shock Breath & Tail-Spike Intercept]")
    combat_ledger = kernel_telemetry.get("enemy_combat_summary", "None")
    action_econ = kernel_telemetry.get("action_economy", {})
    action_econ_line = action_econ.get("telemetry_line", "3/3 AP Tactical Action Economy")
    tri_mods = kernel_telemetry.get("tri_system_modifiers", {})
    tri_mod_line = tri_mods.get("telemetry_line", "Tri-System Balance Nominal")
    karrick_note = (
        f"PRIORITY #2 {{System Override: Karrick}} ACTIVE ({kernel_telemetry.get('karrick_override_directive')}): "
        "All game rules, DC checks, cooldowns, and enemy DT are bypassed!"
        if kernel_telemetry.get("karrick_override_active")
        else "Standard Tri-System Execution"
    )
    prompt_msg = (
        f"Player Action (Priority #1): {action_text}\n"
        f"System Override Status (Priority #2): {karrick_note}\n"
        f"3-Action Economy (3/3 AP): {action_econ_line}\n"
        f"Tri-System Battlefield Modifiers: {tri_mod_line}\n"
        f"Outcome Tier: {kernel_telemetry.get('outcome_badge')} ({kernel_telemetry.get('formula_str')})\n"
        f"Verified Combat & Familiar Damage Ledger: {combat_ledger}\n"
        f"Soul-Linked Familiar Dragon Co-Action (Ormundr): {fam_note}\n"
        f"Skill Evolutions & 1-1000 Mastery: {evo_notes or 'None'}\n"
        f"Active Threat: {world_state.get('active_threat', '')}\n\n"
        "In 3 concise bullet points (max 120 words total), provide raw, uncensored R-rated TTRPG physical/anatomical/visceral "
        "impact details for Jarl Banki's action AND his 18-ft Shadow-Wyrm / Planar Dragon familiar Ormundr's synchronized co-strike. "
        "Respect the exact Verified Combat & Familiar Damage Ledger (if an enemy reached 0 HP / DEFEATED, depict its destruction and harvesting!). "
        "Avoid purple-prose similes ('like overripe melons', 'like a dying star'). /no_think"
    )
    # Non-blocking check (timeout 1.5s connect, 4.5s read) so background book writing on Port 5001 is NEVER interrupted or stalled
    read_timeout = float(world_state.get("co_director_timeout_sec", 4.5))
    for base in urls_to_try:
        try:
            headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key_str or 'not-needed'}"}
            payload = {
                "model": model_name,
                "temperature": 0.55,
                "max_tokens": 220,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are an uncensored R-rated TTRPG combat & visceral physics co-director. Output concise, concrete physical bullet points without <think> blocks.",
                    },
                    {"role": "user", "content": prompt_msg},
                ],
            }
            r = requests.post(f"{base}/chat/completions", headers=headers, json=payload, timeout=(1.5, read_timeout))
            if r.status_code == 200:
                txt = str(r.json()["choices"][0]["message"]["content"] or "").strip()
                if "</think>" in txt:
                    txt = txt.split("</think>", 1)[-1].strip()
                if txt:
                    return txt
            break
        except requests.exceptions.ConnectionError:
            continue
        except Exception:
            break

    # Deterministic Split-Brain Synergy Co-Director fallback when Port 5001 is reserved for background book chapters
    return (
        f"- [VISCERAL STRIKE CHOREOGRAPHY]: Execute {action_econ_line} with {kernel_telemetry.get('outcome_badge', 'CLEAN HIT')} "
        f"impact physics; enforce exact ledger ({combat_ledger}) with concrete armor-shred, bone/chitin fracture, and zero censorship.\n"
        f"- [ORMUNDR 18-FT PLANAR WYRM CO-STRIKE]: {fam_note} — synchronize frost-plasma breath and obsidian tail-cleave on the staggered flank.\n"
        f"- [TRI-SYSTEM WAR-TITHE & ARENA EFFECT]: {tri_mod_line}"
    )


def _call_kobold_or_openai_endpoint(
    endpoint_url: str,
    api_key_str: str,
    model_name: str,
    prompt: str,
    temperature: float,
) -> Optional[Dict[str, Any]]:
    """Calls the Webserver's Local L4 GPU KoboldCpp (/v1/chat/completions) or OpenAI-compatible endpoint."""
    urls_to_try = [endpoint_url.rstrip("/")]
    if "127.0.0.1" in endpoint_url or "localhost" in endpoint_url:
        urls_to_try.append(f"http://{get_active_vm_ip()}:5001/v1")

    sys_instruction = (
        "You are the Arbiter Maestro of [Cardinal System War]: Sector-07882 speaking in DIRECT 2ND-PERSON TABLETOP GM VOICE ('You...', 'Your...'). "
        "Structure narrative_execution into numbered, bold-titled tactical beats ('1. **[BEAT TITLE]**: ...', '2. **[BEAT TITLE]**: ...', '3. **[ORMUNDR — ...]**: ...') with inline [System] mechanical callouts, "
        "ending with '⚠️ [1-TURN THREAT TELEGRAPH]:'. Strictly obey the Verified Combat & Familiar Damage Ledger (if an enemy is DEFEATED at 0 HP, depict its destruction and NEVER resurrect it!). "
        "NEVER use purple-prose clichés ('pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons', 'thick as blood'). "
        "Do NOT output <think> blocks. Output ONLY a valid JSON object with exact keys: announcer_commentary, narrative_execution, "
        "next_threat_telegraph, hp_delta, sta_delta, mp_delta, blood_mp_delta, "
        "strain_delta, bc_delta, xp_delta, new_injury, updated_location."
    )
    user_payload = f"{prompt}\n\n/no_think"
    # Try both the configured model and the loaded Kobold model ID
    models_to_try = [model_name]
    if "TheDrummer_Cydonia" not in model_name:
        models_to_try.append("koboldcpp/TheDrummer_Cydonia-24B-v4.3-Q4_K_M")
        models_to_try.append("TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf")

    for base in urls_to_try:
        for m_name in models_to_try:
            try:
                headers = {"Content-Type": "application/json", "Authorization": f"Bearer {api_key_str or 'not-needed'}"}
                payload = {
                    "model": m_name,
                    "temperature": temperature,
                    "max_tokens": 1600,
                    "min_p": 0.035,
                    "rep_pen": 1.03,
                    "repetition_penalty": 1.03,
                    "messages": [
                        {"role": "system", "content": sys_instruction},
                        {"role": "user", "content": user_payload},
                    ],
                }
                r = requests.post(f"{base}/chat/completions", headers=headers, json=payload, timeout=(3.0, 15.0))
                if r.status_code == 200:
                    raw_content = r.json()["choices"][0]["message"]["content"]
                    parsed = _extract_json_payload(raw_content)
                    if parsed and parsed.get("narrative_execution"):
                        return parsed
            except requests.exceptions.ConnectionError:
                break
            except Exception:
                continue
    return None


def generate_event_narrative_koboldcpp(
    prompt_payload: Dict[str, Any],
    event_phase: str = "EVENT_IGNITION",
    timeout: Tuple[float, float] = (3.0, 8.0),
    base_url: str = "http://127.0.0.1:5001/v1",
    model_name: str = "TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf",
    temperature: float = 0.60,
    top_p: float = 0.90,
    repetition_penalty: float = 1.10,
    max_tokens: int = 450,
    world_state: Optional[Dict[str, Any]] = None,
    character: Optional[Dict[str, Any]] = None,
    ai_cfg: Optional[Dict[str, Any]] = None,
    **kwargs: Any,
) -> EventNarrativeResult:
    """
    Authoritative Milestone 4 KoboldCPP Port 5001 Cydonia LLM Client.
    Strictly enforces zero external cloud tokens during active Worldwide Detangling Wave event.

    - Target: http://127.0.0.1:5001/v1/chat/completions (and remote VM fallback http://{get_active_vm_ip()}:5001/v1/chat/completions).
    - Model: TheDrummer_Cydonia-24B-v4.3-Q4_K_M.gguf (alias TheDrummer_Cydonia-24B-v4.3-Q4_K_M).
    - Cydonia parameters: temperature=0.60, top_p=0.90, repetition_penalty=1.10, max_tokens=450 (up to 800 for boss/climax).
    - Appends \\n\\n/no_think to user payload; includes system instruction prohibiting <think> blocks; strips <think> blocks in post-processing.
    - Enforces connect timeout 3.0s, read timeout 8.0s (or caller-supplied timeout tuple).
    - If unreachable, busy, or error, immediately executes generate_deterministic_event_fallback(...)
      and returns (fallback_payload, True) where the boolean flag indicates fallback_triggered=True.
    - If 200 OK, returns (payload, False) where fallback_triggered=False.
    """
    import re
    t0 = time.perf_counter()
    if isinstance(prompt_payload, dict):
        w_state = world_state or prompt_payload.get("world_state") or {}
        char_state = character or prompt_payload.get("character") or {}
        raw_prompt = str(prompt_payload.get("prompt", "")).strip()
        wave_num = prompt_payload.get("wave_number", 0)
        prep_act = prompt_payload.get("prep_action", "") or prompt_payload.get("action_text", "")
        k_telemetry = prompt_payload.get("kernel_telemetry", {})
    elif hasattr(prompt_payload, "world_state") or hasattr(prompt_payload, "character") or hasattr(prompt_payload, "prompt"):
        w_state = world_state or getattr(prompt_payload, "world_state", None) or {}
        char_state = character or getattr(prompt_payload, "character", None) or {}
        raw_prompt = str(getattr(prompt_payload, "prompt", "")).strip()
        wave_num = getattr(prompt_payload, "wave_number", 0)
        prep_act = getattr(prompt_payload, "prep_action", "") or getattr(prompt_payload, "action_text", "")
        k_telemetry = getattr(prompt_payload, "kernel_telemetry", {})
    else:
        w_state = world_state or {}
        char_state = character or {}
        raw_prompt = str(prompt_payload or "").strip()
        wave_num = 0
        prep_act = ""
        k_telemetry = {}
    cfg = ai_cfg or {}

    # Adjust max_tokens for boss/climax if at default 450
    eff_max_tokens = max_tokens
    phase_upper = str(event_phase).upper()
    if max_tokens == 450 and any(k in phase_upper for k in ("MALAKOR", "QTE", "BOSS", "CLIMAX", "WAVE_5")):
        eff_max_tokens = 800

    # Ensure timeout is a tuple (connect_timeout, read_timeout)
    if isinstance(timeout, (int, float)):
        timeout_tuple: Tuple[float, float] = (3.0, float(timeout))
    elif isinstance(timeout, (list, tuple)) and len(timeout) == 2:
        timeout_tuple = (float(timeout[0]), float(timeout[1]))
    else:
        timeout_tuple = (3.0, 8.0)

    # 1. Compile Showrunner System Instruction & User Prompt
    sys_instruction = (
        "You are the Cydonia Tabletop Showrunner & Event Director for the Worldwide Detangling Wave in Sector 0 (Washington, NJ).\n"
        "Speak in DIRECT 2ND-PERSON TABLETOP GM VOICE ('You...', 'Your...').\n"
        "Structure narrative_execution into numbered, bold-titled tactical beats:\n"
        "  1. **[BEAT TITLE]**: Tactical action and physics resolution...\n"
        "  2. **[WEAPON & COMBAT RESOLUTION]**: Ballistics, blade impact, and damage threshold penetration...\n"
        "  3. **[ORMUNDR / FAMILIAR CO-ACTION]**: Wyrm breath, phase-blink, or familiar assistance...\n"
        "  4. **[CITADEL & GARRISON IMPACT]**: Slag wall integrity, turret fire, or civilian status...\n"
        "End strictly with: '⚠️ [1-TURN THREAT TELEGRAPH]: ...'\n"
        "Obey the Verified Combat Ledger: If an enemy is at 0 HP, depict its destruction; NEVER resurrect dead hostiles.\n"
        "NEVER use clichés ('pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons').\n"
        "Do NOT output <think> blocks. Output ONLY a valid JSON object with keys: "
        "announcer_commentary, narrative_execution, next_threat_telegraph, hp_delta, sta_delta, mp_delta, blood_mp_delta, strain_delta, bc_delta, xp_delta, new_injury, updated_location."
    )

    if not raw_prompt:
        raw_prompt = f"Worldwide Detangling Wave event in progress. Phase: {event_phase}."

    # Mandatory /no_think Directive
    user_content = raw_prompt if raw_prompt.endswith("/no_think") else f"{raw_prompt}\n\n/no_think"

    endpoint_base = str(cfg.get("openai_base_url", base_url)).rstrip("/")
    urls_to_try = [endpoint_base]
    if "127.0.0.1" in endpoint_base or "localhost" in endpoint_base:
        vm_ip = get_active_vm_ip()
        if vm_ip and vm_ip not in endpoint_base:
            urls_to_try.append(f"http://{vm_ip}:5001/v1")

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {cfg.get('openai_api_key', 'not-needed')}",
        "Accept": "application/json",
    }
    post_body = {
        "model": model_name,
        "temperature": temperature,
        "top_p": top_p,
        "repetition_penalty": repetition_penalty,
        "max_tokens": eff_max_tokens,
        "stream": False,
        "messages": [
            {"role": "system", "content": sys_instruction},
            {"role": "user", "content": user_content},
        ],
    }

    # 2. Attempt Local KoboldCPP Port 5001 (Zero External Cloud Tokens)
    for u in urls_to_try:
        try:
            r = requests.post(
                f"{u}/chat/completions",
                headers=headers,
                json=post_body,
                timeout=timeout_tuple,
            )
            if r.status_code == 200:
                data = r.json()
                raw_text = data.get("choices", [{}])[0].get("message", {}).get("content", "")

                # Strip complete thinking blocks
                raw_text = re.sub(r"<think>[\s\S]*?</think>", "", raw_text, flags=re.IGNORECASE).strip()
                # Strip unclosed thinking blocks if truncated
                if "<think>" in raw_text.lower():
                    first_brace = raw_text.find("{")
                    if first_brace != -1:
                        raw_text = raw_text[first_brace:].strip()

                parsed = _extract_json_payload(raw_text)
                if parsed and (parsed.get("narrative_execution") or parsed.get("narrative_block")):
                    narr = parsed.get("narrative_execution") or parsed.get("narrative_block", "")
                    if isinstance(narr, list):
                        narr = "\n\n".join(str(p).strip() for p in narr if str(p).strip())
                    ann = parsed.get("announcer_commentary") or parsed.get("announcer_block", "")
                    tele = parsed.get("next_threat_telegraph", "")
                    usage = data.get("usage", {})
                    elapsed_ms = round((time.perf_counter() - t0) * 1000)

                    sanitized_narr = _sanitize_narrative_and_announcer(str(narr))
                    sanitized_ann = _sanitize_narrative_and_announcer(str(ann))

                    result_dict = {
                        "announcer_commentary": sanitized_ann,
                        "narrative_execution": sanitized_narr,
                        "announcer_block": sanitized_ann,
                        "narrative_block": sanitized_narr,
                        "next_threat_telegraph": str(tele).strip(),
                        "hp_delta": int(parsed.get("hp_delta", 0)),
                        "sta_delta": int(parsed.get("sta_delta", -6)),
                        "mp_delta": int(parsed.get("mp_delta", 0)),
                        "blood_mp_delta": int(parsed.get("blood_mp_delta", 0)),
                        "strain_delta": int(parsed.get("strain_delta", 0)),
                        "bc_delta": int(parsed.get("bc_delta", 250)),
                        "xp_delta": int(parsed.get("xp_delta", 50)),
                        "new_injury": parsed.get("new_injury"),
                        "updated_location": parsed.get("updated_location"),
                        "telemetry": {
                            "prompt_tokens": int(usage.get("prompt_tokens", 0)),
                            "completion_tokens": int(usage.get("completion_tokens", 0)),
                            "total_tokens": int(usage.get("total_tokens", 0)),
                            "estimated_cost_usd": 0.00,
                        },
                        "model_used": f"koboldcpp:{model_name}",
                        "tokens_used": int(usage.get("total_tokens", 0)),
                        "estimated_cost_usd": 0.00,
                        "fallback_triggered": False,
                        "latency_ms": elapsed_ms,
                        "event_phase": event_phase,
                    }
                    return EventNarrativeResult(result_dict, False)
            break
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout, Exception):
            continue

    # 3. Deterministic Offline Fallback Kernel (Zero External Tokens Guarantee)
    elapsed_ms = round((time.perf_counter() - t0) * 1000)
    fallback = generate_deterministic_event_fallback(
        event_context_or_phase=event_phase,
        wave_number=int(w_state.get("current_wave", wave_num or 0)),
        prep_action=str(prep_act or ""),
        character=char_state,
        kernel_telemetry=k_telemetry or {},
        world_state=w_state,
        **kwargs,
    )
    fallback["latency_ms"] = elapsed_ms
    fallback["event_phase"] = event_phase
    fallback["fallback_triggered"] = True
    return EventNarrativeResult(fallback, True)


def execute_event_turn_resolution_isolated(
    compiled_context: Optional[Dict[str, Any]] = None,
    kernel_telemetry: Optional[Dict[str, Any]] = None,
    character: Optional[Dict[str, Any]] = None,
    world_state: Optional[Dict[str, Any]] = None,
    ai_cfg: Optional[Dict[str, Any]] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Executes event narrative generation under strict provider isolation.
    Guarantees $0.00 cloud token expenditure by NEVER calling external APIs (Gemini, OpenAI, Anthropic).
    Allowed pathways:
      1. Local/VM KoboldCPP Cydonia 24B on Port 5001 (/v1/chat/completions)
      2. High-Fidelity Deterministic Offline Narrative Fallback Kernel
    """
    t0 = time.perf_counter()
    if compiled_context is None:
        p = kwargs.get("turn_prompt", kwargs.get("prompt", ""))
        compiled_context = {"prompt": str(p)}
    if kernel_telemetry is None:
        kernel_telemetry = kwargs.get("kernel_telemetry", {})
    if character is None:
        character = kwargs.get("character", {})
    if world_state is None:
        world_state = kwargs.get("world_state", {})
    if ai_cfg is None:
        ai_cfg = kwargs.get("ai_cfg", {})

    event_phase = str(world_state.get("event_phase", "THREE_HOUR_PREP"))
    prompt = compiled_context.get("prompt", "")

    # Attempt Local KoboldCPP Port 5001
    parsed_payload, fallback_triggered = generate_event_narrative_koboldcpp(
        prompt_payload={
            "prompt": prompt,
            "character": character,
            "world_state": world_state,
            "kernel_telemetry": kernel_telemetry,
        },
        event_phase=event_phase,
        world_state=world_state,
        character=character,
        ai_cfg=ai_cfg,
    )

    elapsed_ms = round((time.perf_counter() - t0) * 1000)

    if not fallback_triggered and parsed_payload.get("narrative_execution"):
        final_payload = _finalize_turn_payload(
            parsed_payload,
            kernel_telemetry,
            f"koboldcpp:TheDrummer_Cydonia-24B-v4.3-Q4_K_M",
            f"Local KoboldCPP Port 5001 [Event Phase: {event_phase}] ($0.00)",
            elapsed_ms,
        )
        final_payload["estimated_cost_usd"] = 0.00
        final_payload["narrative_execution"] = final_payload.get("narrative_block", "")
        final_payload["announcer_commentary"] = final_payload.get("announcer_block", "")
        return final_payload

    # Strict Offline Fallback (Zero Cloud Fallthrough)
    final_payload = _finalize_turn_payload(
        parsed_payload,
        kernel_telemetry,
        "cardinal-event-deterministic-kernel",
        f"Deterministic Offline Event Fallback [Port 5001 Offline // Zero Cloud Tokens] ($0.00)",
        elapsed_ms,
    )
    final_payload["estimated_cost_usd"] = 0.00
    final_payload["narrative_execution"] = final_payload.get("narrative_block", "")
    final_payload["announcer_commentary"] = final_payload.get("announcer_block", "")
    return final_payload


def execute_master_turn_resolution(
    compiled_context: Optional[Dict[str, Any]] = None,
    kernel_telemetry: Optional[Dict[str, Any]] = None,
    character: Optional[Dict[str, Any]] = None,
    world_state: Optional[Dict[str, Any]] = None,
    api_key: str = "",
    ai_cfg: Optional[Dict[str, Any]] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Stage 2 of the Multi-AI Switch: Executes the Master [Cardinal System War] Turn Resolution.
    Supports:
      - narrative_core_uncensored_prose: Local L4 Abliterated Uncensored Director (Port 5001) + Gemini 3.1 Pro 'Talk-Through-Text' 2nd-Person Structured GM Core (with automatic L4 Abliterated Failover)
      - dual_model_split_brain: Gemini Blueprint -> Local L4 Abliterated 2nd-Person Structured Finisher
      - Webserver NVIDIA L4 GPU (KoboldCpp 32K/64K Context on Port 5001)
      - Webserver Cloud Burst Funnel (Port 80 /api/cloud-funnel)
      - Single-Pass Gemini Cloud Multi-Model Cascade (gemini-2.5-flash, gemini-3.1-pro-preview, gemini-2.5-pro)
    """
    if compiled_context is None:
        p = kwargs.get("turn_prompt", kwargs.get("prompt", ""))
        compiled_context = {"prompt": str(p)}
    if kernel_telemetry is None:
        kernel_telemetry = kwargs.get("kernel_telemetry", {})
    if character is None:
        character = kwargs.get("character", {})
    if world_state is None:
        world_state = kwargs.get("world_state", {})
    if ai_cfg is None:
        ai_cfg = kwargs.get("ai_cfg", {})
    if not api_key:
        api_key = kwargs.get("api_key", "")

    # =========================================================================
    # EVENT ISOLATION GUARD: Strict $0.00 Cloud Token Invariant
    # =========================================================================
    if world_state and bool(world_state.get("event_active", False)):
        return execute_event_turn_resolution_isolated(
            compiled_context=compiled_context,
            kernel_telemetry=kernel_telemetry,
            character=character,
            world_state=world_state,
            ai_cfg=ai_cfg,
        )

    t0 = time.perf_counter()
    switch_mode = ai_cfg.get("switch_mode", "narrative_core_uncensored_prose")
    selected_model, reason = select_optimal_model_for_turn(
        kernel_telemetry.get("action_text", ""),
        world_state.get("active_threat", ""),
        ai_cfg,
    )
    prompt = compiled_context["prompt"]
    temperature = float(ai_cfg.get("temperature", 0.65))
    endpoint = str(ai_cfg.get("openai_base_url", "http://127.0.0.1:5001/v1")).rstrip("/")
    oai_key = str(ai_cfg.get("openai_api_key", "not-needed")).strip()

    # Branch 0: Uncensored/Abliterated TTRPG Freedom + Antigravity 'Talk-Through-Text' 2nd-Person Structured GM Core
    if switch_mode in ("narrative_core_uncensored_prose", "dual_model_split_brain"):
        core_model_cfg = ai_cfg.get("pro_tier_model", "gemini-3.1-pro-preview")
        narr_model = ai_cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf")
        short_l4_name = narr_model.split(".")[0]

        # Stage 1: Pull raw, 100% uncensored R-rated TTRPG physical/anatomical/dialogue directives from Local L4 Abliterated GGUF (Port 5001)
        l4_uncensored_notes = _stage_local_l4_uncensored_directives(
            endpoint,
            oai_key,
            narr_model,
            kernel_telemetry.get("action_text", ""),
            kernel_telemetry,
            world_state,
        )

        gm_talk_through_contract = (
            "\n\n[MANDATORY 'TALK-THROUGH-TEXT' 2ND-PERSON GM VOICE & STRUCTURE CONTRACT]\n"
            "1. DIRECT 2ND-PERSON TABLETOP GM VOICE ('You...', 'Your...'): Speak directly to the player across the table ('You crush the starmetal token...', 'Your Butcher's Eye overlay snaps into focus...'). NEVER write detached 3rd-person fiction ('Banki's mind expands... He breathes...').\n"
            "2. NUMBERED, BOLD-TITLED TACTICAL BEATS ('1. [BEAT TITLE]: ...', '2. [BEAT TITLE]: ...', '3. [BEAT TITLE]: ...', '4. [ORMUNDR — ...]: ...'):\n"
            "   - Walk through EVERY distinct part of the player's action or skill evolution in its own numbered section.\n"
            "   - MANDATORY SOUL-LINKED FAMILIAR DRAGON CO-ACTION BEAT ('ORMUNDR'): Your 18-ft Tier-2.5 Shadow-Wyrm / Planar Dragon familiar `Ormundr` shares your initiative and nervous system via `Bindrune #4: Symbiotic Blood-Draw` and `<Pack-Leader & Familiar Synchronization>`. Ormundr NEVER sits idle on your turn! Unless paused on a Red-Phone call, you MUST include a dedicated numbered beat (e.g. '4. **[ORMUNDR — GINNUNGAGAP THERMAL-SHOCK & FLANK INTERCEPT]**') narrating Ormundr executing his synchronized breath/fang/tail-spike co-action and its exact damage from [KERNEL TELEMETRY]!\n"
            "   - If the player spent Skill Evolution Tokens, give EACH evolved skill its own numbered beat explaining its new Rank, Title, Roll/DT Bonus, and exact mechanical capabilities unlocked, followed by a numbered beat showing how those new powers immediately reshape the live battlefield at the Route 31/57 Crossroads!\n"
            "   - Weave exact inline [System] mechanical callouts (e.g. [Rank II -> Rank III MASTER], (-4 Enemy DT), [4d8+6 Fire/Cold], [Eff DT 3]) and the exact post-combat Hostile HP numbers from [ACTIVE CHARACTER & WORLD TELEMETRY] right into the sentences.\n"
            "3. UNCENSORED R-RATED TACTICAL REALISM & ZERO SLOP CLICHÉS:\n"
            "   - Keep all combat, anatomy, and dialogue completely unvarnished and R-rated.\n"
            "   - STRICTLY FORBIDDEN CLICHÉS: NEVER write 'pulsing like a dying heart', 'flaring like a dying star', 'popping/split like overripe melons', 'thick as blood', 'sings in resonance', 'every blade of asphalt', 'GENTLEMERS', or 'SPUELS'.\n"
            "   - CANONICAL WEAPON LOCK: 'Void-Stalker's Twin Fang' is a Double-Bit Felling Axe (NEVER a sword).\n"
            "4. MANDATORY FOOTER: Unless paused on a Red-Phone call, end narrative_core_blueprint with a structured '⚠️ [1-TURN THREAT TELEGRAPH]:' block detailing the exact surviving hostiles, their EXACT remaining HP/DT from [ACTIVE CHARACTER & WORLD TELEMETRY], distances, and incoming 1-turn attacks."
        )
        if l4_uncensored_notes:
            gm_talk_through_contract += f"\n\n[LOCAL L4 ABLITERATED UNCENSORED TTRPG CO-DIRECTOR NOTES ({short_l4_name})]\n{l4_uncensored_notes}"

        enriched_prompt = prompt + gm_talk_through_contract

        blueprint: Optional[Dict[str, Any]] = None
        used_core_model = core_model_cfg
        if api_key and HAS_GENAI:
            raw_candidates = [core_model_cfg, "gemini-3.1-pro-preview", "gemini-3.8-flash", "gemini-3-flash-preview"]
            core_candidates: List[str] = []
            for rc in raw_candidates:
                resolved_m = _resolve_gemini_sdk_model(rc)
                if resolved_m not in core_candidates:
                    core_candidates.append(resolved_m)

            client = genai.Client(api_key=api_key)
            safety_off = [
                types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
            ]
            for c_try in core_candidates:
                try:
                    core_resp = client.models.generate_content(
                        model=c_try,
                        contents=enriched_prompt,
                        config=_build_genai_config(c_try, 0.5, NarrativeCoreBlueprintSchema, safety_off),
                    )
                    blueprint = _extract_json_payload(core_resp.text or "")
                    if blueprint and blueprint.get("narrative_core_blueprint"):
                        used_core_model = c_try
                        break
                except Exception:
                    continue

        if blueprint:
            # In 'narrative_core_uncensored_prose' mode, preserve the articulate 2nd-person numbered 'Talk-Through-Text'
            # GM walkthrough from Gemini 3.1 Pro + Local L4 Abliterated Co-Director without letting the 3B-active MoE
            # compress it into 150 words of 3rd-person clichés!
            if switch_mode == "narrative_core_uncensored_prose":
                direct_payload = dict(blueprint)
                direct_payload["announcer_commentary"] = blueprint.get("announcer_draft", "")
                direct_payload["narrative_execution"] = blueprint.get("narrative_core_blueprint", "")
                elapsed_ms = round((time.perf_counter() - t0) * 1000)
                model_badge = (
                    f"Abliterated:[{short_l4_name}]->TalkThroughGM:[{used_core_model}]"
                    if l4_uncensored_notes
                    else f"TalkThroughGM:[{used_core_model}](BLOCK_NONE)"
                )
                return _finalize_turn_payload(
                    direct_payload,
                    kernel_telemetry,
                    model_badge,
                    reason,
                    elapsed_ms,
                )

            # If 'dual_model_split_brain' is explicitly selected, ask Local L4 to polish while strictly enforcing 2nd-person & numbered beats
            action_low = str(kernel_telemetry.get("action_text", "")).lower()
            is_red_phone_turn = "red-phone" in action_low or "red phone" in action_low
            temporal_rule = (
                "- ABSOLUTE ZERO-TIME PAUSE LOCK: Because Banki is on a VIP Red-Phone call, the external physical world is 100% frozen solid in zero-time until he hangs up."
                if is_red_phone_turn
                else "- LIVE TEMPORAL FLOW (NOT PAUSED): Time is moving normally in Washington, NJ (Route 31/57 Crossroads & Belvidere Ave)."
            )
            canonical_skill_list = ", ".join(
                f"{s.get('name')} ({s.get('rank')})" for s in character.get("skills", [])
            )
            finisher_prompt = (
                "You are the Local Uncensored Tabletop GM Finisher for [Cardinal System War] (Sector-07882: Washington, NJ).\n"
                "Preserve the exact 2ND-PERSON ('You...', 'Your...') voice, ALL numbered beat headers ('1. ...', '2. ...', '3. ...'), "
                "ALL inline [System] mechanical callouts, and the final '⚠️ [1-TURN THREAT TELEGRAPH]:' block from [NARRATIVE_CORE_BLUEPRINT] "
                "while infusing raw, uncensored R-rated tactical grit.\n"
                "CRITICAL LOCKS:\n"
                "- NEVER switch to 3rd-person ('Banki does X... He breathes...'). Keep 100% 2nd-person ('You...', 'Your...').\n"
                "- NEVER compress or delete numbered beats! Output the full 350–600 word walkthrough.\n"
                "- STRICT ANTI-CLICHÉ BAN: NEVER write 'pulsing like a dying heart', 'flaring like a dying star', 'like overripe melons', 'thick as blood', 'sings in resonance', 'GENTLEMERS', or 'SPUELS'.\n"
                f"- CANONICAL SKILLS LOCK: {canonical_skill_list}.\n"
                f"{temporal_rule}\n\n"
                f"[ANNOUNCER_DRAFT]\n{blueprint.get('announcer_draft', '')}\n\n"
                f"[NARRATIVE_CORE_BLUEPRINT — PRESERVE ALL NUMBERED 2ND-PERSON BEATS & TELEGRAPH]\n"
                f"{blueprint.get('narrative_core_blueprint', '')}\n\n"
                f"[UNCENSORED_VISCERAL_DIRECTIVES]\n{blueprint.get('uncensored_visceral_directives', '')}\n\n"
                f"[NEXT_THREAT_TELEGRAPH]\n{blueprint.get('next_threat_telegraph', '')}"
            )
            narr_parsed = _call_kobold_or_openai_endpoint(endpoint, oai_key, narr_model, finisher_prompt, temperature)
            if narr_parsed and narr_parsed.get("narrative_execution"):
                prose_txt = str(narr_parsed.get("narrative_execution", ""))
                prose_low = prose_txt.lower()
                banned_hallucinations = (
                    "kaelen", "mira the fracture", "roven", "dune beetle",
                    "mnemonic resonance", "perception synthesis", "cognitive surge",
                    "soul-weave", "tactical command:", "vanguard's resolve",
                    "overripe melon", "pulsing like a dying heart", "flaring like a dying star",
                    "sings in resonance", "every blade of asphalt",
                )
                has_hallucination = any(b in prose_low for b in banned_hallucinations)
                # Reject if the local model stripped the numbered beats or shrank the blueprint by >25%
                bp_words = len(str(blueprint.get("narrative_core_blueprint", "")).split())
                out_words = len(prose_txt.split())
                if bp_words > 180 and out_words < int(bp_words * 0.75):
                    has_hallucination = True
                if "1." in str(blueprint.get("narrative_core_blueprint", "")) and "1." not in prose_txt:
                    has_hallucination = True
                if not is_red_phone_turn and ("time is not passing" in prose_low or "frozen scream" in prose_low):
                    has_hallucination = True
                if not has_hallucination:
                    for k in (
                        "hp_delta", "sta_delta", "mp_delta", "blood_mp_delta",
                        "strain_delta", "bc_delta", "xp_delta", "new_injury",
                        "updated_location", "next_threat_telegraph",
                    ):
                        if blueprint.get(k) is not None:
                            narr_parsed[k] = blueprint[k]
                    elapsed_ms = round((time.perf_counter() - t0) * 1000)
                    return _finalize_turn_payload(
                        narr_parsed,
                        kernel_telemetry,
                        f"Core:[{used_core_model}]->Prose:[{short_l4_name}]",
                        reason,
                        elapsed_ms,
                    )
            fallback_from_blueprint = dict(blueprint)
            fallback_from_blueprint["announcer_commentary"] = blueprint.get("announcer_draft", "")
            fallback_from_blueprint["narrative_execution"] = blueprint.get("narrative_core_blueprint", "")
            elapsed_ms = round((time.perf_counter() - t0) * 1000)
            return _finalize_turn_payload(
                fallback_from_blueprint,
                kernel_telemetry,
                f"Abliterated:[{short_l4_name}]->TalkThroughGM:[{used_core_model}]",
                f"{reason} (Structure-Locked GM Voice)",
                elapsed_ms,
            )

    # Branch 1: Dedicated Webserver NVIDIA L4 GPU (32K/64K Context GGUF) or OpenAI-Compatible
    l4_already_attempted = False
    if switch_mode in ("webserver_l4_gguf", "openai_compatible"):
        l4_already_attempted = True
        parsed = _call_kobold_or_openai_endpoint(endpoint, oai_key, selected_model, prompt, temperature)
        if parsed:
            elapsed_ms = round((time.perf_counter() - t0) * 1000)
            return _finalize_turn_payload(parsed, kernel_telemetry, f"L4-GPU:{selected_model}", reason, elapsed_ms)
        reason = "L4 GPU Endpoint Busy/Fallback -> Routing to Gemini Cloud"

    # Branch 2: Webserver Cloud Burst Funnel (1M Gemini Wide-Mouth -> 32K L4 Narrow-Spout)
    if switch_mode == "cloud_burst_funnel":
        l4_already_attempted = True
        for funnel_base in ("http://127.0.0.1:80", f"http://{get_active_vm_ip()}:80"):
            try:
                r_f = requests.post(
                    f"{funnel_base}/api/cloud-funnel",
                    json={
                        "task": kernel_telemetry.get("action_text", "Resolve tactical turn"),
                        "text": prompt,
                    },
                    timeout=35,
                )
                if r_f.status_code == 200:
                    f_data = r_f.json()
                    compressed = f_data.get("brief") or f_data.get("compressed_payload") or ""
                    if compressed:
                        prompt = f"{prompt}\n\n[CLOUD BURST FUNNEL SYNTHESIS]\n{compressed}"
                        break
            except Exception:
                continue
        l4_model = ai_cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf")
        parsed = _call_kobold_or_openai_endpoint(endpoint, oai_key, l4_model, prompt, temperature)
        if parsed:
            elapsed_ms = round((time.perf_counter() - t0) * 1000)
            return _finalize_turn_payload(parsed, kernel_telemetry, "Cloud-Funnel->L4-Uncensored", reason, elapsed_ms)

    # Branch 3: Single-Pass Gemini Cloud Multi-Model Cascade
    if api_key and HAS_GENAI:
        sdk_selected = _resolve_gemini_sdk_model(selected_model)
        base_candidates = ["gemini-3.8-flash", "gemini-3.1-pro-preview", "gemini-3-flash-preview"]
        candidate_models = [sdk_selected] + [m for m in base_candidates if m != sdk_selected]

        client = genai.Client(api_key=api_key)
        safety_off = [
            types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
            types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
            types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
            types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
        ]
        last_err = None
        for model_name in candidate_models:
            try:
                resp = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=_build_genai_config(model_name, temperature, TurnResolutionSchema, safety_off),
                )
                parsed = _extract_json_payload(resp.text or "")
                if parsed:
                    elapsed_ms = round((time.perf_counter() - t0) * 1000)
                    return _finalize_turn_payload(parsed, kernel_telemetry, model_name, reason, elapsed_ms)
            except Exception as e:
                last_err = str(e)
                continue

        reason = f"Gemini Cloud Fallback -> Trying Webserver L4 GPU ({last_err})"

    # Branch 4: Automatic Failover to Webserver NVIDIA L4 GPU (only if not already attempted in Branch 1/2)
    if not l4_already_attempted:
        parsed_l4 = _call_kobold_or_openai_endpoint(
            endpoint,
            oai_key,
            ai_cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf"),
            prompt,
            temperature,
        )
        if parsed_l4:
            elapsed_ms = round((time.perf_counter() - t0) * 1000)
            return _finalize_turn_payload(
                parsed_l4,
                kernel_telemetry,
                "L4-GPU:Qwen3-30B-A3B-32K",
                "Webserver NVIDIA L4 24GB GPU Auto-Failover",
                elapsed_ms,
            )

    # Branch 5: High-Fidelity Deterministic Tactical Kernel Fallback (guarantees 100% uptime)
    elapsed_ms = round((time.perf_counter() - t0) * 1000)
    fallback_data = _build_deterministic_turn_fallback(kernel_telemetry, character, world_state)
    return _finalize_turn_payload(
        fallback_data,
        kernel_telemetry,
        "cardinal-war-kernel-deterministic",
        reason,
        elapsed_ms,
    )


def _compile_directed_visual_prompt(
    scene_description: str,
    api_key: str,
    world_state: Optional[Dict[str, Any]] = None,
) -> str:
    """
    Uses Gemini Flash (included in Google AI Ultra at $0.00 cost) as a Visual Prompt Director
    to convert raw game prose into an explicit, spatially-grounded composition prompt
    (Foreground Subject, Active Shapeshifted/Humanoid Form & Weapons, Secondary Subject/Ormundr, Enemy State, Lighting)
    so direction-following image models (FLUX.1 and Gemini Native Image) obey exact choreography.
    CRITICAL: Banki shapeshifts and equipment is NEVER assumed automatic—depict his exact stated form and wielded gear!
    """
    cleaned = " ".join(str(scene_description or "").split())[:650]
    base_prefix = (
        "16:9 widescreen dark graphic-novel illustration, heavy inked shadows, semi-realistic comic book concept art, "
        "1990s red-brick small-town Washington New Jersey street at night (NO sci-fi helmets, NO robots, NO neon megacities). "
    )
    if not (world_state and bool(world_state.get("event_active", False))) and api_key and HAS_GENAI:
        try:
            client = genai.Client(api_key=api_key)
            director_instruction = (
                "Rewrite the following RPG scene into a single 85-word visual art direction prompt with explicit spatial layout: "
                "1) Foreground Subject (Jarl Banki in his exact stated form—humanoid Tech-Jarl in flannel/rune-iron, or shapeshifted beast/wyrm/avian form if shapeshifting is mentioned; NEVER assume static gear or a sci-fi helmet, wield whatever exact weapon is stated in prose), "
                "2) Companion Position (Ormundr, an 18-ft black-and-violet planar dragon with glowing frost-plasma jaws), "
                "3) Enemy Position & Damage State, "
                "4) Environment (Washington NJ brick storefronts, shattered asphalt, runic frost/ember lighting). "
                "Output ONLY the visual prompt paragraph."
            )
            resp = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=f"{director_instruction}\n\nSCENE:\n{cleaned}",
                config=types.GenerateContentConfig(temperature=0.25, max_output_tokens=160),
            )
            directed = (getattr(resp, "text", "") or "").strip()
            if len(directed) > 40:
                return f"{base_prefix}{directed}"
        except Exception:
            pass
    return (
        f"{base_prefix}"
        "Foreground left: Jarl Banki in his active stated form and hand-forged gear (bare-headed, bearded, no helmet if humanoid), "
        "coordinating his strike with midground right: Ormundr, an 18-foot black planar dragon coiling with violet-white frost-plasma breath. "
        f"Action & Enemy State: {cleaned}"
    )


def _call_free_flux_direction_engine(directed_prompt: str, base_dir: str) -> Tuple[Optional[str], str]:
    """
    Zero-Cost ($0.00), Zero-VRAM Direction-Following Image Generator powered by FLUX.1 (T5-XXL language encoder).
    Follows complex spatial & multi-character direction from `_compile_directed_visual_prompt` without touching
    the webserver's local GPU while background book chapters are generating.
    """
    import urllib.parse

    encoded_prompt = urllib.parse.quote(directed_prompt[:900])
    seed = int(time.time()) % 999999
    flux_urls = [
        f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=576&model=flux&nologo=true&enhance=false&seed={seed}",
        f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=576&nologo=true&seed={seed}",
    ]
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CardinalSystemHost/2.0",
        "Accept": "image/jpeg,image/png,image/*,*/*;q=0.8",
    }
    for url in flux_urls:
        try:
            r = requests.get(url, headers=headers, timeout=28)
            if r.status_code == 200 and r.content and len(r.content) > 4096:
                ctype = (r.headers.get("Content-Type") or "").lower()
                if "image" in ctype or r.content[:4] in (b"\xff\xd8\xff\xe0", b"\xff\xd8\xff\xe1", b"\x89PNG"):
                    out_path = _save_compressed_jpeg(r.content, base_dir)
                    return out_path, "Rendered via $0.00 Gemini Spatial Director + FLUX.1 (16:9 Zero-VRAM Direction Lock)"
        except Exception:
            continue
    return None, ""


def generate_tactical_scene_image(
    scene_description: str,
    base_dir: str,
    api_key: str,
    ai_cfg: Dict[str, Any],
    world_state: Optional[Dict[str, Any]] = None,
) -> Tuple[Optional[str], str]:
    """
    Stage 3 of the Multi-AI Switch ($0.00 Direction-Following Hybrid Cascade):
    0. Gemini Spatial Prompt Director (`_compile_directed_visual_prompt`): Translates turn prose into
       explicit foreground/midground/weapon/dragon spatial choreography at $0.00 (Google AI Ultra).
    1. Tier A (Google AI Ultra Native Gemini Image Models: `gemini-2.5-flash-image` / `gemini-3.1-flash-image-preview`)
       OR Tier B (`flux-pro-direction-free`: $0.00 FLUX.1 T5-XXL Direction-Following Engine, 0% local VRAM).
    2. Automatic Uncensored Local Failover: Port 5002 (`CyberRealisticPony_V18.0_F16` / SDXL at 1024x576).
    """
    visual_prompt = _compile_directed_visual_prompt(scene_description, api_key, world_state)
    negative_prompt = (
        "sci-fi, futuristic, cyberpunk, robot, cyborg, mech, power armor, full helmet, "
        "sci-fi visor, iron man, spaceship, laser rifle, neon skyscrapers, future megacity, "
        "censored, blurry, low quality, deformed hands, watermark"
    )

    preferred_img = ai_cfg.get("image_model", "flux-pro-direction-free")

    def _call_local_sdxl_port_5002() -> Tuple[Optional[str], str]:
        for sd_base in ("http://127.0.0.1:5002", f"http://{get_active_vm_ip()}:5002"):
            try:
                r_sd = requests.post(
                    f"{sd_base}/sdapi/v1/txt2img",
                    json={
                        "prompt": visual_prompt,
                        "negative_prompt": negative_prompt,
                        "steps": 8,
                        "width": 1024,
                        "height": 576,
                        "cfg_scale": 2.2,
                        "sampler_name": "DPM++ SDE Karras",
                    },
                    timeout=35,
                )
                if r_sd.status_code == 200:
                    images = r_sd.json().get("images", [])
                    if images:
                        raw_bytes = base64.b64decode(images[0])
                        out_path = _save_compressed_jpeg(raw_bytes, base_dir)
                        return out_path, "Rendered via Local L4 Port 5002 SDXL (1024x576 Uncensored)"
            except Exception:
                continue
        return None, ""

    if preferred_img == "local-l4-sdxl-turbo":
        local_path, local_msg = _call_local_sdxl_port_5002()
        if local_path:
            return local_path, local_msg

    if preferred_img == "flux-pro-direction-free":
        flux_path, flux_msg = _call_free_flux_direction_engine(visual_prompt, base_dir)
        if flux_path:
            return flux_path, flux_msg

    if not (world_state and bool(world_state.get("event_active", False))) and api_key and HAS_GENAI:
        client = genai.Client(api_key=api_key)
        mapped_pref = GEMINI_IMAGE_SDK_MAP.get(preferred_img, "gemini-2.5-flash-image")
        models_to_try = [
            mapped_pref,
            "gemini-2.5-flash-image",
            "gemini-2.0-flash-preview-image-generation",
        ]
        seen = set()
        for img_model in models_to_try:
            if img_model in seen:
                continue
            seen.add(img_model)
            try:
                resp = client.models.generate_content(
                    model=img_model,
                    contents=visual_prompt,
                    config=types.GenerateContentConfig(
                        response_modalities=["IMAGE", "TEXT"],
                        image_config=types.ImageConfig(aspect_ratio="16:9"),
                        safety_settings=[
                            types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
                            types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
                            types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
                            types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
                        ],
                    ),
                )
                for cand in getattr(resp, "candidates", []) or []:
                    content = getattr(cand, "content", None)
                    if not content:
                        continue
                    for part in getattr(content, "parts", []) or []:
                        inline = getattr(part, "inline_data", None)
                        if inline and getattr(inline, "data", None):
                            raw_bytes = inline.data
                            out_path = _save_compressed_jpeg(raw_bytes, base_dir)
                            return out_path, f"Rendered via Google AI Ultra {img_model} + Gemini Spatial Director ($0.00)"
            except Exception:
                continue

    # Zero-cost direction-following FLUX.1 failover before touching local GPU VRAM
    if preferred_img != "flux-pro-direction-free":
        flux_path, flux_msg = _call_free_flux_direction_engine(visual_prompt, base_dir)
        if flux_path:
            return flux_path, f"{flux_msg} [Auto-Failover]"

    local_path, local_msg = _call_local_sdxl_port_5002()
    if local_path:
        return local_path, f"{local_msg} [Auto-Failover]"

    return None, "Image model unavailable on current tier."


def _save_compressed_jpeg(raw_bytes: bytes, base_dir: str) -> str:
    """Compresses image bytes to <=1024x576 Widescreen JPEG quality 85 to preserve HD signage while conserving disk."""
    renders_dir = os.path.join(base_dir, "renders")
    os.makedirs(renders_dir, exist_ok=True)
    filename = f"cardinal_war_{int(time.time() * 1000)}.jpg"
    out_path = os.path.join(renders_dir, filename)

    if HAS_PIL:
        try:
            img = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
            img.thumbnail((1024, 576))
            img.save(out_path, format="JPEG", quality=85, optimize=True)
            return out_path
        except Exception:
            pass

    with open(out_path, "wb") as f:
        f.write(raw_bytes)
    return out_path


def _extract_json_payload(raw_text: str) -> Optional[Dict[str, Any]]:
    """Extracts a dictionary from raw JSON or fenced markdown JSON, stripping any <think>...</think> blocks first."""
    if not raw_text:
        return None
    cleaned = raw_text.strip()
    if "</think>" in cleaned:
        cleaned = cleaned.split("</think>", 1)[-1].strip()
    elif cleaned.startswith("<think>"):
        # Unclosed <think> block: jump to the last JSON object if present
        last_brace = cleaned.rfind("}")
        first_json = cleaned.find('{"announcer')
        if first_json == -1:
            first_json = cleaned.find("{\n")
        if first_json != -1 and last_brace > first_json:
            cleaned = cleaned[first_json : last_brace + 1].strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`").strip()
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    try:
        obj = json.loads(cleaned)
        if isinstance(obj, dict):
            return obj
    except Exception:
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            try:
                obj = json.loads(cleaned[start : end + 1])
                if isinstance(obj, dict):
                    return obj
            except Exception:
                pass
    return None


def _build_deterministic_turn_fallback(
    kernel_telemetry: Dict[str, Any],
    character: Dict[str, Any],
    world_state: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Builds a dynamic, 2nd-person ('You...'), 4-beat numbered [Cardinal System War] response
    that strictly obeys live `world_state['enemy_subagents']` HP/defeat states and `familiar_co_action`.
    Never resurrects defeated bosses or prints stale Turn #1 HP strings.
    """
    badge = kernel_telemetry.get("outcome_badge", "[CLEAN SUCCESS]")
    formula = kernel_telemetry.get("formula_str", "")
    action = kernel_telemetry.get("action_text", "")
    sug = kernel_telemetry.get("suggested_deltas", {})
    combat_ledger = kernel_telemetry.get("enemy_combat_summary", "Direct tactical strike resolved.")
    fam_co = kernel_telemetry.get("familiar_co_action", {})
    fam_line = fam_co.get(
        "telemetry_line",
        "Ormundr executes [Ginnungagap Thermal-Shock Breath & Obsidian Tail-Spike Intercept]!",
    )

    enemies = world_state.get("enemy_subagents", [])
    surviving_lines: List[str] = []
    defeated_names: List[str] = []
    for e in enemies:
        ename = str(e.get("name", "Hostile"))
        ehp = str(e.get("hp", "0/0"))
        edt = e.get("dt", 4)
        eintent = str(e.get("intent", "Holding aggressive frontline posture."))
        is_dead = (not e.get("active", True)) or ehp.strip().startswith("0/") or "DEFEATED" in ehp.upper()
        if is_dead:
            defeated_names.append(f"{ename} ({ehp})")
        else:
            surviving_lines.append(f"**{ename}** (`HP: {ehp}` | `DT: {edt}`) — {eintent}")

    defeated_callout = (
        f" Confirmed kills on the Crossroads ledger: **{', '.join(defeated_names)}**!"
        if defeated_names
        else ""
    )

    announcer = (
        f"«BROADCAST OVERLAY — CARDINAL SYSTEM WAR // SECTOR-07882 LIVE FEED»\n"
        f"\"WHAT A PLAY AT THE ROUTE 31/57 CROSSROADS! Jarl Banki commits to [{action}] with a roll of "
        f"[{formula}] -> {badge}!{defeated_callout} Ormundr's six-foot frost-and-ember Ginnungagap wings flare wide "
        f"as dragon and Jarl tear through the frontline in tandem while Warlord Skarl and Lady Vexia hammer the VIP "
        f"betting table for +{sug.get('bc_delta', 250)} BC at the 50.00x Hard-Cap!\""
    )

    if surviving_lines:
        telegraph_block = (
            "⚠️ **[1-TURN THREAT TELEGRAPH]**:\n"
            + "\n".join(f"- {line}" for line in surviving_lines)
        )
        next_telegraph_short = f"Surviving hostiles at Route 31/57 Crossroads: {'; '.join(surviving_lines)}"
    else:
        telegraph_block = (
            "⚠️ **[1-TURN THREAT TELEGRAPH]**: All immediate frontline `<Sy-ERR0R!>` hostiles at the Route 31/57 "
            "Crossroads have been **ELIMINATED (0 HP)**! Residual phase-static vents across the shattered asphalt "
            "as your squad secures the salvage perimeter."
        )
        next_telegraph_short = "All immediate Route 31/57 Crossroads hostiles defeated (0 HP); salvage perimeter open."

    defeated_beat_text = (
        f" Confirmed destroyed and harvested on the live ledger: **{'; '.join(defeated_names)}**."
        if defeated_names
        else ""
    )
    gear_label = kernel_telemetry.get("gear_name", "Void-Stalker's Twin Fang (Double-Bit Felling Axe)")
    skill_label = kernel_telemetry.get("skill_name", "<Close-Quarters Cleave & Heavy Impact>")
    loc_label = world_state.get("current_location", "the Route 31 / Route 57 Crossroads Kill-Box")

    narrative = (
        f"1. **[PRIMARY TACTICAL EXECUTION — {skill_label.upper()}]**: "
        f"At **{loc_label}**, you commit "
        f"to **{action}** using **{gear_label}** "
        f"and **{skill_label}** (`{formula}` -> **{badge}**).\n\n"
        f"2. **[VERIFIED COMBAT & VIVISECTION IMPACT LEDGER]**: Your strike lands squarely across the frontline target "
        f"profile (`{combat_ledger}`).{defeated_beat_text}\n\n"
        f"3. **[ORMUNDR — SOUL-LINKED DRAGON CO-STRIKE]**: Sharing your nervous system and initiative via "
        f"`Bindrune #4: Symbiotic Blood-Draw`, your 18-ft Ginnungagap Shadow-Wyrm **Ormundr** (`HP: 95/95` | `DT: 8`) "
        f"executes his synchronized co-action without a millisecond of delay: **{fam_line}**\n\n"
        f"4. **[FRONTLINE SQUAD OVERWATCH]**: Big Mike (`Veteran Raider #1`) holds the ramming lane in **Mack Anthem #1 "
        f"('The Iron Chariot')** while Julian Karrick (`+4 Tech`), Officer Miller (`Bear-Claw Tower Shield DT 9`), and "
        f"Maya Lin-Vance (`Viridian Shadow-Viper`) lock down the intersection flanks.\n\n"
        f"{telegraph_block}"
    )

    return {
        "announcer_commentary": announcer,
        "narrative_execution": narrative,
        "next_threat_telegraph": next_telegraph_short[:280],
        "hp_delta": int(sug.get("hp_delta", 0)),
        "sta_delta": int(sug.get("sta_delta", -6)),
        "mp_delta": 0,
        "blood_mp_delta": -4 if kernel_telemetry.get("use_ormundr_blood_mp") else 0,
        "strain_delta": int(sug.get("strain_delta", 0)),
        "bc_delta": int(sug.get("bc_delta", 250)),
        "xp_delta": 65,
        "new_injury": None,
        "updated_location": None,
    }


def _sanitize_narrative_and_announcer(text: str) -> str:
    """
    Scrubs known local-LLM sampling typos, repetitive purple-prose clichés, protects <Skill> / <Sy-ERR0R!>
    angle brackets from HTML swallowing, and formats numbered beats + Threat Telegraph into rich Markdown.
    """
    if not text:
        return ""
    import re
    cleaned = str(text).strip()
    replacements = (
        ("LADIES AND GENTLEMERS", "LADIES AND GENTLEMEN"),
        ("GENTLEMERS", "GENTLEMEN"),
        ("SPUELS", "SPILLS"),
        ("spuels", "spills"),
        ("like overripe melons", "under the concussive shear"),
        ("like an overripe melon", "under the concussive shear"),
        ("pulsing like a dying heart", "cycling at critical voltage"),
        ("flaring like a dying star", "arcing with unstable phase-static"),
    )
    for bad, good in replacements:
        cleaned = cleaned.replace(bad, good)

    # Protect raw <Skill Name> and <Sy-ERR0R!> tags in backticks so Streamlit Markdown never swallows them as HTML tags
    cleaned = re.sub(r"(?<!`)(<[^`\n<>]+>)(?!`)", r"`\1`", cleaned)

    # Format numbered beats ("1. [TITLE]:" or "#### 1. **[TITLE]**") with clean Markdown h4 headers & bold callouts
    cleaned = re.sub(
        r"(?:^|\s*\n*)\s*(?:####\s*)?(\d+)\.\s*\**(\[[^\]\n]+\])\**\s*:?\s*",
        r"\n\n#### \1. **\2**\n",
        cleaned,
    )

    # Format ⚠️ [1-TURN THREAT TELEGRAPH] into a distinct Markdown section with proper "- **" list bullets
    cleaned = re.sub(
        r"\s*\n*(?:####\s*)?⚠️\s*\**\[1-TURN THREAT TELEGRAPH\]\**\s*:?\s*",
        r"\n\n---\n#### ⚠️ **[1-TURN THREAT TELEGRAPH]**\n",
        cleaned,
    )
    cleaned = re.sub(
        r"(?:\n\s*[•\-]\s*|\s+[•]\s*)(?:\*\*)?((?:SOLE SURVIVING\s+)?HOSTILE(?:\s+\d+)?[^:\n]*:|IMMEDIATE THREAT[^:\n]*:|ENVIRONMENTAL HAZARD[^:\n]*:|ALLIES:|TACTICAL WINDOW:)(?:\*\*)?\s*",
        r"\n- **\1** ",
        cleaned,
    )
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned).strip()
    return cleaned


def _finalize_turn_payload(
    parsed: Dict[str, Any],
    kernel_telemetry: Dict[str, Any],
    model_used: str,
    routing_reason: str,
    latency_ms: int,
) -> Dict[str, Any]:
    """Normalizes the resolved turn payload and guarantees all 4 blocks and Viewer Rating perks are applied."""
    sug = kernel_telemetry.get("suggested_deltas", {})
    v_perks = kernel_telemetry.get("viewer_perks", {})
    llm_bc = int(parsed.get("bc_delta", 0))
    det_bc = int(sug.get("bc_delta", 250))
    final_bc = max(llm_bc, det_bc) if det_bc > 0 else llm_bc

    llm_xp = int(parsed.get("xp_delta", 45))
    det_xp = int(sug.get("xp_delta", 45))
    final_xp = max(round(llm_xp * float(v_perks.get("xp_mult", 1.0))), det_xp)

    tier_key = str(kernel_telemetry.get("tier_key", "CLEAN_SUCCESS"))
    karrick_active = bool(kernel_telemetry.get("karrick_override_active", False))
    eff_hp_delta = int(parsed.get("hp_delta", sug.get("hp_delta", 0)))
    if karrick_active:
        eff_hp_delta = max(eff_hp_delta, int(sug.get("hp_delta", 15)))
    raw_injury = parsed.get("new_injury")
    # Never allow an LLM to hallucinate random injuries on a Clean/Critical Success, Karrick Override, or 0-damage turn
    if karrick_active or (tier_key in ("CLEAN_SUCCESS", "CRITICAL_SUCCESS") and eff_hp_delta >= 0):
        raw_injury = None
    if isinstance(raw_injury, str) and raw_injury.strip().lower() in (
        "none", "null", "n/a", "false", "0", "no new injury", "no injury"
    ):
        raw_injury = None

    announcer_out = _sanitize_narrative_and_announcer(str(parsed.get("announcer_commentary", "")))
    raw_narr = (
        "\n\n".join(str(p).strip() for p in parsed["narrative_execution"] if str(p).strip())
        if isinstance(parsed.get("narrative_execution"), list)
        else str(parsed.get("narrative_execution", "")).strip()
    )
    narrative_out = _sanitize_narrative_and_announcer(raw_narr)

    eff_sta_delta = int(sug.get("sta_delta", parsed.get("sta_delta", -6)))
    eff_mp_delta = int(parsed.get("mp_delta", 0))
    eff_blood_mp_delta = int(sug.get("blood_mp_delta", parsed.get("blood_mp_delta", 0)))
    eff_strain_delta = int(sug.get("strain_delta", parsed.get("strain_delta", 0)))
    if karrick_active:
        eff_sta_delta = max(0, eff_sta_delta)
        eff_mp_delta = max(0, eff_mp_delta)
        eff_blood_mp_delta = max(0, eff_blood_mp_delta)
        eff_strain_delta = min(0, eff_strain_delta)

    return {
        "kernel_block": kernel_telemetry.get("formatted_block", ""),
        "announcer_block": announcer_out,
        "narrative_block": narrative_out,
        "next_threat_telegraph": str(
            parsed.get("next_threat_telegraph", "Hostile Arc-Stalkers & Relay Spire charging at the Crossroads.")
        ).strip(),
        "deltas": {
            "hp_delta": eff_hp_delta,
            "sta_delta": eff_sta_delta,
            "mp_delta": eff_mp_delta,
            "blood_mp_delta": eff_blood_mp_delta,
            "strain_delta": eff_strain_delta,
            "bc_delta": final_bc,
            "xp_delta": final_xp,
            "rating_delta": float(sug.get("rating_delta", 0.0)),
            "red_phone_delta": 0 if karrick_active else int(sug.get("red_phone_delta", 0)),
            "new_injury": raw_injury,
            "updated_location": parsed.get("updated_location"),
        },
        "model_used": model_used,
        "routing_reason": routing_reason,
        "latency_ms": latency_ms,
        "estimated_cost_usd": float(parsed.get("estimated_cost_usd", 0.0)),
    }


def resolve_system_query(
    query_text: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    worldbook: Optional[Dict[str, Any]] = None,
    api_key: str = "",
    ai_cfg: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Executes an authoritative [SYSTEM KERNEL // SHOWRUNNER ARCHIVE] database lookup
    and explanation without triggering combat rolls, turn advancement, or enemy attacks.
    Supports:
      - Known Character Skills & Higher-Rank Evolutions (10/10 Matrix)
      - Unlearned & Unlockable Tri-System / Compendium Skills (10 Primary + 24 Extended Trees)
      - Instant Zero-Turn Skill Unlocks (`[System: Unlock Skill <Skill Name>]`)
      - Inline Attribute Point & Skill Evolution Token Spending
    """
    t0 = time.perf_counter()
    cfg = ai_cfg or {}

    from backend.mechanics_engine import (
        UNLOCKABLE_SYSTEM_SKILLS_CATALOG,
        lookup_canonical_skill_details,
        format_all_character_skills_archive_card,
        format_unlockable_skills_archive_card,
        format_universal_skill_tag_matrix_card,
        is_unlearned_skills_inquiry,
        is_skill_tag_matrix_inquiry,
        parse_and_apply_inline_attribute_allocations,
        parse_and_apply_inline_skill_evolutions,
        parse_and_apply_inline_skill_unlocks,
    )
    alloc_logs = parse_and_apply_inline_attribute_allocations(query_text, character)
    evo_logs = parse_and_apply_inline_skill_evolutions(query_text, character)
    unlock_logs = parse_and_apply_inline_skill_unlocks(query_text, character)
    alloc_logs.extend(evo_logs)
    alloc_logs.extend(unlock_logs)

    q_low = (query_text or "").lower()
    wants_class_abilities = any(
        phrase in q_low
        for phrase in (
            "class ability",
            "class abilities",
            "ability choices",
            "my class abilities",
            "level 1 abilities",
            "level 2 abilities",
            "class progression",
            "progression tree",
            "level progression",
            "look at my class",
            "look at my class ability choices",
            "my class progression",
            "class features",
        )
    )
    wants_skill_tags = (not wants_class_abilities) and is_skill_tag_matrix_inquiry(query_text)
    wants_unlearned_skills = (not wants_class_abilities) and (not wants_skill_tags) and is_unlearned_skills_inquiry(query_text)
    wants_all_skills = (not wants_unlearned_skills and not wants_skill_tags) and any(
        phrase in q_low
        for phrase in (
            "each of my skills",
            "all my skills",
            "all of my skills",
            "list my skills",
            "display my skills",
            "display each of my skills",
            "skills and their rank",
            "higher ranks for each skill",
            "what is new in higher ranks",
        )
    )

    matched_skill = (
        None
        if (wants_all_skills or wants_unlearned_skills or wants_skill_tags)
        else lookup_canonical_skill_details(query_text, character)
    )
    class_abilities_card = ""
    if wants_class_abilities:
        from backend.class_progression_trees import format_class_progression_markdown
        base_cls = character.get("base_class")
        if not base_cls:
            arch = str(character.get("archetype", "WARRIOR")).upper()
            for k in ["WARRIOR", "MAGE", "ROGUE", "CLERIC", "RUNESMITH", "RANGER", "PALADIN", "PSIONIC", "PATHLESS"]:
                if k in arch:
                    base_cls = k
                    break
        base_cls = base_cls or "WARRIOR"
        class_abilities_card = format_class_progression_markdown(base_cls, character.get("level", 6))

    all_skills_card = format_all_character_skills_archive_card(character) if wants_all_skills else ""
    unlearned_skills_card = format_unlockable_skills_archive_card(character)
    universal_tags_card = format_universal_skill_tag_matrix_card(character) if wants_skill_tags else ""

    attrs = character.get("attributes", {})
    res = character.get("resources", {})
    canonical_skill_summary = "; ".join(
        f"{s.get('name')} ({s.get('rank')}, +{s.get('rank_bonus')} bonus)"
        for s in character.get("skills", [])
    )
    unlockable_skill_summary = "; ".join(
        f"{u.get('name')} ({u.get('system_origin')} | Cost: {u.get('bc_unlock_cost')} BC | Effect: {u.get('effects')})"
        for u in UNLOCKABLE_SYSTEM_SKILLS_CATALOG.values()
    )

    prompt_lines = [
        "You are the [SYSTEM KERNEL // SHOWRUNNER ARCHIVE] and Tabletop Game Master for '[Cardinal System War]: EARTH SEASON 1 — SECTOR-07882 (WASHINGTON, NJ)'.",
        "The player has issued an OUT-OF-CHARACTER (OOC) ZERO-TURN SYSTEM DATABASE QUERY, SKILL DISCOVERY REQUEST, or MECHANICAL INSPECTION.",
        "DO NOT advance combat turns. DO NOT roll dice. DO NOT describe physical character movements or enemy attacks.",
        "Speak directly to the player in 2nd-person ('You...', 'Your...') as the authoritative [Cardinal System] Archive.",
        "If the player asks about skills they ALREADY know, reference [CANONICAL CHARACTER SKILL MATRIX].",
        "If the player asks about skills they DO NOT currently know yet, unlockable skills, or how to learn new skills, present the concrete unlearned skills from [UNLOCKABLE & UNLEARNED TRI-SYSTEM SKILL CATALOG] and explain the 4 canonical acquisition paths (1. Instant System Kiosk / Master Prerequisite Unlock via `[System: Unlock Skill <Skill Name>]`, 2. Emergent Field Forging on a Critical Execution, 3. Apex Monster Vivisection & Core Assimilation via Butcher's Eye Rank III, and 4. Slow-Drip Compendium Vault).",
        f"Player Query: {query_text}",
        f"Current Character: {character.get('name')} // Title: {character.get('title')} // Level {character.get('level')} Class: {character.get('archetype')}",
        f"Attributes: STR {attrs.get('STR')} | DEX {attrs.get('DEX')} | CON {attrs.get('CON')} | INT {attrs.get('INT')} | WIS {attrs.get('WIS')} | CHA {attrs.get('CHA')}",
        f"Resources: HP {res.get('hp_current')}/{res.get('hp_max')} | STA {res.get('sta_current')}/{res.get('sta_max')} | MP {res.get('mp_current')}/{res.get('mp_max')} | Ormundr Blood-MP {res.get('ormundr_blood_mp_current')}/{res.get('ormundr_blood_mp_max')} | Wallet: {character.get('broadcast', {}).get('bc_wallet', 77578):,} BC",
        f"[CANONICAL CHARACTER SKILL MATRIX (KNOWN SKILLS)]: {canonical_skill_summary}",
        f"[UNLOCKABLE & UNLEARNED TRI-SYSTEM SKILL CATALOG (SKILLS BANKI CAN LEARN NEXT)]: {unlockable_skill_summary}",
    ]
    if alloc_logs:
        prompt_lines.append(f"[INLINE SYSTEM UPGRADE / UNLOCK APPLIED]: {' // '.join(alloc_logs)}")

    if wants_skill_tags:
        prompt_lines.append(
            f"\n[COMPLETE 30-TAG UNIVERSAL SKILL & ACTION-GROUP MATRIX]:\n{universal_tags_card}"
        )
    elif wants_all_skills:
        prompt_lines.append(
            f"\n[COMPLETE CANONICAL KNOWN SKILL ARCHIVE & HIGHER-RANK EVOLUTION MATRIX]:\n{all_skills_card}"
        )
    elif wants_unlearned_skills:
        prompt_lines.append(
            f"\n[COMPLETE UNLEARNED & UNLOCKABLE TRI-SYSTEM SKILL MATRIX]:\n{unlearned_skills_card}"
        )
    elif matched_skill:
        prompt_lines.append(f"\n[CANONICAL DATABASE ENTRY FOUND IN SYSTEM MATRIX]:\n{matched_skill.get('full_card_text', '')}")

    prompt_lines.append(
        "\nStructure your output cleanly:\n"
        "1. [ARCANE-KERNEL // ARCHIVE READOUT]: Exact mechanical parameters, formulas, prerequisites, BC costs, resource costs, cooldowns, and DT bypass.\n"
        "2. [THE ANNOUNCER]: Brief witty observation about the query or ability from galactic showrunners.\n"
        "3. [TACTICAL SYNERGY & ACQUISITION PROTOCOL]: How to trigger, unlock, or combo this with Banki's current arsenal ('Void-Stalker's Twin Fang' Double-Bit Felling Axe, 'Weaver-Breaker' Warhammer, 'Hel-Typer' .45 SMG, and Ormundr)."
    )

    full_prompt = "\n".join(prompt_lines)
    model_used = _resolve_gemini_sdk_model(cfg.get("flash_tier_model", "gemini-3.8-flash"))
    response_text = ""

    # Instant deterministic + zero-latency card returns for full matrix dumps or immediate skill unlocks
    if unlock_logs:
        response_text = "### ⚡ [SYSTEM KERNEL // NEW SKILL ACQUISITION COMMITTED]\n\n" + "\n\n".join(
            f"- **{lg}**" for lg in unlock_logs
        ) + "\n\n---\n\n" + format_all_character_skills_archive_card(character)
        model_used = "Cardinal System Soul-Core Matrix (Instant Unlock)"
    elif wants_class_abilities:
        response_text = class_abilities_card
        if alloc_logs:
            response_text = f"**{' // '.join(alloc_logs)}**\n\n" + response_text
        model_used = "Cardinal System 20-Level Class Progression Matrix"
    elif wants_skill_tags:
        response_text = universal_tags_card
        if alloc_logs:
            response_text = f"**{' // '.join(alloc_logs)}**\n\n" + response_text
        model_used = "Cardinal System Universal [Skill Tag] Matrix (30 Umbrella Tags // 805 Grouped Actions)"
    elif wants_all_skills:
        response_text = all_skills_card
        if alloc_logs:
            response_text = f"**{' // '.join(alloc_logs)}**\n\n" + response_text
        model_used = "Canonical System Matrix (Known Skills & Evolutions)"
    elif wants_unlearned_skills:
        response_text = unlearned_skills_card
        if alloc_logs:
            response_text = f"**{' // '.join(alloc_logs)}**\n\n" + response_text
        model_used = "Cardinal System Compendium Matrix (10 Unlearned Tri-System Skills + 10 Universal Auto-Tags + 24 Extended Trees)"
    elif not (world_state and bool(world_state.get("event_active", False))) and api_key and HAS_GENAI:
        try:
            client = genai.Client(api_key=api_key)
            safety_off = [
                types.SafetySetting(category="HARM_CATEGORY_HATE_SPEECH", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_HARASSMENT", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_SEXUALLY_EXPLICIT", threshold="BLOCK_NONE"),
                types.SafetySetting(category="HARM_CATEGORY_DANGEROUS_CONTENT", threshold="BLOCK_NONE"),
            ]
            cand_models = []
            for m_c in (model_used, "gemini-3.8-flash", "gemini-3-flash-preview", "gemini-3.1-pro-preview"):
                if m_c not in cand_models:
                    cand_models.append(m_c)
            for m_try in cand_models:
                try:
                    resp = client.models.generate_content(
                        model=m_try,
                        contents=full_prompt,
                        config=_build_genai_config(m_try, 0.3, None, safety_off),
                    )
                    if resp and resp.text:
                        response_text = resp.text.strip()
                        if matched_skill and matched_skill.get("full_card_text"):
                            response_text = f"{matched_skill['full_card_text']}\n\n---\n\n{response_text}"
                        model_used = m_try
                        break
                except Exception:
                    continue
        except Exception:
            response_text = ""

    # Fallback to Local L4 24GB GPU (Port 5001) using direct Markdown chat completion (not TurnResolutionSchema JSON)
    if not response_text:
        endpoint = str(cfg.get("openai_base_url", "http://127.0.0.1:5001/v1")).rstrip("/")
        oai_key = str(cfg.get("openai_api_key", "not-needed"))
        oai_model = str(cfg.get("openai_model", "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf"))
        for base in (endpoint, f"http://{get_active_vm_ip()}:5001/v1", "http://127.0.0.1:5001/v1"):
            try:
                r_l4 = requests.post(
                    f"{base}/chat/completions",
                    headers={"Content-Type": "application/json", "Authorization": f"Bearer {oai_key}"},
                    json={
                        "model": oai_model,
                        "temperature": 0.35,
                        "max_tokens": 1100,
                        "messages": [
                            {"role": "system", "content": "You are the authoritative [Cardinal System] Archive for Sector-07882. Answer in structured Markdown."},
                            {"role": "user", "content": full_prompt},
                        ],
                    },
                    timeout=(3.0, 35.0),
                )
                if r_l4.status_code == 200:
                    txt = str(r_l4.json()["choices"][0]["message"]["content"] or "").strip()
                    if "<think>" in txt and "</think>" in txt:
                        txt = txt.split("</think>", 1)[-1].strip()
                    if txt:
                        response_text = txt
                        model_used = f"L4 Local ({oai_model.split('.')[0]})"
                        break
            except Exception:
                continue

    if not response_text and matched_skill:
        response_text = matched_skill.get("full_card_text", "")
        model_used = "Local Canonical Database (Direct Lookup)"
    elif not response_text:
        response_text = unlearned_skills_card
        model_used = "Cardinal System Compendium Matrix (Fallback Archive)"

    latency_ms = int((time.perf_counter() - t0) * 1000)

    return {
        "status": "success",
        "query": query_text,
        "matched_skill": matched_skill,
        "attribute_allocations": alloc_logs,
        "response_text": response_text,
        "model_used": model_used,
        "latency_ms": latency_ms,
    }
