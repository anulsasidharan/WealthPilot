# Roadmap

Sources: §16, §17, §18, §24. Tasks: [TASKS.md](TASKS.md). Requirements: [PRD.md](PRD.md).
> ASSUMPTION: §17 phases are kept; the §24 vertical slice is delivered as Phases 1-3. §17 durations are indicative for one experienced developer plus professional review.

| Phase | Goal | Deliverables | Exit criteria |
|---|---|---|---|
| 0 Setup / discovery (1-2 wk) | Foundations and decisions | User stories, wireframes, tax-expert engagement, ADRs for IdP/cloud/LLM, monorepo scaffold, CI | Repo builds; CI green on empty tests; open ADRs resolved or consciously deferred |
| 1 Platform foundation (2 wk) | Auth, profile, DB, audit | Next.js + FastAPI skeleton, Postgres + Alembic, auth with ownership checks, profile CRUD, audit log, tenant-isolation tests | NFR-6,7,8,9 tests pass; cross-tenant access test fails as expected |
| 2 Tax engine (3-4 wk) | Versioned federal + Ontario engine | Rules registry + schemas, brackets, credits, surtax, health premium, CPP/CPP2/EI, result/assumption schemas | NFR-1,2,3 pass; official-example tests pass; rules status `requires_review` until CPA review |
| 3 First comparison / vertical slice (2-3 wk) | Ontario 2026 T4 vs incorporated (§24) | T4 and incorporated forms, corporate tax, side-by-side UI, breakdown, assumptions, PSB/SBD warnings, regression fixtures | FR-7,8,10,12,26,33,34 met; CPA reviews sample cases |
| 4 Salary/dividend + corporate cash (2-3 wk) | Distribution comparison | Scenarios A-D, retained earnings, HST separation, sole proprietor | FR-9,11 met; HST never in revenue (M4) |
| 5 Registered accounts (2 wk) | TFSA/RRSP/FHSA calculators | Room tracking, withdrawal rules, warnings, missing-room flags | FR-14,15,16 met |
| 6 Tracking + dashboard (2 wk) | Income, expense, net worth | Records, CSV import/export, dashboard with provenance, saved scenarios, reports | FR-3,22,27,31,32 met |
| 7 AI + RAG (2-3 wk) | Grounded explanations | Source registry, ingestion, Qdrant, LangGraph Explainer + Analyst, citations, eval suite | NFR-12 eval passes; AI cannot compute tax without engine call |
| 8 Hardening (2-3 wk) | Release readiness | Security testing, accessibility, backup restore test, export/delete workflows, CPA + legal review, deployment | §22 launch checklist complete; no open Sev-1/2 |
| 9 Post-MVP | Expansion | RESP/RDSP, investments, retirement, family, documents, deadlines, more provinces, integrations | Per-feature criteria; each needs its own review (§2.2, §15, §21) |

## Gates
- No tax year published as production until CPA review + passing tests (§6).
- Personalized investment recommendations, trade execution and referrals blocked until specialist regulatory advice (§14).
