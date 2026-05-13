"""Input/output helpers for portfolio data."""

from __future__ import annotations

import json
from pathlib import Path

from crypto_claude_lab.models import PortfolioSnapshot


def load_portfolio(path: Path) -> PortfolioSnapshot:
    """Load a portfolio snapshot from JSON."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    return PortfolioSnapshot.model_validate(payload)
