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

## ADR-0007 Identity provider - Open (§9 says "established IdP; MFA")
Options: Auth0, Clerk, AWS Cognito, Keycloak. Needs: MFA, Canadian data-residency posture, cost. Decide in P1-5.

## ADR-0008 Cloud / deployment target - Open (§9 "managed cloud")
Docker locally; provider unchosen. > ASSUMPTION: a Canadian region is preferred for PIPEDA comfort. Terraform deferred (§9).

## ADR-0009 LLM provider and embeddings - Open (§9 "provider abstraction")
Criteria: privacy (no training on customer data), quality, cost, data residency. Keep a thin provider interface.

## ADR-0010 Corporate and personal cash are never merged without deferral labelling - Accepted (§21.6)
Consequences: comparison outputs separate personal cash, corporate retained cash, and future tax on distribution.

## ADR-0011 Provenance on every figure - Accepted (§21.7, §4.11)
Consequences: `provenance` field (actual/imported/estimated) in data model and UI.

## ADR-0012 Tooling choices (uv, pnpm, pytest, Hypothesis, ruff, mypy, Vitest, Playwright) - Proposed
Rationale: matches stated stack and the property/boundary testing in §6. Statement does not name tools.

## ADR-0013 PDF as primary report format; English only - Proposed
Statement says "downloadable report" without format or language. Revisit with user.
