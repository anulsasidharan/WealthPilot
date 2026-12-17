# Security and Privacy

Sources: §14 (release blocker), §4.1, §12, §15, §20. Requirements: [PRD.md](PRD.md) NFR-5..11, 17, 19, 20.

## Assets
Financial records, income, balances, uploaded tax slips, corporate details, DOB, scenario history, AI chat transcripts, rule data integrity (a tampered rule silently harms every user).

## Threat model (STRIDE-oriented, > ASSUMPTION: the statement lists controls, not threats)
| Threat | Example | Mitigation |
|---|---|---|
| Broken object-level auth | User A reads B's income by ID | Ownership check in repository layer; cross-tenant tests (NFR-7) |
| Account takeover | Credential stuffing | IdP with MFA, secure recovery, rate limits (NFR-6, NFR-9) |
| Data breach | DB/backup/object leak | Encryption at rest, private buckets, least privilege, minimal PII (NFR-5, NFR-10) |
| Malicious upload | Malware or parser exploit in PDF | Type/size limits, malware scan, isolated parsing, private storage (NFR-19) |
| Rule tampering | Edit of approved rule | Approved rules immutable; changes by reviewed PR; `last_verified_at` + reviewer recorded |
| Audit tampering | Deleting traces | Append-only audit; no UPDATE/DELETE grants (NFR-8) |
| Replay/duplication | Double-submit of records | Idempotency keys (§12) |
| Supply chain | Vulnerable dependency | Dependency scanning, lockfiles (NFR-17) |
| PII in logs/traces | Amounts in AI traces | Redaction; no PII in logs |

## Controls
- **Authn:** established IdP, MFA required (§9, §14). > ASSUMPTION: short-lived JWTs verified by signature, issuer, audience.
- **Authz:** object-level on every route; least-privilege DB roles; no shared admin path to user data without audit.
- **Data minimization:** never collect SIN, bank credentials, full account numbers (§4.1, §14). Future bank connections are token-based, never passwords (§15).
- **Secrets:** secrets manager, `.env` ignored, `.env.example` only; secret scanning in CI (NFR-17).
- **Transport/storage:** TLS everywhere; encryption at rest; private object storage.
- **Retention and deletion:** export + delete workflows (FR-28). Retention periods: open question.
- **Backups:** automated; restore tested before release (NFR-14).
- **Privacy law:** legal review of PIPEDA and provincial laws, anti-spam, consumer protection, payments (§14).
- **Consent:** no training on customer data without explicit informed consent (NFR-11); document purpose for each external connection (NFR-20).
- **Regulatory:** no personalized investment recommendations, portfolio management, referrals or execution before specialist advice (§14).

## OWASP Top 10 (2021) mapping
A01 broken access control (ownership tests) · A02 crypto failures (TLS, at-rest) · A03 injection (parameterized SQLAlchemy, Pydantic validation) · A04 insecure design (this model) · A05 misconfiguration (hardened containers, CORS allowlist) · A06 vulnerable components (scanning) · A07 auth failures (IdP + MFA) · A08 integrity (signed CI artifacts, immutable rules) · A09 logging failures (audit + alerting) · A10 SSRF (allowlist of official source domains for ingestion; no user-supplied fetch URLs).

## OWASP Top 10 for LLM Applications (2025)
| Risk | Mitigation here |
|---|---|
| LLM01 Prompt injection | Retrieved docs and uploads treated as untrusted data; tool arguments schema-validated; no tool can write or move money |
| LLM02 Sensitive info disclosure | Only the user's own approved data in context; PII redaction in traces; provider with no-training terms |
| LLM03 Supply chain | Pin model/provider versions, vet embedding/rerank models |
| LLM04 Data/model poisoning | Ingest only allowlisted official sources; provenance metadata on chunks |
| LLM05 Improper output handling | Render model text as plain/escaped markdown; numbers come from engine fields, not model prose |
| LLM06 Excessive agency | Read-only tools plus calculation APIs; no execution of financial actions (§4.12) |
| LLM07 System prompt leakage | No secrets in prompts |
| LLM08 Vector/embedding weaknesses | Metadata filtering by jurisdiction/year; per-tenant data never embedded into the shared official-source collection |
| LLM09 Misinformation | Grounding, citations, refusal without evidence (NFR-12); evals in [TESTING.md](TESTING.md) |
| LLM10 Unbounded consumption | Per-user rate limits and token budgets |

## Open questions
Data-residency requirement for the LLM provider (hosting is ca-central-1; OpenAI residency to verify, ADR-0009), Keycloak operations ownership (ADR-0007), incident-response owner, pen-test cadence.
