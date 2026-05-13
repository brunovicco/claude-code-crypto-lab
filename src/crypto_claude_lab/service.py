"""Application service wiring deterministic dependencies."""

from __future__ import annotations

from pathlib import Path

from crypto_claude_lab.io import load_portfolio
from crypto_claude_lab.market_data import MarketDataClient
from crypto_claude_lab.models import PortfolioAnalysis, PortfolioSnapshot
from crypto_claude_lab.policy import load_asset_policy
from crypto_claude_lab.report import render_markdown_report
from crypto_claude_lab.risk import analyze_portfolio


def analyze_snapshot(snapshot: PortfolioSnapshot) -> PortfolioAnalysis:
    """Analyze a portfolio snapshot with default deterministic dependencies."""
    return analyze_portfolio(
        portfolio=snapshot,
        market_data=MarketDataClient.with_static_prices(),
        asset_policy=load_asset_policy(),
    )


def analyze_portfolio_file(path: Path) -> PortfolioAnalysis:
    """Load and analyze a portfolio JSON file."""
    return analyze_snapshot(load_portfolio(path))


def render_report_from_file(path: Path) -> str:
    """Load, analyze, and render a portfolio report."""
    return render_markdown_report(analyze_portfolio_file(path))
