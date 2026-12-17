# WealthPilot Canada

Canadian personal-finance platform: tax calculation, T4 vs sole-proprietor vs incorporated comparison, registered-account planning (TFSA/RRSP/FHSA first), and a source-grounded AI explainer. Ontario first, national-ready.

**The tax engine calculates; the LLM only explains.** The first milestone is a trustworthy Ontario 2026 T4-vs-incorporated comparison, not a chatbot.

> Status: early scaffold. Progress is tracked in [docs/TASKS.md](docs/TASKS.md). Tax rules are not production-ready until CPA-reviewed.

## Layout

| Path | Purpose |
|---|---|
| `apps/web` | Next.js UI |
| `apps/api` | FastAPI modular monolith |
| `packages/tax_engine` | Deterministic `Decimal` tax math (no I/O) |
| `packages/finance_engine` | Cash flow and projections |
| `packages/scenario_engine` | Scenario comparison |
| `packages/rules_registry` | Versioned rules loader/validator |
| `packages/ai_orchestration` | LangGraph agents and RAG |
| `data/` | Reviewed tax rules and source registry (added in later tasks) |
| `infrastructure/` | Docker, Terraform (later) |
| `docs/` | PRD, architecture, data model, API spec, roadmap, tasks, testing, security, ADRs |
| `tests/` | `unit`, `integration`, `regression`, `scenario`, `ai_evals` |

## Prerequisites

- Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- Node 20+ and [pnpm](https://pnpm.io/) 9 (`corepack enable` picks up the pinned version)

## Setup (PowerShell)

```powershell
uv sync                 # installs all Python workspace members and dev tools
pnpm install            # installs Node workspace deps
Copy-Item .env.example .env   # then fill in local values; never commit .env
```

## Common commands

```powershell
uv run pytest tests/unit -q
uv run ruff check .; uv run ruff format .
uv run mypy packages apps/api
```

Start local services with `docker compose up -d postgres redis qdrant` (Docker Desktop must be running). The web app arrives in P12-1.

## Contributing

One `feature/<name>` branch per task in `docs/TASKS.md`, PR into `development`. See [docs/GIT_GITHUB_WORKFLOW_GUIDE.md](docs/GIT_GITHUB_WORKFLOW_GUIDE.md). Never commit secrets.
