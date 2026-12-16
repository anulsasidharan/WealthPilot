# Data Model

Source: §11 ("logical inventory, not a final migration script"), §4.2, §5. Storage: PostgreSQL via SQLAlchemy/Alembic; documents in private object storage; vectors in Qdrant.
Conventions (> ASSUMPTION): UUID primary keys; `created_at`/`updated_at` timestamptz; money as `NUMERIC(18,2)`, rates as `NUMERIC(9,6)`; currency code default `CAD`; every user-owned table has `user_id` (tenant key).

```mermaid
erDiagram
  users ||--o{ financial_profiles : has
  users ||--o{ employment_profiles : has
  users ||--o{ corporations : owns
  users ||--o{ income_records : has
  users ||--o{ expense_records : has
  users ||--o{ financial_scenarios : saves
  users ||--o{ tax_calculations : runs
  users ||--o{ registered_accounts : holds
  registered_accounts ||--o{ contribution_records : receives
  users ||--o{ investment_accounts : holds
  investment_accounts ||--o{ investment_holdings : contains
  investment_accounts ||--o{ investment_transactions : records
  users ||--o{ financial_goals : sets
  users ||--o{ recommendations : receives
  users ||--o{ documents : uploads
  documents ||--o{ document_extractions : yields
  tax_rule_versions ||--o{ tax_calculations : used_by
  financial_scenarios ||--o{ tax_calculations : produces
  users ||--o{ audit_logs : acts
```

| Table | Key fields | Notes (source) |
|---|---|---|
| users | id, idp_subject (unique), status | No credentials stored locally (§11, §9) |
| financial_profiles | user_id, province, tax_year default, dob, marital_status, dependants, risk_tolerance, horizon | No SIN (§4.1) |
| employment_profiles | user_id, employment_type, base_comp, benefits, employer_match | §4.4 A |
| corporations | user_id, legal_name, fiscal_year_end, ownership, hst_status, province | §4.1, §4.8 |
| income_records | user_id, category, gross_amount, date, tax_year, currency, classification, source_document_id, confirmation_status, provenance (actual/imported/estimated) | §4.2, §4.11 |
| expense_records | user_id, corporation_id?, category, amount, business_use_pct, receipt_document_id, tax_year | §11 |
| tax_rule_versions | rule_id, jurisdiction, tax_year, category, effective_from/to, value (JSONB), source_name, source_url, publication_date, last_verified_at, reviewer, status (draft/requires_review/approved/retired), test_refs | Immutable once approved (§5) |
| tax_calculations | user_id, scenario_id?, inputs_snapshot (JSONB), outputs (JSONB), assumptions, warnings, rule_version_ids, engine_version, created_at | Reproducibility (FR-33) |
| financial_scenarios | user_id, type (t4/sole_prop/incorporated/salary_dividend), assumptions (JSONB), comparison_group_id | §11 |
| registered_accounts | user_id, account_type, institution, balance, balance_as_of, user_confirmed_room (JSONB with confirmed date) | Room is user-confirmed, not authoritative (§4.6) |
| contribution_records | account_id, amount, date, tax_year, kind (contribution/withdrawal) | §11 |
| investment_accounts | user_id, owner (personal/corporate), registration_type, provider | Post-MVP |
| investment_holdings | account_id, asset, units, market_value, cost_basis (ACB), as_of | Post-MVP |
| investment_transactions | account_id, type (buy/sell/distribution/fee), units, amount, date | Post-MVP |
| financial_goals | user_id, goal, target_amount, target_date, priority | §11 |
| recommendations | user_id, opportunity_type, evidence, estimated_impact, impact_kind, assumptions, source_url, last_verified_at, status | Must carry eligibility + limitations (§4.5) |
| documents | user_id, storage_key, type, extraction_status, scan_status | Private storage (§14) |
| document_extractions | document_id, field, candidate_value, confidence, approval_status, approved_at | User approval required |
| deadlines | jurisdiction, deadline_type, tax_year, due_date, source_url | Derived from verified rules (§8) |
| audit_logs | actor, action, object_type, object_id, timestamp, request_id | Append-only; no UPDATE/DELETE grants (§14) |

Qdrant collection `official_sources`: payload = jurisdiction, tax_year, topic, source_authority, effective_from, effective_to, publication_date, last_verified_at, source_url, document_version (§8).

## Open questions
- Household/spouse linking (§4.9): separate users with a relationship table, or sub-profiles under one user? Not specified.
- Retention periods for deleted data and audit logs (§14 requires retention workflows, gives no durations).
- Whether `tax_rule_versions.value` is normalized per category or stored as JSONB (assumed JSONB, validated by Pydantic schemas per category).
