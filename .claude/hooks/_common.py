"""Shared helpers for Claude Code hook scripts."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any


def read_hook_payload() -> dict[str, Any]:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"raw": raw}


def project_dir() -> Path:
    return Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()


def block(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(2)


def allow() -> None:
    raise SystemExit(0)
