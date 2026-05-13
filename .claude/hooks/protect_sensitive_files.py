"""Block edits to files that should not be modified by Claude Code."""

from __future__ import annotations

from pathlib import Path

from _common import allow, block, read_hook_payload

SENSITIVE_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519"}
SENSITIVE_SUFFIXES = {".pem", ".key", ".p12", ".pfx"}

payload = read_hook_payload()
tool_input = payload.get("tool_input", {})
file_path = str(tool_input.get("file_path") or tool_input.get("path") or "")
path = Path(file_path)

if path.name in SENSITIVE_NAMES or path.suffix in SENSITIVE_SUFFIXES:
    block(f"Blocked by project hook: refusing to edit sensitive file: {file_path}")

allow()
