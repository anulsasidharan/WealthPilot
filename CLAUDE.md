# WealthPilot Canada

Source of truth: `docs/PROBLEM_STATEMENT.md` (cited as §N). Do not invent requirements; mark gaps `> ASSUMPTION:` or add to Open Questions.

## Overview
Canadian personal-finance platform: tax calculation, T4 vs sole-proprietor vs incorporated comparison, registered-account planning (TFSA/RRSP/FHSA first), and a source-grounded AI explainer. Ontario first, national-ready (§2, §21). **The tax engine calculates; the LLM only explains** (§1). First milestone is a trustworthy Ontario 2026 T4-vs-incorporated comparison, not a chatbot (§24).

## Tech stack (§9; versions are assumptions)
- Web: Next.js (App Router), React, TypeScript, Tailwind, shadcn/ui, Recharts. Node 20+ LTS, pnpm.
- API: Python 3.12+, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, PostgreSQL, Redis. Package manager: uv.
- AI: LangGraph, Qdrant, Docling, provider-abstracted LLM. Infra: Docker, GitHub Actions, Terraform later.
- Tests/lint: pytest + Hypothesis, ruff, mypy --strict; Vitest, Playwright, ESLint, Prettier.
- Decided (ADR-0007/8/9): Keycloak (self-hosted) for identity, AWS ca-central-1 for cloud, OpenAI behind a provider abstraction for LLM. See @docs/DECISIONS.md.

## Repo structure (planned, §19)
```
apps/web/            Next.js UI
apps/api/            FastAPI modular monolith (identity, profiles, income, tax, scenarios, ...)
packages/tax_engine/       Deterministic Decimal tax math (no I/O, no DB)
packages/finance_engine/   Cash flow and projections
packages/scenario_engine/  T4/sole-prop/incorporated/salary-dividend comparison
packages/rules_registry/   Loads + validates versioned rules
packages/ai_orchestration/ LangGraph agents and RAG
data/tax_rules/      Reviewed rule data by jurisdiction/year (YAML/JSON)
data/source_registry/ Official source metadata
infrastructure/      docker/, terraform/
docs/                Detailed docs (below)
tests/               unit/ integration/ regression/ scenario/
```

## Commands (PowerShell; placeholders until scaffolded)
```powershell
uv sync                                   # Python deps
pnpm install                              # Node deps
docker compose up -d postgres redis qdrant   # local services (needs POSTGRES_PASSWORD in .env)
uv run alembic upgrade head               # migrations
uv run uvicorn app.main:app --reload --app-dir apps/api   # API (health: http://localhost:8000/health)
pnpm --filter web dev                     # web
uv run pytest                             # all Python tests
uv run pytest tests/unit -q               # fast loop
uv run ruff check .; uv run ruff format . # lint / format
uv run mypy packages apps/api             # types
pnpm --filter web test; pnpm --filter web lint; pnpm --filter web build
```
Replace placeholders with real commands as soon as they exist and keep this block accurate.

## Coding conventions
- Python: snake_case, full type hints, Pydantic models at every boundary. Money is `decimal.Decimal` built from strings; never `float` (§6). Rounding goes through `common/money.py` only.
- TypeScript: strict mode, no `any`; money arrives from the API as decimal strings, never `number` math.
- Engine packages are pure functions: no network, DB, clock or randomness. Same input + rule version => same output.
- Never hard-code a rate, bracket, limit or threshold in code; load it from versioned rules (§4.6, §5).
- Errors: raise typed domain exceptions; API maps them to the codes in @docs/API_SPEC.md. Never swallow errors.
- Logging: structured JSON; never log SIN, account numbers, income amounts or tokens.
- Imports: absolute, grouped stdlib/third-party/local; no cross-module reaches into another module's internals.

## Workflow rules
- Plan before coding; for non-trivial work state scope (callers, tests, fixtures) first.
- Branch from `development` as `feature/<name>` per TASKS.md row; PR into `development` only (@docs/GIT_GITHUB_WORKFLOW_GUIDE.md).
- Small commits, one concern each; tests written with each feature (TDD for tax math).
- Never commit secrets; `.env` is gitignored; use `.env.example`.
- Update docs when architecture, data model or API changes (`/update-docs`).
- Do not mark work done without command evidence from this session.
- Pick work from @docs/TASKS.md; keep FR/NFR IDs in commit messages and test names.

## Do
- Show tax year, jurisdiction, rule version, assumptions and exclusions on every result (§16).
- Treat HST as a separate liability, never revenue (§4.8, §7). Treat salary and dividends as non-interchangeable (§16).
- Include corporate AND personal tax in incorporated comparisons; compare on equivalent economic assumptions (§7).
- Label data as actual / imported / estimated (§4.11). Ask users to confirm CRA room figures; flag missing room (§4.6).
- Require user confirmation of extracted document values before use (§3, §22).
- Cite official sources for every recommendation, with eligibility conditions and limitations (§4.5).

## Don't
- Don't let the LLM compute tax, invent rates/room, or modify inputs silently (§4.12, §8).
- Don't equate a deduction with tax saved (§4.5). Don't optimize only for lowest current-year personal tax (§4.4).
- Don't present PSB/SBD as a legal determination; it is risk screening (§4.4).
- Don't collect SIN, bank credentials or full account numbers (§4.1). Don't train on customer data (§14).
- Don't publish a tax year as production-ready before CPA review and passing tests (§6).
- Don't add microservices/Kubernetes, trade execution, CRA filing or bank connections in the MVP (§2.2, §9, §21).
- Don't write numeric tax rules from memory; every value needs an official URL and verification date (§5).

## Detailed docs
@docs/PRD.md
@docs/ARCHITECTURE.md
@docs/DATA_MODEL.md
@docs/API_SPEC.md
@docs/ROADMAP.md
@docs/TASKS.md
@docs/TESTING.md
@docs/SECURITY.md
@docs/DECISIONS.md
@docs/GLOSSARY.md
