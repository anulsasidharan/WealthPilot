# API Specification

Source: §12 (endpoint outline, "example REST endpoints"). Base path `/api/v1`. JSON over HTTPS. Models: Pydantic v2; OpenAPI is generated from code and is the contract once it exists.
Requirements: [PRD.md](PRD.md) NFR-9. Data: [DATA_MODEL.md](DATA_MODEL.md).

## Conventions
- **Auth:** `Authorization: Bearer <JWT>` from the identity provider; MFA enforced at the IdP. All endpoints require auth except `GET /health` (below). Ownership checked on every object (NFR-7).
- **Request id:** every response carries `X-Request-ID`; a well-formed inbound value (8-64 chars of `A-Za-z0-9._-`) is echoed, otherwise one is generated. The same id appears in the error `request_id` and in logs.
- **Money:** decimal strings, e.g. `"1234.50"`; never JSON numbers. > ASSUMPTION.
- **Idempotency:** `Idempotency-Key` header required on POST that creates financial records.
- **Rate limits:** per user, `429` with `Retry-After`. > ASSUMPTION: 60 req/min default, 10/min for `/assistant/chat`.
- **Audit:** every call logged (actor, action, object, time).
- **Calculation envelope** (all `/tax/*` and `/scenarios/*` results):
```json
{
  "tax_year": 2026, "jurisdiction": "ON",
  "rule_versions": ["<rule_id>@<version>"],
  "inputs": {}, "outputs": {},
  "assumptions": [], "exclusions": [], "warnings": [],
  "coverage_status": "complete|partial",
  "sources": [{"name": "", "url": "", "last_verified_at": ""}]
}
```
- **Error shape:**
```json
{"error": {"code": "TAX_YEAR_UNSUPPORTED", "message": "...", "details": {}, "request_id": "..."}}
```

## Endpoints
| Method | Path | Request -> Response | Req |
|---|---|---|---|
| GET | `/health` | -> `{status, service, version}`; unauthenticated liveness, served at the root (not under `/api/v1`) > ASSUMPTION | NFR-9 |
| POST/GET | `/profile` | profile fields -> profile | FR-1 |
| POST | `/income` | income record -> record | FR-3 |
| GET | `/income?tax_year=` | -> list | FR-3 |
| POST | `/tax/calculate/personal` | profile + income + deductions -> envelope | FR-4,5,7 |
| POST | `/tax/calculate/corporate` | corp revenue/expenses/salary/dividends -> envelope | FR-6,7 |
| POST | `/scenarios/compare` | T4 / sole-prop / incorporated inputs -> side-by-side envelope | FR-8..10,34 |
| POST | `/scenarios/salary-dividend` | corp profit + distribution options -> comparison envelope | FR-11 |
| GET/POST | `/accounts` | registered account list / create | FR-14 |
| POST | `/accounts/{id}/contributions` | amount, date, tax_year -> record + room warnings | FR-15 |
| POST | `/accounts/{id}/withdrawals` | amount, date -> record + restored-room note | FR-15 |
| GET | `/investments/portfolio` | -> holdings, allocation | FR-18 (post-MVP) |
| POST | `/investments/transactions` | transaction -> record | FR-18 |
| POST | `/investments/projections` | assumptions -> range projections | FR-18 |
| POST | `/documents` | multipart upload -> document | FR-25 |
| POST | `/documents/{id}/extract` | -> candidate fields | FR-25 |
| POST | `/documents/{id}/confirm` | approved fields -> created records | FR-25 |
| GET | `/recommendations` | -> opportunities (each with eligibility + limitations) | FR-13 |
| POST | `/assistant/chat` | message, optional scenario_id -> answer + citations + engine refs | FR-23 |
| GET | `/deadlines` | -> deadlines | FR-30 |
| GET | `/reports/net-worth` | -> report | FR-27 |
| GET | `/reports/tax-summary` | -> report (PDF/JSON) | FR-27 |

> ASSUMPTION (not in §12, needed by FR-28/FR-26/FR-29): `POST /me/export`, `DELETE /me`, `GET/POST /scenarios`, `GET /rules?jurisdiction=&tax_year=`.

## Error codes (> ASSUMPTION: names proposed here, not in the statement)
| HTTP | Code | Meaning |
|---|---|---|
| 400 | VALIDATION_ERROR | Schema or business validation failed. `details.errors` lists `loc`/`msg`/`type` only; submitted values are never echoed |
| 401 | UNAUTHENTICATED | Missing/invalid token |
| 403 | FORBIDDEN | Object not owned by caller |
| 404 | NOT_FOUND | Object absent (also used instead of 403 to avoid leaking existence) |
| 409 | IDEMPOTENCY_CONFLICT | Key reused with different body |
| 422 | TAX_YEAR_UNSUPPORTED / RULES_NOT_APPROVED | No approved rules for jurisdiction + year |
| 422 | MISSING_ROOM_DATA | Contribution room not confirmed; calculation partial |
| 422 | INSUFFICIENT_INPUT | Not enough data for balance owing/refund |
| 413 | FILE_TOO_LARGE / 415 UNSUPPORTED_MEDIA_TYPE | Upload rejected |
| 429 | RATE_LIMITED | Too many requests |
| 502 | AI_PROVIDER_ERROR | LLM/RAG unavailable; no ungrounded fallback answer |
| 500 | INTERNAL_ERROR | Unhandled; includes `request_id` |

## Open questions
- Sync vs async for long calculations/report generation (assumed sync for calculations, async job for reports).
- Pagination and API versioning policy beyond `/v1`.
