#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ping Venice AI chat completions to confirm VENICE_API_KEY and model access.

Reads VENICE_API_KEY from the environment or gitignored .env / scripts/.env.
Never hardcode or print the API key.

Usage (project root):
    python scripts/venice_chat_ping.py
    python scripts/venice_chat_ping.py --model zai-org-glm-5-2
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from venice_client import (  # noqa: E402
    DEFAULT_MODEL,
    assistant_text,
    chat_completions,
    get_api_key,
    redact_secret,
)

PING_PROMPT = "Reply with the single word pong."
SNIPPET_LEN = 80


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ping Venice AI chat completions.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Venice model id")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    api_key = get_api_key()
    payload = chat_completions(
        [{"role": "user", "content": PING_PROMPT}],
        model=args.model,
        api_key=api_key,
        extra={
            # GLM 5.2 defaults to max reasoning; keep the ping short and cheap.
            "reasoning_effort": "none",
            "max_tokens": 32,
        },
    )
    model_name = str(payload.get("model") or args.model)
    text = assistant_text(payload)
    snippet = redact_secret(text.replace("\n", " ")[:SNIPPET_LEN], api_key)
    if not snippet:
        print("FAIL: Venice chat ping returned no assistant text.")
        print(f"model: {model_name}")
        return 1
    print("OK: Venice chat ping succeeded.")
    print(f"model: {model_name}")
    print(f"response: {snippet}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
