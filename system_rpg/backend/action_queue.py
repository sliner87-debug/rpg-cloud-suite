"""
action_queue.py
=============================================================================
Zero-Agent-Token Persistent Action Queue Engine for [System RPG / Cardinal System War].
Runs on the 24/7 Always-On Gatekeeper (e2-micro) or locally, maintaining a persistent
queue in SQLite (system_rpg.db) with rolling 4-6 message context windows.

Execution Routing Priority:
1. Local L4 Spot GPU (http://10.138.0.3:5001/v1/chat/completions) if awake.
2. Webserver Cloud Engine (Gemini 3.8 Flash via server secrets & x-goog-api-key) 
   if GPU is asleep for zero-wait instant turn resolution.
3. Zero Agent Context Tokens: All inference happens on the webserver models.
=============================================================================
"""

import os
import sys
import json
import time
import uuid
import sqlite3
import urllib.request
import urllib.error
from typing import Dict, Any, List, Optional

DB_FILE = os.environ.get("SYSTEM_RPG_DB", "system_rpg.db")
KOBOLD_URL = os.environ.get("KOBOLD_LLM_URL", "http://10.138.0.3:5001")

def get_db_connection(db_path: str = None) -> sqlite3.Connection:
    target_path = db_path or DB_FILE
    conn = sqlite3.connect(target_path, timeout=30.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    return conn

def init_action_queue_table(db_path: str = None) -> None:
    conn = get_db_connection(db_path)
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS rpg_action_queue (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                queue_id TEXT UNIQUE NOT NULL,
                campaign_id TEXT NOT NULL,
                player_action TEXT NOT NULL,
                context_window_json TEXT NOT NULL,
                character_snapshot_json TEXT,
                status TEXT NOT NULL DEFAULT 'QUEUED',
                ai_provider TEXT,
                ai_response TEXT,
                error_message TEXT,
                created_at REAL NOT NULL,
                resolved_at REAL
            );
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_rpg_action_queue_status 
            ON rpg_action_queue(status, campaign_id);
        """)
    conn.close()

def is_spot_gpu_awake(timeout: float = 1.5) -> bool:
    """Checks if KoboldCpp on the Spot L4 GPU is awake and responding."""
    try:
        url = f"{KOBOLD_URL}/v1/models"
        req = urllib.request.Request(url, headers={"User-Agent": "ActionQueue/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status == 200:
                data = json.loads(resp.read().decode("utf-8"))
                return bool(data.get("data"))
    except Exception:
        pass
    return False

def get_webserver_gemini_key() -> Optional[str]:
    """Retrieves the Gemini API key from webserver secrets or environment."""
    key = os.environ.get("GEMINI_API_KEY")
    if key and key.strip():
        return key.strip()
    
    candidates = [
        os.path.join(os.getcwd(), ".streamlit", "secrets.toml"),
        "/home/sline/.streamlit/secrets.toml",
        "/home/sline/system-rpg/.streamlit/secrets.toml"
    ]
    for p in candidates:
        if os.path.exists(p):
            try:
                with open(p, "r", encoding="utf-8") as f:
                    for line in f:
                        if "GEMINI_API_KEY" in line and "=" in line:
                            val = line.split("=", 1)[1].strip().strip('"').strip("'")
                            if val:
                                return val
            except Exception:
                pass
    return None

def fetch_last_messages(campaign_id: str, depth: int = 6, db_path: str = None) -> List[Dict[str, str]]:
    """Pulls the last 4-6 turns from turn_logs and constructs a clean chat history."""
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT turn_index, player_action, narrative_block, announcer_block, hud_block 
        FROM turn_logs 
        WHERE campaign_id = ? 
        ORDER BY turn_index DESC, id DESC 
        LIMIT ?
    """, (campaign_id, depth))
    rows = cursor.fetchall()
    conn.close()

    history = []
    for r in reversed(rows):
        p_act = r["player_action"]
        narr = r["narrative_block"] or ""
        ann = r["announcer_block"] or ""
        
        history.append({
            "role": "user",
            "content": f"[Player Action - Turn {r['turn_index']}]: {p_act}"
        })
        ai_combined = f"{ann}\n\n{narr}".strip()
        history.append({
            "role": "assistant",
            "content": ai_combined or f"[Turn {r['turn_index']} Concluded]"
        })
    return history

def enqueue_rpg_action(
    campaign_id: str,
    player_action: str,
    context_depth: int = 6,
    db_path: str = None
) -> Dict[str, Any]:
    """
    Enqueues a player combat/exploration action on the always-on server.
    Captures rolling context of the last 4-6 messages and the current character sheet.
    """
    init_action_queue_table(db_path)
    
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT character_json, title FROM campaigns WHERE campaign_id = ?", (campaign_id,))
    camp_row = cursor.fetchone()
    char_snap = camp_row["character_json"] if camp_row else "{}"
    conn.close()

    context_window = fetch_last_messages(campaign_id, depth=context_depth, db_path=db_path)
    queue_id = f"ACT-{uuid.uuid4().hex[:8].upper()}"
    now = time.time()
    
    conn = get_db_connection(db_path)
    with conn:
        conn.execute("""
            INSERT INTO rpg_action_queue (
                queue_id, campaign_id, player_action, 
                context_window_json, character_snapshot_json, 
                status, created_at
            ) VALUES (?, ?, ?, ?, ?, 'QUEUED', ?)
        """, (
            queue_id, campaign_id, player_action,
            json.dumps(context_window), char_snap, now
        ))
    conn.close()

    return {
        "status": "QUEUED",
        "queue_id": queue_id,
        "campaign_id": campaign_id,
        "player_action": player_action,
        "context_turns_captured": len(context_window) // 2,
        "created_at": now
    }

def resolve_with_webserver_gemini(messages: List[Dict[str, str]], system_prompt: str, api_key: Optional[str] = None) -> str:
    """Invokes the webserver's Gemini 3.8 Flash model via verified REST API with x-goog-api-key."""
    if not api_key:
        api_key = get_webserver_gemini_key()
    if not api_key:
        raise RuntimeError("Webserver Gemini API key not found in environment or secrets.toml.")
    models_to_try = ["gemini-3.8-flash", "gemini-2.5-flash", "gemini-2.0-flash"]
    
    # Format contents
    contents = []
    for m in messages:
        role = "user" if m["role"] == "user" else "model"
        contents.append({
            "role": role,
            "parts": [{"text": m["content"]}]
        })

    last_error = None
    for model_name in models_to_try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
        payload = {
            "contents": contents,
            "systemInstruction": {
                "parts": [{"text": system_prompt}]
            },
            "generationConfig": {
                "temperature": 0.75,
                "maxOutputTokens": 8192
            }
        }
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                res_data = json.loads(resp.read().decode("utf-8"))
                candidates = res_data.get("candidates", [])
                if candidates and "content" in candidates[0]:
                    parts = candidates[0]["content"].get("parts", [])
                    if parts and "text" in parts[0]:
                        finish_reason = candidates[0].get("finishReason", "UNKNOWN")
                        if finish_reason == "MAX_TOKENS":
                            print(f"[ACTION QUEUE WARNING] {model_name} hit MAX_TOKENS ceiling.")
                        return parts[0]["text"]
        except Exception as e:
            last_error = e
            continue

    raise RuntimeError(f"All Webserver Gemini models failed. Last error: {last_error}")

def resolve_with_kobold_gpu(messages: List[Dict[str, str]], system_prompt: str) -> str:
    """Invokes KoboldCpp on the Spot L4 GPU."""
    formatted_msgs = [{"role": "system", "content": system_prompt}] + messages
    payload = {
        "messages": formatted_msgs,
        "temperature": 0.78,
        "min_p": 0.035,
        "max_tokens": 4096,
        "stream": False
    }
    req = urllib.request.Request(
        f"{KOBOLD_URL}/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return res["choices"][0]["message"]["content"]

def process_action_queue(max_items: int = 5, db_path: str = None) -> int:
    """
    Drains pending items in the Action Queue:
    - Primary: KoboldCpp on Spot L4 GPU if awake.
    - Fallback: Webserver Gemini 3.8 Flash if GPU is asleep (Zero-Wait).
    """
    init_action_queue_table(db_path)
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM rpg_action_queue 
        WHERE status = 'QUEUED' 
        ORDER BY created_at ASC 
        LIMIT ?
    """, (max_items,))
    items = cursor.fetchall()
    conn.close()

    if not items:
        return 0

    gpu_awake = is_spot_gpu_awake()
    gemini_key = get_webserver_gemini_key()
    processed = 0

    for item in items:
        queue_id = item["queue_id"]
        campaign_id = item["campaign_id"]
        player_action = item["player_action"]
        context_msgs = json.loads(item["context_window_json"])
        char_snap = json.loads(item["character_snapshot_json"] or "{}")

        char_name = char_snap.get("name", "Player")
        char_lvl = char_snap.get("level", 5)
        char_class = char_snap.get("character_class") or char_snap.get("archetype") or "Pathless Sovereign"
        
        system_prompt = (
            f"You are the authoritative Tactical Wargame GM and Cardinal System Overseer for [System RPG].\n"
            f"Active Character: {char_name} (Level {char_lvl} {char_class}).\n"
            f"CRITICAL RULES:\n"
            f"1. Resolve the player's action with visceral tactical consequence, adhering strictly to the 3-action economy.\n"
            f"2. Output the 4 mandatory blocks:\n"
            f"   [KERNEL TELEMETRY]\n"
            f"   [THE ANNOUNCER]\n"
            f"   NARRATIVE EXECUTION\n"
            f"   [SYSTEM HUD]\n"
            f"3. Always conclude with a telegraphed enemy counter-threat for the next turn.\n"
        )

        turn_messages = list(context_msgs)
        turn_messages.append({"role": "user", "content": f"[Action Input]: {player_action}"})

        # Mark as PROCESSING
        conn = get_db_connection(db_path)
        with conn:
            conn.execute("UPDATE rpg_action_queue SET status = 'PROCESSING' WHERE queue_id = ?", (queue_id,))
        conn.close()

        provider = "NONE"
        ai_resp = ""
        error_msg = None

        try:
            if gpu_awake:
                provider = "KOBOLD_L4_GPU"
                ai_resp = resolve_with_kobold_gpu(turn_messages, system_prompt)
            elif gemini_key:
                provider = "WEBSERVER_GEMINI_3.8_FLASH"
                ai_resp = resolve_with_webserver_gemini(turn_messages, system_prompt, gemini_key)
            else:
                raise RuntimeError("No AI backend available: Spot GPU is asleep and Gemini key not configured.")

            now = time.time()
            conn = get_db_connection(db_path)
            with conn:
                conn.execute("""
                    UPDATE rpg_action_queue 
                    SET status = 'COMPLETED', ai_provider = ?, ai_response = ?, resolved_at = ?
                    WHERE queue_id = ?
                """, (provider, ai_resp, now, queue_id))
            conn.close()
            processed += 1

        except Exception as e:
            error_msg = str(e)
            conn = get_db_connection(db_path)
            with conn:
                conn.execute("""
                    UPDATE rpg_action_queue 
                    SET status = 'FAILED', error_message = ? 
                    WHERE queue_id = ?
                """, (error_msg, queue_id))
            conn.close()

    return processed

def get_action_status(queue_id: str, db_path: str = None) -> Optional[Dict[str, Any]]:
    init_action_queue_table(db_path)
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM rpg_action_queue WHERE queue_id = ?", (queue_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    return dict(row)

def list_action_queue(campaign_id: Optional[str] = None, limit: int = 10, db_path: str = None) -> List[Dict[str, Any]]:
    init_action_queue_table(db_path)
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    if campaign_id:
        cursor.execute("""
            SELECT * FROM rpg_action_queue 
            WHERE campaign_id = ? 
            ORDER BY created_at DESC 
            LIMIT ?
        """, (campaign_id, limit))
    else:
        cursor.execute("""
            SELECT * FROM rpg_action_queue 
            ORDER BY created_at DESC 
            LIMIT ?
        """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]
