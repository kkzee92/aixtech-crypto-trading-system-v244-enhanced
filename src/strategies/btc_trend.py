"""Enhanced multi-factor BTC trend strategy (v244)."""

from typing import Any, Dict
from .base import BaseStrategy


class BTCTrendStrategy(BaseStrategy):
    """Multi-horizon trend + momentum + regime strategy for Bitcoin."""

    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        close = market_snapshot.get("close", 0)
        ema20 = market_snapshot.get("ema20", close)
        ema50 = market_snapshot.get("ema50", close)
        ema200 = market_snapshot.get("ema200", close)
        rsi = market_snapshot.get("rsi", 50)
        atr = market_snapshot.get("atr", close * 0.02)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)  # vs average
        anomaly_score = market_snapshot.get("anomaly_score", 0.0)
        regime = market_snapshot.get("regime", "unknown")  # trending / ranging

        # Anomaly veto
        if anomaly_score > 0.75:
            return {
                "action": "hold",
                "confidence": 0.9,
                "size_hint": 0.0,
                "rationale": "High anomaly score detected — standing aside",
                "metadata": {"asset_class": "BTC", "style": "multi-factor", "anomaly": True},
            }

        # Multi-horizon trend alignment
        bullish_align = close > ema20 > ema50 > ema200
        bearish_align = close < ema20 < ema50 < ema200

        # Momentum and volume confirmation
        momentum_ok = (rsi > 45 and rsi < 75) if bullish_align else (rsi < 55 and rsi > 25)
        volume_ok = volume_ratio > 0.8

        if regime == "trending" and bullish_align and momentum_ok and volume_ok:
            action = "buy"
            confidence = min(0.85, 0.55 + (volume_ratio - 1) * 0.1 + (0.7 - abs(rsi - 60) / 100))
            size_hint = min(0.03, 0.015 + (atr / close) * 0.5)  # adaptive to volatility
            rationale = "Multi-horizon EMA alignment (20>50>200) + momentum + volume confirmation in trending regime"
        elif regime == "trending" and bearish_align and momentum_ok and volume_ok:
            action = "sell"
            confidence = min(0.80, 0.50 + (volume_ratio - 1) * 0.1)
            size_hint = min(0.03, 0.015 + (atr / close) * 0.5)
            rationale = "Multi-horizon EMA alignment (20<50<200) + momentum + volume confirmation in trending regime"
        else:
            action = "hold"
            confidence = 0.25
            size_hint = 0.0
            rationale = f"No clear multi-factor alignment (regime={regime}, RSI={rsi:.1f})"

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": round(size_hint, 4),
            "rationale": rationale,
            "metadata": {
                "asset_class": "BTC",
                "style": "multi-factor-trend",
                "regime": regime,
                "anomaly_score": anomaly_score,
                "indicators": {"ema_align": bullish_align or bearish_align, "rsi": rsi, "volume_ratio": volume_ratio},
            },
        }
