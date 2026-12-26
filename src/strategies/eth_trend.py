"""Enhanced multi-factor ETH strategy with funding awareness (v244)."""

from typing import Any, Dict
from .base import BaseStrategy


class ETHTrendStrategy(BaseStrategy):
    """Multi-horizon trend for ETH with funding rate and relative strength."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        rsi = market_snapshot.get("rsi", 50)
        funding = market_snapshot.get("funding_rate", 0.0)
        eth_btc_rs = market_snapshot.get("eth_btc_relative", 1.0)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        regime = market_snapshot.get("regime", "unknown")

        if anomaly_score > 0.75:
            return {
                "action": "hold",
                "confidence": 0.85,
                "size_hint": 0.0,
                "rationale": "High anomaly — standing aside on ETH",
                "metadata": {"asset_class": "ETH", "anomaly": True},
            }

        bullish = close > ema20 > ema50 and rsi > 40 and rsi < 70
        bearish = close < ema20 < ema50 and rsi < 60 and rsi > 30

        # Funding filter: avoid extreme positive funding for longs
        funding_ok_long = funding < 0.0005
        funding_ok_short = funding > -0.0005

        if regime == "trending" and bullish and funding_ok_long and eth_btc_rs > 0.95:
            action = "buy"
            confidence = 0.72
            size_hint = 0.025
            rationale = "Multi-horizon trend + neutral/negative funding + relative strength vs BTC"
        elif regime == "trending" and bearish and funding_ok_short:
            action = "sell"
            confidence = 0.68
            size_hint = 0.025
            rationale = "Multi-horizon downtrend with acceptable funding"
        else:
            action = "hold"
            confidence = 0.3
            size_hint = 0.0
            rationale = "No clear ETH multi-factor setup"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"asset_class": "ETH", "style": "multi-factor", "funding": funding, "regime": regime},
        }
