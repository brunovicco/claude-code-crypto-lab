from pathlib import Path

from crypto_claude_lab.report import render_markdown_report
from crypto_claude_lab.service import analyze_portfolio_file


def test_markdown_report_contains_disclaimer() -> None:
    analysis = analyze_portfolio_file(Path("data/sample_portfolio.json"))
    report = render_markdown_report(analysis)

    assert "Not financial advice" in report
    assert "## Risk Findings" in report
    assert "| Asset | Category | Quantity |" in report
