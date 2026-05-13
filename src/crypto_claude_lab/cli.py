"""Typer CLI for the educational crypto portfolio lab."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from crypto_claude_lab.report import render_markdown_report
from crypto_claude_lab.service import analyze_portfolio_file

app = typer.Typer(help="Educational crypto portfolio analysis CLI.")
console = Console()
PORTFOLIO_FILE_OPTION = typer.Option(Path("data/sample_portfolio.json"), exists=True)
OUTPUT_FILE_OPTION = typer.Option(None)


@app.command()
def analyze(
    portfolio_file: Path = PORTFOLIO_FILE_OPTION,
) -> None:
    """Analyze a portfolio and print a compact table."""
    analysis = analyze_portfolio_file(portfolio_file)

    table = Table(title=f"Portfolio Analysis - {analysis.investor_alias}")
    table.add_column("Asset")
    table.add_column("Allocation", justify="right")
    table.add_column("Value USD", justify="right")
    table.add_column("Category")
    table.add_column("Volatility", justify="right")

    for position in analysis.positions:
        table.add_row(
            position.symbol,
            f"{position.allocation_pct:.2f}%",
            f"${position.value_usd:,.2f}",
            position.category.value,
            str(position.volatility_score),
        )

    console.print(table)
    console.print(f"Risk score: [bold]{analysis.risk_score}/100[/bold]")
    console.print(f"Risk level: [bold]{analysis.risk_level.value}[/bold]")
    console.print("[yellow]Educational only. Not financial advice.[/yellow]")


@app.command()
def report(
    portfolio_file: Path = PORTFOLIO_FILE_OPTION,
    output: Path | None = OUTPUT_FILE_OPTION,
) -> None:
    """Generate a Markdown report."""
    analysis = analyze_portfolio_file(portfolio_file)
    markdown = render_markdown_report(analysis)

    if output is None:
        console.print(markdown)
        return

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(markdown, encoding="utf-8")
    console.print(f"Report written to {output}")


if __name__ == "__main__":
    app()
