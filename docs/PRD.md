# Product Requirements Document

Source: [PROBLEM_STATEMENT.md](PROBLEM_STATEMENT.md). `§` = section of that file. Terms: [GLOSSARY.md](GLOSSARY.md).

## 1. Problem (§1)
Canadians and incorporated contractors struggle to understand after-tax income, compare work structures, find lawful planning opportunities and plan registered savings. Promise: *understand what you earn, owe, can save, and how today's decisions affect future wealth.*

## 2. Goals (§2.1)
G1 estimate personal tax and payroll (Ontario first, rules system national-ready); G2 compare T4 / sole proprietor / incorporated consistently; G3 model salary, dividends, retained earnings; G4 explain registered-account rules; G5 track income, expenses, assets, liabilities; G6 project investments and retirement; G7 traceable, sourced recommendations; G8 reproducible historical calculations; G9 protect sensitive data.

## 3. Non-goals for MVP (§2.2)
No CRA filing; no trades or money movement; no dealer/advisor role; no guaranteed returns or savings; no automated employee-vs-contractor decision; no definitive legal opinion on PSB/TOSI; no full coverage of all provinces.

## 4. Personas (§3)
T4 employee · Incorporated contractor (primary for first slice, §24) · Sole proprietor · Family planner · Financially engaged investor.

## 5. Functional requirements
Phase column: **S** = first vertical slice (§24), **M** = MVP (§16), **P** = post-MVP.

| ID | Requirement | Source | Phase |
|---|---|---|---|
| FR-1 | Profile: province (Ontario first), tax year, DOB/age, marital status, dependants, employment type, corporation details, goals, risk tolerance (education only). No SIN/bank credentials. | §4.1 | S/M |
| FR-2 | Versioned rule registry: each rule has jurisdiction, tax year, id, category, effective dates, value/formula, source name+URL, publication date, last-verified timestamp, reviewer, approval status, test refs. Limits are never hard-coded. | §5, §4.6 | S |
| FR-3 | Income records by category (T4, self-employment, corporate salary, eligible/non-eligible dividends, interest, capital gains, rental, pension/benefits, foreign, other) storing gross amount, date, source doc, tax year, currency, classification, confirmation status. | §4.2 | M |
| FR-4 | Federal + Ontario personal tax: brackets, credits, basic personal amounts, surtax, Ontario Health Premium, dividend gross-up/credit, capital-gains inclusion by year, RRSP/FHSA deductions subject to confirmed room. | §4.3 | S/M |
| FR-5 | Payroll: employee/employer CPP, CPP2, EI; owner-manager and EI-eligibility special cases explicitly modelled and flagged for review. | §4.3 | S/M |
| FR-6 | Corporate tax: active business income, SBD eligibility and business limit, general rate, provincial rate, salary expense and employer payroll costs, dividend integration. Associated-corporation and passive-income grind where in scope. | §4.3 | S/M |
| FR-7 | Every calculation returns: gross, taxable income, federal/provincial tax, credits/deductions, CPP/CPP2/EI, corporate tax, effective and marginal rates, personal cash, corporate retained cash, combined position, balance owing/refund (only with sufficient data), assumptions, exclusions, coverage status, rule version. | §4.3, §16 | S |
| FR-8 | Scenario A (T4): salary, bonus, taxable benefits, pension/RRSP match, vacation, benefits -> tax, payroll, net pay, benefit value, savings capacity. | §4.4 | S |
| FR-9 | Scenario B (sole proprietor): revenue, deductible expenses, business-use %, CPP, insurance, unpaid vacation -> net business income, personal tax, self-employed CPP, cash flow. | §4.4 | M |
| FR-10 | Scenario C (incorporated): revenue, expenses, salary, dividends, year-end, rate-eligibility assumptions, HST status, professional fees, insurance, benefits, retained earnings -> corporate and personal tax, payroll costs, combined position. | §4.4 | S |
| FR-11 | Scenario D (salary/dividend mix): all salary, all dividends, mix, salary + retained earnings, user-defined. Compare personal cash, corporate retained cash, current combined tax, deferral, CPP, RRSP room generated, future tax on distribution, admin costs, benefit/insurance differences. | §4.4 | M |
| FR-12 | PSB risk-screening questionnaire with conservative warnings; never an automated legal determination; unverified SBD assumptions flagged. | §4.4, §18 | S/M |
| FR-13 | Opportunity engine; each opportunity shows: what, who qualifies, inputs/evidence, impact and method, type (deduction/credit/deferral/grant/return), risks, year and jurisdiction, official source + last verified, when professional review is required. Deduction is never shown as tax saved. | §4.5 | P (RRSP/TFSA/FHSA subset M) |
| FR-14 | Registered-account framework with per-account rules stored by tax year (TFSA, RRSP, FHSA first; RESP, RDSP, non-registered, RRIF, LIRA/LIF/RPP/PRPP later). | §4.6 | M/P |
| FR-15 | TFSA/RRSP/FHSA planning calculators: room tracking, withdrawals (TFSA room restored next calendar year), overcontribution warnings, RRSP deduction room vs annual limit, FHSA eligibility/timeline. | §4.6, §16 | M |
| FR-16 | Prompt user to confirm official CRA room; flag missing room data; never claim real-time CRA access or cross-person room use. | §4.6, §4.9, §16 | M |
| FR-17 | RESP (CESG) and RDSP (grants/bonds) modelling. | §4.6 | P |
| FR-18 | Investment tracking: holdings, transaction ledger, ACB, allocation, fees/MER, dividends/interest, charts, concentration warnings, lump-sum/recurring calculators, nominal and inflation-adjusted projections with ranges and downside scenarios. No promised returns. | §4.7 | P |
| FR-19 | Corporate finance: profile, ledger, HST collected/ITCs as separate liability, payroll/salary history, dividends, instalment reminders, retained earnings, cash runway, corporate investments, accountant export. | §4.8 | M (basic)/P |
| FR-20 | Family planning: household cash flow, spouse profiles with separate room, RESP beneficiaries, child-care/medical tracking, spousal RRSP modelling, household net worth. | §4.9 | P |
| FR-21 | Retirement planning: projected balances, withdrawal scenarios, RRIF minimums, OAS recovery sensitivity, longevity/downside, readiness gap. | §4.10 | P |
| FR-22 | Dashboard cards (income/net, tax, personal/corporate cash, monthly flow, net worth, registered balances, allocation, savings rate/emergency fund, deadlines, opportunities). Each figure shows date, tax year, source, and actual/imported/estimated. | §4.11 | M (subset) |
| FR-23 | AI assistant via LangGraph agents (Tax Explainer, Scenario Analyst, Registered Account Guide, Document Assistant, Deadline Assistant, Portfolio Education). Uses a strict tool contract; calls the tax engine for any number; asks for missing data; refuses when evidence is missing. | §4.12, §8 | M (Explainer/Analyst) |
| FR-24 | RAG knowledge base: official sources fetched, parsed, chunked with metadata (jurisdiction, tax_year, topic, authority, dates, URL, version), hybrid retrieval + rerank, filtered by user's province and year. | §5, §8 | M |
| FR-25 | Document upload, extraction of candidate values, user review and approval before use in calculations. | §3 journey 5, §11 | P |
| FR-26 | Saved scenarios and side-by-side comparison dashboard with detailed breakdowns. | §16, §18 | S/M |
| FR-27 | Downloadable report with sources and assumptions. > ASSUMPTION: PDF first, CSV secondary. | §16 | M |
| FR-28 | User data export and deletion workflows. | §16, §14 | M |
| FR-29 | Audit log of data access and changes (actor, action, object, timestamp), append-only where practical. | §11, §14 | M |
| FR-30 | Deadlines derived from verified rule records. | §8, §11 | P |
| FR-31 | Basic income, expense and net-worth tracking. | §16 item 9 | M |
| FR-32 | CSV import/export and manual entry. | §15 | M |
| FR-33 | Reproducibility: stored calculation = inputs snapshot + outputs + rule version + timestamp; re-run with archived rules yields identical output. | §2.1, §11, §16 | S |
| FR-34 | Scenario comparison uses equivalent economic assumptions (benefits, vacation, downtime, insurance, fees, CPP/EI, employer costs, HST as separate flow, future distribution tax). | §7 | S |

## 6. Non-functional requirements
| ID | Requirement (measurable) | Source |
|---|---|---|
| NFR-1 | Determinism: identical inputs + rule version produce byte-identical outputs (tested). | §6, §16 |
| NFR-2 | All money uses `Decimal`; zero `float` in engine packages (lint-enforced). | §6 |
| NFR-3 | Boundary tests below/at/above every bracket and limit; unit test per formula; property tests for monotonicity and arithmetic consistency. | §6 |
| NFR-4 | A tax year is not marked production until rules reviewed (status `approved`) and tests pass; CPA sign-off recorded. | §6, §22 |
| NFR-5 | TLS in transit, encryption at rest for DB and object storage. | §14 |
| NFR-6 | MFA and secure account recovery. | §14 |
| NFR-7 | Object-level authorization and tenant isolation on every financial record; cross-tenant access test must fail. | §11, §14 |
| NFR-8 | Audit trail on reads/writes of financial data; append-only. | §14 |
| NFR-9 | Every endpoint: authn, authz, input validation, rate limit, audit log; idempotency keys on financial record creation. | §12 |
| NFR-10 | Data minimization: no SIN, bank credentials or full account numbers. | §4.1, §14 |
| NFR-11 | No use of customer data for model training without explicit informed consent. | §14 |
| NFR-12 | AI answers cite official source + tax-engine output; 0 uncited numeric claims in eval set. | §8, §16 |
| NFR-13 | Provenance (actual/imported/estimated) shown on all dashboard figures. | §4.11, §21 |
| NFR-14 | Backups with a tested restore. | §14, §22 |
| NFR-15 | Accessibility and usability testing before release. > ASSUMPTION: WCAG 2.1 AA target. | §22 |
| NFR-16 | > ASSUMPTION: personal/scenario calculation API responds < 500 ms p95 at 50 concurrent users. | none |
| NFR-17 | Secrets in a secrets manager; none in git; dependency + secret scanning in CI. | §14 |
| NFR-18 | Modular monolith; no microservices/Kubernetes without justified need. | §9 |
| NFR-19 | Private object storage with file scanning for uploads. | §14 |
| NFR-20 | Privacy notice, consent flow and documented purpose for every external data connection. | §14, §22 |

## 7. Success metrics
From acceptance criteria (§16), each pass/fail:
- M1 Every result carries tax year, jurisdiction, inputs, assumptions, exclusions, rule version (FR-7).
- M2 Reproducibility suite passes (NFR-1, FR-33).
- M3 Boundary tests pass for all supported brackets and limits (NFR-3).
- M4 HST excluded from revenue/profit in 100% of scenario tests (FR-19, FR-34).
- M5 Incorporated comparisons include corporate and personal tax (FR-10).
- M6 Missing contribution room is flagged (FR-16).
- M7 No recommendation renders without eligibility and limitations (FR-13).
- M8 User export and delete complete end to end (FR-28).
- M9 > ASSUMPTION: CPA-reviewed golden cases match engine output to the cent; target 100%.
- M10 > ASSUMPTION (business metrics, e.g. activation, retention): not defined in the statement; see Open Questions.

## 8. Open questions
1. Which tax years beyond 2026 are in scope, and who is the CPA reviewer?
2. Report format (PDF/CSV), language (EN only?), accessibility target.
3. Are business success metrics (users, conversion) wanted?
4. Identity provider, cloud and LLM vendor are decided (ADR-0007/8/9, see [DECISIONS.md](DECISIONS.md)). Still open: whether OpenAI can meet a Canadian data-residency requirement.
