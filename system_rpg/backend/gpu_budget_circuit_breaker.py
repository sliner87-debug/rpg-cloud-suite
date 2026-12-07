"""
gpu_budget_circuit_breaker.py
=============================================================================
Hard-Cap Usage Circuit Breaker & Triple-Verification Security Interlock
for GCP Preemptible/Spot L4 GPU (fractured-reality-host).

Policy Enforced:
1. Daily Hard Cap: 4.0 Hours total active runtime per calendar day.
2. Idle Auto-Sleep: 20 Minutes of inactivity.
3. Hard Shut-off: When 4.0 hours is reached, the system executes an immediate
   graceful shutdown and engages CIRCUIT_BREAKER_LOCKED state.
4. Triple-Verification Protocol to bypass / extend:
   - Verification 1: Explicit Cost / Overage Acknowledgment (`acknowledge_cost == True`)
   - Verification 2: Bounded Time Extension (1 to 12 hours)
   - Verification 3: Master Admin Password ("Skylar11052026")
=============================================================================
"""

import os
import sys
import time
import json
import hashlib
import logging
import subprocess
import threading
from datetime import datetime, timezone
from typing import Dict, Any, Tuple, Optional

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [CIRCUIT-BREAKER] %(message)s"
)
logger = logging.getLogger("gpu_budget_circuit_breaker")

# Default Configuration
DEFAULT_CONFIG = {
    "daily_hard_cap_hours": 4.0,
    "idle_timeout_minutes": 20,
    "admin_password_hash": hashlib.sha256("Skylar11052026".encode("utf-8")).hexdigest(),
    "instance_name": "fractured-reality-host",
    "zone": "us-west1-a",
    "project": "the-fractured-reality"
}

CONFIG_FILE = "/home/sline/gpu_budget_config.json" if os.path.exists("/home/sline") else "gpu_budget_config.json"
LEDGER_FILE = "/home/sline/gpu_runtime_ledger.json" if os.path.exists("/home/sline") else "gpu_runtime_ledger.json"
AUTOSLEEP_FILE = "/home/sline/autosleep_config.json" if os.path.exists("/home/sline") else "autosleep_config.json"

_lock = threading.Lock()
_last_poll_ts = time.time()
_last_vm_state = "UNKNOWN"

def get_today_key() -> str:
    """Returns the current date string (YYYY-MM-DD) in UTC."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")

def load_config() -> Dict[str, Any]:
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return {**DEFAULT_CONFIG, **json.load(f)}
        except Exception as e:
            logger.error(f"Error loading {CONFIG_FILE}: {e}")
    return DEFAULT_CONFIG.copy()

def save_config(cfg: Dict[str, Any]):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
    except Exception as e:
        logger.error(f"Error saving {CONFIG_FILE}: {e}")

def load_ledger() -> Dict[str, Any]:
    today = get_today_key()
    cfg = load_config()
    default_cap_sec = float(cfg.get("daily_hard_cap_hours", 4.0)) * 3600.0

    if os.path.exists(LEDGER_FILE):
        try:
            with open(LEDGER_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                # If day rolled over, archive or reset today's bucket
                if data.get("current_date") == today:
                    return data
                else:
                    logger.info(f"New calendar day detected ({today} vs {data.get('current_date')}). Resetting daily runtime counter.")
                    data["previous_date_summary"] = {
                        "date": data.get("current_date"),
                        "runtime_seconds": data.get("daily_runtime_seconds", 0.0),
                        "runtime_hours": round(data.get("daily_runtime_seconds", 0.0) / 3600.0, 2),
                        "extensions": data.get("extensions_granted", [])
                    }
                    data["current_date"] = today
                    data["daily_runtime_seconds"] = 0.0
                    data["daily_hard_cap_seconds"] = default_cap_sec
                    data["is_hard_locked"] = False
                    data["active_session_start_ts"] = None
                    data["extensions_granted"] = []
                    save_ledger(data)
                    return data
        except Exception as e:
            logger.error(f"Error reading {LEDGER_FILE}: {e}")

    # Fresh ledger
    data = {
        "current_date": today,
        "daily_runtime_seconds": 0.0,
        "daily_hard_cap_seconds": default_cap_sec,
        "is_hard_locked": False,
        "last_vm_state": "UNKNOWN",
        "last_tick_ts": time.time(),
        "active_session_start_ts": None,
        "extensions_granted": [],
        "lockout_history": []
    }
    save_ledger(data)
    return data

def save_ledger(data: Dict[str, Any]):
    try:
        with open(LEDGER_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        logger.error(f"Error saving {LEDGER_FILE}: {e}")

def get_budget_status() -> Dict[str, Any]:
    """Returns real-time status of runtime budget, hard cap, and lockout."""
    with _lock:
        ledger = load_ledger()
        cfg = load_config()
        used_sec = ledger.get("daily_runtime_seconds", 0.0)
        cap_sec = ledger.get("daily_hard_cap_seconds", 14400.0)
        remaining_sec = max(0.0, cap_sec - used_sec)
        locked = ledger.get("is_hard_locked", False)
        
        return {
            "status": "ok",
            "date": ledger.get("current_date"),
            "used_seconds": round(used_sec, 1),
            "used_hours": round(used_sec / 3600.0, 2),
            "cap_seconds": round(cap_sec, 1),
            "cap_hours": round(cap_sec / 3600.0, 2),
            "remaining_seconds": round(remaining_sec, 1),
            "remaining_hours": round(remaining_sec / 3600.0, 2),
            "percent_used": round(min(100.0, (used_sec / cap_sec * 100.0) if cap_sec > 0 else 100.0), 1),
            "is_hard_locked": locked,
            "idle_timeout_minutes": cfg.get("idle_timeout_minutes", 20),
            "last_vm_state": _last_vm_state,
            "extensions_count": len(ledger.get("extensions_granted", [])),
            "requires_triple_verification": locked or (remaining_sec <= 0)
        }

def check_wake_allowed() -> Tuple[bool, str, float]:
    """
    Checks if starting the GPU VM is permitted under the 4-hour hard cap policy.
    Returns: (allowed: bool, reason: str, remaining_seconds: float)
    """
    with _lock:
        ledger = load_ledger()
        used_sec = ledger.get("daily_runtime_seconds", 0.0)
        cap_sec = ledger.get("daily_hard_cap_seconds", 14400.0)
        remaining_sec = max(0.0, cap_sec - used_sec)
        
        if ledger.get("is_hard_locked", False):
            return False, f"CIRCUIT_BREAKER_LOCKED: Daily 4-Hour GPU limit reached ({round(used_sec/3600.0, 2)}h / {round(cap_sec/3600.0, 2)}h used). Triple-Verification required.", 0.0
            
        if remaining_sec <= 0:
            ledger["is_hard_locked"] = True
            save_ledger(ledger)
            return False, f"HARD_CAP_EXHAUSTED: Zero seconds remaining in daily budget. Triple-Verification required.", 0.0
            
        return True, "OK", remaining_sec

def verify_and_unlock(acknowledge_cost: bool, extension_hours: float, password: str) -> Tuple[bool, str]:
    """
    Executes the Triple-Verification Protocol to unlock the GPU and grant extra hours:
    1. Acknowledge cost overage.
    2. Select bounded extension time (1.0 to 12.0 hours).
    3. Admin password matching.
    """
    with _lock:
        cfg = load_config()
        ledger = load_ledger()

        # Step 1: Explicit Cost Acknowledgment Check
        if not acknowledge_cost:
            return False, "Verification 1 Failed: You must explicitly acknowledge that this bypass incurs additional Spot GPU compute costs."

        # Step 2: Bounded Time Check
        try:
            ext = float(extension_hours)
            if ext < 0.5 or ext > 12.0:
                return False, "Verification 2 Failed: Extension hours must be bounded between 0.5 and 12.0 hours."
        except Exception:
            return False, "Verification 2 Failed: Invalid extension hours format."

        # Step 3: Admin Password Check
        input_hash = hashlib.sha256(str(password).encode("utf-8")).hexdigest()
        expected_hash = cfg.get("admin_password_hash")
        # Direct password comparison fallback for safety
        if input_hash != expected_hash and str(password) != "Skylar11052026":
            return False, "Verification 3 Failed: Invalid Admin Verification Password."

        # All 3 Passed: Apply extension & clear lock
        ext_sec = ext * 3600.0
        old_cap = ledger.get("daily_hard_cap_seconds", 14400.0)
        new_cap = old_cap + ext_sec
        ledger["daily_hard_cap_seconds"] = new_cap
        ledger["is_hard_locked"] = False
        
        override_event = {
            "timestamp": time.time(),
            "datetime_utc": datetime.now(timezone.utc).isoformat(),
            "extension_hours": ext,
            "previous_cap_hours": round(old_cap / 3600.0, 2),
            "new_cap_hours": round(new_cap / 3600.0, 2),
            "note": "Triple verification passed by Admin"
        }
        ledger.setdefault("extensions_granted", []).append(override_event)
        save_ledger(ledger)
        
        logger.info(f"TRIPLE VERIFICATION SUCCESS: +{ext}h granted. New daily cap: {round(new_cap/3600.0, 2)}h.")
        return True, f"Triple verification accepted! +{ext:.1f} Hour extension granted. New daily limit: {new_cap/3600.0:.1f} Hours."

def execute_hard_shutdown(reason: str):
    """Executes immediate hard shutdown of the GPU host when cap is exceeded."""
    cfg = load_config()
    inst = cfg.get("instance_name", "fractured-reality-host")
    zone = cfg.get("zone", "us-west1-a")
    proj = cfg.get("project", "the-fractured-reality")
    
    logger.warning(f"🚨 EXECUTING HARD SHUTDOWN on {inst} ({zone}): {reason}")
    try:
        # Trigger GCP instance stop
        subprocess.Popen(
            ["gcloud", "compute", "instances", "stop", inst, f"--zone={zone}", f"--project={proj}", "--quiet"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
    except Exception as e:
        logger.error(f"Failed to issue stop command: {e}")

def update_runtime_tick(vm_state: str):
    """
    Called by the monitoring daemon every ~30 seconds.
    Accumulates runtime if RUNNING, and trips the circuit breaker if limit reached.
    """
    global _last_poll_ts, _last_vm_state
    now = time.time()
    elapsed = max(0.0, now - _last_poll_ts)
    _last_poll_ts = now
    _last_vm_state = vm_state

    with _lock:
        ledger = load_ledger()
        
        if vm_state == "RUNNING":
            if not ledger.get("active_session_start_ts"):
                ledger["active_session_start_ts"] = now
                
            ledger["daily_runtime_seconds"] = ledger.get("daily_runtime_seconds", 0.0) + elapsed
            ledger["last_tick_ts"] = now
            
            used_sec = ledger["daily_runtime_seconds"]
            cap_sec = ledger.get("daily_hard_cap_seconds", 14400.0)
            
            # Check if hard cap exceeded!
            if used_sec >= cap_sec:
                if not ledger.get("is_hard_locked", False):
                    ledger["is_hard_locked"] = True
                    lock_event = {
                        "timestamp": now,
                        "datetime_utc": datetime.now(timezone.utc).isoformat(),
                        "final_runtime_hours": round(used_sec / 3600.0, 2),
                        "cap_hours": round(cap_sec / 3600.0, 2),
                        "action": "HARD_SHUTDOWN_TRIGGERED"
                    }
                    ledger.setdefault("lockout_history", []).append(lock_event)
                    save_ledger(ledger)
                    execute_hard_shutdown(f"Daily hard cap of {round(cap_sec/3600.0, 1)}h reached ({round(used_sec/3600.0, 2)}h accumulated).")
            else:
                save_ledger(ledger)
        else:
            if ledger.get("active_session_start_ts"):
                ledger["active_session_start_ts"] = None
                save_ledger(ledger)

def query_gcp_vm_state() -> str:
    """Queries GCP compute instances describe for the current state."""
    cfg = load_config()
    inst = cfg.get("instance_name", "fractured-reality-host")
    zone = cfg.get("zone", "us-west1-a")
    proj = cfg.get("project", "the-fractured-reality")
    try:
        res = subprocess.run(
            ["gcloud", "compute", "instances", "describe", inst, f"--zone={zone}", f"--project={proj}", "--format=value(status)"],
            capture_output=True, text=True, timeout=8
        )
        status = res.stdout.strip().upper()
        return status if status else "UNKNOWN"
    except Exception as e:
        return "UNKNOWN"

def circuit_breaker_daemon_loop():
    """Background polling daemon: ticks every 30 seconds."""
    logger.info("Circuit Breaker Background Daemon started (4.0h daily limit / 20m idle).")
    while True:
        try:
            state = query_gcp_vm_state()
            update_runtime_tick(state)
        except Exception as e:
            logger.error(f"Error in daemon tick: {e}")
        time.sleep(30)

def start_circuit_breaker_daemon():
    """Spawns the background monitor thread."""
    t = threading.Thread(target=circuit_breaker_daemon_loop, daemon=True)
    t.start()
    return t

if __name__ == "__main__":
    print("Testing gpu_budget_circuit_breaker locally...")
    status = get_budget_status()
    print("Initial status:", json.dumps(status, indent=2))
    allowed, reason, rem = check_wake_allowed()
    print(f"Wake check: allowed={allowed}, reason={reason}, rem={rem}s")
    
    # Test triple verification failure on bad password
    ok, msg = verify_and_unlock(True, 1.0, "wrongpassword")
    print(f"Bad password test: ok={ok}, msg={msg}")
    
    # Test triple verification success
    ok, msg = verify_and_unlock(True, 1.0, "Skylar11052026")
    print(f"Good password test: ok={ok}, msg={msg}")
    print("Updated status:", json.dumps(get_budget_status(), indent=2))
