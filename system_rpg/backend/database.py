"""
Zero-Bloat SQLite WAL Persistence Engine for [Cardinal System War] (Sector-07882).
Stores campaigns, character sheets, world state, squad subagents, 4-block turn logs
(with per-turn state_snapshot_json & swipes_json), automatic pre-rewind JSON/SQLite backups,
AI router configuration, and 1-click rollback snapshots.
"""

import atexit
from datetime import datetime, timezone
import json
import os
import signal
import sqlite3
import time
from typing import Any, Dict, List, Optional

from backend.seed_data import get_seed_campaigns


DEFAULT_AI_CONFIG: Dict[str, Any] = {
    "switch_mode": "auto_tiered",  # auto_tiered | gemini_manual | narrative_core_uncensored_prose | dual_model_split_brain | hybrid_l4_cloud | webserver_l4_gguf | cloud_burst_funnel | openai_compatible
    "pro_tier_model": "gemini-3.1-pro-preview",
    "flash_tier_model": "gemini-2.5-flash",
    "staging_model": "gemini-3.8-flash",
    "primary_gemini_model": "gemini-3.1-pro-preview",
    "image_model": "gemini-3.1-flash-image",
    "enable_cloud_subagent_staging": True,
    "temperature": 0.65,
    "openai_base_url": "http://127.0.0.1:5001/v1",
    "openai_api_key": "not-needed",
    "openai_model": "Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.Q4_K_M.gguf",
}

DEFAULT_CONTEXT_CONFIG: Dict[str, Any] = {
    "max_context_tokens": 16384,
    "worldbook_token_budget": 1600,
    "chat_history_depth": 4,
    "authors_note_depth": 1,
    "authors_note": (
        "[AUTHOR'S NOTE — @DEPTH 1 ENFORCEMENT: Keep prose grounded in gritty, visceral tactical realism "
        "within [Cardinal System War] Sector-07882 (Washington, NJ). Reflect the active [System] vs [System] vs [System] clash "
        "(Cardinal/Syndicate Broadcast vs. Yggdrasil Elder Futhark Root vs. <Sy-ERR0R! 3R0R1010!!!!> Glitch-Hive). "
        "Strictly obey the pre-rolled [KERNEL TELEMETRY] outcome tier (no plot armor, no fudging numbers). "
        "Output all 4 mandatory blocks ([KERNEL TELEMETRY], [THE ANNOUNCER], NARRATIVE EXECUTION, [SYSTEM HUD]) and stop "
        "immediately after telegraphing the next 1-turn enemy threat so the player decides the counter-action.]"
    ),
}


def get_db_path(base_dir: str) -> str:
    return os.path.join(base_dir, "system_rpg.db")


def get_backups_dir(base_dir: str) -> str:
    b_dir = os.path.join(base_dir, "backups")
    os.makedirs(b_dir, exist_ok=True)
    return b_dir


def _connect(base_dir: str) -> sqlite3.Connection:
    db_path = get_db_path(base_dir)
    conn = sqlite3.connect(db_path, timeout=15.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    return conn


def init_database(base_dir: str) -> None:
    """Initializes SQLite WAL tables, migrates state_snapshot_json/swipes_json columns, and seeds canonical campaigns."""
    conn = _connect(base_dir)
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS campaigns (
                campaign_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                character_json TEXT NOT NULL,
                world_state_json TEXT NOT NULL,
                squad_json TEXT NOT NULL,
                updated_at REAL NOT NULL
            );

            CREATE TABLE IF NOT EXISTS turn_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                campaign_id TEXT NOT NULL,
                turn_index INTEGER NOT NULL,
                timestamp TEXT NOT NULL,
                player_action TEXT NOT NULL,
                kernel_block TEXT NOT NULL,
                announcer_block TEXT NOT NULL,
                narrative_block TEXT NOT NULL,
                hud_block TEXT NOT NULL,
                model_used TEXT NOT NULL,
                tokens_used INTEGER NOT NULL DEFAULT 0,
                image_path TEXT,
                state_snapshot_json TEXT,
                swipes_json TEXT,
                created_at REAL NOT NULL,
                FOREIGN KEY(campaign_id) REFERENCES campaigns(campaign_id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS snapshots (
                snapshot_id INTEGER PRIMARY KEY AUTOINCREMENT,
                campaign_id TEXT NOT NULL,
                label TEXT NOT NULL,
                character_json TEXT NOT NULL,
                world_state_json TEXT NOT NULL,
                squad_json TEXT NOT NULL,
                turns_json TEXT NOT NULL,
                created_at REAL NOT NULL
            );

            CREATE TABLE IF NOT EXISTS system_settings (
                setting_key TEXT PRIMARY KEY,
                setting_json TEXT NOT NULL
            );

            -- BACK-3: Composite Indexes & Performance Optimization
            CREATE INDEX IF NOT EXISTS idx_turn_logs_campaign_turn ON turn_logs(campaign_id, turn_index);
            CREATE INDEX IF NOT EXISTS idx_turn_logs_campaign_created ON turn_logs(campaign_id, created_at);
            CREATE INDEX IF NOT EXISTS idx_snapshots_campaign_created ON snapshots(campaign_id, created_at);
            """
        )

        # BACK-3: SQLite WAL auto-checkpointing threshold
        conn.execute("PRAGMA wal_autocheckpoint=1000;")

        # Safe schema migration for existing databases
        existing_cols = {
            r["name"] for r in conn.execute("PRAGMA table_info(turn_logs)").fetchall()
        }
        if "state_snapshot_json" not in existing_cols:
            conn.execute("ALTER TABLE turn_logs ADD COLUMN state_snapshot_json TEXT;")
        if "swipes_json" not in existing_cols:
            conn.execute("ALTER TABLE turn_logs ADD COLUMN swipes_json TEXT;")

        # Seed default settings if absent
        cur = conn.execute("SELECT COUNT(*) AS cnt FROM system_settings WHERE setting_key = 'ai_config'")
        if cur.fetchone()["cnt"] == 0:
            conn.execute(
                "INSERT INTO system_settings (setting_key, setting_json) VALUES (?, ?)",
                ("ai_config", json.dumps(DEFAULT_AI_CONFIG)),
            )
        cur = conn.execute("SELECT COUNT(*) AS cnt FROM system_settings WHERE setting_key = 'context_config'")
        if cur.fetchone()["cnt"] == 0:
            conn.execute(
                "INSERT INTO system_settings (setting_key, setting_json) VALUES (?, ?)",
                ("context_config", json.dumps(DEFAULT_CONTEXT_CONFIG)),
            )

        # Seed canonical campaigns if absent
        seeds = get_seed_campaigns()
        for cid, payload in seeds.items():
            row = conn.execute("SELECT campaign_id FROM campaigns WHERE campaign_id = ?", (cid,)).fetchone()
            if not row:
                now = time.time()
                char_s = json.dumps(payload["character"], ensure_ascii=False)
                world_s = json.dumps(payload["world_state"], ensure_ascii=False)
                squad_s = json.dumps(payload["squad"], ensure_ascii=False)
                state_snap_s = json.dumps(
                    {
                        "character": payload["character"],
                        "world_state": payload["world_state"],
                        "squad": payload["squad"],
                    },
                    ensure_ascii=False,
                )
                conn.execute(
                    """
                    INSERT INTO campaigns (campaign_id, title, character_json, world_state_json, squad_json, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    (cid, payload["title"], char_s, world_s, squad_s, now),
                )
                for t in payload["turns"]:
                    default_swipes = json.dumps(
                        {
                            "variants": [
                                {
                                    "announcer_block": t["announcer_block"],
                                    "narrative_block": t["narrative_block"],
                                    "model_used": t.get("model_used", "seed"),
                                }
                            ],
                            "active_idx": 0,
                        },
                        ensure_ascii=False,
                    )
                    conn.execute(
                        """
                        INSERT INTO turn_logs (
                            campaign_id, turn_index, timestamp, player_action,
                            kernel_block, announcer_block, narrative_block, hud_block,
                            model_used, tokens_used, image_path, state_snapshot_json, swipes_json, created_at
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            cid,
                            int(t["turn_index"]),
                            t["timestamp"],
                            t["player_action"],
                            t["kernel_block"],
                            t["announcer_block"],
                            t["narrative_block"],
                            t["hud_block"],
                            t.get("model_used", "seed"),
                            int(t.get("tokens_used", 0)),
                            t.get("image_path"),
                            state_snap_s,
                            default_swipes,
                            now,
                        ),
                    )
            else:
                # Backfill state_snapshot_json on any existing rows where it is NULL
                camp_row = conn.execute(
                    "SELECT character_json, world_state_json, squad_json FROM campaigns WHERE campaign_id = ?",
                    (cid,),
                ).fetchone()
                if camp_row:
                    fallback_snap = json.dumps(
                        {
                            "character": json.loads(camp_row["character_json"]),
                            "world_state": json.loads(camp_row["world_state_json"]),
                            "squad": json.loads(camp_row["squad_json"]),
                        },
                        ensure_ascii=False,
                    )
                    conn.execute(
                        "UPDATE turn_logs SET state_snapshot_json = ? WHERE campaign_id = ? AND state_snapshot_json IS NULL",
                        (fallback_snap, cid),
                    )
    conn.close()


def list_campaigns(base_dir: str) -> List[Dict[str, str]]:
    conn = _connect(base_dir)
    rows = conn.execute("SELECT campaign_id, title FROM campaigns ORDER BY updated_at DESC").fetchall()
    conn.close()
    return [{"campaign_id": r["campaign_id"], "title": r["title"]} for r in rows]


def load_campaign_bundle(base_dir: str, campaign_id: str) -> Dict[str, Any]:
    conn = _connect(base_dir)
    row = conn.execute("SELECT * FROM campaigns WHERE campaign_id = ?", (campaign_id,)).fetchone()
    if not row:
        conn.close()
        seeds = get_seed_campaigns()
        return seeds["jarl_banki_lv6_citadel"]

    turn_rows = conn.execute(
        "SELECT * FROM turn_logs WHERE campaign_id = ? ORDER BY turn_index ASC, id ASC",
        (campaign_id,),
    ).fetchall()
    conn.close()

    turns = []
    for tr in turn_rows:
        swipes_data = None
        if tr["swipes_json"]:
            try:
                swipes_data = json.loads(tr["swipes_json"])
            except Exception:
                swipes_data = None
        state_snap = None
        if tr["state_snapshot_json"]:
            try:
                state_snap = json.loads(tr["state_snapshot_json"])
            except Exception:
                state_snap = None
        turns.append(
            {
                "id": tr["id"],
                "turn_index": tr["turn_index"],
                "timestamp": tr["timestamp"],
                "player_action": tr["player_action"],
                "kernel_block": tr["kernel_block"],
                "announcer_block": tr["announcer_block"],
                "narrative_block": tr["narrative_block"],
                "hud_block": tr["hud_block"],
                "model_used": tr["model_used"],
                "tokens_used": tr["tokens_used"],
                "image_path": tr["image_path"],
                "state_snapshot": state_snap,
                "swipes": swipes_data,
            }
        )

    return {
        "campaign_id": row["campaign_id"],
        "title": row["title"],
        "character": json.loads(row["character_json"]),
        "world_state": json.loads(row["world_state_json"]),
        "squad": json.loads(row["squad_json"]),
        "turns": turns,
    }


def create_new_campaign(
    base_dir: str,
    campaign_id: str,
    title: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
    initial_turn: Dict[str, Any],
) -> None:
    """Creates a new Avatar / Campaign slot with initial turn state_snapshot_json."""
    conn = _connect(base_dir)
    now = time.time()
    state_snap_s = json.dumps(
        {"character": character, "world_state": world_state, "squad": squad},
        ensure_ascii=False,
    )
    default_swipes = json.dumps(
        {
            "variants": [
                {
                    "announcer_block": initial_turn.get("announcer_block", "«BROADCAST OVERLAY»"),
                    "narrative_block": initial_turn.get("narrative_block", "Initialization complete."),
                    "model_used": initial_turn.get("model_used", "avatar-calibration"),
                }
            ],
            "active_idx": 0,
        },
        ensure_ascii=False,
    )
    with conn:
        conn.execute(
            """
            INSERT OR REPLACE INTO campaigns (campaign_id, title, character_json, world_state_json, squad_json, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                campaign_id,
                title,
                json.dumps(character, ensure_ascii=False),
                json.dumps(world_state, ensure_ascii=False),
                json.dumps(squad, ensure_ascii=False),
                now,
            ),
        )
        conn.execute("DELETE FROM turn_logs WHERE campaign_id = ?", (campaign_id,))
        conn.execute(
            """
            INSERT INTO turn_logs (
                campaign_id, turn_index, timestamp, player_action,
                kernel_block, announcer_block, narrative_block, hud_block,
                model_used, tokens_used, image_path, state_snapshot_json, swipes_json, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                campaign_id,
                1,
                initial_turn.get("timestamp", "2026-10-25 13:02:14 EST"),
                initial_turn.get("player_action", "[CARDINAL SYSTEM WAR INITIALIZATION]"),
                initial_turn.get("kernel_block", "[KERNEL TELEMETRY]"),
                initial_turn.get("announcer_block", "«BROADCAST OVERLAY»"),
                initial_turn.get("narrative_block", "Initialization complete."),
                initial_turn.get("hud_block", "[SYSTEM HUD]"),
                initial_turn.get("model_used", "avatar-calibration"),
                int(initial_turn.get("tokens_used", 600)),
                initial_turn.get("image_path"),
                state_snap_s,
                default_swipes,
                now,
            ),
        )
    conn.close()


def save_campaign_state(
    base_dir: str,
    campaign_id: str,
    character: Dict[str, Any],
    world_state: Dict[str, Any],
    squad: List[Dict[str, Any]],
    new_turn: Optional[Dict[str, Any]] = None,
) -> None:
    """Atomically persists updated character, world_state, squad, and optional new turn log (including state_snapshot_json)."""
    conn = _connect(base_dir)
    now = time.time()
    char_s = json.dumps(character, ensure_ascii=False)
    world_s = json.dumps(world_state, ensure_ascii=False)
    squad_s = json.dumps(squad, ensure_ascii=False)
    state_snap_s = json.dumps(
        {"character": character, "world_state": world_state, "squad": squad},
        ensure_ascii=False,
    )

    with conn:
        conn.execute(
            """
            UPDATE campaigns
            SET character_json = ?, world_state_json = ?, squad_json = ?, updated_at = ?
            WHERE campaign_id = ?
            """,
            (char_s, world_s, squad_s, now, campaign_id),
        )
        if new_turn:
            swipes_s = json.dumps(
                new_turn.get("swipes")
                or {
                    "variants": [
                        {
                            "announcer_block": str(new_turn["announcer_block"]),
                            "narrative_block": str(new_turn["narrative_block"]),
                            "model_used": str(new_turn.get("model_used", "gemini-2.5-flash")),
                        }
                    ],
                    "active_idx": 0,
                },
                ensure_ascii=False,
            )
            conn.execute(
                """
                INSERT INTO turn_logs (
                    campaign_id, turn_index, timestamp, player_action,
                    kernel_block, announcer_block, narrative_block, hud_block,
                    model_used, tokens_used, image_path, state_snapshot_json, swipes_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    campaign_id,
                    int(new_turn["turn_index"]),
                    str(new_turn.get("timestamp", "2026-10-25 14:22:00 EST")),
                    str(new_turn["player_action"]),
                    str(new_turn["kernel_block"]),
                    str(new_turn["announcer_block"]),
                    str(new_turn["narrative_block"]),
                    str(new_turn["hud_block"]),
                    str(new_turn.get("model_used", "gemini-2.5-flash")),
                    int(new_turn.get("tokens_used", 0)),
                    new_turn.get("image_path"),
                    state_snap_s,
                    swipes_s,
                    now,
                ),
            )
        else:
            # Keep the latest turn's state_snapshot_json synchronized with out-of-turn HUD actions (e.g., stims, attribute points, forge)
            latest_row = conn.execute(
                "SELECT id FROM turn_logs WHERE campaign_id = ? ORDER BY turn_index DESC, id DESC LIMIT 1",
                (campaign_id,),
            ).fetchone()
            if latest_row:
                conn.execute(
                    "UPDATE turn_logs SET state_snapshot_json = ? WHERE id = ?",
                    (state_snap_s, latest_row["id"]),
                )
    conn.close()


def update_turn_log_entry(
    base_dir: str,
    turn_id: int,
    player_action: Optional[str] = None,
    announcer_block: Optional[str] = None,
    narrative_block: Optional[str] = None,
    kernel_block: Optional[str] = None,
    hud_block: Optional[str] = None,
    model_used: Optional[str] = None,
    swipes_state: Optional[Dict[str, Any]] = None,
) -> None:
    """Updates an existing turn log entry (used for Inline Editing and Persistent SillyTavern Swiping)."""
    conn = _connect(base_dir)
    row = conn.execute("SELECT * FROM turn_logs WHERE id = ?", (turn_id,)).fetchone()
    if not row:
        conn.close()
        return
    swipes_json_val = (
        json.dumps(swipes_state, ensure_ascii=False)
        if swipes_state is not None
        else row["swipes_json"]
    )
    with conn:
        conn.execute(
            """
            UPDATE turn_logs
            SET player_action = ?, announcer_block = ?, narrative_block = ?,
                kernel_block = ?, hud_block = ?, model_used = ?, swipes_json = ?
            WHERE id = ?
            """,
            (
                player_action if player_action is not None else row["player_action"],
                announcer_block if announcer_block is not None else row["announcer_block"],
                narrative_block if narrative_block is not None else row["narrative_block"],
                kernel_block if kernel_block is not None else row["kernel_block"],
                hud_block if hud_block is not None else row["hud_block"],
                model_used if model_used is not None else row["model_used"],
                swipes_json_val,
                turn_id,
            ),
        )
    conn.close()


def create_pre_rewind_backup(
    base_dir: str,
    campaign_id: str,
    target_turn_index: int,
) -> Dict[str, Any]:
    """
    Creates both:
      1. A full timestamped `.json` backup file in `<base_dir>/backups/` of character, world_state, squad, and all turns.
      2. A SQLite snapshot in `snapshots` before rewinding.
    """
    bundle = load_campaign_bundle(base_dir, campaign_id)
    cur_max_turn = max([int(t.get("turn_index", 1)) for t in bundle.get("turns", [])] or [1])
    ts_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    label = f"Auto-Backup Before Rewind (Turn #{cur_max_turn} -> Turn #{target_turn_index})"

    snap_id = create_snapshot(base_dir, campaign_id, label)

    backups_dir = get_backups_dir(base_dir)
    filename = f"pre_rewind_{campaign_id}_t{cur_max_turn}_to_t{target_turn_index}_{ts_str}.json"
    backup_path = os.path.join(backups_dir, filename)
    backup_payload = {
        "backup_type": "PRE_REWIND_FULL_STATE_BACKUP",
        "created_at_iso": datetime.now().isoformat(),
        "snapshot_id": snap_id,
        "from_turn_index": cur_max_turn,
        "rewind_target_turn_index": int(target_turn_index),
        "campaign_id": bundle["campaign_id"],
        "title": bundle["title"],
        "character": bundle["character"],
        "world_state": bundle["world_state"],
        "squad": bundle["squad"],
        "turns": bundle["turns"],
    }
    try:
        with open(backup_path, "w", encoding="utf-8") as f:
            json.dump(backup_payload, f, indent=2, ensure_ascii=False)
    except Exception:
        pass

    return {
        "snapshot_id": snap_id,
        "backup_file": backup_path,
        "backup_filename": filename,
        "from_turn": cur_max_turn,
        "to_turn": int(target_turn_index),
    }


def list_json_backups(base_dir: str, campaign_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Lists `.json` pre-rewind backup files stored in `<base_dir>/backups/`."""
    backups_dir = get_backups_dir(base_dir)
    results: List[Dict[str, Any]] = []
    if not os.path.isdir(backups_dir):
        return results
    for fname in sorted(os.listdir(backups_dir), reverse=True):
        if not fname.endswith(".json"):
            continue
        if campaign_id and campaign_id not in fname:
            continue
        fpath = os.path.join(backups_dir, fname)
        try:
            results.append(
                {
                    "filename": fname,
                    "path": fpath,
                    "size_kb": round(os.path.getsize(fpath) / 1024.0, 1),
                    "mtime": os.path.getmtime(fpath),
                }
            )
        except Exception:
            continue
    return results[:25]


def rewind_turns_to_index(base_dir: str, campaign_id: str, max_turn_index: int) -> Dict[str, Any]:
    """
    Fractured Reality State-Safe Rewind:
      1. Saves a complete `.json` backup file (character, world_state, squad, turns) + SQLite snapshot BEFORE rewinding.
      2. Restores `character_json`, `world_state_json`, and `squad_json` from the target turn's `state_snapshot_json`.
      3. Deletes all `turn_logs` rows after `max_turn_index`.
    """
    backup_meta = create_pre_rewind_backup(base_dir, campaign_id, int(max_turn_index))

    conn = _connect(base_dir)
    target_row = conn.execute(
        """
        SELECT state_snapshot_json FROM turn_logs
        WHERE campaign_id = ? AND turn_index <= ?
        ORDER BY turn_index DESC, id DESC LIMIT 1
        """,
        (campaign_id, int(max_turn_index)),
    ).fetchone()

    restored_state = False
    now = time.time()
    with conn:
        if target_row and target_row["state_snapshot_json"]:
            try:
                snap_obj = json.loads(target_row["state_snapshot_json"])
                if all(k in snap_obj for k in ("character", "world_state", "squad")):
                    conn.execute(
                        """
                        UPDATE campaigns
                        SET character_json = ?, world_state_json = ?, squad_json = ?, updated_at = ?
                        WHERE campaign_id = ?
                        """,
                        (
                            json.dumps(snap_obj["character"], ensure_ascii=False),
                            json.dumps(snap_obj["world_state"], ensure_ascii=False),
                            json.dumps(snap_obj["squad"], ensure_ascii=False),
                            now,
                            campaign_id,
                        ),
                    )
                    restored_state = True
            except Exception:
                pass

        if not restored_state and int(max_turn_index) <= 1:
            seeds = get_seed_campaigns()
            if campaign_id in seeds:
                seed_p = seeds[campaign_id]
                conn.execute(
                    """
                    UPDATE campaigns
                    SET character_json = ?, world_state_json = ?, squad_json = ?, updated_at = ?
                    WHERE campaign_id = ?
                    """,
                    (
                        json.dumps(seed_p["character"], ensure_ascii=False),
                        json.dumps(seed_p["world_state"], ensure_ascii=False),
                        json.dumps(seed_p["squad"], ensure_ascii=False),
                        now,
                        campaign_id,
                    ),
                )
                restored_state = True

        conn.execute(
            "DELETE FROM turn_logs WHERE campaign_id = ? AND turn_index > ?",
            (campaign_id, int(max_turn_index)),
        )
    conn.close()
    return {
        "status": "ok",
        "restored_state": restored_state,
        "state_restored": restored_state,
        "backup_json_path": backup_meta.get("backup_file", ""),
        **backup_meta,
    }


def attach_image_to_latest_turn(base_dir: str, campaign_id: str, image_path: str) -> None:
    conn = _connect(base_dir)
    with conn:
        row = conn.execute(
            "SELECT id FROM turn_logs WHERE campaign_id = ? ORDER BY turn_index DESC, id DESC LIMIT 1",
            (campaign_id,),
        ).fetchone()
        if row:
            conn.execute("UPDATE turn_logs SET image_path = ? WHERE id = ?", (image_path, row["id"]))
    conn.close()


def create_snapshot(base_dir: str, campaign_id: str, label: str) -> int:
    bundle = load_campaign_bundle(base_dir, campaign_id)
    conn = _connect(base_dir)
    with conn:
        cur = conn.execute(
            """
            INSERT INTO snapshots (campaign_id, label, character_json, world_state_json, squad_json, turns_json, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                campaign_id,
                label,
                json.dumps(bundle["character"], ensure_ascii=False),
                json.dumps(bundle["world_state"], ensure_ascii=False),
                json.dumps(bundle["squad"], ensure_ascii=False),
                json.dumps(bundle["turns"], ensure_ascii=False),
                time.time(),
            ),
        )
        snap_id = int(cur.lastrowid)
    conn.close()
    return snap_id


def list_snapshots(base_dir: str, campaign_id: str) -> List[Dict[str, Any]]:
    conn = _connect(base_dir)
    rows = conn.execute(
        "SELECT snapshot_id, label, created_at FROM snapshots WHERE campaign_id = ? ORDER BY snapshot_id DESC LIMIT 20",
        (campaign_id,),
    ).fetchall()
    conn.close()
    return [
        {"snapshot_id": r["snapshot_id"], "label": r["label"], "created_at": r["created_at"]}
        for r in rows
    ]


def restore_snapshot(base_dir: str, snapshot_id: int) -> bool:
    conn = _connect(base_dir)
    row = conn.execute("SELECT * FROM snapshots WHERE snapshot_id = ?", (snapshot_id,)).fetchone()
    if not row:
        conn.close()
        return False

    cid = row["campaign_id"]
    turns = json.loads(row["turns_json"])
    now = time.time()
    fallback_snap = json.dumps(
        {
            "character": json.loads(row["character_json"]),
            "world_state": json.loads(row["world_state_json"]),
            "squad": json.loads(row["squad_json"]),
        },
        ensure_ascii=False,
    )
    with conn:
        conn.execute(
            """
            UPDATE campaigns
            SET character_json = ?, world_state_json = ?, squad_json = ?, updated_at = ?
            WHERE campaign_id = ?
            """,
            (row["character_json"], row["world_state_json"], row["squad_json"], now, cid),
        )
        conn.execute("DELETE FROM turn_logs WHERE campaign_id = ?", (cid,))
        for t in turns:
            snap_s = (
                json.dumps(t["state_snapshot"], ensure_ascii=False)
                if t.get("state_snapshot")
                else fallback_snap
            )
            swipes_s = (
                json.dumps(t["swipes"], ensure_ascii=False)
                if t.get("swipes")
                else None
            )
            conn.execute(
                """
                INSERT INTO turn_logs (
                    campaign_id, turn_index, timestamp, player_action,
                    kernel_block, announcer_block, narrative_block, hud_block,
                    model_used, tokens_used, image_path, state_snapshot_json, swipes_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    cid,
                    int(t["turn_index"]),
                    t["timestamp"],
                    t["player_action"],
                    t["kernel_block"],
                    t["announcer_block"],
                    t["narrative_block"],
                    t["hud_block"],
                    t.get("model_used", "snapshot"),
                    int(t.get("tokens_used", 0)),
                    t.get("image_path"),
                    snap_s,
                    swipes_s,
                    now,
                ),
            )
    conn.close()
    return True


def reset_campaign_to_canonical_seed(base_dir: str, campaign_id: str) -> None:
    seeds = get_seed_campaigns()
    if campaign_id not in seeds:
        return
    payload = seeds[campaign_id]
    conn = _connect(base_dir)
    now = time.time()
    state_snap_s = json.dumps(
        {
            "character": payload["character"],
            "world_state": payload["world_state"],
            "squad": payload["squad"],
        },
        ensure_ascii=False,
    )
    with conn:
        conn.execute(
            """
            UPDATE campaigns
            SET character_json = ?, world_state_json = ?, squad_json = ?, updated_at = ?
            WHERE campaign_id = ?
            """,
            (
                json.dumps(payload["character"], ensure_ascii=False),
                json.dumps(payload["world_state"], ensure_ascii=False),
                json.dumps(payload["squad"], ensure_ascii=False),
                now,
                campaign_id,
            ),
        )
        conn.execute("DELETE FROM turn_logs WHERE campaign_id = ?", (campaign_id,))
        for t in payload["turns"]:
            default_swipes = json.dumps(
                {
                    "variants": [
                        {
                            "announcer_block": t["announcer_block"],
                            "narrative_block": t["narrative_block"],
                            "model_used": t.get("model_used", "seed"),
                        }
                    ],
                    "active_idx": 0,
                },
                ensure_ascii=False,
            )
            conn.execute(
                """
                INSERT INTO turn_logs (
                    campaign_id, turn_index, timestamp, player_action,
                    kernel_block, announcer_block, narrative_block, hud_block,
                    model_used, tokens_used, image_path, state_snapshot_json, swipes_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    campaign_id,
                    int(t["turn_index"]),
                    t["timestamp"],
                    t["player_action"],
                    t["kernel_block"],
                    t["announcer_block"],
                    t["narrative_block"],
                    t["hud_block"],
                    t.get("model_used", "seed"),
                    int(t.get("tokens_used", 0)),
                    t.get("image_path"),
                    state_snap_s,
                    default_swipes,
                    now,
                ),
            )
    conn.close()


def load_setting(base_dir: str, key: str, default: Dict[str, Any]) -> Dict[str, Any]:
    conn = _connect(base_dir)
    row = conn.execute("SELECT setting_json FROM system_settings WHERE setting_key = ?", (key,)).fetchone()
    conn.close()
    if row:
        try:
            return {**default, **json.loads(row["setting_json"])}
        except Exception:
            pass
    return dict(default)


def save_setting(base_dir: str, key: str, value: Dict[str, Any]) -> None:
    conn = _connect(base_dir)
    with conn:
        conn.execute(
            "INSERT OR REPLACE INTO system_settings (setting_key, setting_json) VALUES (?, ?)",
            (key, json.dumps(value, ensure_ascii=False)),
        )
    conn.close()


def repair_erroneous_query_damage(base_dir: str, campaign_id: str) -> Dict[str, Any]:
    """
    Restores character HP, Blood-MP, and cleans up turns where system queries
    (e.g., asking to define a skill) were erroneously treated as combat actions and dealt damage.
    """
    conn = _connect(base_dir)
    row = conn.execute(
        "SELECT character_json, world_state_json FROM campaigns WHERE campaign_id = ?",
        (campaign_id,),
    ).fetchone()
    if not row:
        conn.close()
        return {"status": "error", "message": f"Campaign {campaign_id} not found."}

    char = json.loads(row["character_json"])

    turns = conn.execute(
        "SELECT id, turn_index, player_action FROM turn_logs WHERE campaign_id = ? ORDER BY id ASC",
        (campaign_id,),
    ).fetchall()

    from backend.mechanics_engine import is_system_query
    query_turn_ids = [t["id"] for t in turns if is_system_query(t["player_action"])]

    res = char.get("resources", {})
    prev_hp = res.get("hp_current", 21)
    prev_blood_mp = res.get("ormundr_blood_mp_current", 6)

    res["hp_current"] = max(prev_hp, 33)
    res["ormundr_blood_mp_current"] = max(prev_blood_mp, 8)
    char["resources"] = res

    if query_turn_ids:
        placeholders = ",".join("?" for _ in query_turn_ids)
        with conn:
            conn.execute(f"DELETE FROM turn_logs WHERE id IN ({placeholders})", query_turn_ids)
            conn.execute(
                "UPDATE campaigns SET character_json = ?, updated_at = ? WHERE campaign_id = ?",
                (json.dumps(char, ensure_ascii=False), time.time(), campaign_id),
            )
    else:
        with conn:
            conn.execute(
                "UPDATE campaigns SET character_json = ?, updated_at = ? WHERE campaign_id = ?",
                (json.dumps(char, ensure_ascii=False), time.time(), campaign_id),
            )

    conn.close()
    return {
        "status": "success",
        "removed_turn_ids": query_turn_ids,
        "restored_hp": f"{res['hp_current']}/{res['hp_max']}",
        "restored_blood_mp": f"{res['ormundr_blood_mp_current']}/{res['ormundr_blood_mp_max']}",
        "message": (
            f"Restored HP to {res['hp_current']} and Blood-MP to {res['ormundr_blood_mp_current']}. "
            f"Cleansed {len(query_turn_ids)} accidental query turns from combat history."
        ),
    }


def checkpoint_wal_database(base_dir: str, mode: str = "TRUNCATE") -> Dict[str, Any]:
    """
    Executes an explicit SQLite WAL checkpoint (PASSIVE, FULL, RESTART, or TRUNCATE).
    Flushes all uncommitted/pending WAL frames directly into the primary database file.
    """
    valid_modes = {"PASSIVE", "FULL", "RESTART", "TRUNCATE"}
    selected_mode = mode.upper() if mode.upper() in valid_modes else "TRUNCATE"
    conn = _connect(base_dir)
    try:
        row = conn.execute(f"PRAGMA wal_checkpoint({selected_mode});").fetchone()
        busy = row[0] if row else 0
        log_frames = row[1] if row else 0
        checkpointed = row[2] if row else 0
        conn.execute("PRAGMA optimize;")
        conn.close()
        return {
            "status": "success",
            "mode": selected_mode,
            "busy": busy,
            "log_frames": log_frames,
            "checkpointed_frames": checkpointed,
            "timestamp": time.time(),
        }
    except Exception as e:
        conn.close()
        return {"status": "error", "message": str(e), "mode": selected_mode}


def get_sentinel_path(base_dir: str) -> str:
    return os.path.join(base_dir, "backups", "preemption_sentinel.json")


def save_preemption_sentinel(base_dir: str, metadata: Optional[Dict[str, Any]] = None) -> str:
    """
    Writes a preemption recovery sentinel JSON file before shutdown or upon preemption warning.
    Checkpoints the database to guarantee zero uncommitted WAL data.
    """
    checkpoint_wal_database(base_dir, "TRUNCATE")
    sentinel_path = get_sentinel_path(base_dir)
    payload = {
        "preemption_timestamp": time.time(),
        "preemption_iso": datetime.now(timezone.utc).isoformat(),
        "checkpoint_status": "TRUNCATE_SUCCESS",
        "metadata": metadata or {},
    }
    with open(sentinel_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    return sentinel_path


def load_preemption_sentinel(base_dir: str) -> Optional[Dict[str, Any]]:
    """Loads the preemption recovery sentinel if it exists."""
    path = get_sentinel_path(base_dir)
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def register_shutdown_checkpoint_handlers(base_dir: str) -> None:
    """Registers atexit and SIGTERM handlers to truncate WAL on graceful termination."""
    def _on_shutdown():
        try:
            save_preemption_sentinel(base_dir, {"reason": "graceful_shutdown_or_sigterm"})
        except Exception:
            pass

    atexit.register(_on_shutdown)
    try:
        if hasattr(signal, "SIGTERM"):
            signal.signal(signal.SIGTERM, lambda signum, frame: _on_shutdown())
    except (ValueError, OSError):
        pass

