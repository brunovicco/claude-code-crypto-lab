"""Block dangerous Bash commands before Claude Code executes them."""

from __future__ import annotations

import re

from _common import allow, block, read_hook_payload

BLOCK_PATTERNS = [
    re.compile(r"\brm\s+-rf\b"),
    re.compile(r"\bgit\s+push\s+--force\b"),
    re.compile(r"\bgit\s+reset\s+--hard\b"),
    re.compile(r"\bchmod\s+777\b"),
    re.compile(r"\bcurl\b.+\|\s*(sh|bash)\b"),
    re.compile(r"\bwget\b.+\|\s*(sh|bash)\b"),
    re.compile(r"\bcat\s+\.env\b"),
    re.compile(r"\bprintenv\b.*(KEY|TOKEN|SECRET|PASSWORD)", re.IGNORECASE),
]

payload = read_hook_payload()
command = str(payload.get("tool_input", {}).get("command", ""))

for pattern in BLOCK_PATTERNS:
    if pattern.search(command):
        block(
            "Blocked by project hook: command is considered dangerous or may expose secrets. "
            f"Command: {command}"
        )

allow()
