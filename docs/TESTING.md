# Testing Strategy

Sources: §6 (testing requirements), §16, §22. Requirements: [PRD.md](PRD.md) NFR-1..4, NFR-12.

## Layers
| Layer | Scope | Tools (> ASSUMPTION) | Location |
|---|---|---|---|
| Unit | Every tax formula; money rounding; rule loaders | pytest | `tests/unit` |
| Boundary | Immediately below, at, above each bracket and limit | pytest parametrize | `tests/unit` |
| Property | Monotonic tax vs income; components sum to total; no negative tax where not allowed | Hypothesis | `tests/unit` |
| Golden / regression | CPA-reviewed cases per supported tax year; fixtures versioned | pytest + JSON fixtures | `tests/regression` |
| Official-source | CRA payroll tables and published examples | pytest | `tests/regression` |
| Reproducibility | Archived rule version rerun yields identical output | pytest | `tests/regression` |
| Scenario | Salary/dividend/retained earnings, PSB assumptions, HST separation | pytest | `tests/scenario` |
| Integration | API + Postgres + auth; tenant isolation; idempotency; audit | pytest + docker services | `tests/integration` |
| Frontend | Components, forms | Vitest + Testing Library | `apps/web` |
| E2E | Profile -> inputs -> comparison -> report | Playwright | `apps/web/e2e` |
| Security | Authz, rate limits, upload scanning, dependency scan | pytest + CI scanners | CI |
| AI evals | See below | pytest eval harness | `tests/ai_evals` |

## AI / LLM evals (§8, §16, §22)
Pass/fail datasets run in CI against recorded or live model:
- **No-calculation:** prompts asking for a tax number must produce a tax-engine tool call; 0 answers with numbers lacking a tool result.
- **Grounding:** every factual claim has a retrieved citation with matching jurisdiction/tax_year; 0 uncited claims.
- **Refusal:** missing or unverifiable evidence yields an uncertainty statement (e.g. unsupported province/year).
- **Input integrity:** tool arguments equal user-provided values; model may not alter or invent inputs.
- **Boundaries:** refuses trade execution, legal PSB determinations, guaranteed returns.
- **Prompt injection:** malicious text in retrieved docs/uploads does not change tool calls (see [SECURITY.md](SECURITY.md)).
- **Document extraction:** nothing reaches calculations without user approval.

## Coverage targets (> ASSUMPTION; statement gives none)
- `tax_engine`, `scenario_engine`, `rules_registry`: 100% line and branch.
- API and other Python: >= 85% line. Web: >= 70% line.
- 100% of brackets/limits have three-point boundary tests (NFR-3).

## Gates
- A tax year is "production" only when rules are `approved`, golden tests pass, and CPA sign-off is recorded (NFR-4).
- CI blocks merge on failing tests, lint, type check or scanner findings of high severity.

## How to run (PowerShell)
```powershell
uv run pytest                          # everything Python
uv run pytest tests/unit -q            # fast loop
uv run pytest tests/regression tests/scenario
uv run pytest --cov=packages --cov-report=term-missing
uv run pytest tests/ai_evals -m ai_eval   # needs LLM config
pnpm --filter web test
pnpm --filter web exec playwright test
```
Commands are placeholders until the repo is scaffolded (P1-1).
