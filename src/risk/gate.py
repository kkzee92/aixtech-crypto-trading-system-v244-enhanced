"""Deterministic pre-trade risk gate with anomaly and volatility checks (v244)."""

from typing import Any, Dict, List, Tuple


class RiskGate:
    """Hard-coded risk checks that must pass before any paper order is considered."""

    def __init__(self, config: Dict[str, Any] | None = None):
        self.config = config or {
            "max_position_pct": 0.04,       # tightened from 5%
            "max_portfolio_heat": 0.22,
            "max_daily_drawdown": 0.025,
            "min_liquidity_usd": 250_000,
            "max_anomaly_score": 0.70,
            "max_volatility_atr_pct": 0.08,  # reject if ATR too high relative to price
        }

    def evaluate(
        self,
        proposal: Dict[str, Any],
        portfolio_state: Dict[str, Any],
        market_context: Dict[str, Any],
    ) -> Tuple[bool, List[str]]:
        reasons: List[str] = []

        size_hint = proposal.get("size_hint", 0.0)
        if size_hint > self.config["max_position_pct"]:
            reasons.append(f"Position size {size_hint:.2%} exceeds max {self.config['max_position_pct']:.2%}")

        current_heat = portfolio_state.get("current_heat", 0.0)
        if current_heat + size_hint > self.config["max_portfolio_heat"]:
            reasons.append("Would exceed maximum portfolio heat")

        daily_pnl = portfolio_state.get("daily_pnl_pct", 0.0)
        if daily_pnl < -self.config["max_daily_drawdown"]:
            reasons.append("Daily drawdown limit already breached")

        anomaly = market_context.get("anomaly_score", proposal.get("metadata", {}).get("anomaly_score", 0.0))
        if anomaly > self.config["max_anomaly_score"]:
            reasons.append(f"Anomaly score {anomaly:.2f} exceeds threshold")

        atr_pct = market_context.get("atr_pct", 0.0)
        if atr_pct > self.config["max_volatility_atr_pct"]:
            reasons.append("Volatility (ATR) too high for new risk")

        liquidity = market_context.get("liquidity_usd", float("inf"))
        if liquidity < self.config["min_liquidity_usd"]:
            reasons.append("Insufficient liquidity")

        approved = len(reasons) == 0
        return approved, reasons
