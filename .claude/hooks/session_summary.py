"""Record a lightweight session stop event."""

from __future__ import annotations

from datetime import UTC, datetime

from _common import allow, project_dir

log_dir = project_dir()/".claude"/"audit"
log_dir.mkdir(parents=True, exist_ok=True)
with (log_dir/"session.log").open("a", encoding="utf-8") as fp:
    fp.write(f"{datetime.now(UTC).isoformat()} stop\n")

allow()
