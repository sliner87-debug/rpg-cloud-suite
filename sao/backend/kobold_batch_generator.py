"""
backend/kobold_batch_generator.py - Zero-Cost Production Batch Generator for KoboldCpp

Integrates with the remote KoboldCpp instance hosting:
Model: koboldcpp/TheDrummer_Cydonia-24B-v4.3-Q4_K_M
Context: 24,576 tokens
Endpoint: http://136.87.179.80:5001 (DNAT to 10.138.0.3:5001)

Features:
- Zero-cost enforcement (strictly local/self-hosted GPU endpoints, rejects external paid APIs)
- Exponential backoff retry with jitter on HTTP 503 / network timeouts
- /v1/chat/completions (OpenAI compatible) and /api/v1/generate (native Kobold) support
- Batch generation pipelines for SillyTavern V2 companion dialogues and modular lorebook entries
- Real-time progress reporting and metrics tracking
- Standalone CLI interface for diagnostic health checks and batch runs
"""

import sys
import os
import json
import time
import random
import logging
import urllib.request
import urllib.error
import urllib.parse
from typing import Dict, Any, List, Optional, Union, Callable, Tuple

# Set up logger
logger = logging.getLogger("KoboldBatchGenerator")
if not logger.handlers:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("[%(asctime)s][%(levelname)s] %(message)s", datefmt="%H:%M:%S"))
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)

# ==============================================================================
# CONFIGURATION & ZERO-COST ENFORCEMENT CONSTANTS
# ==============================================================================

DEFAULT_KOBOLD_BASE_URL = "http://136.87.179.80:5001"
INTERNAL_KOBOLD_BASE_URL = "http://10.138.0.3:5001"
LOCALHOST_KOBOLD_BASE_URL = "http://127.0.0.1:5001"

EXPECTED_MODEL_NAME = "koboldcpp/TheDrummer_Cydonia-24B-v4.3-Q4_K_M"
EXPECTED_MAX_CONTEXT_TOKENS = 24576

# Allowed hosts for zero-cost compliance. Any remote paid API endpoint will trigger a hard block.
ALLOWED_ZERO_COST_HOSTS = {
    "136.87.179.80",
    "10.138.0.3",
    "127.0.0.1",
    "localhost",
    "0.0.0.0",
}

DISALLOWED_PAID_DOMAINS = [
    "openai.com",
    "googleapis.com",
    "anthropic.com",
    "mistral.ai",
    "cohere.ai",
    "groq.com",
    "together.xyz",
    "openrouter.ai",
    "perplexity.ai",
]


class ZeroCostViolationError(RuntimeError):
    """Raised when an external paid API or unauthorized remote endpoint is requested."""
    pass


class KoboldConnectionError(RuntimeError):
    """Raised when the KoboldCpp instance is unreachable after exhausting retries."""
    pass


# ==============================================================================
# ZERO-COST SECURITY GUARD
# ==============================================================================

def verify_zero_cost_url(url: str) -> None:
    """
    Guarantees that no paid API services can be accessed.
    Validates host against the allowed zero-cost self-hosted infrastructure.
    """
    try:
        parsed = urllib.parse.urlparse(url)
        host = parsed.hostname or ""
    except Exception as e:
        raise ZeroCostViolationError(f"Invalid endpoint URL: {url} ({e})")

    for paid_domain in DISALLOWED_PAID_DOMAINS:
        if paid_domain in host.lower():
            raise ZeroCostViolationError(
                f"STRICT ZERO-COST POLICY VIOLATION: Endpoint '{url}' targets paid API service '{paid_domain}'."
            )

    if host not in ALLOWED_ZERO_COST_HOSTS and not host.startswith("10.") and not host.startswith("192.168."):
        raise ZeroCostViolationError(
            f"STRICT ZERO-COST POLICY VIOLATION: Host '{host}' is not in allowed self-hosted whitelist {ALLOWED_ZERO_COST_HOSTS}."
        )


# ==============================================================================
# CORE KOBOLD BATCH GENERATOR CLIENT
# ==============================================================================

class KoboldBatchGenerator:
    """
    Client and batch processor for self-hosted KoboldCpp LLMs.
    """

    def __init__(
        self,
        base_url: str = DEFAULT_KOBOLD_BASE_URL,
        model_name: str = EXPECTED_MODEL_NAME,
        timeout: int = 120,
        max_retries: int = 5,
        backoff_factor: float = 2.0,
        initial_backoff: float = 1.0,
    ):
        verify_zero_cost_url(base_url)
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name
        self.timeout = timeout
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor
        self.initial_backoff = initial_backoff

    def _post_with_retry(self, endpoint_path: str, payload: Dict[str, Any], timeout: Optional[int] = None) -> Dict[str, Any]:
        """
        Executes an HTTP POST with exponential backoff on HTTP 503 or transient network failures.
        """
        url = f"{self.base_url}{endpoint_path}"
        verify_zero_cost_url(url)
        req_timeout = timeout or self.timeout
        data_bytes = json.dumps(payload).encode("utf-8")

        for attempt in range(1, self.max_retries + 1):
            try:
                req = urllib.request.Request(
                    url,
                    data=data_bytes,
                    headers={
                        "Content-Type": "application/json",
                        "Accept": "application/json",
                    },
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=req_timeout) as resp:
                    resp_body = resp.read().decode("utf-8")
                    return json.loads(resp_body)

            except urllib.error.HTTPError as http_err:
                status = http_err.code
                # 503 Service Unavailable indicates GPU busy or queue full in KoboldCpp
                # 502/504 indicates gatekeeper proxy reload
                if status in (502, 503, 504) and attempt < self.max_retries:
                    sleep_time = (self.initial_backoff * (self.backoff_factor ** (attempt - 1))) + random.uniform(0.1, 0.75)
                    logger.warning(
                        f"[RETRY {attempt}/{self.max_retries}] HTTP {status} from {url}. Retrying in {sleep_time:.2f}s..."
                    )
                    time.sleep(sleep_time)
                    continue
                err_content = ""
                try:
                    err_content = http_err.read().decode("utf-8", errors="ignore")
                except Exception:
                    pass
                raise KoboldConnectionError(f"HTTP {status} from {url}: {http_err.reason} ({err_content[:200]})")

            except (urllib.error.URLError, TimeoutError, ConnectionResetError) as net_err:
                if attempt < self.max_retries:
                    sleep_time = (self.initial_backoff * (self.backoff_factor ** (attempt - 1))) + random.uniform(0.2, 1.0)
                    logger.warning(
                        f"[RETRY {attempt}/{self.max_retries}] Network error ({net_err}) contacting {url}. Retrying in {sleep_time:.2f}s..."
                    )
                    time.sleep(sleep_time)
                    continue
                raise KoboldConnectionError(f"Connection failed to {url} after {self.max_retries} attempts: {net_err}")

            except Exception as e:
                raise RuntimeError(f"Unexpected error calling {url}: {e}")

        raise KoboldConnectionError(f"Exhausted {self.max_retries} retries calling {url}")

    def check_health(self) -> Dict[str, Any]:
        """
        Verifies connection, model name, and context length against the live KoboldCpp server.
        """
        health: Dict[str, Any] = {
            "status": "unhealthy",
            "base_url": self.base_url,
            "zero_cost_verified": True,
            "model_match": False,
            "context_match": False,
        }

        # 1. Fetch Model Name
        try:
            req = urllib.request.Request(f"{self.base_url}/api/v1/model")
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                health["model"] = data.get("result", "")
                health["model_match"] = (health["model"] == self.model_name)
        except Exception as e:
            health["error"] = f"Model check failed: {e}"
            return health

        # 2. Fetch Max Context Length
        try:
            req = urllib.request.Request(f"{self.base_url}/api/v1/config/max_context_length")
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                health["max_context_length"] = data.get("value", 0)
                health["context_match"] = (health["max_context_length"] == EXPECTED_MAX_CONTEXT_TOKENS)
        except Exception as e:
            health["error"] = f"Context check failed: {e}"
            return health

        # 3. Fetch Version
        try:
            req = urllib.request.Request(f"{self.base_url}/api/extra/version")
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                health["version"] = data.get("version", "")
                health["server_type"] = data.get("result", "")
        except Exception:
            health["version"] = "unknown"

        if health.get("model_match") and health.get("context_match"):
            health["status"] = "healthy"
        else:
            health["status"] = "degraded"

        return health

    def generate_chat(
        self,
        messages: List[Dict[str, str]],
        max_tokens: int = 1024,
        temperature: float = 0.7,
        top_p: float = 0.9,
        stop: Optional[Union[str, List[str]]] = None,
        timeout: Optional[int] = None,
    ) -> str:
        """
        Executes a chat completion request against `/v1/chat/completions`.
        Returns the assistant's response string.
        """
        payload: Dict[str, Any] = {
            "model": self.model_name,
            "messages": messages,
            "temperature": float(temperature),
            "top_p": float(top_p),
            "max_tokens": int(max_tokens),
        }
        if stop:
            payload["stop"] = [stop] if isinstance(stop, str) else list(stop)

        resp = self._post_with_retry("/v1/chat/completions", payload, timeout=timeout)
        try:
            return resp["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as e:
            raise RuntimeError(f"Malformed chat completion response: {resp} (missing choices/message: {e})")

    def generate_raw(
        self,
        prompt: str,
        max_length: int = 512,
        temperature: float = 0.7,
        stop_sequence: Optional[List[str]] = None,
        timeout: Optional[int] = None,
    ) -> str:
        """
        Executes a raw completion request against `/api/v1/generate`.
        Returns the generated text string.
        """
        payload: Dict[str, Any] = {
            "prompt": prompt,
            "max_length": int(max_length),
            "temperature": float(temperature),
            "stop_sequence": stop_sequence or [],
        }

        resp = self._post_with_retry("/api/v1/generate", payload, timeout=timeout)
        try:
            return resp["results"][0]["text"]
        except (KeyError, IndexError) as e:
            raise RuntimeError(f"Malformed raw generate response: {resp} (missing results/text: {e})")

    def batch_generate_companion_dialogues(
        self,
        companions_list: List[Union[Dict[str, Any], str]],
        on_progress: Optional[Callable[[int, int, str, str], None]] = None,
    ) -> Dict[str, Dict[str, Any]]:
        """
        Batch pipeline to generate first messages, example dialogues, and alternate greetings
        for companions identified across the Fractured Reality corpus.
        """
        results: Dict[str, Dict[str, Any]] = {}
        total = len(companions_list)

        for idx, item in enumerate(companions_list, 1):
            if isinstance(item, str):
                comp_name = item
                comp_data: Dict[str, Any] = {"name": item}
            else:
                comp_data = item
                comp_name = comp_data.get("name", f"Companion_{idx}")

            if on_progress:
                on_progress(idx, total, comp_name, "generating")
            logger.info(f"[{idx}/{total}] Generating dialogue for companion: {comp_name}...")

            title = comp_data.get("title", "")
            role = comp_data.get("role", "")
            cls = comp_data.get("class", comp_data.get("archetype", "Vanguard Scout"))
            personality = comp_data.get("personality", "Loyal, observant, and determined companion.")
            quirks = comp_data.get("quirks", [])
            tactical = comp_data.get("tactical_style", "")
            secret = comp_data.get("secret", comp_data.get("personal_quest", ""))

            prompt_user = (
                f"Generate SillyTavern V2 character card dialogue elements for:\n"
                f"Name: {comp_name}\n"
                f"Title: {title}\n"
                f"Class/Role: {cls} ({role})\n"
                f"Personality: {personality}\n"
                f"Quirks: {quirks}\n"
                f"Tactical Style: {tactical}\n"
                f"Context/Secret: {secret}\n\n"
                f"Output strictly a JSON object with exactly two keys:\n"
                f"1. \"first_mes\": 2-3 immersive paragraphs establishing the character's presence, sensory details, weapon inspection, and an opening spoken query to {{{{user}}}}.\n"
                f"2. \"mes_example\": Two distinct <START> dialogue blocks demonstrating combat coordination and quiet camp/tavern roleplay.\n"
                f"Do not include extra markdown fences or surrounding commentary if possible."
            )

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are an expert TTRPG narrative designer and SillyTavern character card author for "
                        "The Fractured Reality (a grimdark sci-fi/fantasy Sword Art Online post-apocalyptic TTRPG). "
                        "Always use {{user}} and {{char}} tokens appropriately. Do not roleplay or speak for {{user}}."
                    ),
                },
                {"role": "user", "content": prompt_user},
            ]

            t0 = time.time()
            try:
                raw_out = self.generate_chat(messages, max_tokens=1024, temperature=0.7)
                elapsed = time.time() - t0

                # Attempt JSON extraction
                cleaned = raw_out.strip()
                if cleaned.startswith("```json"):
                    cleaned = cleaned[7:]
                if cleaned.startswith("```"):
                    cleaned = cleaned[3:]
                if cleaned.endswith("```"):
                    cleaned = cleaned[:-3]
                cleaned = cleaned.strip()

                first_mes = ""
                mes_example = ""
                try:
                    parsed = json.loads(cleaned)
                    first_mes = parsed.get("first_mes", "")
                    mes_example = parsed.get("mes_example", "")
                except Exception:
                    # Fallback parser if output was not pure JSON
                    first_mes = raw_out
                    mes_example = "<START>\n{{user}}: \"What's the situation?\"\n{{char}}: \"Holding position. On your mark.\""

                results[comp_name] = {
                    "first_mes": first_mes,
                    "mes_example": mes_example,
                    "raw_output": raw_out,
                    "elapsed_sec": round(elapsed, 2),
                }

                if on_progress:
                    on_progress(idx, total, comp_name, "completed")
                logger.info(f"[{idx}/{total}] Completed {comp_name} in {elapsed:.2f}s.")

            except Exception as e:
                logger.error(f"[{idx}/{total}] Failed to generate {comp_name}: {e}")
                results[comp_name] = {
                    "first_mes": f"*{comp_name} nods quietly as you approach.* \"Ready when you are.\"",
                    "mes_example": f"<START>\n{{{{user}}}}: \"Ready?\"\n{{{{char}}}}: \"Always.\"",
                    "error": str(e),
                }
                if on_progress:
                    on_progress(idx, total, comp_name, f"failed: {e}")

        return results

    def batch_generate_lorebook_entries(
        self,
        entries_list: List[Dict[str, Any]],
        on_progress: Optional[Callable[[int, int, str, str], None]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Batch pipeline to generate prose summaries and tactical details for SillyTavern World Lorebook entries.
        """
        enriched_entries: List[Dict[str, Any]] = []
        total = len(entries_list)

        for idx, entry in enumerate(entries_list, 1):
            name = entry.get("name", entry.get("comment", f"Entry_{idx}"))
            category = entry.get("category", "General")
            keys = entry.get("keys", entry.get("key", [name]))
            notes = entry.get("notes", entry.get("content", ""))

            if on_progress:
                on_progress(idx, total, name, "generating")
            logger.info(f"[{idx}/{total}] Generating lorebook entry: {name} ({category})...")

            prompt_user = (
                f"Topic: {name}\n"
                f"Category: {category}\n"
                f"Associated Keywords: {', '.join(keys)}\n"
                f"Core Lore Facts: {notes}\n\n"
                f"Write 1-2 paragraphs of authoritative, atmospheric, tactical lorebook prose for this topic in The Fractured Reality. "
                f"Include specific terrain hazards, faction allegiances, or mechanical implications where relevant. Do not use conversational intros."
            )

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are the Lead Worldbuilding Scribe for The Fractured Reality (a grimdark sci-fi/fantasy SAO TTRPG). "
                        "Write dense, authoritative, atmospheric worldbook prose for SillyTavern World Info. Avoid filler phrases."
                    ),
                },
                {"role": "user", "content": prompt_user},
            ]

            t0 = time.time()
            try:
                prose = self.generate_chat(messages, max_tokens=512, temperature=0.7)
                elapsed = time.time() - t0

                entry_copy = dict(entry)
                entry_copy["content"] = prose.strip()
                entry_copy["key"] = keys
                entry_copy["comment"] = f"{category}: {name}"
                enriched_entries.append(entry_copy)

                if on_progress:
                    on_progress(idx, total, name, "completed")
                logger.info(f"[{idx}/{total}] Completed {name} in {elapsed:.2f}s.")

            except Exception as e:
                logger.error(f"[{idx}/{total}] Failed to generate {name}: {e}")
                entry_copy = dict(entry)
                entry_copy["error"] = str(e)
                enriched_entries.append(entry_copy)
                if on_progress:
                    on_progress(idx, total, name, f"failed: {e}")

        return enriched_entries


# ==============================================================================
# CONVENIENCE FACTORY FUNCTIONS
# ==============================================================================

_DEFAULT_GENERATOR: Optional[KoboldBatchGenerator] = None

def get_generator(base_url: str = DEFAULT_KOBOLD_BASE_URL) -> KoboldBatchGenerator:
    """Returns a singleton or configured KoboldBatchGenerator instance."""
    global _DEFAULT_GENERATOR
    if _DEFAULT_GENERATOR is None or _DEFAULT_GENERATOR.base_url != base_url.rstrip("/"):
        _DEFAULT_GENERATOR = KoboldBatchGenerator(base_url=base_url)
    return _DEFAULT_GENERATOR

def check_health(base_url: str = DEFAULT_KOBOLD_BASE_URL) -> Dict[str, Any]:
    return get_generator(base_url).check_health()

def generate_chat(messages: List[Dict[str, str]], **kwargs: Any) -> str:
    return get_generator().generate_chat(messages, **kwargs)

def generate_raw(prompt: str, **kwargs: Any) -> str:
    return get_generator().generate_raw(prompt, **kwargs)

def batch_generate_companion_dialogues(companions_list: List[Union[Dict[str, Any], str]], **kwargs: Any) -> Dict[str, Dict[str, Any]]:
    return get_generator().batch_generate_companion_dialogues(companions_list, **kwargs)

def batch_generate_lorebook_entries(entries_list: List[Dict[str, Any]], **kwargs: Any) -> List[Dict[str, Any]]:
    return get_generator().batch_generate_lorebook_entries(entries_list, **kwargs)


# ==============================================================================
# CLI INTERFACE & DIAGNOSTIC RUNNER
# ==============================================================================

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Zero-Cost Production KoboldCpp Batch Generator")
    parser.add_argument("--health", action="store_true", help="Perform health check and print server telemetry")
    parser.add_argument("--test-chat", action="store_true", help="Execute single-turn chat completion diagnostic")
    parser.add_argument("--test-raw", action="store_true", help="Execute single-turn raw generation diagnostic")
    parser.add_argument("--base-url", default=DEFAULT_KOBOLD_BASE_URL, help="KoboldCpp base URL")

    args = parser.parse_args()
    gen = KoboldBatchGenerator(base_url=args.base_url)

    if args.health:
        print("[KOBOLD HEALTH CHECK]")
        health = gen.check_health()
        print(json.dumps(health, indent=2))
        sys.exit(0 if health.get("status") == "healthy" else 1)

    if args.test_chat:
        print("[KOBOLD CHAT DIAGNOSTIC]")
        res = gen.generate_chat([
            {"role": "system", "content": "You are a tactical combat telemetry AI."},
            {"role": "user", "content": "Acknowledge system diagnostics with: SYSTEM READY."},
        ], max_tokens=30)
        print("Response:", res)
        sys.exit(0)

    if args.test_raw:
        print("[KOBOLD RAW DIAGNOSTIC]")
        res = gen.generate_raw("System: Telemetry Ping\nAssistant: Telemetry", max_length=20)
        print("Response:", res)
        sys.exit(0)

    # Default if no flags provided
    health = gen.check_health()
    print("Health Status:", health.get("status"))
    print("Model:", health.get("model"))
    print("Max Context:", health.get("max_context_length"))
