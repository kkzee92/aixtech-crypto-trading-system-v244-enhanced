# Cyber & Data Security Architecture (v244 Enhanced)

## Threat Model (Expanded)

- API key compromise → unauthorized trading or withdrawals
- Supply-chain / dependency compromise
- Prompt injection or AI-agent tool misuse (if LLMs are involved)
- Network interception (MITM)
- Insider or misconfiguration leading to excessive permissions
- Loss of audit trail integrity or log tampering
- Anomalous market data injection or flash-crash style events
- Excessive position concentration due to correlated signals

## Zero-Trust Controls

### Key Management & Custody
- Never hardcode keys. Environment variables or external secrets manager only.
- Strict trade-only permissions (no withdrawal, no transfer, no margin increase).
- Key rotation policy (90 days or on suspicion).
- Patterns inspired by Trusted Execution Environments (Intel TDX / AMD SEV-SNP): signing material never leaves an enclave; remote attestation for authorization.
- Hardware security modules (HSM) or cloud KMS recommended for any elevated research.

### AI-Agent Harness Patterns
- Specialist agents receive only redacted, normalized market snapshots and high-level portfolio summaries.
- No raw API keys, private keys, or full order history in agent context.
- Tool calls from agents are validated and rate-limited.
- Deterministic pure-code modules (risk gate, execution) cannot be overridden by agents.

### Network & Transport
- TLS 1.3 exclusively.
- Certificate pinning for exchange endpoints.
- IP allowlisting on all API keys.
- Outbound firewall restricting destinations to known endpoints.

### Access Control & Least Privilege
- Principle of least privilege for every agent, service, and process.
- Internal mTLS or short-lived tokens for service-to-service communication.
- Separate roles for research agents vs. execution engine.

### Data Protection & Audit
- Encryption at rest (AES-256-GCM) for sensitive state.
- Immutable, append-only audit logs with correlation/request IDs, HMAC chaining, or digital signatures.
- Minimize retention of sensitive data.
- Structured logging with redaction of any potential secrets.

### Runtime Protections & Anomaly Detection
- Circuit breakers on all external calls.
- Rate-limit awareness and exponential backoff.
- Multi-level kill switches (strategy, account, global).
- Advanced anomaly detection: unusual volume spikes, price gaps, funding rate extremes, order-flow deviations, API usage anomalies.
- Volatility and correlation monitoring integrated into risk gates.

### Development & Supply Chain
- Dependency pinning (requirements.txt / lock files).
- Regular vulnerability scanning (Dependabot, pip-audit, etc.).
- Signed commits and protected branches.
- Secret scanning in CI pipelines.
- No secrets in logs, traces, or exception messages.

### Operational Security
- Incident response plan including immediate key revocation and position flattening.
- Monitoring and alerting on authentication failures, unusual volume, error rates, and anomaly scores.
- Regular security reviews for any research environment.

## Audit Logging Requirements

Every signal, risk-gate evaluation, order attempt, fill, and anomaly event must include:
- UTC timestamp
- Correlation / request ID
- Inputs (redacted)
- Decision, confidence, rationale
- Outcome and any rejection reasons

Logs must support full forensic reconstruction of any session.
