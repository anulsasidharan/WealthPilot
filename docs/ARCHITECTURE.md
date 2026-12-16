# Architecture

Sources: §6, §8, §9, §10, §19. Requirements: [PRD.md](PRD.md). Entities: [DATA_MODEL.md](DATA_MODEL.md). Decisions: [DECISIONS.md](DECISIONS.md).

## Principle
Modular monolith (NFR-18). Tax math is a pure, versioned library with no I/O. AI orchestrates and explains; it calls deterministic APIs for every number (§1, §8).

## Components
| Component | Responsibility | Location |
|---|---|---|
| Web app | UI, forms, comparison views, charts | `apps/web` |
| API | FastAPI modular monolith: identity, profiles, income, expenses, tax, scenarios, registered_accounts, investments, corporate, family, retirement, documents, recommendations, knowledge_base, audit (§10) | `apps/api` |
| Tax engine | Federal, Ontario, payroll, corporate, investment-income, registered-account formulas (`Decimal`) | `packages/tax_engine` |
| Rules registry | Loads, validates and selects rule versions by jurisdiction/year/date | `packages/rules_registry`, `data/tax_rules` |
| Scenario engine | T4 / sole-prop / incorporated / salary-dividend comparison on equal assumptions | `packages/scenario_engine` |
| Finance engine | Cash flow, net worth, projections | `packages/finance_engine` |
| AI orchestration | LangGraph agents, tool contract, RAG | `packages/ai_orchestration` |
| PostgreSQL | System of record | infra |
| Redis | Cache, rate limits, background jobs | infra |
| Object storage | Private encrypted documents | infra |
| Qdrant | Vector store for official-source chunks | infra |
| Identity provider | Authentication + MFA | external (open ADR) |

## System diagram

```mermaid
flowchart TD
  U["User browser"] --> W["Next.js web app"]
  W -->|"HTTPS + JWT"| A["FastAPI backend"]

  A --> IDP["Identity provider / MFA"]
  A --> R[("Redis")]
  A --> AUD["Audit log"]

  subgraph Domain["Domain modules"]
    TAX["Tax module"]
    FIN["Finance module"]
    DOC["Document module"]
    RR["Rules registry"]
    TE["tax_engine"]
    SC["scenario_engine"]
  end

  subgraph AIL["AI layer"]
    AI["AI orchestration - LangGraph"]
    RAG["Hybrid retrieval + rerank"]
    LLM["LLM provider abstraction"]
  end

  subgraph Ingest["Ingestion pipeline"]
    SRC["Official sources: CRA, Finance, Ontario"]
    ING["Fetch / Docling / chunk / embed"]
  end

  subgraph Stores["Data stores"]
    PG[("PostgreSQL")]
    OS[("Private object storage")]
    QD[("Qdrant")]
  end

  A --> TAX
  A --> FIN
  A --> DOC
  A --> AI

  TAX --> RR
  TAX --> TE
  TAX --> SC
  RR --> PG
  FIN --> PG
  DOC --> OS
  DOC --> PG
  AUD --> PG

  AI -->|"tool calls only"| TAX
  AI --> RAG
  AI --> LLM
  RAG --> QD

  SRC --> ING
  ING --> QD
  ING --> RR
```


## Data flows
**Tax calculation (§6):** validate profile + year -> load rule version -> classify income/deductions -> taxable income -> federal -> provincial -> CPP/CPP2/EI -> corporate + payroll cost -> personal salary/dividend tax -> reconcile corporate vs personal cash -> return result with assumptions, warnings, source refs. Result persisted in `tax_calculations` with inputs snapshot and rule version (FR-33).

**AI question (§8):** user question -> router agent -> retrieve chunks filtered by `jurisdiction` + `tax_year` -> if numbers needed, call tax/scenario API (inputs passed unmodified) -> compose answer citing sources and engine output -> if evidence is missing, say so and decline a definitive answer.

**Rule ingestion (§5):** source registry -> fetch -> parse (Docling/OCR) -> chunk with metadata -> embed -> Qdrant. Numeric rules are NOT derived from the vector store; they are human-reviewed records in `data/tax_rules` loaded into `tax_rule_versions`.

**Document upload (§3):** upload -> malware scan -> store -> extract candidates -> user reviews/approves -> approved values become income records.

## External integrations
MVP: manual entry, CSV import/export, secure upload, downloadable reports (§15). Later: Plaid/Flinks/Yodlee (evaluate first; token-based only, never bank passwords). Official-source fetching is read-only.

## Deployment
Docker initially; managed cloud services; Terraform once the environment is chosen (§9). > ASSUMPTION: docker compose for local dev (postgres, redis, qdrant). Cloud provider is an open question (DECISIONS ADR-0008).

## Cross-cutting
- Tenancy: every row carries `user_id`; repository layer enforces ownership checks (NFR-7).
- Observability: structured logs, metrics, AI tracing (§9). Never log PII.
- Config: tax year and jurisdiction are data, not code branches (§18 Week 1).
