"""Optional step: ask an LLM to answer using ONLY the retrieved passages.

Needs the ANTHROPIC_API_KEY environment variable. Without it, the tool still works in offline mode.
The sender is injectable so the prompt and parsing can be unit tested without network access.
"""
import json
import os
import urllib.request
from typing import Callable

from .loader import Chunk

API_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5")

SYSTEM = (
    "You answer questions about security using ONLY the numbered passages provided. "
    "Cite the passages you use like [1] or [2]. "
    "If the passages do not contain the answer, say you cannot answer from the notes. "
    "Keep the answer short and do not add facts that are not in the passages."
)


def build_prompt(question: str, hits: list[tuple[float, Chunk]]) -> str:
    passages = "\n\n".join(f"[{i}] ({c.label})\n{c.text}" for i, (_, c) in enumerate(hits, 1))
    return f"Passages:\n{passages}\n\nQuestion: {question}"


def _post(payload: dict, api_key: str) -> dict:
    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode(),
        headers={"content-type": "application/json", "x-api-key": api_key, "anthropic-version": "2023-06-01"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def ask_llm(question: str, hits: list[tuple[float, Chunk]], sender: Callable[[dict], dict] | None = None) -> str:
    if not hits:
        return "I cannot answer from the notes: no relevant passages were found."
    payload = {
        "model": DEFAULT_MODEL,
        "max_tokens": 500,
        "system": SYSTEM,
        "messages": [{"role": "user", "content": build_prompt(question, hits)}],
    }
    if sender is None:
        key = os.environ.get("ANTHROPIC_API_KEY")
        if not key:
            raise RuntimeError("ANTHROPIC_API_KEY is not set.")
        sender = lambda p: _post(p, key)  # noqa: E731
    reply = sender(payload)
    return "".join(b.get("text", "") for b in reply.get("content", []) if b.get("type") == "text").strip()
