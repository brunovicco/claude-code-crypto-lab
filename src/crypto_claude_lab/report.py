"""Markdown report rendering for portfolio analysis."""

from __future__ import annotations

from crypto_claude_lab.models import PortfolioAnalysis


def render_markdown_report(analysis: PortfolioAnalysis) -> str:
    """Render a readable Markdown report for educational review."""
    lines = [
        f"# Crypto Portfolio Report - {analysis.investor_alias}",
        "",
        "> Educational report only. Not financial advice.",
        "",
        "## Summary",
        "",
        f"- Base currency: `{analysis.base_currency}`",
        f"- Total value: `${analysis.total_value_usd:,.2f}`",
        f"- Risk score: `{analysis.risk_score}/100`",
        f"- Risk level: `{analysis.risk_level.value}`",
        "",
        "## Positions",
        "",
        "| Asset | Category | Quantity | Price USD | Value USD | Allocation | Volatility |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]

    for position in analysis.positions:
        lines.append(
            f"| {position.symbol} | {position.category.value} | {position.quantity:,.6f} | ${position.price_usd:,.2f} | ${position.value_usd:,.2f} | {position.allocation_pct:.2f}% | {position.volatility_score}/5 |"
        )

    lines.extend(["", "## Risk Findings", ""])

    if not analysis.findings:
        lines.append("No risk findings were triggered by the simplified rules.")
    else:
        for finding in analysis.findings:
            lines.extend(
                [
                    f"### {finding.title}",
                    "",
                    f"- Rule: `{finding.rule_id}`",
                    f"- Severity: `{finding.severity.value}`",
                    f"- Score impact: `{finding.score_impact}`",
                    f"- Message: {finding.message}",
                    "",
                ]
            )

    lines.extend(
        [
            "## Limitations",
            "",
            "- Prices are static and deterministic.",
            "- Risk rules are simplified for software training.",
            "- No wallet, exchange, or trading integration is included.",
            "",
            "## Disclaimer",
            "",
            analysis.disclaimer,
            "",
        ]
    )

    return "\n".join(lines)
