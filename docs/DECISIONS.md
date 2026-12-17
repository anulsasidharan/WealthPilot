# Decision Log (ADRs)

Format: context -> decision -> consequences. Status: Accepted (stated in problem statement), Proposed (assumed), Open (needs user).

## ADR-0001 Tax engine before AI - Accepted (§21.1, §24)
Context: LLMs hallucinate rates and cannot be audited. Decision: deterministic engine first; AI only explains and calls engine APIs. Consequences: first milestone has no chatbot; AI work waits for Phase 7; AI evals must prove no self-calculation.

## ADR-0002 Decimal for all money - Accepted (§6)
Decision: Python `Decimal` built from strings; rounding centralized in `common/money.py`. Consequences: API serializes money as strings; no float in engine (lint-enforced).

## ADR-0003 Versioned rules as data, not code - Accepted (§4.6, §5)
Decision: rules stored by jurisdiction + tax year with source URL, verification date, reviewer, status. Consequences: reproducible history; adding a year is a data change plus tests; every number needs verification (no values from memory).

## ADR-0004 Modular monolith, monorepo - Accepted (§9, §19)
Decision: FastAPI monolith with module boundaries; pure engine packages. Consequences: simple ops; strict module boundaries needed to allow later extraction. No Kubernetes/microservices until justified.

## ADR-0005 Ontario first, national-ready - Accepted (§21.2)
Consequences: jurisdiction is a parameter everywhere; no Ontario special-casing outside `provinces/ontario`.

## ADR-0006 Manual data first; no bank connections or execution in MVP - Accepted (§21.3-4, §15)
Consequences: CSV/manual/upload only; integrations deferred until consent, coverage and terms confirmed.

## ADR-0007 Identity provider: Keycloak (self-hosted) - Accepted 2026-12-16 (§9 "established IdP; MFA")
Context: need MFA, secure recovery, a Canadian data-residency posture and low per-user cost (NFR-6, NFR-7, NFR-14). Options weighed: Auth0, Clerk, AWS Cognito, Keycloak.
Decision: Keycloak, self-hosted in our AWS account (ADR-0008). The API verifies short-lived JWTs by signature (JWKS), issuer and audience; no credentials are stored in our DB (`users.idp_subject` only). MFA (TOTP/WebAuthn) is enforced by a Keycloak required-action/browser-flow policy.
Consequences: full control over user data location and no per-MAU fees. We own operations: upgrades, patching, HA, backups of the Keycloak database, and the account-recovery flow. Add Keycloak to the compose stack and Terraform plan, and to the backup/restore test (P16-4). Auth code (P3-2) depends only on standard OIDC/JWKS, so a later switch to a managed IdP stays cheap. Recommended alternative was AWS Cognito (less ops); revisit if the operating burden proves too high.

## ADR-0008 Cloud / deployment target: AWS, ca-central-1 - Accepted 2026-12-16 (§9 "managed cloud")
Context: Docker locally; PIPEDA comfort favours a Canadian region (> ASSUMPTION, see SECURITY.md open questions).
Decision: AWS, primary region `ca-central-1`. Managed services where available (RDS PostgreSQL, ElastiCache Redis, S3 with SSE and private buckets, Secrets Manager); containers for the API, web, Keycloak and Qdrant. Infrastructure as code with Terraform, deferred to P16-6 (§9).
Consequences: encryption at rest and private storage map directly to NFR-5/NFR-19. Container orchestration choice (ECS Fargate vs EC2) is deferred to P16-6; no Kubernetes (NFR-18). Do not use cross-region replication or backups outside Canada without a new decision.

## ADR-0009 LLM provider and embeddings: OpenAI behind a provider abstraction - Accepted 2026-12-16 (§9 "provider abstraction")
Context: criteria are privacy (no training on customer data, NFR-11), quality, cost and data residency.
Decision: OpenAI is the first provider for chat and embeddings, used only through a thin internal interface (`LLMProvider`, `Embedder`) with a fake provider for offline tests (P14-1). No other module imports the vendor SDK.
Consequences: prompts and retrieved chunks leave the AWS boundary, so the privacy notice and consent flow must disclose OpenAI as a processor (NFR-20). Before launch, verify and record: API data-usage/no-training terms, retention (and zero-retention eligibility), and whether Canadian data residency is available; if residency is required and unavailable, switch via the abstraction (Bedrock is the fallback). Only the user's own approved data may enter prompts, with PII redaction in traces (SECURITY.md LLM02). Embeddings model change forces a Qdrant re-index, so pin model versions (LLM03).

## ADR-0010 Corporate and personal cash are never merged without deferral labelling - Accepted (§21.6)
Consequences: comparison outputs separate personal cash, corporate retained cash, and future tax on distribution.

## ADR-0011 Provenance on every figure - Accepted (§21.7, §4.11)
Consequences: `provenance` field (actual/imported/estimated) in data model and UI.

## ADR-0012 Tooling choices (uv, pnpm, pytest, Hypothesis, ruff, mypy, Vitest, Playwright) - Proposed
Rationale: matches stated stack and the property/boundary testing in §6. Statement does not name tools.

## ADR-0013 PDF as primary report format; English only - Proposed
Statement says "downloadable report" without format or language. Revisit with user.
