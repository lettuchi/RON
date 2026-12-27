#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Minimal Venice AI client for Ryoko Owari project tooling.

Venice is OpenAI-compatible. This helper loads VENICE_API_KEY from the
environment or gitignored dotenv files and posts to /chat/completions.

Never hardcode the API key. Never commit .env or scripts/.env.
Docs: https://docs.venice.ai
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any
from urllib import error, request

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = ROOT / "scripts"
ROOT_ENV_FILE = ROOT / ".env"
SCRIPTS_ENV_FILE = SCRIPTS_DIR / ".env"

API_BASE = "https://api.venice.ai/api/v1"
CHAT_COMPLETIONS_PATH = "/chat/completions"
DEFAULT_MODEL = "zai-org-glm-5-2"
REQUEST_TIMEOUT = 120
USER_AGENT = "ryoko-owari-venice/1.0 (+https://docs.venice.ai)"


def load_env_file(path: Path) -> None:
    if not path.exists():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, val = line.partition("=")
        os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


def load_venice_env() -> None:
    """Load gitignored dotenv files. Real environment variables win."""
    load_env_file(ROOT_ENV_FILE)
    load_env_file(SCRIPTS_ENV_FILE)


def redact_secret(text: str, secret: str) -> str:
    if not text or not secret:
        return text
    return text.replace(secret, "[REDACTED]")


def get_api_key(*, required: bool = True) -> str:
    load_venice_env()
    key = os.environ.get("VENICE_API_KEY", "").strip()
    if not key and required:
        print(
            "ERROR: VENICE_API_KEY is not set.\n"
            "  1. Add VENICE_API_KEY to the gitignored repo-root .env\n"
            "     (or scripts/.env, which other project scripts already use)\n"
            "  2. Copy the placeholder from scripts/.env.example if needed\n"
            "  3. Do not commit .env or scripts/.env",
            file=sys.stderr,
        )
        raise SystemExit(2)
    return key


def chat_completions(
    messages: list[dict[str, Any]],
    *,
    model: str = DEFAULT_MODEL,
    api_key: str | None = None,
    extra: dict[str, Any] | None = None,
    timeout: int = REQUEST_TIMEOUT,
) -> dict[str, Any]:
    key = api_key if api_key is not None else get_api_key()
    body: dict[str, Any] = {"model": model, "messages": messages}
    if extra:
        body.update(extra)
    url = f"{API_BASE}{CHAT_COMPLETIONS_PATH}"
    data = json.dumps(body).encode("utf-8")
    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    req = request.Request(url, data=data, headers=headers, method="POST")
    try:
        with request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8")
    except error.HTTPError as exc:
        detail = ""
        try:
            detail = exc.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        detail = redact_secret(detail[:800] if detail else "(no body)", key)
        print(
            f"ERROR: Venice chat/completions HTTP {exc.code}: {detail}",
            file=sys.stderr,
        )
        raise SystemExit(1) from exc
    except error.URLError as exc:
        print(
            f"ERROR: Network failure contacting Venice: {redact_secret(str(exc), key)}",
            file=sys.stderr,
        )
        raise SystemExit(1) from exc
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        snippet = redact_secret(raw[:200], key)
        print(f"ERROR: Venice returned non-JSON: {snippet}", file=sys.stderr)
        raise SystemExit(1) from exc
    if not isinstance(payload, dict):
        print("ERROR: Venice returned an unexpected JSON payload.", file=sys.stderr)
        raise SystemExit(1)
    return payload


def assistant_text(payload: dict[str, Any]) -> str:
    choices = payload.get("choices") or []
    if not choices:
        return ""
    message = (choices[0] or {}).get("message") or {}
    content = message.get("content")
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                parts.append(str(item.get("text") or ""))
            elif isinstance(item, str):
                parts.append(item)
        return "".join(parts).strip()
    return ""
