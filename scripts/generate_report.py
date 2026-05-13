"""Generate the sample report without going through the console CLI."""

from __future__ import annotations

from pathlib import Path

from crypto_claude_lab.service import render_report_from_file

output = Path("reports/sample-report.md")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(render_report_from_file(Path("data/sample_portfolio.json")), encoding="utf-8")
print(f"Wrote {output}")
