# aixtech-crypto-trading-system-v244-enhanced

**v244 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v244

- **Multi-factor strategies**: Combines trend (multi-horizon EMA), momentum (RSI proxy), volatility (ATR), volume confirmation (OBV-style), and regime detection (trending vs ranging).
- **Adaptive thresholds**: Dynamic confidence and size hints based on market regime and volatility.
- **Advanced anomaly detection**: Flags unusual volume, price gaps, funding extremes, or order-flow deviations before signal generation.
- **Strengthened zero-trust architecture**: Agents receive only redacted snapshots; no raw keys; deterministic risk gates; immutable audit logs with correlation IDs; kill switches at multiple layers.
- **Asset-class specialization**: Distinct logic and risk parameters for BTC (lower risk, wider ATR stops), ETH (funding awareness), Alts (relative strength + liquidity filters), DeFi (on-chain narrative + higher risk controls).
- **Builds on**: secure-crypto-trading-system-v2, prior aixtech v243 series, and patterns from zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter)
        ↓
Multi-Agent Analysis Layer (specialists — redacted context only)
        ↓
Multi-Factor Strategy Modules (per asset class)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly score)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced)

| Asset Class          | Primary Style                          | Key Indicators                     | Risk Profile |
|----------------------|----------------------------------------|------------------------------------|--------------|
| BTC                  | Multi-horizon trend + regime filter    | EMA 20/50/200, RSI, ATR, Volume    | Lower        |
| ETH                  | Trend + funding rate + relative strength| EMA, RSI, Funding, ETH/BTC         | Medium       |
| Major Alts           | Momentum + relative strength ranking   | RSI, Volume, Correlation to BTC    | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| ATR, Volume surge, Spread check    | Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding           | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy, Volume, Regime          | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
