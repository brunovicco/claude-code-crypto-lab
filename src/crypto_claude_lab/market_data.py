"""Deterministic market data provider for the demo project."""

from __future__ import annotations

from dataclasses import dataclass

from crypto_claude_lab.models import PricePoint

STATIC_PRICES_USD: dict[str, float] = {
    "BTC": 103_500.00,
    "ETH": 3_850.00,
    "SOL": 172.50,
    "LINK": 18.20,
    "UNI": 9.15,
    "USDC": 1.00,
    "DOGE": 0.18,
}


@dataclass(frozen=True)
class MarketDataClient:
    """Static market data client.

    This intentionally avoids live exchange calls so tests remain deterministic and no API
    keys are required.
    """

    prices: dict[str, float]

    @classmethod
    def with_static_prices(cls) -> MarketDataClient:
        """Create a client backed by deterministic sample prices."""
        return cls(prices=STATIC_PRICES_USD.copy())

    def get_price(self, symbol: str) -> PricePoint:
        """Return a static price for a symbol.

        Raises:
            KeyError: If the symbol is not supported by the static dataset.
        """
        normalized = symbol.upper().strip()
        if normalized not in self.prices:
            raise KeyError(f"Unsupported asset symbol: {normalized}")
        return PricePoint(symbol=normalized, price_usd=self.prices[normalized])
