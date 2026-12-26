# System Architecture (v244)

## High-Level Flow

1. **Data Ingestion Layer**  
   WebSocket primary + REST fallback. Pre-filters for basic anomalies (gaps, extreme volume).

2. **Multi-Agent Analysis Layer**  
   Specialist agents (optional LLM or rule-based) receive only redacted snapshots. Produce research notes or candidate signals.

3. **Strategy Modules (per Asset Class)**  
   Pure or lightly assisted multi-factor logic: multi-horizon EMA, RSI, ATR, volume/OBV proxy, regime, relative strength. Emit structured signals.

4. **Deterministic Risk Gate**  
   Hard-coded checks for size, heat, drawdown, anomaly score, volatility, liquidity. Cannot be overridden by agents.

5. **Paper Execution Engine**  
   Simulated fills with slippage models. No real orders in this framework.

6. **Audit + State + Monitoring**  
   Immutable chained logs, portfolio state reconciliation, multi-level kill switches, alerting.

## Design Principles

- Security and risk enforcement in pure code.
- Asset-class specialization for better risk/reward profiles.
- Observability and recoverability first.
- Educational modular design that can be extended carefully.

See `security-architecture.md` and `strategies-per-asset-class.md` for deeper details.
