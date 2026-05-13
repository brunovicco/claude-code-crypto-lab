"""FastAPI application for the educational crypto portfolio lab."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.responses import PlainTextResponse

from crypto_claude_lab.io import load_portfolio
from crypto_claude_lab.models import PortfolioAnalysis, PortfolioSnapshot
from crypto_claude_lab.policy import load_asset_policy
from crypto_claude_lab.report import render_markdown_report
from crypto_claude_lab.service import analyze_snapshot

app = FastAPI(
    title="Claude Code Crypto Lab",
    version="0.1.0",
    description="Educational crypto portfolio analysis API for Claude Code demos.",
)


def _extract_error_detail(exc: Exception) -> str:
    """Return a clean error detail message from domain exceptions."""
    if exc.args and isinstance(exc.args[0], str):
        return exc.args[0]
    return str(exc)


def _build_bad_request_detail(exc: Exception) -> dict[str, object]:
    """Build an API-friendly validation payload for invalid portfolio content."""
    return {
        "error": _extract_error_detail(exc),
        "supported_symbols": sorted(load_asset_policy().keys()),
    }


@app.get("/health")
def health() -> dict[str, str]:
    """Return service health."""
    return {"status": "ok"}


@app.get("/portfolio/sample", response_model=PortfolioSnapshot)
def sample_portfolio() -> PortfolioSnapshot:
    """Return the bundled sample portfolio."""
    return load_portfolio(path=__import__("pathlib").Path("data/sample_portfolio.json"))


@app.post("/portfolio/analyze", response_model=PortfolioAnalysis)
def analyze(portfolio: PortfolioSnapshot) -> PortfolioAnalysis:
    """Analyze an input portfolio snapshot."""
    try:
        return analyze_snapshot(portfolio)
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=_build_bad_request_detail(exc)) from exc


@app.post("/portfolio/report", response_class=PlainTextResponse)
def report(portfolio: PortfolioSnapshot) -> str:
    """Return a Markdown report for an input portfolio snapshot."""
    try:
        return render_markdown_report(analyze_snapshot(portfolio))
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=_build_bad_request_detail(exc)) from exc
