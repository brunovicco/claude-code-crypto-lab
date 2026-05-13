from fastapi.testclient import TestClient

from crypto_claude_lab.api import app
from crypto_claude_lab.io import load_portfolio

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_analyze_endpoint() -> None:
    portfolio = load_portfolio(__import__("pathlib").Path("data/sample_portfolio.json"))
    response = client.post("/portfolio/analyze", json=portfolio.model_dump())

    assert response.status_code == 200
    payload = response.json()
    assert payload["risk_score"] >= 0
    assert payload["positions"]


def test_analyze_endpoint_returns_400_for_unsupported_asset() -> None:
    payload = {
        "investor_alias": "educational-user",
        "base_currency": "USD",
        "holdings": [{"symbol": "STRING", "quantity": 1}],
    }

    response = client.post("/portfolio/analyze", json=payload)

    assert response.status_code == 400
    detail = response.json()["detail"]
    assert detail["error"] == "Missing policy metadata for asset: STRING"
    assert detail["supported_symbols"] == ["BTC", "DOGE", "ETH", "LINK", "SOL", "UNI", "USDC"]


def test_report_endpoint_returns_400_for_unsupported_asset() -> None:
    payload = {
        "investor_alias": "educational-user",
        "base_currency": "USD",
        "holdings": [{"symbol": "STRING", "quantity": 1}],
    }

    response = client.post("/portfolio/report", json=payload)

    assert response.status_code == 400
    detail = response.json()["detail"]
    assert detail["error"] == "Missing policy metadata for asset: STRING"
    assert detail["supported_symbols"] == ["BTC", "DOGE", "ETH", "LINK", "SOL", "UNI", "USDC"]
