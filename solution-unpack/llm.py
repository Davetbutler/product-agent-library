from __future__ import annotations

import json
import os
import subprocess
import urllib.error
import urllib.request


ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = os.environ.get("SOLUTION_UNPACK_MODEL", "claude-sonnet-4-6")
DEFAULT_MAX_TOKENS = 4096


def call_claude(
    prompt: str,
    *,
    system: str | None = None,
    model: str | None = None,
    max_tokens: int = DEFAULT_MAX_TOKENS,
    temperature: float = 0.7,
) -> str:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Export it before running solution-unpack."
        )

    payload = {
        "model": model or DEFAULT_MODEL,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        payload["system"] = system

    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }

    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(ANTHROPIC_URL, data=body, headers=headers, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            data = json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, OSError):
        data = _curl_fallback(payload, headers)

    return _extract_text(data)


def _curl_fallback(payload: dict, headers: dict) -> dict:
    args = ["curl", "-sS", "--max-time", "180", ANTHROPIC_URL]
    for key, value in headers.items():
        args += ["-H", f"{key}: {value}"]
    args += ["--data-binary", "@-"]
    result = subprocess.run(
        args,
        input=json.dumps(payload),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(result.stdout)


def _extract_text(data: dict) -> str:
    if "content" not in data:
        raise RuntimeError(f"Unexpected response shape: {data}")
    blocks = data.get("content", [])
    parts = [block.get("text", "") for block in blocks if block.get("type") == "text"]
    return "".join(parts).strip()
