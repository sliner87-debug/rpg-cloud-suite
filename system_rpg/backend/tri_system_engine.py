"""
[System] vs [System] vs [System] — Tri-Kernel Jurisdictional Warfare Engine
for Earth's Initialization (Sector-07882: Washington, NJ).

Implements the Hub-and-Spoke Deterministic State Machine (DSM) + Multi-Agent Intent Architecture:
  1. [SYSTEM A] THE SYNDICATE BROADCAST KERNEL (Order, Commercial Ratings, War-Tithe Soul-Core Quota)
  2. [SYSTEM B] THE YGGDRASIL ELDER FUTHARK ROOT-KERNEL (Earth's Primordial Runes, Galdr, Slag-Citadel Sovereignty)
  3. [SYSTEM C] <Sy-ERR0R! 3R0R1010!!!!> PARASITE KERNEL (Abyssal Hive Mutation, Paradox Glitches, Logic Corrosion)
"""

from typing import Any, Dict, List, Tuple


COMPETING_SYSTEMS_CATALOG: Dict[str, Dict[str, Any]] = {
    "SYNDICATE": {
        "id": "SYNDICATE",
        "code_name": "[SYSTEM A // SYNDICATE BROADCAST KERNEL]",
        "short_label": "Syndicate Broadcast",
        "color": "#f59e0b",
        "philosophy": "Bureaucratic Order, Commercial Spectacle (50.00x PPV), & War-Tithe Soul-Core Harvesting",
        "ui_signature": "«SYNDICATE KERNEL v9.4 // EARTH: SEASON 1»",
        "preferred_model": "gemini-3.5-flash-lite",
        "temperature": 0.35,
        "boon": "+25% Broadcast Credit (BC) payouts; Sponsor Wager multipliers; Legal Safe-Zone taxation authority.",
        "hazard": "Bureaucratic Calcification & War-Tithe Audits if Runic/Glitch anomalies exceed licensed thresholds.",
    },
    "YGGDRASIL": {
        "id": "YGGDRASIL",
        "code_name": "[SYSTEM B // YGGDRASIL ELDER FUTHARK ROOT]",
        "short_label": "Yggdrasil Runic Root",
        "color": "#38bdf8",
        "philosophy": "Primordial Earth Bedrock Sovereignty, 24 Elder Futhark Galdr, & Symbiotic Beast-Binding",
        "ui_signature": "ᛟ «YGGDRASIL ROOT-PROTOCOL // OTHALA DOMAIN»",
        "preferred_model": "gemini-3.8-flash",
        "temperature": 0.55,
        "boon": "Bypasses 2 to 4 points of alien Carapace DT; enables 0%-Strain Ormundr Blood-MP via Bindrune #4.",
        "hazard": "Runic Metabolic Strain% accumulation when carving high-density glyphs without Blood-MP shielding.",
    },
    "GLITCH_3R0R": {
        "id": "GLITCH_3R0R",
        "code_name": "[SYSTEM C // <Sy-ERR0R! 3R0R1010!!!!> PARASITE]",
        "short_label": "<3R0R1010> Glitch-Hive",
        "color": "#ef4444",
        "philosophy": "Entropic Logic-Corrosion, Subterranean Chitin Mutation, & Administrative Loophole Exploits",
        "ui_signature": "⚠️ «<Sy-ERR0R! 3R0R1010!!!!> // KERNEL OVERWRITE»",
        "preferred_model": "gemini-3.8-flash",
        "temperature": 0.80,
        "boon": "+2 Cross-System Exploit Roll Bonus when pitting Syndicate code against Glitch static; Temporal Stasis splices.",
        "hazard": "Spawns mutated Elite Subterranean Brood-Guards and destabilizes local gravity/mana conduits.",
    },
}

EXECUTION_PROTOCOLS: Dict[str, Dict[str, Any]] = {
    "BALANCED_TRI_KERNEL": {
        "label": "⚖️ Balanced Tri-Kernel Execution (Standard)",
        "roll_mod": 0,
        "dc_mod": 0,
        "strain_mod": 0,
        "bc_mult": 1.0,
        "shifts": {"SYNDICATE": 0, "YGGDRASIL": 1, "GLITCH_3R0R": -1},
        "description": "Standard tactical execution balancing Syndicate HUD telemetry with Yggdrasil Runic gear.",
    },
    "YGGDRASIL_RUNIC_OVERWRITE": {
        "label": "ᛟ Yggdrasil Runic Overwrite (Bypass Alien DT / Assert Earth Sovereignty)",
        "roll_mod": 2,
        "dc_mod": 0,
        "strain_mod": 2,
        "bc_mult": 1.15,
        "shifts": {"SYNDICATE": -2, "YGGDRASIL": 4, "GLITCH_3R0R": -2},
        "description": "Forces raw Elder Futhark Galdr over the local zone, granting +2 Roll Bonus and expanding Yggdrasil Sovereignty.",
    },
    "SYNDICATE_BROADCAST_EXPLOIT": {
        "label": "📺 Syndicate Switchboard Spectacle (Maximize Sponsor BC & Camera Angles)",
        "roll_mod": 1,
        "dc_mod": 0,
        "strain_mod": 0,
        "bc_mult": 1.60,
        "shifts": {"SYNDICATE": 4, "YGGDRASIL": -2, "GLITCH_3R0R": -2},
        "description": "Weaponizes Executive Producer camera lenses and Sponsor hype (+1 Roll Bonus, +60% BC Payout).",
    },
    "CROSS_SYSTEM_PARADOX_CLASH": {
        "label": "⚡ Cross-System Paradox Collision (Pit [Syndicate] vs [<3R0R1010>] for +3 Exploit Bonus)",
        "roll_mod": 3,
        "dc_mod": 1,
        "strain_mod": 3,
        "bc_mult": 1.40,
        "shifts": {"SYNDICATE": -3, "YGGDRASIL": 0, "GLITCH_3R0R": 3},
        "description": "Forces the Syndicate Kernel and <3R0R1010> to audit each other mid-action (+3 Exploit Bonus, +1 DC, +40% BC).",
    },
}


def ensure_tri_system_state(world_state: Dict[str, Any]) -> Dict[str, Any]:
    """Ensures world_state contains normalized 3-System Jurisdiction metrics summing to 100%."""
    tri = world_state.get("tri_system_state")
    if not isinstance(tri, dict):
        is_turn0 = world_state.get("campaign_id") == "banki_turn0_dollar_tree"
        tri = {
            "jurisdiction": {
                "SYNDICATE": 68 if is_turn0 else 30,
                "YGGDRASIL": 12 if is_turn0 else 48,
                "GLITCH_3R0R": 20 if is_turn0 else 22,
            },
            "dominant_system": "SYNDICATE" if is_turn0 else "YGGDRASIL",
            "friction_index": 24 if is_turn0 else 62,
            "active_clash_condition": (
                "Planetary Formatting Shock (Syndicate Overwrite Active)"
                if is_turn0
                else "Othala Slag-Citadel Sovereign Lock vs. Subterranean <3R0R1010> Cellar Breach"
            ),
            "last_system_decrees": [
                {
                    "system": "SYNDICATE",
                    "decree": "«SYNDICATE KERNEL»: Sector-07882 feed locked at 50.00x. Soul-Core harvest quota pending.",
                },
                {
                    "system": "YGGDRASIL",
                    "decree": "ᛟ «YGGDRASIL ROOT»: 100 Belvidere Ave bedrock vitrified under Othala + Uruz Runic Law.",
                },
                {
                    "system": "GLITCH_3R0R",
                    "decree": "⚠️ «<Sy-ERR0R! 3R0R1010!!!!>»: Sub-basement chitin brood-conduit injecting corrosive static.",
                },
            ],
        }
        world_state["tri_system_state"] = tri
    return tri


def normalize_jurisdiction(jur: Dict[str, int]) -> Dict[str, int]:
    """Normalizes the 3 System jurisdiction percentages so they stay in [0, 100] and sum to 100."""
    s = max(0, int(jur.get("SYNDICATE", 30)))
    y = max(0, int(jur.get("YGGDRASIL", 48)))
    g = max(0, int(jur.get("GLITCH_3R0R", 22)))
    total = s + y + g
    if total <= 0:
        return {"SYNDICATE": 34, "YGGDRASIL": 33, "GLITCH_3R0R": 33}
    s_norm = round((s / total) * 100)
    y_norm = round((y / total) * 100)
    g_norm = max(0, 100 - s_norm - y_norm)
    return {"SYNDICATE": s_norm, "YGGDRASIL": y_norm, "GLITCH_3R0R": g_norm}


def evaluate_tri_system_clash(
    action_text: str,
    protocol_key: str,
    world_state: Dict[str, Any],
    outcome_tier_key: str,
) -> Dict[str, Any]:
    """
    Deterministic State Machine (DSM) calculation of the 3-System Clash for the current turn.
    Computes Jurisdiction shifts, Friction Index, and compact Intent Packets for all 3 Systems
    at 0 token cost before the Arbiter LLM synthesizes the turn.
    """
    tri = ensure_tri_system_state(world_state)
    protocol = EXECUTION_PROTOCOLS.get(protocol_key, EXECUTION_PROTOCOLS["BALANCED_TRI_KERNEL"])

    jur = dict(tri.get("jurisdiction", {"SYNDICATE": 30, "YGGDRASIL": 48, "GLITCH_3R0R": 22}))
    shifts = dict(protocol["shifts"])

    # Adjust shifts based on action keywords & roll success
    lower = (action_text or "").lower()
    if any(w in lower for w in ("rune", "bindrune", "futhark", "galdr", "ormundr", "citadel", "othala")):
        shifts["YGGDRASIL"] += 2
        shifts["SYNDICATE"] -= 1
        shifts["GLITCH_3R0R"] -= 1
    if any(w in lower for w in ("wager", "sponsor", "skarl", "vexia", "camera", "broadcast", "switchboard")):
        shifts["SYNDICATE"] += 2
        shifts["GLITCH_3R0R"] -= 1
    if any(w in lower for w in ("glitch", "stasis", "exploit", "loop", "paradox", "plot-hole", "corrupt")):
        shifts["GLITCH_3R0R"] += 2
        shifts["SYNDICATE"] -= 2

    if outcome_tier_key in ("CRITICAL_FAILURE", "FAILURE"):
        # Hostile <3R0R1010> brood pressure advances on failed turns
        shifts["GLITCH_3R0R"] += 3
        shifts["YGGDRASIL"] -= 2
        shifts["SYNDICATE"] -= 1

    new_jur = normalize_jurisdiction(
        {
            "SYNDICATE": jur.get("SYNDICATE", 30) + shifts["SYNDICATE"],
            "YGGDRASIL": jur.get("YGGDRASIL", 48) + shifts["YGGDRASIL"],
            "GLITCH_3R0R": jur.get("GLITCH_3R0R", 22) + shifts["GLITCH_3R0R"],
        }
    )

    dominant = max(new_jur.items(), key=lambda kv: kv[1])[0]
    # Friction is highest when all 3 systems are tightly contested or Glitch is high
    spread = max(new_jur.values()) - min(new_jur.values())
    friction = min(100, max(15, round(100 - spread + (new_jur["GLITCH_3R0R"] * 0.5))))

    decrees = [
        {
            "system": "SYNDICATE",
            "header": COMPETING_SYSTEMS_CATALOG["SYNDICATE"]["ui_signature"],
            "jurisdiction_pct": new_jur["SYNDICATE"],
            "decree": (
                f"Jurisdiction {new_jur['SYNDICATE']}% ({shifts['SYNDICATE']:+d}%). "
                f"{'Sponsor payout boost authorized (+60% BC).' if protocol_key == 'SYNDICATE_BROADCAST_EXPLOIT' else 'War-Tithe telemetry logging anomalous combat signatures.'}"
            ),
        },
        {
            "system": "YGGDRASIL",
            "header": COMPETING_SYSTEMS_CATALOG["YGGDRASIL"]["ui_signature"],
            "jurisdiction_pct": new_jur["YGGDRASIL"],
            "decree": (
                f"Sovereignty {new_jur['YGGDRASIL']}% ({shifts['YGGDRASIL']:+d}%). "
                f"{'Elder Futhark bedrock resonance suppresses alien carapace DT!' if new_jur['YGGDRASIL'] >= 40 else 'Geomagnetic ley-lines straining against foreign overlays.'}"
            ),
        },
        {
            "system": "GLITCH_3R0R",
            "header": COMPETING_SYSTEMS_CATALOG["GLITCH_3R0R"]["ui_signature"],
            "jurisdiction_pct": new_jur["GLITCH_3R0R"],
            "decree": (
                f"Corruption {new_jur['GLITCH_3R0R']}% ({shifts['GLITCH_3R0R']:+d}%). "
                f"{'PARADOX AUDIT LOOP TRIGGERED: Syndicate firewall blinded (+3 Roll Bonus)!' if protocol_key == 'CROSS_SYSTEM_PARADOX_CLASH' else 'Subterranean brood-link pulsing through cellar breach.'}"
            ),
        },
    ]

    if dominant == "YGGDRASIL":
        clash_cond = "Yggdrasil Runic Sovereignty Dominant — Earth Bedrock Rejects Syndicate Zoning"
    elif dominant == "SYNDICATE":
        clash_cond = "Syndicate Broadcast Jurisdiction Dominant — Commercial Arena Rules Enforced"
    else:
        clash_cond = "<Sy-ERR0R! 3R0R1010!!!!> Glitch Dominance — Reality & Physics Destabilizing"

    return {
        "protocol_key": protocol_key,
        "protocol_label": protocol["label"],
        "roll_mod": protocol["roll_mod"],
        "dc_mod": protocol["dc_mod"],
        "strain_mod": protocol["strain_mod"],
        "bc_mult": protocol["bc_mult"],
        "jurisdiction": new_jur,
        "shifts": shifts,
        "dominant_system": dominant,
        "friction_index": friction,
        "active_clash_condition": clash_cond,
        "decrees": decrees,
    }


def format_tri_system_Prompt_slice(clash_report: Dict[str, Any]) -> str:
    """
    Formats a hyper-compact State-Slice (~140 tokens) for the Arbiter LLM prompt
    representing all 3 competing Systems without multi-agent transcript bloat.
    """
    jur = clash_report.get("jurisdiction", {})
    lines = [
        f"[TRI-SYSTEM JURISDICTION CLASH — ACTIVE PROTOCOL: {clash_report.get('protocol_label')}]",
        f"• Sector-07882 Authority Split: [SYSTEM A: Syndicate {jur.get('SYNDICATE')}%] vs "
        f"[SYSTEM B: Yggdrasil Runic {jur.get('YGGDRASIL')}%] vs [SYSTEM C: <3R0R1010> Glitch {jur.get('GLITCH_3R0R')}%]",
        f"• Dominant Overlay: {clash_report.get('dominant_system')} | Systemic Friction Index: {clash_report.get('friction_index')}%",
    ]
    for d in clash_report.get("decrees", []):
        lines.append(f"• {d['header']}: {d['decree']}")
    return "\n".join(lines)
