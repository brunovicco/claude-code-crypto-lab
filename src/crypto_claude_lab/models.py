"""Domain models for educational crypto portfolio analysis."""

from __future__ import annotations

from enum import StrEnum
from typing import Annotated

from pydantic import BaseModel, Field, field_validator

PositiveFloat = Annotated[float, Field(gt=0)]
NonNegativeFloat = Annotated[float, Field(ge=0)]


class AssetCategory(StrEnum):
    """High-level category used for simplified risk rules."""

    BLUE_CHIP = "blue_chip"
    LAYER_1 = "layer_1"
    DEFI = "defi"
    ORACLE = "oracle"
    STABLECOIN = "stablecoin"
    MEME = "meme"
    OTHER = "other"


class RiskLevel(StrEnum):
    """Educational risk bands used by the demo project."""

    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"
    VERY_HIGH = "very_high"


class AssetPolicy(BaseModel):
    """Static policy metadata for a crypto asset."""

    symbol: str = Field(min_length=2, max_length=12)
    name: str = Field(min_length=1)
    category: AssetCategory
    volatility_score: Annotated[int, Field(ge=1, le=5)]
    notes: str = ""

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        """Normalize asset symbols to uppercase."""
        return value.upper().strip()


class Holding(BaseModel):
    """A single holding in the sample portfolio."""

    symbol: str = Field(min_length=2, max_length=12)
    quantity: PositiveFloat
    average_cost_usd: NonNegativeFloat | None = None

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        """Normalize asset symbols to uppercase."""
        return value.upper().strip()


class PortfolioSnapshot(BaseModel):
    """Portfolio input received by the CLI or API."""

    investor_alias: str = Field(default="educational-user", min_length=1)
    base_currency: str = Field(default="USD", pattern="^[A-Z]{3}$")
    holdings: list[Holding] = Field(min_length=1)


class PricePoint(BaseModel):
    """Static price point used by the deterministic demo."""

    symbol: str
    price_usd: PositiveFloat

    @field_validator("symbol")
    @classmethod
    def normalize_symbol(cls, value: str) -> str:
        """Normalize asset symbols to uppercase."""
        return value.upper().strip()


class PortfolioPosition(BaseModel):
    """Calculated position with value and allocation."""

    symbol: str
    quantity: PositiveFloat
    price_usd: PositiveFloat
    value_usd: PositiveFloat
    allocation_pct: Annotated[float, Field(ge=0, le=100)]
    category: AssetCategory
    volatility_score: Annotated[int, Field(ge=1, le=5)]


class RiskFinding(BaseModel):
    """A transparent risk finding triggered by a rule."""

    rule_id: str
    title: str
    severity: RiskLevel
    message: str
    score_impact: Annotated[int, Field(ge=0, le=100)]


class PortfolioAnalysis(BaseModel):
    """Complete analysis output."""

    investor_alias: str
    base_currency: str
    total_value_usd: PositiveFloat
    positions: list[PortfolioPosition]
    findings: list[RiskFinding]
    risk_score: Annotated[int, Field(ge=0, le=100)]
    risk_level: RiskLevel
    disclaimer: str
