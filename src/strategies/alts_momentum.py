"""Enhanced major alts momentum / relative strength strategy (v244)."""

from typing import Any, Dict
from .base import BaseStrategy


class AltsMomentumStrategy(BaseStrategy):
    """Relative strength and momentum for major altcoins."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        rsi = market_snapshot.get("rsi", 50)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        relative_strength = market_snapshot.get("relative_strength_btc", 1.0)
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        liquidity = market_snapshot.get("liquidity_usd", 0)

        if anomaly_score > 0.7 or liquidity < 500_000:
            return {
                "action": "hold",
                "confidence": 0.8,
                "size_hint": 0.0,
                "rationale": "Anomaly or insufficient liquidity for alt",
                "metadata": {"asset_class": "ALTS", "anomaly": True},
            }

        if relative_strength > 1.05 and rsi > 50 and rsi < 75 and volume_ratio > 1.1:
            action = "buy"
            confidence = 0.65
            size_hint = 0.02
            rationale = "Positive relative strength vs BTC + momentum + volume surge"
        elif relative_strength < 0.95 and rsi < 50:
            action = "sell"
            confidence = 0.60
            size_hint = 0.015
            rationale = "Weak relative strength and fading momentum"
        else:
            action = "hold"
            confidence = 0.25
            size_hint = 0.0
            rationale = "No clear relative strength edge"

        return {
            "action": action,
            "confidence": confidence,
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"asset_class": "ALTS", "style": "momentum-rs", "rs": relative_strength},
        }
