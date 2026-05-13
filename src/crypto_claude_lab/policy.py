"""Load static asset policy metadata."""

from __future__ import annotations

import json
from pathlib import Path

from crypto_claude_lab.models import AssetPolicy

DEFAULT_POLICY_PATH = Path("data/asset_policy.json")


def load_asset_policy(path: Path = DEFAULT_POLICY_PATH) -> dict[str, AssetPolicy]:
    """Load asset policy data from JSON and return it indexed by symbol."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    policies = [AssetPolicy.model_validate(item) for item in payload["assets"]]
    return {policy.symbol: policy for policy in policies}
