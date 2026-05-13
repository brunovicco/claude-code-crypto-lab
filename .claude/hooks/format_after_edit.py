"""Format edited Python files after Claude Code writes them."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from _common import allow, project_dir, read_hook_payload

payload = read_hook_payload()
tool_input = payload.get("tool_input", {})
file_path = tool_input.get("file_path") or tool_input.get("path")

if not file_path:
    allow()

path = Path(file_path)
if not path.is_absolute():
    path = project_dir()/path

if path.suffix == ".py" and path.exists() and shutil.which("ruff"):
    subprocess.run(["ruff", "format", str(path)], check=False, cwd=project_dir())

allow()
