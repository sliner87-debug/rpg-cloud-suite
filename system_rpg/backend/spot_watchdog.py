"""
Spot Preemption Auto-Recovery Watchdog for System RPG ($0.00 Reliability Engine).
Monitors Google Cloud Metadata Server for preemption notifications (30-second ACPI window),
executes instantaneous SQLite WAL truncate checkpoints, and logs recovery sentinels.
"""

from datetime import datetime
import json
import logging
import os
import signal
import sys
import time
import urllib.error
import urllib.request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from backend.database import checkpoint_wal_database, save_preemption_sentinel

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [SPOT-WATCHDOG] %(message)s",
)

METADATA_PREEMPTED_URL = "http://metadata.google.internal/computeMetadata/v1/instance/preempted"
METADATA_HEADERS = {"Metadata-Flavor": "Google"}


def check_gcp_preemption_notice() -> bool:
    """Checks Google Cloud metadata server for preemption notice."""
    try:
        req = urllib.request.Request(METADATA_PREEMPTED_URL, headers=METADATA_HEADERS)
        with urllib.request.urlopen(req, timeout=1.5) as resp:
            body = resp.read().decode("utf-8").strip().upper()
            return body == "TRUE"
    except Exception:
        return False


def handle_emergency_preemption(reason: str = "gcp_metadata_notice"):
    logging.warning(f"🚨 Preemption event detected ({reason})! Initiating immediate emergency checkpoint...")
    try:
        res = checkpoint_wal_database(BASE_DIR, "TRUNCATE")
        logging.info(f"WAL Checkpoint result: {res}")
        sentinel_path = save_preemption_sentinel(BASE_DIR, {"trigger": reason})
        logging.info(f"Sentinel written to: {sentinel_path}")
    except Exception as e:
        logging.error(f"Failed to checkpoint during preemption: {e}")


def main():
    logging.info("Starting GCP Spot Preemption Watchdog daemon...")
    # Also catch SIGTERM for graceful OS shutdown
    def _sigterm_handler(signum, frame):
        handle_emergency_preemption("sigterm_received")
        sys.exit(0)

    try:
        signal.signal(signal.SIGTERM, _sigterm_handler)
        signal.signal(signal.SIGINT, _sigterm_handler)
    except Exception:
        pass

    while True:
        try:
            if check_gcp_preemption_notice():
                handle_emergency_preemption("gcp_metadata_notice")
                # Wait for shutdown to complete
                time.sleep(30)
                sys.exit(0)
        except Exception as e:
            pass
        time.sleep(4.0)


if __name__ == "__main__":
    main()
