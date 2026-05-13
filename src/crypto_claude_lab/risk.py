"""Transparent educational portfolio risk rules."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

from crypto_claude_lab.market_data import MarketDataClient
from crypto_claude_lab.models import (
    AssetCategory,
    AssetPolicy,
    PortfolioAnalysis,
    PortfolioPosition,
    PortfolioSnapshot,
    RiskFinding,
    RiskLevel,
)

DISCLAIMER = (
    "Educational analysis only. This is not financial advice, not a recommendation, "
    "and not a promise of returns. Cryptoassets are volatile and can lead to total loss."
)


def analyze_portfolio(
    portfolio: PortfolioSnapshot,
    market_data: MarketDataClient,
    asset_policy: dict[str, AssetPolicy],
) -> PortfolioAnalysis:
    """Analyze a crypto portfolio using deterministic prices and transparent rules."""
    positions = _build_positions(portfolio, market_data, asset_policy)
    findings = list(_evaluate_risk_rules(positions))
    risk_score = min(100, sum(finding.score_impact for finding in findings))
    risk_level = _risk_level_from_score(risk_score)
    total_value_usd = sum(position.value_usd for position in positions)

    return PortfolioAnalysis(
        investor_alias=portfolio.investor_alias,
        base_currency=portfolio.base_currency,
        total_value_usd=round(total_value_usd, 2),
        positions=positions,
        findings=findings,
        risk_score=risk_score,
        risk_level=risk_level,
        disclaimer=DISCLAIMER,
    )


def _build_positions(
    portfolio: PortfolioSnapshot,
    market_data: MarketDataClient,
    asset_policy: dict[str, AssetPolicy],
) -> list[PortfolioPosition]:
    values: list[tuple[str, float, float, float, AssetPolicy]] = []

    for holding in portfolio.holdings:
        if holding.symbol not in asset_policy:
            raise KeyError(f"Missing policy metadata for asset: {holding.symbol}")
        price = market_data.get_price(holding.symbol)
        value_usd = holding.quantity * price.price_usd
        values.append(
            (
                holding.symbol,
                holding.quantity,
                price.price_usd,
                value_usd,
                asset_policy[holding.symbol],
            )
        )

    total_value = sum(item[3] for item in values)
    if total_value <= 0:
        raise ValueError("Portfolio total value must be greater than zero")

    return [
        PortfolioPosition(
            symbol=symbol,
            quantity=quantity,
            price_usd=round(price_usd, 8),
            value_usd=round(value_usd, 2),
            allocation_pct=round(value_usd/total_value * 100, 2),
            category=policy.category,
            volatility_score=policy.volatility_score,
        )
        for symbol, quantity, price_usd, value_usd, policy in values
    ]


def _evaluate_risk_rules(positions: Iterable[PortfolioPosition]) -> Iterable[RiskFinding]:
    position_list = list(positions)
    allocation_by_category: dict[AssetCategory, float] = defaultdict(float)

    for position in position_list:
        allocation_by_category[position.category] += position.allocation_pct

    max_position = max(position_list, key=lambda position: position.allocation_pct)
    if max_position.allocation_pct >= 50:
        yield RiskFinding(
            rule_id="CONCENTRATION_SINGLE_ASSET",
            title="High concentration in one asset",
            severity=RiskLevel.HIGH,
            message=(
                f"{max_position.symbol} represents {max_position.allocation_pct:.2f}% "
                "of the portfolio. Concentration can increase drawdown risk."
            ),
            score_impact=30,
        )

    if allocation_by_category[AssetCategory.STABLECOIN] < 5:
        yield RiskFinding(
            rule_id="LOW_STABLECOIN_BUFFER",
            title="Low stablecoin buffer",
            severity=RiskLevel.MODERATE,
            message="Stablecoin allocation is below 5%, which may reduce liquidity flexibility.",
            score_impact=10,
        )

    high_volatility_allocation = sum(
        position.allocation_pct for position in position_list if position.volatility_score >= 4
    )
    if high_volatility_allocation >= 35:
        yield RiskFinding(
            rule_id="HIGH_VOLATILITY_EXPOSURE",
            title="High exposure to volatile assets",
            severity=RiskLevel.HIGH,
            message=(
                f"Assets with volatility score 4 or 5 represent "
                f"{high_volatility_allocation:.2f}% of the portfolio."
            ),
            score_impact=25,
        )

    speculative_allocation = (
        allocation_by_category[AssetCategory.MEME] + allocation_by_category[AssetCategory.DEFI]
    )
    if speculative_allocation >= 20:
        yield RiskFinding(
            rule_id="SPECULATIVE_BUCKET_EXPOSURE",
            title="Speculative bucket exposure",
            severity=RiskLevel.MODERATE,
            message=(
                f"DeFi and meme assets represent {speculative_allocation:.2f}% of the portfolio. "
                "This bucket is treated as speculative in this demo."
            ),
            score_impact=15,
        )


def _risk_level_from_score(score: int) -> RiskLevel:
    if score < 20:
        return RiskLevel.LOW
    if score < 45:
        return RiskLevel.MODERATE
    if score < 70:
        return RiskLevel.HIGH
    return RiskLevel.VERY_HIGH
