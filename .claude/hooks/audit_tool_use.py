"""Append Claude Code edit activity to a local audit log."""

from __future__ import annotations

import json
from datetime import UTC, datetime

from _common import allow, project_dir, read_hook_payload

payload = read_hook_payload()
audit_dir = project_dir()/".claude"/"audit"
audit_dir.mkdir(parents=True, exist_ok=True)
record = {
    "timestamp": datetime.now(UTC).isoformat(),
    "event": payload.get("hook_event_name", "PostToolUse"),
    "tool": payload.get("tool_name"),
    "tool_input": payload.get("tool_input"),
}
with (audit_dir/"tool-use.jsonl").open("a", encoding="utf-8") as fp:
    fp.write(json.dumps(record, ensure_ascii=False) + "\n")

allow()
