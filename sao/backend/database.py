"""
Multiplayer Relational + JSONB Persistence Engine for The Fractured Overlay (SAO TTRPG V2 - Section 6).

Decouples Streamlit session state from global world state and replaces single-file `save.json`
bottlenecks with an ACID-compliant relational + JSONB schema supporting Optimistic Concurrency
Control (`version_id` / `ConcurrencyConflictError`).

Supports:
- External PostgreSQL (`POSTGRES_URI` environment variable via psycopg2/psycopg)
- Zero-daemon out-of-the-box local multi-client SQLite3 in WAL (`PRAGMA journal_mode=WAL`) + JSON mode.
"""

import copy
import json
import os
import sqlite3
import threading
import uuid
from typing import Any, Callable


class ConcurrencyConflictError(Exception):
    """
    Raised when an Optimistic Concurrency Control (`version_id`) check fails because
    another connected client modified the same row before this transaction committed.
    """
    def __init__(self, table: str, record_id: str, expected_version: int, actual_version: int | None):
        self.table = table
        self.record_id = record_id
        self.expected_version = expected_version
        self.actual_version = actual_version
        super().__init__(
            f"[OCC CONFLICT] Table '{table}' record '{record_id}' version mismatch: "
            f"expected version_id={expected_version}, found version_id={actual_version}."
        )


class MultiplayerDatabase:
    """
    Production-grade Relational + JSONB Persistence Engine for The Fractured Overlay.
    Operates seamlessly over PostgreSQL (`POSTGRES_URI`) or concurrent WAL-mode SQLite3.
    """

    REQUIRED_TABLES = (
        "campaigns",
        "players",
        "inventories",
        "companions",
        "world_nodes_and_raids",
        "combat_encounters",
    )

    def __init__(self, db_path: str | None = None, postgres_uri: str | None = None):
        self.postgres_uri = postgres_uri or os.environ.get("POSTGRES_URI")
        self.backend_type = "postgres" if self.postgres_uri else "sqlite"
        self._lock = threading.RLock()

        if db_path is None:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            state_dir = os.path.join(base_dir, ".game_state")
            os.makedirs(state_dir, exist_ok=True)
            db_path = os.path.join(state_dir, "fractured_earth_multiplayer.db")

        self.db_path = db_path
        self._memory_conn = None
        if self.backend_type == "sqlite" and self.db_path == ":memory:":
            self._memory_conn = sqlite3.connect(":memory:", check_same_thread=False)
            self._memory_conn.row_factory = sqlite3.Row

        self.initialize_schema()

    def _get_connection(self):
        """Returns a configured database connection (PostgreSQL or WAL-mode SQLite3)."""
        if self.backend_type == "postgres":
            try:
                import psycopg2
                import psycopg2.extras
                conn = psycopg2.connect(self.postgres_uri)
                return conn
            except ImportError:
                import psycopg
                conn = psycopg.connect(self.postgres_uri)
                return conn

        if self._memory_conn is not None:
            return self._memory_conn

        conn = sqlite3.connect(self.db_path, timeout=30.0, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("PRAGMA foreign_keys=ON;")
        conn.execute("PRAGMA busy_timeout=15000;")
        return conn

    def _close_if_not_shared(self, conn):
        if conn is not None and conn is not self._memory_conn:
            conn.close()

    def _placeholder(self) -> str:
        return "%s" if self.backend_type == "postgres" else "?"

    def _translate_sql(self, sql: str) -> str:
        if self.backend_type == "postgres":
            return sql.replace("?", "%s")
        return sql

    def initialize_schema(self) -> None:
        """
        Creates the 6 core relational tables if they do not already exist:
        1. campaigns
        2. players
        3. inventories
        4. companions
        5. world_nodes_and_raids
        6. combat_encounters
        """
        json_type = "JSONB" if self.backend_type == "postgres" else "TEXT"
        bool_default_false = "FALSE" if self.backend_type == "postgres" else "0"

        ddl_statements = [
            f"""
            CREATE TABLE IF NOT EXISTS campaigns (
                campaign_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                world_clock_minutes INTEGER NOT NULL DEFAULT 570,
                current_weather TEXT NOT NULL DEFAULT 'clear_skies',
                global_news_json {json_type} NOT NULL DEFAULT '[]',
                version_id INTEGER NOT NULL DEFAULT 1
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS players (
                player_id TEXT PRIMARY KEY,
                campaign_id TEXT NOT NULL,
                username TEXT NOT NULL,
                cursor_tier TEXT NOT NULL DEFAULT 'green',
                infamy INTEGER NOT NULL DEFAULT 0,
                level INTEGER NOT NULL DEFAULT 1,
                xp INTEGER NOT NULL DEFAULT 0,
                col INTEGER NOT NULL DEFAULT 100,
                stats_json {json_type} NOT NULL DEFAULT '{{}}',
                combat_resource_json {json_type} NOT NULL DEFAULT '{{}}',
                equipped_json {json_type} NOT NULL DEFAULT '{{}}',
                grafts_json {json_type} NOT NULL DEFAULT '{{}}',
                post_op_state_json {json_type} NOT NULL DEFAULT '{{}}',
                location_node TEXT NOT NULL DEFAULT 'Sector 1 Safe-Zone: Washington Borough, NJ',
                gps_x REAL NOT NULL DEFAULT 50.0,
                gps_y REAL NOT NULL DEFAULT 50.0,
                version_id INTEGER NOT NULL DEFAULT 1
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS inventories (
                item_uid TEXT PRIMARY KEY,
                player_id TEXT NOT NULL,
                campaign_id TEXT NOT NULL,
                item_key TEXT NOT NULL,
                name TEXT NOT NULL,
                grade INTEGER NOT NULL DEFAULT 1,
                enhancement_lvl INTEGER NOT NULL DEFAULT 0,
                durability INTEGER NOT NULL DEFAULT 100,
                max_durability INTEGER NOT NULL DEFAULT 100,
                weight_lbs REAL NOT NULL DEFAULT 1.0,
                qty INTEGER NOT NULL DEFAULT 1,
                sockets_json {json_type} NOT NULL DEFAULT '[]'
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS companions (
                companion_uid TEXT PRIMARY KEY,
                campaign_id TEXT NOT NULL,
                party_leader_id TEXT NOT NULL,
                companion_key TEXT NOT NULL,
                affinity INTEGER NOT NULL DEFAULT 35,
                stance TEXT NOT NULL DEFAULT 'overwatch_hacking',
                hp INTEGER NOT NULL DEFAULT 35,
                max_hp INTEGER NOT NULL DEFAULT 35,
                personal_quest_stage INTEGER NOT NULL DEFAULT 0,
                subroutine_stage INTEGER NOT NULL DEFAULT 0,
                visible_room_json {json_type} NOT NULL DEFAULT '{{}}'
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS world_nodes_and_raids (
                node_id TEXT NOT NULL,
                campaign_id TEXT NOT NULL,
                controlling_faction TEXT NOT NULL DEFAULT 'vanguard_coalition',
                anomaly_bleed_pct REAL NOT NULL DEFAULT 0.0,
                is_stabilized BOOLEAN NOT NULL DEFAULT {bool_default_false},
                highest_floor_cleared INTEGER NOT NULL DEFAULT 0,
                active_entities_json {json_type} NOT NULL DEFAULT '[]',
                corpse_caches_json {json_type} NOT NULL DEFAULT '[]',
                version_id INTEGER NOT NULL DEFAULT 1,
                PRIMARY KEY (node_id, campaign_id)
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS combat_encounters (
                encounter_id TEXT PRIMARY KEY,
                campaign_id TEXT NOT NULL,
                node_id TEXT NOT NULL,
                round_number INTEGER NOT NULL DEFAULT 1,
                initiative_order_json {json_type} NOT NULL DEFAULT '[]',
                active_turn_entity_id TEXT NOT NULL DEFAULT '',
                combat_log_json {json_type} NOT NULL DEFAULT '[]',
                version_id INTEGER NOT NULL DEFAULT 1
            );
            """
        ]

        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                for stmt in ddl_statements:
                    cur.execute(stmt)
                conn.commit()
            finally:
                self._close_if_not_shared(conn)

    # --------------------------------------------------------------------------
    # CAMPAIGN MANAGEMENT & OPTIMISTIC CONCURRENCY
    # --------------------------------------------------------------------------
    def ensure_campaign(
        self,
        campaign_id: str = "default_campaign",
        name: str = "Fractured Earth Persistent World"
    ) -> dict:
        """Ensures a campaign record exists and returns its state dictionary."""
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql("SELECT * FROM campaigns WHERE campaign_id = ?"),
                    (campaign_id,)
                )
                row = cur.fetchone()
                if not row:
                    cur.execute(
                        self._translate_sql(
                            "INSERT INTO campaigns (campaign_id, name, world_clock_minutes, current_weather, global_news_json, version_id) "
                            "VALUES (?, ?, ?, ?, ?, 1)"
                        ),
                        (campaign_id, name, 570, "clear_skies", json.dumps([]))
                    )
                    conn.commit()
                    return {
                        "campaign_id": campaign_id,
                        "name": name,
                        "world_clock_minutes": 570,
                        "current_weather": "clear_skies",
                        "global_news": [],
                        "version_id": 1
                    }
                r_dict = dict(row)
                news = r_dict.get("global_news_json", "[]")
                if isinstance(news, str):
                    try:
                        news = json.loads(news)
                    except Exception:
                        news = []
                return {
                    "campaign_id": r_dict["campaign_id"],
                    "name": r_dict["name"],
                    "world_clock_minutes": int(r_dict["world_clock_minutes"]),
                    "current_weather": r_dict["current_weather"],
                    "global_news": news,
                    "version_id": int(r_dict["version_id"])
                }
            finally:
                self._close_if_not_shared(conn)

    def update_campaign_clock_and_weather_atomic(
        self,
        campaign_id: str = "default_campaign",
        minutes_delta: int = 0,
        new_weather: str | None = None,
        news_items: list[str] | None = None,
        expected_version_id: int | None = None
    ) -> dict:
        """Atomically updates campaign clock, weather, and global news with OCC version checking."""
        state = self.ensure_campaign(campaign_id)
        cur_ver = state["version_id"]
        if expected_version_id is not None and expected_version_id != cur_ver:
            raise ConcurrencyConflictError("campaigns", campaign_id, expected_version_id, cur_ver)

        new_clock = state["world_clock_minutes"] + int(minutes_delta)
        weather = new_weather if new_weather is not None else state["current_weather"]
        news = list(state["global_news"])
        if news_items:
            news.extend(news_items)
        next_ver = cur_ver + 1

        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql(
                        "UPDATE campaigns SET world_clock_minutes = ?, current_weather = ?, "
                        "global_news_json = ?, version_id = ? "
                        "WHERE campaign_id = ? AND version_id = ?"
                    ),
                    (new_clock, weather, json.dumps(news), next_ver, campaign_id, cur_ver)
                )
                if cur.rowcount == 0:
                    conn.rollback()
                    raise ConcurrencyConflictError("campaigns", campaign_id, cur_ver, None)
                conn.commit()
            finally:
                self._close_if_not_shared(conn)

        return {
            "campaign_id": campaign_id,
            "world_clock_minutes": new_clock,
            "current_weather": weather,
            "global_news": news,
            "version_id": next_ver
        }

    # --------------------------------------------------------------------------
    # PLAYER STATE SERIALIZATION, ATOMIC UPDATES & MIGRATION
    # --------------------------------------------------------------------------
    def get_player_state(self, player_id: str, campaign_id: str = "default_campaign") -> dict | None:
        """
        Reconstructs the complete, canonical player_state dictionary from relational rows
        across `players`, `inventories`, and `companions`.
        """
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql("SELECT * FROM players WHERE player_id = ? AND campaign_id = ?"),
                    (player_id, campaign_id)
                )
                p_row = cur.fetchone()
                if not p_row:
                    return None
                p = dict(p_row)

                def _parse_json(val, default):
                    if isinstance(val, (dict, list)):
                        return copy.deepcopy(val)
                    if isinstance(val, str) and val.strip():
                        try:
                            return json.loads(val)
                        except Exception:
                            return copy.deepcopy(default)
                    return copy.deepcopy(default)

                stats_blob = _parse_json(p.get("stats_json"), {})
                core_stats = stats_blob.get("core_stats", stats_blob) if "core_stats" in stats_blob else stats_blob
                sheet_meta = stats_blob.get("sheet_meta", {}) if isinstance(stats_blob, dict) else {}

                combat_res = _parse_json(p.get("combat_resource_json"), {"name": "Poise & Threat", "current": 0, "max": 100, "type": "poise"})
                equipped = _parse_json(p.get("equipped_json"), {})
                grafts_data = _parse_json(p.get("grafts_json"), {"installed_grafts": {}, "harmonized_grafts": []})
                post_op = _parse_json(p.get("post_op_state_json"), {"active": False, "hours_remaining_safe": 0, "hours_remaining_travel": 0})

                # Fetch inventory items
                cur.execute(
                    self._translate_sql("SELECT * FROM inventories WHERE player_id = ? AND campaign_id = ?"),
                    (player_id, campaign_id)
                )
                inv_rows = cur.fetchall()
                inventory = []
                for ir in inv_rows:
                    ird = dict(ir)
                    sockets = _parse_json(ird.get("sockets_json"), [])
                    item_dict = {
                        "item_uid": ird["item_uid"],
                        "id": ird["item_key"],
                        "name": ird["name"],
                        "grade": int(ird["grade"]),
                        "enhancement_lvl": int(ird["enhancement_lvl"]),
                        "durability": int(ird["durability"]),
                        "max_durability": int(ird["max_durability"]),
                        "weight_lbs": float(ird["weight_lbs"]),
                        "qty": int(ird["qty"]),
                        "socketed_gems": sockets,
                        "rarity": sheet_meta.get("item_metadata", {}).get(ird["name"], {}).get("rarity", "Common"),
                        "desc": sheet_meta.get("item_metadata", {}).get(ird["name"], {}).get("desc", "")
                    }
                    inventory.append(item_dict)

                # Fetch companions
                cur.execute(
                    self._translate_sql("SELECT * FROM companions WHERE party_leader_id = ? AND campaign_id = ?"),
                    (player_id, campaign_id)
                )
                comp_rows = cur.fetchall()
                companions = {}
                for cr in comp_rows:
                    crd = dict(cr)
                    c_key = crd["companion_key"]
                    vis_room = _parse_json(crd.get("visible_room_json"), {})
                    companions[c_key] = {
                        "companion_uid": crd["companion_uid"],
                        "name": c_key if c_key != "Ren" else "Ren Sasaki",
                        "affinity": int(crd["affinity"]),
                        "stance": crd["stance"],
                        "hp": int(crd["hp"]),
                        "max_hp": int(crd["max_hp"]),
                        "personal_quest_stage": int(crd["personal_quest_stage"]),
                        "subroutine_stage": int(crd["subroutine_stage"]),
                        "visible_room": vis_room,
                        "recruited": True,
                        "active": True
                    }

                player_state = {
                    "player_id": p["player_id"],
                    "campaign_id": p["campaign_id"],
                    "name": p["username"],
                    "cursor_tier": p["cursor_tier"],
                    "infamy": int(p["infamy"]),
                    "level": int(p["level"]),
                    "xp": int(p["xp"]),
                    "col": int(p["col"]),
                    "hp": int(sheet_meta.get("hp", 100)),
                    "max_hp": int(sheet_meta.get("max_hp", 100)),
                    "race": sheet_meta.get("race", "Pure-Blood Human"),
                    "class": sheet_meta.get("class", "Pathless"),
                    "stats": core_stats,
                    "skills": sheet_meta.get("skills", {}),
                    "spells": sheet_meta.get("spells", []),
                    "feats": sheet_meta.get("feats", []),
                    "fused_abilities": sheet_meta.get("fused_abilities", []),
                    "slotted_abilities": sheet_meta.get("slotted_abilities", {"max_slots": 5, "active": []}),
                    "gear_durability": sheet_meta.get("gear_durability", {}),
                    "homestead": sheet_meta.get("homestead", {}),
                    "faction_reputation": sheet_meta.get("faction_reputation", {}),
                    "chrono": sheet_meta.get("chrono", {}),
                    "combat_resource": combat_res,
                    "equipped": equipped,
                    "graft_system": grafts_data,
                    "post_op_state": post_op,
                    "inventory": inventory,
                    "companions": companions,
                    "location": p["location_node"],
                    "gps_x": float(p["gps_x"]),
                    "gps_y": float(p["gps_y"]),
                    "version_id": int(p["version_id"])
                }
                return player_state
            finally:
                self._close_if_not_shared(conn)

    def update_player_state_atomic(
        self,
        player_id: str,
        updated_state: dict,
        expected_version_id: int | None = None,
        campaign_id: str = "default_campaign"
    ) -> dict:
        """
        Atomically persists `updated_state` into `players`, `inventories`, and `companions`.
        Enforces Optimistic Concurrency Control (`version_id`): raises `ConcurrencyConflictError`
        if the database row was modified by another request since it was read.
        """
        self.ensure_campaign(campaign_id)
        username = str(updated_state.get("name", player_id))
        infamy = max(0, int(updated_state.get("infamy", 0)))
        if infamy >= 10:
            cursor_tier = "red"
        elif infamy >= 1:
            cursor_tier = "orange"
        else:
            cursor_tier = updated_state.get("cursor_tier", "green")

        level = int(updated_state.get("level", 1))
        xp = int(updated_state.get("xp", 0))
        col = int(updated_state.get("col", 100))

        item_metadata = {}
        for it in updated_state.get("inventory", []):
            if isinstance(it, dict) and "name" in it:
                item_metadata[it["name"]] = {
                    "rarity": it.get("rarity", "Common"),
                    "desc": it.get("desc", "")
                }

        stats_payload = {
            "core_stats": updated_state.get("stats", {"STR": 10, "DEX": 10, "CON": 10, "INT": 10, "WIS": 10, "CHA": 10}),
            "sheet_meta": {
                "hp": int(updated_state.get("hp", 100)),
                "max_hp": int(updated_state.get("max_hp", 100)),
                "race": updated_state.get("race", "Pure-Blood Human"),
                "class": updated_state.get("class", "Pathless"),
                "skills": updated_state.get("skills", {}),
                "spells": updated_state.get("spells", []),
                "feats": updated_state.get("feats", []),
                "fused_abilities": updated_state.get("fused_abilities", []),
                "slotted_abilities": updated_state.get("slotted_abilities", {"max_slots": 5, "active": []}),
                "gear_durability": updated_state.get("gear_durability", {}),
                "homestead": updated_state.get("homestead", {}),
                "faction_reputation": updated_state.get("faction_reputation", {}),
                "chrono": updated_state.get("chrono", {}),
                "item_metadata": item_metadata
            }
        }

        combat_res_json = json.dumps(updated_state.get("combat_resource", {}))
        equipped_json = json.dumps(updated_state.get("equipped", {}))
        grafts_json = json.dumps(updated_state.get("graft_system", {"installed_grafts": {}}))
        post_op_json = json.dumps(updated_state.get("post_op_state", {"active": False}))
        location_node = str(updated_state.get("location", "Sector 1 Safe-Zone: Washington Borough, NJ"))
        gps_x = float(updated_state.get("gps_x", 50.0))
        gps_y = float(updated_state.get("gps_y", 50.0))

        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql("SELECT version_id FROM players WHERE player_id = ? AND campaign_id = ?"),
                    (player_id, campaign_id)
                )
                row = cur.fetchone()

                if row is None:
                    if expected_version_id is not None and expected_version_id not in (0, 1):
                        raise ConcurrencyConflictError("players", player_id, expected_version_id, None)
                    new_version = 1
                    cur.execute(
                        self._translate_sql(
                            "INSERT INTO players ("
                            "player_id, campaign_id, username, cursor_tier, infamy, level, xp, col, "
                            "stats_json, combat_resource_json, equipped_json, grafts_json, post_op_state_json, "
                            "location_node, gps_x, gps_y, version_id"
                            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
                        ),
                        (
                            player_id, campaign_id, username, cursor_tier, infamy, level, xp, col,
                            json.dumps(stats_payload), combat_res_json, equipped_json, grafts_json,
                            post_op_json, location_node, gps_x, gps_y, new_version
                        )
                    )
                else:
                    db_version = int(dict(row)["version_id"])
                    check_ver = expected_version_id if expected_version_id is not None else int(updated_state.get("version_id", db_version))
                    if check_ver != db_version:
                        raise ConcurrencyConflictError("players", player_id, check_ver, db_version)
                    new_version = db_version + 1
                    cur.execute(
                        self._translate_sql(
                            "UPDATE players SET "
                            "username = ?, cursor_tier = ?, infamy = ?, level = ?, xp = ?, col = ?, "
                            "stats_json = ?, combat_resource_json = ?, equipped_json = ?, grafts_json = ?, "
                            "post_op_state_json = ?, location_node = ?, gps_x = ?, gps_y = ?, version_id = ? "
                            "WHERE player_id = ? AND campaign_id = ? AND version_id = ?"
                        ),
                        (
                            username, cursor_tier, infamy, level, xp, col,
                            json.dumps(stats_payload), combat_res_json, equipped_json, grafts_json,
                            post_op_json, location_node, gps_x, gps_y, new_version,
                            player_id, campaign_id, db_version
                        )
                    )
                    if cur.rowcount == 0:
                        conn.rollback()
                        raise ConcurrencyConflictError("players", player_id, check_ver, None)

                # Synchronize player inventory table
                cur.execute(
                    self._translate_sql("DELETE FROM inventories WHERE player_id = ? AND campaign_id = ?"),
                    (player_id, campaign_id)
                )
                for idx, item in enumerate(updated_state.get("inventory", [])):
                    if isinstance(item, dict):
                        item_uid = item.get("item_uid") or f"{player_id}_item_{idx}_{uuid.uuid4().hex[:6]}"
                        item_key = str(item.get("id") or item.get("name", "item")).lower().replace(" ", "_")
                        name = str(item.get("name", "Unknown Item"))
                        grade = int(item.get("grade", 1))
                        enh = int(item.get("enhancement_lvl", 0))
                        dur = int(item.get("durability", 100))
                        max_dur = int(item.get("max_durability", 100))
                        weight = float(item.get("weight_lbs", item.get("weight", 1.0)))
                        qty = int(item.get("qty", 1))
                        sockets = json.dumps(item.get("socketed_gems", item.get("sockets", [])))
                    else:
                        item_uid = f"{player_id}_item_{idx}_{uuid.uuid4().hex[:6]}"
                        name = str(item)
                        item_key = name.lower().replace(" ", "_")
                        grade, enh, dur, max_dur, weight, qty, sockets = 1, 0, 100, 100, 1.0, 1, "[]"

                    cur.execute(
                        self._translate_sql(
                            "INSERT INTO inventories ("
                            "item_uid, player_id, campaign_id, item_key, name, grade, enhancement_lvl, "
                            "durability, max_durability, weight_lbs, qty, sockets_json"
                            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
                        ),
                        (item_uid, player_id, campaign_id, item_key, name, grade, enh, dur, max_dur, weight, qty, sockets)
                    )

                # Synchronize companions table if present
                comps = updated_state.get("companions", {})
                if isinstance(comps, dict) and comps:
                    cur.execute(
                        self._translate_sql("DELETE FROM companions WHERE party_leader_id = ? AND campaign_id = ?"),
                        (player_id, campaign_id)
                    )
                    for c_key, c_data in comps.items():
                        if isinstance(c_data, dict):
                            c_uid = c_data.get("companion_uid") or f"{player_id}_{c_key}"
                            cur.execute(
                                self._translate_sql(
                                    "INSERT INTO companions ("
                                    "companion_uid, campaign_id, party_leader_id, companion_key, "
                                    "affinity, stance, hp, max_hp, personal_quest_stage, subroutine_stage, visible_room_json"
                                    ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
                                ),
                                (
                                    c_uid,
                                    campaign_id,
                                    player_id,
                                    c_key,
                                    int(c_data.get("affinity", 35)),
                                    str(c_data.get("stance", "overwatch_hacking")),
                                    int(c_data.get("hp", 35)),
                                    int(c_data.get("max_hp", 35)),
                                    int(c_data.get("personal_quest_stage", 0)),
                                    int(c_data.get("subroutine_stage", 0)),
                                    json.dumps(c_data.get("visible_room", {}))
                                )
                            )

                conn.commit()
                updated_state["version_id"] = new_version
                return {
                    "success": True,
                    "player_id": player_id,
                    "version_id": new_version
                }
            finally:
                self._close_if_not_shared(conn)

    # --------------------------------------------------------------------------
    # WORLD NODES, ROOM ENTITY SYNC & DUAL-TECH DEBUFF PERSISTENCE
    # --------------------------------------------------------------------------
    def get_world_node(self, node_id: str, campaign_id: str = "default_campaign") -> dict:
        """Retrieves or initializes a world/raid node row with mutable `active_entities`."""
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql("SELECT * FROM world_nodes_and_raids WHERE node_id = ? AND campaign_id = ?"),
                    (node_id, campaign_id)
                )
                row = cur.fetchone()
                if not row:
                    cur.execute(
                        self._translate_sql(
                            "INSERT INTO world_nodes_and_raids ("
                            "node_id, campaign_id, controlling_faction, anomaly_bleed_pct, "
                            "is_stabilized, highest_floor_cleared, active_entities_json, corpse_caches_json, version_id"
                            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)"
                        ),
                        (node_id, campaign_id, "vanguard_coalition", 0.0, False, 0, "[]", "[]")
                    )
                    conn.commit()
                    return {
                        "node_id": node_id,
                        "campaign_id": campaign_id,
                        "controlling_faction": "vanguard_coalition",
                        "anomaly_bleed_pct": 0.0,
                        "is_stabilized": False,
                        "highest_floor_cleared": 0,
                        "active_entities": [],
                        "corpse_caches": [],
                        "version_id": 1
                    }
                r = dict(row)
                entities = r.get("active_entities_json", "[]")
                if isinstance(entities, str):
                    entities = json.loads(entities)
                caches = r.get("corpse_caches_json", "[]")
                if isinstance(caches, str):
                    caches = json.loads(caches)

                # Ensure every entity has a mutable active_debuffs array
                for ent in entities:
                    if isinstance(ent, dict):
                        ent.setdefault("active_debuffs", [])

                return {
                    "node_id": r["node_id"],
                    "campaign_id": r["campaign_id"],
                    "controlling_faction": r["controlling_faction"],
                    "anomaly_bleed_pct": float(r["anomaly_bleed_pct"]),
                    "is_stabilized": bool(r["is_stabilized"]),
                    "highest_floor_cleared": int(r["highest_floor_cleared"]),
                    "active_entities": entities,
                    "corpse_caches": caches,
                    "version_id": int(r["version_id"])
                }
            finally:
                self._close_if_not_shared(conn)

    def sync_room_entities_atomic(
        self,
        node_id: str,
        mutator_or_entities: Callable[[list[dict]], list[dict]] | list[dict],
        expected_version_id: int | None = None,
        campaign_id: str = "default_campaign"
    ) -> dict:
        """
        Atomically updates `active_entities_json` on a world/raid node so all connected party
        members see real-time HP changes, boss phases, and permanent Dual-Tech `active_debuffs`
        (such as AC shred or DR dissolution).
        """
        node = self.get_world_node(node_id, campaign_id)
        cur_ver = node["version_id"]
        if expected_version_id is not None and expected_version_id != cur_ver:
            raise ConcurrencyConflictError("world_nodes_and_raids", node_id, expected_version_id, cur_ver)

        current_entities = copy.deepcopy(node["active_entities"])
        if callable(mutator_or_entities):
            new_entities = mutator_or_entities(current_entities)
        else:
            new_entities = copy.deepcopy(mutator_or_entities)

        for ent in new_entities:
            if isinstance(ent, dict):
                ent.setdefault("active_debuffs", [])

        next_ver = cur_ver + 1
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql(
                        "UPDATE world_nodes_and_raids SET active_entities_json = ?, version_id = ? "
                        "WHERE node_id = ? AND campaign_id = ? AND version_id = ?"
                    ),
                    (json.dumps(new_entities), next_ver, node_id, campaign_id, cur_ver)
                )
                if cur.rowcount == 0:
                    conn.rollback()
                    raise ConcurrencyConflictError("world_nodes_and_raids", node_id, cur_ver, None)
                conn.commit()
            finally:
                self._close_if_not_shared(conn)

        return {
            "success": True,
            "node_id": node_id,
            "active_entities": new_entities,
            "version_id": next_ver
        }

    def apply_enemy_debuff_atomic(
        self,
        node_id: str,
        entity_id_or_name: str,
        debuff_entry: dict | str,
        campaign_id: str = "default_campaign"
    ) -> dict:
        """
        Appends a permanent or timed debuff (e.g. Dual-Tech 'Corrosive Slag-Shatter: DR=0'
        or 'Foundry Hydraulic Overdrive: -4 AC') to an enemy's `active_debuffs` array in the DB.
        """
        def _mutate(entities: list[dict]) -> list[dict]:
            q = str(entity_id_or_name).strip().lower()
            for ent in entities:
                if not isinstance(ent, dict):
                    continue
                ename = str(ent.get("name", ent.get("id", ""))).lower()
                if q in ename or ename in q:
                    debuffs = ent.setdefault("active_debuffs", [])
                    debuffs.append(debuff_entry)
                    if isinstance(debuff_entry, dict):
                        if debuff_entry.get("dr_Zero") or debuff_entry.get("dissolve_dr"):
                            ent["dr"] = 0
                        if "ac_mod" in debuff_entry:
                            ent["ac"] = max(1, int(ent.get("ac", 14)) + int(debuff_entry["ac_mod"]))
                    break
            return entities

        return self.sync_room_entities_atomic(node_id, _mutate, campaign_id=campaign_id)

    # --------------------------------------------------------------------------
    # MULTI-CLIENT PARTY & COMPANION SYNCHRONIZATION
    # --------------------------------------------------------------------------
    def get_players_in_node(self, node_id: str, campaign_id: str = "default_campaign") -> list[dict]:
        """Returns all players currently located in the specified `node_id`."""
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql(
                        "SELECT player_id, username, cursor_tier, infamy, level, gps_x, gps_y, version_id "
                        "FROM players WHERE location_node = ? AND campaign_id = ?"
                    ),
                    (node_id, campaign_id)
                )
                return [dict(r) for r in cur.fetchall()]
            finally:
                self._close_if_not_shared(conn)

    def sync_companion_visible_room(
        self,
        party_leader_id: str,
        companion_key: str,
        visible_room_snapshot: dict,
        campaign_id: str = "default_campaign"
    ) -> bool:
        """Updates a companion's siloed `visible_room_json` column without exposing hidden secrets."""
        with self._lock:
            conn = self._get_connection()
            try:
                cur = conn.cursor()
                cur.execute(
                    self._translate_sql(
                        "UPDATE companions SET visible_room_json = ? "
                        "WHERE party_leader_id = ? AND companion_key = ? AND campaign_id = ?"
                    ),
                    (json.dumps(visible_room_snapshot), party_leader_id, companion_key, campaign_id)
                )
                conn.commit()
                return cur.rowcount > 0
            finally:
                self._close_if_not_shared(conn)

    # --------------------------------------------------------------------------
    # LEGACY SAVE.JSON / SAVE_GAME.JSON MIGRATION
    # --------------------------------------------------------------------------
    def migrate_from_save_json(
        self,
        save_path_or_data: str | dict,
        campaign_id: str = "default_campaign",
        player_id: str | None = None
    ) -> dict:
        """
        Migrates a legacy single-player `save.json` / `save_game.json` file (or raw save dict)
        into the 6 multiplayer relational tables.
        """
        if isinstance(save_path_or_data, str):
            if not os.path.exists(save_path_or_data):
                return {"success": False, "message": f"Save file '{save_path_or_data}' does not exist."}
            with open(save_path_or_data, "r", encoding="utf-8") as f:
                raw_data = json.load(f)
        elif isinstance(save_path_or_data, dict):
            raw_data = copy.deepcopy(save_path_or_data)
        else:
            return {"success": False, "message": "Invalid save input."}

        player_sheet = raw_data.get("player", raw_data) if isinstance(raw_data, dict) else {}
        p_name = str(player_sheet.get("name", "Banki")).strip() or "Banki"
        pid = player_id or p_name.lower().replace(" ", "_")

        # 1. Initialize Campaign
        chrono = player_sheet.get("chrono", {})
        clock_mins = (int(chrono.get("day", 1) - 1) * 1440) + (int(chrono.get("hour", 9)) * 60) + int(chrono.get("minute", 30))
        weather = chrono.get("weather", "clear_skies")
        global_news = raw_data.get("global_news", []) if isinstance(raw_data, dict) else []

        self.ensure_campaign(campaign_id=campaign_id)
        self.update_campaign_clock_and_weather_atomic(
            campaign_id=campaign_id,
            minutes_delta=clock_mins - 570,
            new_weather=weather,
            news_items=global_news
        )

        # 2. Migrate Player, Inventory & Companions
        res = self.update_player_state_atomic(
            player_id=pid,
            updated_state=player_sheet,
            expected_version_id=None,
            campaign_id=campaign_id
        )

        # 3. Migrate current room / node entities if present
        loc_node = str(player_sheet.get("location", "Sector 1 Safe-Zone: Washington Borough, NJ"))
        entities = raw_data.get("entities_in_room", []) if isinstance(raw_data, dict) else []
        if entities:
            self.sync_room_entities_atomic(loc_node, entities, campaign_id=campaign_id)
        else:
            self.get_world_node(loc_node, campaign_id=campaign_id)

        return {
            "success": True,
            "campaign_id": campaign_id,
            "player_id": pid,
            "username": p_name,
            "version_id": res["version_id"],
            "inventory_count": len(player_sheet.get("inventory", [])),
            "companions_count": len(player_sheet.get("companions", {}))
        }
