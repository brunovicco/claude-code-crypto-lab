from crypto_claude_lab.io import load_portfolio
from crypto_claude_lab.service import analyze_portfolio_file


def test_sample_portfolio_analysis_has_positions() -> None:
    analysis = analyze_portfolio_file(load_path())

    assert analysis.total_value_usd > 0
    assert len(analysis.positions) == 6
    assert sum(position.allocation_pct for position in analysis.positions) == 100.0


def test_sample_portfolio_triggers_transparent_findings() -> None:
    analysis = analyze_portfolio_file(load_path())
    rule_ids = {finding.rule_id for finding in analysis.findings}

    assert "LOW_STABLECOIN_BUFFER" in rule_ids
    assert analysis.risk_score > 0


def test_portfolio_loader_normalizes_symbols() -> None:
    portfolio = load_portfolio(load_path())

    assert all(holding.symbol == holding.symbol.upper() for holding in portfolio.holdings)


def load_path():
    from pathlib import Path

    return Path("data/sample_portfolio.json")
