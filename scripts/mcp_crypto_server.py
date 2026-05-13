"""Local MCP server exposing read-only crypto lab tools to Claude Code.

Run through Claude Code using `.mcp.json`, or manually:

    PYTHONPATH=src python scripts/mcp_crypto_server.py
"""

from __future__ import annotations

import json
from pathlib import Path

from crypto_claude_lab.io import load_portfolio
from crypto_claude_lab.service import analyze_portfolio_file

try:
    from mcp.server.fastmcp import FastMCP
except ImportError as exc:  # pragma: no cover - optional dependency guard
    raise SystemExit(
        "The optional 'mcp' dependency is required. Install with: pip install -e '.[mcp]'"
    ) from exc

mcp = FastMCP("crypto-lab")


@mcp.tool()
def list_supported_assets() -> list[str]:
    """List asset symbols supported by the educational policy file."""
    payload = json.loads(Path("data/asset_policy.json").read_text(encoding="utf-8"))
    return [asset["symbol"] for asset in payload["assets"]]


@mcp.tool()
def get_asset_policy(symbol: str) -> dict[str, str | int]:
    """Return static policy metadata for an asset symbol."""
    payload = json.loads(Path("data/asset_policy.json").read_text(encoding="utf-8"))
    normalized = symbol.upper().strip()
    for asset in payload["assets"]:
        if asset["symbol"] == normalized:
            return asset
    raise ValueError(f"Unsupported asset symbol: {normalized}")


@mcp.tool()
def list_risk_rules() -> list[dict[str, str]]:
    """List simplified risk rules implemented in the codebase."""
    return [
        {
            "rule_id": "CONCENTRATION_SINGLE_ASSET",
            "description": "Flags a position that represents at least 50% of portfolio value.",
        },
        {
            "rule_id": "LOW_STABLECOIN_BUFFER",
            "description": "Flags stablecoin allocation below 5%.",
        },
        {
            "rule_id": "HIGH_VOLATILITY_EXPOSURE",
            "description": "Flags allocation of at least 35% to assets with volatility score 4 or 5.",
        },
        {
            "rule_id": "SPECULATIVE_BUCKET_EXPOSURE",
            "description": "Flags DeFi + meme allocation of at least 20%.",
        },
    ]


@mcp.tool()
def analyze_sample_portfolio() -> dict[str, object]:
    """Analyze the bundled sample portfolio and return a compact summary."""
    portfolio = load_portfolio(Path("data/sample_portfolio.json"))
    analysis = analyze_portfolio_file(Path("data/sample_portfolio.json"))
    return {
        "investor_alias": portfolio.investor_alias,
        "total_value_usd": analysis.total_value_usd,
        "risk_score": analysis.risk_score,
        "risk_level": analysis.risk_level.value,
        "findings": [finding.model_dump() for finding in analysis.findings],
        "disclaimer": analysis.disclaimer,
    }


if __name__ == "__main__":
    mcp.run()
