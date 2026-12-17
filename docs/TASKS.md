# WealthPilot Canada — Task Tracker


> Concise checklist for GitHub-visible progress.

> Full spec: `CLAUDE.md` · Problem: `docs/PROBLEM_STATEMENT.md` · PRD: `docs/PRD.md` · Architecture: `docs/ARCHITECTURE.md`


**Branch convention:** `feature/<repo-name>` (one feature branch per sub-task; open the PR against `development`; see `docs/GIT_GITHUB_WORKFLOW_GUIDE.md`)

**Status:** `Pending ❌` · `Completed ✅`

**Traceability:** IDs in parentheses (FR-n, NFR-n) point to `docs/PRD.md`. Phases here are dependency-ordered build units; `docs/ROADMAP.md` phases are delivery milestones.


Sub-tasks in the same phase that do not share files can be open at the same time. Do not stack a branch on another feature branch. Merge the listed predecessor first when a row names one.


---


## Phase 1 — Repo and Runtime Skeleton


> Depends on: nothing. Unblocks: every later phase.

> Merge order: P1-1 first. P1-2, P1-3, P1-4, and P1-5 in parallel after it.


| Task | Branch | Status |
|------|--------|--------|
| P1-1 · Monorepo scaffold: uv and pnpm workspaces, `.gitignore`, `.env.example`, README (NFR-17, NFR-18) | `feature/monorepo-scaffold` | Completed ✅ |
| P1-2 · FastAPI skeleton: settings, JSON structured logging, error envelope, request-id, health route (NFR-9) | `feature/api-skeleton` | Completed ✅ |
| P1-3 · Docker Compose for local PostgreSQL, Redis, and Qdrant (NFR-18) | `feature/docker-compose-local` | Completed ✅ |
| P1-4 · CI pipeline: ruff, mypy, pytest, web lint and test, dependency and secret scanning (NFR-17) | `feature/ci-pipeline` | Completed ✅ |
| P1-5 · Platform ADRs: identity provider, cloud target, LLM vendor (ADR-0007, 0008, 0009) | `feature/adr-platform-decisions` | Completed ✅ |


---


## Phase 2 — Money and Rules Foundation


> Depends on: P1-1. Unblocks: Phases 4, 5, 6, 7, 10, and 14. Parallel with: Phase 3.

> Merge order: P2-1 first. P2-2, P2-4, and P2-5 in parallel after it. P2-3 any time (data only).


| Task | Branch | Status |
|------|--------|--------|
| P2-1 · Money module (`Decimal`, rounding rules) and lint rule banning `float` in engine packages (NFR-2) | `feature/engine-money-decimal` | Completed ✅ |
| P2-2 · Rule schemas and versioned rules registry loader (FR-2, NFR-4) | `feature/rules-registry-core` | Pending ❌ |
| P2-3 · Official source registry data from the §23 URLs (FR-2, FR-24) | `feature/source-registry-data` | Pending ❌ |
| P2-4 · Calculation result, assumption, warning, and source-reference schemas (FR-7) | `feature/engine-result-schemas` | Pending ❌ |
| P2-5 · Tax-year and jurisdiction config with input validation (FR-1, FR-2) | `feature/engine-tax-year-validation` | Pending ❌ |


---


## Phase 3 — Persistence, Identity, and API Contract


> Depends on: P1-2 and P1-3. P3-2 also needs P1-5 (identity provider chosen). P3-5 also needs P2-5. Unblocks: Phases 7, 10, 11, 12, and 15. Parallel with: Phase 2.

> Merge order: P3-1 first. P3-2 after it. P3-3, P3-4, and P3-5 in parallel after P3-2. P3-6 any time.


| Task | Branch | Status |
|------|--------|--------|
| P3-1 · SQLAlchemy base, Alembic, `users` and `financial_profiles` tables (FR-1) | `feature/db-models-alembic` | Pending ❌ |
| P3-2 · Identity provider authentication with MFA and object-ownership dependency (NFR-6, NFR-7) | `feature/auth-ownership` | Pending ❌ |
| P3-3 · Append-only audit log and audit middleware (FR-29, NFR-8) | `feature/audit-log-middleware` | Pending ❌ |
| P3-4 · Redis rate limiting and idempotency keys (NFR-9) | `feature/rate-limit-idempotency` | Pending ❌ |
| P3-5 · Profile endpoints with validation (`POST/GET /profile`) (FR-1) | `feature/api-profile` | Pending ❌ |
| P3-6 · API contract and frontend assumptions docs (`docs/API_SPEC.md` sync) | `feature/api-contract-docs` | Pending ❌ |


---


## Phase 4 — Personal Tax Engine


> Depends on: P2-1, P2-2, and P2-4. Unblocks: Phases 6, 7, and 8. Parallel with: Phases 3, 5, 10, 11, 12, and 14.

> Merge order: P4-1 first (it owns the shared bracket helper). P4-2 after it. P4-3, P4-4, and P4-5 in parallel after P4-2. P4-6 after all of them. P4-7 last.

> Every rule value needs an official URL and verification date before merge (never from memory).


| Task | Branch | Status |
|------|--------|--------|
| P4-1 · Federal bracket calculator and verified 2026 rule data (FR-4, NFR-3) | `feature/engine-federal-brackets` | Pending ❌ |
| P4-2 · Ontario brackets, surtax, and Ontario Health Premium as separate components (FR-4) | `feature/engine-ontario-tax` | Pending ❌ |
| P4-3 · Federal and Ontario non-refundable credits and basic personal amounts (FR-4) | `feature/engine-credits` | Pending ❌ |
| P4-4 · Dividend gross-up and tax credits, eligible vs non-eligible (FR-4) | `feature/engine-dividends` | Pending ❌ |
| P4-5 · Capital gains inclusion by tax year and interest income treatment (FR-4) | `feature/engine-investment-income` | Pending ❌ |
| P4-6 · Personal tax orchestrator: full flow, effective and marginal rates (FR-4, FR-7) | `feature/engine-personal-tax` | Pending ❌ |
| P4-7 · Property tests: monotonicity and arithmetic consistency (NFR-3) | `feature/engine-property-tests` | Pending ❌ |


---


## Phase 5 — Payroll Engine


> Depends on: P2-1, P2-2, and P2-4. Unblocks: Phases 6, 7, and 8. Parallel with: Phases 3, 4, 10, 11, 12, and 14.

> Merge order: P5-1 and P5-2 in parallel. P5-3 after P5-1. P5-4 after P5-1 and P5-2.


| Task | Branch | Status |
|------|--------|--------|
| P5-1 · CPP and CPP2, employee and employer, tested against CRA payroll tables (FR-5) | `feature/engine-cpp` | Pending ❌ |
| P5-2 · EI employee and employer premiums (FR-5) | `feature/engine-ei` | Pending ❌ |
| P5-3 · Self-employed CPP (FR-5, FR-9) | `feature/engine-self-employed-cpp` | Pending ❌ |
| P5-4 · Owner-manager payroll rules and EI-eligibility review flags (FR-5) | `feature/engine-owner-manager-payroll` | Pending ❌ |


---


## Phase 6 — Corporate Tax and PSB Screening


> Depends on: Phases 2 and 5. P6-3 needs P5-4. P6-5 needs P4-4. Unblocks: Phases 7 and 8.

> Merge order: P6-1 and P6-4 in parallel first. P6-2, P6-3, and P6-5 in parallel after P6-1.


| Task | Branch | Status |
|------|--------|--------|
| P6-1 · Corporate tax: general and provincial rates, Small Business Deduction with eligibility-assumption flag (FR-6) | `feature/engine-corporate-tax` | Pending ❌ |
| P6-2 · Passive-income grind and associated-corporation flags (FR-6) | `feature/engine-passive-income` | Pending ❌ |
| P6-3 · Salary expense and employer payroll cost in the corporation (FR-6) | `feature/engine-corporate-payroll-cost` | Pending ❌ |
| P6-4 · PSB risk-screening questionnaire and conservative warnings, never a legal determination (FR-12) | `feature/engine-psb-screening` | Pending ❌ |
| P6-5 · Dividend distribution integration, corporate to personal (FR-6, FR-11) | `feature/engine-dividend-integration` | Pending ❌ |


---


## Phase 7 — Calculation Persistence and Tax API


> Depends on: P3-3, P4-6, P5-2, and P6-1. P7-1 also needs P2-2 and P3-1. Unblocks: Phases 9, 11 (P11-6), and 15.

> Merge order: P7-1 first. P7-2 after it. P7-3 and P7-4 in parallel after P7-2. P7-5 last.


| Task | Branch | Status |
|------|--------|--------|
| P7-1 · `tax_rule_versions` table and registry loader, approved rules immutable (FR-2, NFR-4) | `feature/db-rule-versions` | Pending ❌ |
| P7-2 · `tax_calculations` persistence with inputs snapshot and rule version (FR-33) | `feature/db-tax-calculations` | Pending ❌ |
| P7-3 · Personal tax endpoint `POST /tax/calculate/personal` with result envelope (FR-4, FR-5, FR-7) | `feature/api-tax-personal` | Pending ❌ |
| P7-4 · Corporate tax endpoint `POST /tax/calculate/corporate` (FR-6, FR-7) | `feature/api-tax-corporate` | Pending ❌ |
| P7-5 · Reproducibility tests using archived rule versions (NFR-1, FR-33) | `feature/test-reproducibility` | Pending ❌ |


---


## Phase 8 — Scenario Engine


> Depends on: P4-6, Phase 5, and Phase 6. Unblocks: Phase 9. Parallel with: Phase 7.

> Merge order: P8-1 first (shared assumptions). P8-2, P8-3, P8-4, and P8-5 in parallel after it. P8-6 after P8-3 and P8-5. P8-7 last.


| Task | Branch | Status |
|------|--------|--------|
| P8-1 · Equivalent-assumption normalizer: benefits, vacation, downtime, fees (FR-34) | `feature/scenario-normalizer` | Pending ❌ |
| P8-2 · Scenario A: T4 employee (FR-8) | `feature/scenario-t4` | Pending ❌ |
| P8-3 · Scenario C: incorporated contractor with retained earnings and future distribution tax (FR-10) | `feature/scenario-incorporated` | Pending ❌ |
| P8-4 · Scenario B: sole proprietor (FR-9) | `feature/scenario-sole-proprietor` | Pending ❌ |
| P8-5 · HST as a separate liability, never revenue or profit (FR-19, FR-34) | `feature/scenario-hst` | Pending ❌ |
| P8-6 · Scenario D: salary and dividend mix (FR-11) | `feature/scenario-salary-dividend` | Pending ❌ |
| P8-7 · Comparison aggregator: combined position, deferral, CPP, RRSP room generated (FR-11, FR-34) | `feature/scenario-comparison` | Pending ❌ |


---


## Phase 9 — Scenario API, Golden Cases, and Reports


> Depends on: Phases 7 and 8. P9-2 also needs P3-4. Unblocks: Phases 13 and 15.

> Merge order: P9-1 first. P9-2 after it. P9-3, P9-4, and P9-5 in parallel after P9-2.


| Task | Branch | Status |
|------|--------|--------|
| P9-1 · Saved scenarios model and CRUD (FR-26) | `feature/api-scenarios-saved` | Pending ❌ |
| P9-2 · Endpoints `POST /scenarios/compare` and `/scenarios/salary-dividend` (FR-26) | `feature/api-scenarios-compare` | Pending ❌ |
| P9-3 · Golden-case fixtures exported for CPA review (NFR-4) | `feature/golden-cases-cpa` | Pending ❌ |
| P9-4 · Downloadable PDF report with assumptions and sources (FR-27) | `feature/report-pdf` | Pending ❌ |
| P9-5 · Scenario regression tests: salary, dividends, retained earnings, PSB, HST (NFR-3) | `feature/test-scenario-regression` | Pending ❌ |


---


## Phase 10 — Registered Accounts


> Depends on: P2-2, P2-4, P3-1, and P3-2. Unblocks: Phases 11 (P11-6), 13, and 15. Parallel with: Phases 4–9.

> Merge order: P10-1 first. P10-2, P10-3, and P10-4 in parallel after it. P10-5 after all three. P10-6 last.


| Task | Branch | Status |
|------|--------|--------|
| P10-1 · Registered account framework, tables, and per-year rule hooks (FR-14) | `feature/accounts-framework` | Pending ❌ |
| P10-2 · TFSA room and next-year withdrawal restoration (FR-15) | `feature/accounts-tfsa` | Pending ❌ |
| P10-3 · RRSP deduction room, distinct from the annual limit (FR-15) | `feature/accounts-rrsp` | Pending ❌ |
| P10-4 · FHSA eligibility, annual and lifetime room, withdrawal timeline (FR-15) | `feature/accounts-fhsa` | Pending ❌ |
| P10-5 · Missing-room flags and CRA-confirmation workflow (FR-16) | `feature/accounts-room-confirmation` | Pending ❌ |
| P10-6 · Account endpoints: list, create, contributions, withdrawals (FR-15) | `feature/api-accounts` | Pending ❌ |


---


## Phase 11 — Income, Expenses, and Net Worth


> Depends on: P3-2 and P3-3. P11-6 also needs P7-3 and P10-6. Unblocks: Phase 13. Parallel with: Phases 4–10.

> Merge order: P11-1, P11-2, and P11-3 in parallel. P11-4 and P11-5 in parallel after them. P11-6 last.


| Task | Branch | Status |
|------|--------|--------|
| P11-1 · Income records model and endpoints with provenance (FR-3) | `feature/api-income` | Pending ❌ |
| P11-2 · Expense records model and endpoints (FR-31) | `feature/api-expenses` | Pending ❌ |
| P11-3 · Assets, liabilities, and net-worth calculation (FR-31) | `feature/net-worth` | Pending ❌ |
| P11-4 · CSV import and export (FR-32) | `feature/csv-import-export` | Pending ❌ |
| P11-5 · User data export and account deletion workflows (FR-28) | `feature/data-export-delete` | Pending ❌ |
| P11-6 · Dashboard summary API with actual, imported, or estimated labels (FR-22, NFR-13) | `feature/api-dashboard` | Pending ❌ |


---


## Phase 12 — Frontend Foundation


> Depends on: P1-1 and P3-6 (API contract). P12-4 also needs P3-5. Parallel with: Phases 4–11.

> Merge order: P12-1 first. P12-2 and P12-5 in parallel after it. P12-3 after P12-2. P12-4 after P12-3.


| Task | Branch | Status |
|------|--------|--------|
| P12-1 · Next.js app shell, Tailwind, shadcn/ui, and navigation per the §13 information architecture (NFR-15) | `feature/frontend-app-shell` | Pending ❌ |
| P12-2 · Typed API client with decimal-string money handling | `feature/frontend-api-client` | Pending ❌ |
| P12-3 · Login, MFA flow, and authenticated layout | `feature/frontend-auth-layout` | Pending ❌ |
| P12-4 · Profile form with province and tax-year selection (FR-1) | `feature/frontend-profile` | Pending ❌ |
| P12-5 · Shared result components: assumptions panel, provenance badge, source links (FR-7, NFR-13) | `feature/frontend-result-components` | Pending ❌ |


---


## Phase 13 — Frontend Feature Screens


> Depends on: Phase 12. P13-1 and P13-2 need P9-2. P13-3 needs P10-6. P13-4 needs P11-1 to P11-4. P13-5 needs P11-5 and P11-6.

> Merge order: P13-1, P13-3, P13-4, and P13-5 in parallel. P13-2 after P13-1.


| Task | Branch | Status |
|------|--------|--------|
| P13-1 · T4 and incorporated input forms with side-by-side comparison and breakdown (FR-8, FR-10, FR-26) | `feature/frontend-comparison` | Pending ❌ |
| P13-2 · Salary vs dividends and sole-proprietor views, saved scenarios, PDF download (FR-9, FR-11, FR-27) | `feature/frontend-scenarios-reports` | Pending ❌ |
| P13-3 · TFSA, RRSP, and FHSA planning screens with missing-room warnings (FR-15, FR-16) | `feature/frontend-registered-accounts` | Pending ❌ |
| P13-4 · Income, expense, and net-worth screens with CSV import (FR-31, FR-32) | `feature/frontend-tracking` | Pending ❌ |
| P13-5 · Dashboard cards and settings: data export, deletion, privacy (FR-22, FR-28) | `feature/frontend-dashboard-settings` | Pending ❌ |


---


## Phase 14 — Knowledge Base and LLM Foundation


> Depends on: P1-2, P1-3, and P2-3. Unblocks: Phase 15. Parallel with: Phases 3–13.

> Merge order: P14-1 and P14-2 in parallel. P14-3 after both. P14-4 after P14-3. P14-5 last.


| Task | Branch | Status |
|------|--------|--------|
| P14-1 · LLM provider abstraction and fake provider for offline tests (ADR-0009) | `feature/llm-provider-fake` | Pending ❌ |
| P14-2 · Official-source fetcher with domain allowlist and Docling parsing (FR-24) | `feature/rag-fetch-parse` | Pending ❌ |
| P14-3 · Chunking with metadata enrichment and embeddings (FR-24) | `feature/rag-chunk-embed` | Pending ❌ |
| P14-4 · Qdrant vector store adapter filtered by jurisdiction and tax year (FR-24) | `feature/rag-vector-store` | Pending ❌ |
| P14-5 · Hybrid retrieval and reranking (FR-24) | `feature/rag-hybrid-retrieval` | Pending ❌ |


---


## Phase 15 — AI Orchestration


> Depends on: Phase 14, P3-4, P7-3, P9-2, and P10-6. Unblocks: Phase 16.

> Merge order: P15-1 and P15-2 in parallel. P15-3 after both. P15-4 and P15-5 in parallel after P15-3. P15-6 and P15-7 in parallel after P15-4 and P15-5.


| Task | Branch | Status |
|------|--------|--------|
| P15-1 · Tool contract: calculation tools wrapping the tax, scenario, and account APIs with unmodified inputs (FR-23, NFR-12) | `feature/ai-tool-contract` | Pending ❌ |
| P15-2 · Guardrails: prompt-injection handling, output validation, PII redaction in traces (NFR-11, NFR-12) | `feature/ai-guardrails` | Pending ❌ |
| P15-3 · LangGraph router and Tax Explainer agent with citations and refusal (FR-23) | `feature/ai-tax-explainer` | Pending ❌ |
| P15-4 · Scenario Analyst and Registered Account Guide agents (FR-23) | `feature/ai-scenario-analyst` | Pending ❌ |
| P15-5 · `POST /assistant/chat` with rate limit, audit, and citations (FR-23, NFR-9) | `feature/api-assistant-chat` | Pending ❌ |
| P15-6 · AI eval suite: no-calculation, grounding, refusal, input integrity, injection (NFR-12) | `feature/ai-eval-suite` | Pending ❌ |
| P15-7 · Assistant chat UI with citations and links to engine output (FR-23) | `feature/frontend-assistant` | Pending ❌ |


---


## Phase 16 — Hardening and Release


> Depends on: Phases 13 and 15. Unblocks: Phase 17.

> Merge order: P16-1 to P16-6 in parallel. P16-7 last (it records the final review sign-off).


| Task | Branch | Status |
|------|--------|--------|
| P16-1 · Playwright end-to-end suite for the core journeys | `feature/e2e-journeys` | Pending ❌ |
| P16-2 · Security pass: tenant isolation, authorization, rate limits, dependency findings (NFR-7, NFR-9, NFR-17) | `feature/security-hardening` | Pending ❌ |
| P16-3 · Privacy notice and consent flows (NFR-20) | `feature/privacy-consent` | Pending ❌ |
| P16-4 · Backup and restore test (NFR-14) | `feature/backup-restore-test` | Pending ❌ |
| P16-5 · Accessibility and usability audit (NFR-15) | `feature/accessibility-audit` | Pending ❌ |
| P16-6 · Terraform and deployment for the chosen cloud (ADR-0008) | `feature/deploy-terraform` | Pending ❌ |
| P16-7 · CPA, legal, and security review sign-off recorded; 2026 rules set to approved (NFR-4) | `feature/release-signoff` | Pending ❌ |


---


## Phase 17 — Post-MVP Backlog


> Depends on: Phase 16 (MVP released). Items are independent of each other. Each needs its own review before launch.

> Merge order: all seven branches can be open together.


| Task | Branch | Status |
|------|--------|--------|
| P17-1 · Opportunity engine with eligibility, impact method, and limitations (FR-13) | `feature/opportunity-engine` | Pending ❌ |
| P17-2 · Document upload, extraction, and user approval (FR-25) | `feature/documents-extraction` | Pending ❌ |
| P17-3 · RESP and RDSP modelling (FR-17) | `feature/accounts-resp-rdsp` | Pending ❌ |
| P17-4 · Investment tracking and projections (FR-18) | `feature/investments-tracking` | Pending ❌ |
| P17-5 · Retirement planning and RRIF (FR-21) | `feature/retirement-planning` | Pending ❌ |
| P17-6 · Family planning (FR-20) | `feature/family-planning` | Pending ❌ |
| P17-7 · Deadlines from verified rule records (FR-30) | `feature/deadlines` | Pending ❌ |


---


## Dependency overview


```text
P1 Repo & Runtime Skeleton
  ├─► P2 Money & Rules Foundation
  │     ├─► P4 Personal Tax Engine ──┐
  │     ├─► P5 Payroll Engine ───────┼─► P6 Corporate Tax & PSB ─┐
  │     │                            └───────────────────────────┤
  │     │                                                        ├─► P8 Scenario Engine ─┐
  │     ├─► P10 Registered Accounts ─────────────────────────────┼───────────┐           │
  │     └─► P14 Knowledge Base & LLM ──────────────────────┐     │           │           │
  ├─► P3 Persistence, Identity, Contract                   │     │           │           │
  │     ├─► P7 Calculation Persistence & Tax API ◄─ P4, P5, P6   │           │           │
  │     │         └──────────────────────────────────────────────┴─► P9 Scenario API ◄──┘
  │     ├─► P11 Income, Expenses, Net Worth ◄─ (P11-6 needs P7-3, P10-6)
  │     └─► P12 Frontend Foundation
  │               └─► P13 Frontend Feature Screens ◄─ P9, P10, P11
  └──────────────────────────────────────────────────────────────────────────────┐
P15 AI Orchestration ◄─ P14, P7-3, P9-2, P10-6                                     │
P16 Hardening & Release ◄─ P13, P15                                                │
P17 Post-MVP Backlog ◄─ P16  ◄───────────────────────────────────────────────────┘
```


Phases 4, 5, 10, 11, 12, and 14 can all proceed in parallel once their listed Phase 2 and Phase 3 predecessors have merged. The tax engine (Phases 4–6) never imports the database or the API, so it can be built and tested alone. Phase 15 is the AI join point: it needs the retrieval stack (Phase 14) and the calculation APIs (P7-3, P9-2, P10-6). Phase 16 is the release join. Phase 12 only needs the API contract (P3-6) to start.


---


## Progress summary


| Phase | Name | Tasks | Completed |
|-------|------|-------|-----------|
| 1 | Repo and runtime skeleton | 5 | 5 |
| 2 | Money and rules foundation | 5 | 1 |
| 3 | Persistence, identity, and API contract | 6 | 0 |
| 4 | Personal tax engine | 7 | 0 |
| 5 | Payroll engine | 4 | 0 |
| 6 | Corporate tax and PSB screening | 5 | 0 |
| 7 | Calculation persistence and tax API | 5 | 0 |
| 8 | Scenario engine | 7 | 0 |
| 9 | Scenario API, golden cases, and reports | 5 | 0 |
| 10 | Registered accounts | 6 | 0 |
| 11 | Income, expenses, and net worth | 6 | 0 |
| 12 | Frontend foundation | 5 | 0 |
| 13 | Frontend feature screens | 5 | 0 |
| 14 | Knowledge base and LLM foundation | 5 | 0 |
| 15 | AI orchestration | 7 | 0 |
| 16 | Hardening and release | 7 | 0 |
| 17 | Post-MVP backlog | 7 | 0 |
| **Total** | | **97** | **6** |
