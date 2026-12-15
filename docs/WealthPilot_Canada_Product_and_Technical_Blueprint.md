# WealthPilot Canada

## Product Requirements & Technical Build Blueprint

**Version:** 1.0\
**Prepared:** December 14, 2026\
**Initial market:** Canada, with Ontario as the first supported
province\
**Product type:** Personal finance, tax planning, savings and investment
management platform

------------------------------------------------------------------------

# 1. Executive summary

WealthPilot Canada is a Canadian personal-finance platform designed to
help individuals and incorporated contractors understand their after-tax
income, compare work structures, identify lawful tax-planning
opportunities, manage registered savings accounts, track investments and
plan for long-term financial goals.

The product combines four capabilities:

1.  **Tax calculation:** deterministic, tax-year-specific calculations
    for personal, payroll and corporate scenarios.
2.  **Scenario planning:** compare T4 employment, sole proprietorship
    and incorporation, including salary/dividend and retained-earnings
    scenarios.
3.  **Savings and investing:** model TFSA, RRSP, FHSA, RESP, RDSP,
    non-registered and corporate investment accounts.
4.  **Financial intelligence:** explain results, retrieve current
    official rules and surface planning opportunities with evidence and
    clear assumptions.

The product must not present an LLM as a tax calculator or claim to
replace a CPA, tax lawyer, portfolio manager or other regulated
professional. The tax engine calculates; the AI explains and helps users
explore scenarios.

## Product promise

**Understand what you earn, what you owe, what you can save, and how
today's decisions affect your future wealth.**

------------------------------------------------------------------------

# 2. Product goals and non-goals

## 2.1 Goals

-   Estimate personal income tax and payroll deductions for Canadian
    residents.
-   Initially support Ontario; design the rules system for all provinces
    and territories.
-   Compare T4, sole proprietor and incorporated contractor scenarios on
    a consistent basis.
-   Model salary, dividends, retained earnings and corporate investment
    income.
-   Explain registered-account rules, contribution limits, withdrawals
    and tax treatment.
-   Track personal and corporate income, expenses, assets, liabilities
    and cash flow.
-   Model investment contributions, compound growth, inflation and
    retirement outcomes.
-   Provide traceable recommendations with source, tax year, eligibility
    conditions and assumptions.
-   Maintain reproducible historical calculations using the rules that
    applied at the time.
-   Protect highly sensitive personal and financial information.

## 2.2 Non-goals for the MVP

-   Filing tax returns directly with CRA.
-   Executing trades or moving money.
-   Acting as a registered investment dealer, portfolio manager or
    discretionary advisor.
-   Guaranteeing investment returns or tax savings.
-   Automatically deciding whether a worker is an employee or an
    independent contractor.
-   Giving definitive legal opinions on Personal Services Business
    (PSB), TOSI or complex corporate structures.
-   Supporting every province's complete tax rules in the first release.

------------------------------------------------------------------------

# 3. Target users and core use cases

## Primary personas

### A. T4 employee

Needs an estimate of net pay, tax liability, RRSP/FHSA planning, savings
allocation and retirement projections.

### B. Incorporated contractor

Needs to compare employment income with corporate revenue, eligible
expenses, salary, dividends, retained earnings, HST and corporate
investment considerations.

### C. Sole proprietor

Needs business income and expense tracking, CPP estimates, tax
instalment planning and personal savings projections.

### D. Family planner

Needs household cash flow, RESP planning, eligible family credits, debt
management and retirement projections.

### E. Financially engaged investor

Needs consolidated account tracking, portfolio allocation, fee
awareness, investment projections and tax-aware asset location
education.

## Core user journeys

1.  Create profile → select province and tax year → enter income →
    calculate estimated tax.
2.  Enter one annual compensation figure → compare T4, sole proprietor
    and incorporated scenarios.
3.  Adjust salary/dividends/retained earnings → compare personal cash,
    corporate cash and combined after-tax position.
4.  Enter registered account balances and contribution room → simulate
    contribution options.
5.  Upload or manually enter tax slips and statements → review extracted
    data → approve it for calculations.
6.  Set a goal → model monthly contributions, expected return
    assumptions and timeline.
7.  Ask the AI assistant a question → receive an explanation grounded in
    current official sources and linked to the relevant calculation.

------------------------------------------------------------------------

# 4. Product modules

## 4.1 Financial profile

Capture only data required for the selected features.

-   Province/territory of residence for tax purposes.
-   Tax year.
-   Date of birth and age.
-   Marital status and relevant household details.
-   Dependants and eligible-beneficiary information.
-   Employment type and employer benefits.
-   Corporation details, fiscal year-end and ownership information.
-   Financial goals and target dates.
-   Risk tolerance and investment time horizon (for educational
    modelling only).

Sensitive identifiers such as SIN, banking credentials and full account
numbers should not be collected in the MVP.

## 4.2 Income and cash-flow management

Support categorized records for:

-   T4 employment income and taxable benefits.
-   Self-employment/business income.
-   Salary paid by the user's corporation.
-   Eligible and non-eligible dividends.
-   Interest, capital gains and other investment income.
-   Rental income.
-   Pension and government benefits.
-   Foreign income and foreign tax paid.
-   Other taxable or non-taxable income, based on its legal
    classification.

Store gross amounts, dates, source documents, tax year, currency,
classification and user confirmation status.

## 4.3 Tax calculation

### Personal tax

-   Federal income tax.
-   Provincial/territorial income tax.
-   Non-refundable and refundable credits where supported.
-   Basic personal amounts and applicable reductions.
-   Surtaxes and provincial health premiums where applicable.
-   Capital gains inclusion rules for the applicable tax year.
-   Dividend gross-up, dividend tax credits and eligible/non-eligible
    classifications.
-   RRSP and FHSA deductions, subject to confirmed contribution room.
-   CPP, CPP2 and EI/payroll calculations where relevant.

### Corporate tax

-   Active business income.
-   Small Business Deduction eligibility and business limit.
-   General corporate rate.
-   Provincial corporate tax.
-   Associated-corporation/business-limit considerations where in scope.
-   Passive investment income and small-business-limit grind.
-   PSB scenario modelling and warnings.
-   Salary expense and employer payroll costs.
-   Dividend distributions and corporate tax integration.

### Payroll

-   Employee CPP and CPP2.
-   Employer CPP and CPP2.
-   EI premiums and employer EI premiums.
-   Special cases such as owner-manager payroll and EI eligibility must
    be explicitly modelled and reviewed.

### Calculation output

-   Gross income/revenue.
-   Taxable income.
-   Federal and provincial tax.
-   Credits and deductions.
-   CPP/CPP2/EI.
-   Corporate tax.
-   Personal tax.
-   Estimated balance owing/refund (only when sufficient information
    exists).
-   Effective and marginal tax rates.
-   Personal cash available.
-   Corporate cash retained.
-   Combined cash and asset position.
-   Assumptions, exclusions and confidence/coverage status.

## 4.4 Employment structure comparison

Provide side-by-side scenarios:

### Scenario A: T4 employee

Inputs: annual salary, bonus, taxable benefits, employer pension/RRSP
match, vacation, health benefits, insurance and other compensation.

Outputs: estimated tax, payroll deductions, net pay, value of employer
benefits and available savings capacity.

### Scenario B: Sole proprietor

Inputs: gross business revenue, deductible expenses, business-use
percentages, CPP treatment, insurance, unpaid vacation, benefits and
administrative costs.

Outputs: net business income, personal tax, self-employed CPP, cash flow
and savings capacity.

### Scenario C: Incorporated contractor

Inputs: corporation revenue, operating expenses, salary, dividends,
corporate year-end, tax rate eligibility assumptions, HST status,
accounting/legal fees, insurance, benefits and retained earnings.

Outputs: corporate taxable income, corporate tax, personal salary tax,
dividend tax, employer payroll costs, retained earnings and total
combined position.

### Scenario D: salary/dividend mix

Allow custom amounts and compare: - All salary. - All dividends. - Mixed
salary and dividends. - Salary plus retained earnings. - User-defined
distributions.

Do not optimize only for the lowest current-year personal tax.
Compare: - Personal cash available. - Corporate cash retained. - Current
combined tax. - Tax deferral. - CPP benefits/contributions. - RRSP room
generated by salary. - Future tax when retained earnings are
distributed. - Accounting and administration costs. - Employment
benefits and insurance differences.

### Important legal/tax warning

Incorporation alone does not guarantee access to the Small Business
Deduction. PSB status, associated corporations, control, business
activity and other facts can materially change the outcome. Present PSB
as a risk-screening workflow, not an automated legal determination.

## 4.5 Tax planning and opportunity engine

The engine should evaluate potential opportunities and explain
eligibility, constraints and trade-offs.

Potential planning areas:

-   RRSP deduction timing and contribution planning.
-   FHSA eligibility and contribution planning.
-   TFSA use and contribution-room tracking.
-   RESP contributions and CESG eligibility.
-   RDSP grants and bonds for eligible beneficiaries.
-   Eligible business expense classification.
-   Home-office and vehicle expense rules where applicable.
-   Charitable donation credits.
-   Eligible medical expense credits.
-   Child-care expense deductions.
-   Spousal RRSP planning.
-   Pension income splitting where eligible.
-   Capital gains and capital loss planning, including superficial-loss
    restrictions.
-   Salary/dividend planning.
-   Corporate retained earnings and passive-income effects.
-   Individual Pension Plan (IPP) suitability screening.
-   Private Health Services Plan / Health Spending Account eligibility
    screening.
-   Tax instalment and remittance planning.

Every opportunity must show: 1. What it is. 2. Who may qualify. 3.
Required inputs and evidence. 4. Estimated impact and calculation
method. 5. Whether the impact is a deduction, credit, deferral, grant or
investment return. 6. Risks and limitations. 7. Applicable tax year and
jurisdiction. 8. Official source and last-verified date. 9. When
professional review is required.

Never equate a deduction with the amount of tax saved. For example, a
\$1,000 deduction does not create \$1,000 of tax savings.

## 4.6 Registered savings accounts

Build a common account framework with account-specific rules.

  -------------------------------------------------------------------------------
  Account             Contribution tax  Growth/withdrawal   Key application
                      treatment         treatment           features
  ------------------- ----------------- ------------------- ---------------------
  TFSA                No deduction      Generally tax-free  Room tracking,
                                        growth and          withdrawals,
                                        withdrawals         overcontribution
                                                            warnings

  RRSP                Deductible within Tax-deferred;       Room, deduction
                      available room    withdrawals         timing, withholding
                                        generally taxable   and retirement
                                                            modelling

  FHSA                Deductible within Qualifying home     Eligibility,
                      available room    withdrawal tax-free annual/lifetime room,
                                                            qualifying withdrawal
                                                            timeline

  RESP                Contributions not Growth              CESG tracking,
                      deductible        tax-deferred;       beneficiary, grant
                                        grants and EAP      carry-forward,
                                        rules apply         education projections

  RDSP                Contributions not Growth              Eligibility,
                      deductible        tax-deferred;       grant/bond estimates,
                                        grants/bonds and    assistance-holdback
                                        withdrawal rules    rules
                                        apply               

  Non-registered      No contribution   Taxable income      ACB,
                      deduction         depends on          realized/unrealized
                                        interest, dividends gains, distributions
                                        and capital gains   and tax reporting

  RRIF                Funded from       Withdrawals         Minimum withdrawal
                      eligible          generally taxable   estimates and
                      registered                            retirement cash flow
                      savings                               

  LIRA/LIF/RPP/PRPP   Plan-specific     Plan-specific       Educational overview
                                                            and balance tracking
  -------------------------------------------------------------------------------

Rules, contribution limits and eligibility must be stored by tax year.
Do not hard-code a limit in application code.

Important account behaviours: - TFSA withdrawals generally restore
contribution room in the following calendar year, not immediately. -
RRSP deduction room is not the same as the annual dollar limit. - FHSA
eligibility and room depend on individual circumstances and opening
dates. - RESP grants depend on beneficiary, contributions, age and prior
grant history. - RDSP is subject to disability-tax-credit eligibility
and detailed grant/bond rules.

The application should ask users to confirm official CRA room figures
rather than treating its own estimates as authoritative. CRA account
data may lag or differ from a user's records.

## 4.7 Investment management

Initial scope should be portfolio tracking and educational modelling,
not trade execution.

Asset categories: - Cash and high-interest savings. - GICs. - Government
and corporate bonds. - Broad-market and sector ETFs. - Individual
equities. - Mutual funds. - REITs. - Other supported assets.

Features: - Holdings and transaction ledger. - Cost basis/adjusted cost
base tracking for non-registered holdings. - Asset allocation by class,
geography and sector. - Fees and MER tracking. - Dividend and interest
tracking. - Contribution and performance charts. - Rebalancing
education. - Risk and concentration warnings. - Lump-sum and
recurring-contribution calculators. - Nominal and inflation-adjusted
projections.

All future returns must be assumptions or scenario ranges, not promises.
Show volatility and downside scenarios where practical.

## 4.8 Corporate finance

-   Corporate profile and fiscal year.
-   Revenue and expense ledger.
-   HST collected and input tax credits.
-   Payroll and salary history.
-   Dividend declarations and payment history.
-   Corporate tax estimates and instalment reminders.
-   Retained earnings and cash runway.
-   Corporate investment account tracking.
-   Passive investment income and business-limit impact.
-   Document storage and accountant export.

Do not treat HST collected as revenue or profit. Track it as a separate
liability, subject to input tax credits and filing adjustments.

## 4.9 Family planning

-   Household cash-flow view.
-   Spouse profiles with separate ownership and contribution room.
-   RESP beneficiaries and grant estimates.
-   Eligible child-care and medical expense tracking.
-   Spousal RRSP scenario modelling.
-   Family debt and savings goals.
-   Household net worth and retirement projections.

Never imply that one family member can use another person's
registered-account contribution room or freely transfer registered
assets.

## 4.10 Retirement planning

Inputs: - Current age and planned retirement age. - Current balances by
account. - Contributions and employer pension. - Expected retirement
spending. - CPP/OAS estimates supplied by user or official tools. -
Return and inflation assumptions. - Other pension/annuity income.

Outputs: - Projected balances at retirement. - Withdrawal scenarios by
account. - Estimated taxable income in retirement. - RRIF minimum
withdrawals where applicable. - OAS recovery-tax sensitivity. -
Longevity and downside scenarios. - Retirement readiness gap.

## 4.11 Dashboard and analytics

Dashboard cards: - Gross income and estimated net income. - Estimated
tax and payroll deductions. - Personal and corporate cash. - Monthly
income and expenses. - Net worth and liabilities. - Registered-account
balances. - Investment allocation. - Savings rate and emergency-fund
coverage. - Upcoming deadlines. - Actionable opportunities.

Every dashboard figure should show its date, tax year, source and
whether it is actual, imported or estimated.

## 4.12 AI financial assistant

Use AI for: - Explaining tax and account rules in plain language. -
Summarizing a user's approved financial data. - Retrieving official
guidance. - Comparing deterministic scenario outputs. - Asking for
missing information. - Generating planning checklists and reports.

Do not use AI to: - Invent tax rates or contribution room. - Calculate
tax independently of the tax engine. - Make unsupported investment
performance forecasts. - Execute financial transactions. - Make
definitive legal or regulated suitability decisions.

------------------------------------------------------------------------

# 5. Tax and regulatory source strategy

Use official sources as the primary authority. Third-party sources may
help with research but should not override legislation, CRA publications
or provincial government guidance.

Core source catalogue: - Canada Revenue Agency (CRA):
https://www.canada.ca/en/revenue-agency.html - Department of Finance
Canada: https://www.canada.ca/en/department-finance.html - Government of
Ontario: https://www.ontario.ca/ - Financial Consumer Agency of Canada:
https://www.canada.ca/en/financial-consumer-agency.html - Bank of
Canada: https://www.bankofcanada.ca/ - Canadian Investment Regulatory
Organization (CIRO): https://www.ciro.ca/ - Ontario Securities
Commission: https://www.osc.ca/

Tax knowledge base topics: - Federal and provincial tax brackets and
credits. - Payroll deductions, CPP, CPP2 and EI. - Corporate tax rates
and Small Business Deduction. - PSB and associated-corporation rules. -
Dividends and capital gains. - RRSP, TFSA, FHSA, RESP and RDSP. -
GST/HST registration, collection and input tax credits. - Business
expenses and capital cost allowance. - Retirement, CPP, OAS and RRIF. -
Privacy, securities and financial-advice regulatory requirements.

## Rule versioning

Each rule should include: - Country and jurisdiction. - Tax year. - Rule
identifier and category. - Effective-from and effective-to dates. -
Value/formula and calculation notes. - Source title and official URL. -
Source publication/effective date. - Last verified timestamp. - Reviewer
and approval status. - Automated test references.

Example:

``` json
{
  "rule_id": "ca.on.personal_tax_bracket.2026.example",
  "jurisdiction": "ON",
  "tax_year": 2026,
  "category": "personal_income_tax",
  "effective_from": "2026-01-01",
  "effective_to": "2026-12-31",
  "source_name": "Official government publication",
  "source_url": "https://www.canada.ca/",
  "last_verified_at": "2026-12-14",
  "status": "requires_review"
}
```

The example is a schema illustration, not an actual tax rule. Production
rule records must contain verified official values.

------------------------------------------------------------------------

# 6. Tax calculation engine design

## Principle

The tax engine must be deterministic, independently testable, auditable
and versioned. Use Python `Decimal` for monetary calculations. Do not
use binary floating-point for currency.

Suggested package:

``` text
tax_engine/
  canada/
    federal/
      income_tax.py
      brackets.py
      credits.py
    provinces/
      ontario/
        income_tax.py
        surtax.py
        health_premium.py
    payroll/
      cpp.py
      cpp2.py
      ei.py
    corporate/
      corporate_tax.py
      small_business_deduction.py
      passive_income.py
      psb_scenarios.py
    investment_income/
      interest.py
      dividends.py
      capital_gains.py
    registered_accounts/
      tfsa.py
      rrsp.py
      fhsa.py
      resp.py
      rdsp.py
  scenarios/
    t4.py
    sole_proprietor.py
    incorporated.py
    salary_dividend.py
  common/
    money.py
    tax_year.py
    validation.py
  tests/
```

## Calculation flow

1.  Validate profile and tax-year inputs.
2.  Load the correct versioned rules.
3.  Classify income and deductions.
4.  Calculate taxable income.
5.  Calculate federal tax and credits.
6.  Calculate provincial tax and credits.
7.  Calculate CPP/CPP2/EI where applicable.
8.  Calculate corporate tax and payroll costs for corporate scenarios.
9.  Calculate personal dividend/salary tax.
10. Reconcile corporate and personal cash.
11. Return calculation details, assumptions, warnings and source
    references.

## Testing requirements

-   Unit tests for every tax formula.
-   Boundary tests immediately below, at and above each bracket/limit.
-   Regression tests for each supported tax year.
-   Tests against official CRA payroll tables and published examples.
-   Golden test cases reviewed by a Canadian CPA or tax professional.
-   Property tests for monotonicity and arithmetic consistency.
-   Scenario tests for salary, dividends, retained earnings and PSB
    assumptions.
-   Tests for rounding rules and cents.
-   Reproducibility tests using archived rule versions.

Never publish a tax year as production-ready until the rule set has been
reviewed and test cases pass.

------------------------------------------------------------------------

# 7. Scenario comparison methodology

A fair comparison must use equivalent economic assumptions.

For a T4-versus-incorporation comparison, account for: - Employer
benefits and pension match. - Paid vacation and statutory holidays. -
Contractor downtime and unpaid leave. - Insurance and professional
fees. - Accounting and legal costs. - Equipment and other legitimate
business expenses. - CPP and EI differences. - Employer-side payroll
costs. - HST as a separate tax flow, not income. - Personal cash versus
corporate retained cash. - Future tax when retained earnings are
distributed. - Investment return assumptions and timing.

## Example input set

The user enters: - Province: Ontario. - Tax year: selected year. - T4
salary or contract revenue: CAD 200,000. - Business expenses: CAD
15,000. - Corporation salary: CAD 80,000. - Dividend: user-defined. -
Corporate tax eligibility: unconfirmed/assumption. - PSB risk questions:
answered by user. - RRSP/FHSA room: user-confirmed. - Benefits and
unpaid time: user-provided.

The app generates a comparison table, detailed breakdowns, warnings and
a downloadable report.

Do not publish illustrative outputs as tax advice. Mark incomplete
assumptions and require user confirmation.

------------------------------------------------------------------------

# 8. AI and RAG architecture

## Recommended architecture

``` text
Official CRA / Finance Canada / Provincial Sources
                      |
               Source Registry
                      |
          Fetch, Parse and Version
                      |
                Docling / OCR
                      |
          Chunk + Metadata Enrichment
                      |
             Embedding Generation
                      |
              Qdrant Vector Store
                      |
        Hybrid Retrieval + Reranking
                      |
                LangGraph
                      |
      +---------------+----------------+
      |               |                |
 Tax Explainer   Scenario Analyst   Document Helper
      |               |                |
      +---------------+----------------+
                      |
       Deterministic Tax/Finance APIs
                      |
             Grounded Response
```

## Agent responsibilities

-   **Tax Explainer:** explains rules with citations and
    jurisdiction/tax-year context.
-   **Scenario Analyst:** calls tax-engine APIs and explains returned
    comparisons.
-   **Registered Account Guide:** explains account rules and checks
    user-entered room.
-   **Document Assistant:** extracts candidate values and asks the user
    to confirm them.
-   **Deadline Assistant:** identifies upcoming deadlines from verified
    rule records.
-   **Portfolio Education Assistant:** explains diversification, fees
    and risk without making unsupported promises.

Use a strict tool contract. The model should call calculation APIs and
present their returned results; it must not silently modify inputs or
invent missing data.

## RAG metadata

-   jurisdiction
-   tax_year
-   topic
-   source_authority
-   effective_from
-   effective_to
-   publication_date
-   last_verified_at
-   source_url
-   document_version

Retrieve only rules relevant to the user's province and tax year. If
current official information cannot be verified, say so and avoid a
definitive answer.

------------------------------------------------------------------------

# 9. Recommended technology stack

## MVP stack

  -----------------------------------------------------------------------
  Layer                               Recommendation
  ----------------------------------- -----------------------------------
  Frontend                            Next.js, React, TypeScript

  UI                                  Tailwind CSS, shadcn/ui

  Charts                              Recharts

  API                                 Python, FastAPI, Pydantic

  ORM/migrations                      SQLAlchemy, Alembic

  Database                            PostgreSQL

  Cache/background jobs               Redis; add a worker when required

  Authentication                      Established identity provider; MFA

  File storage                        Private encrypted object storage

  AI orchestration                    LangGraph

  LLM                                 Provider abstraction; select model
                                      based on privacy, quality and cost

  RAG                                 Qdrant, Docling, embeddings and
                                      reranking

  Observability                       Structured logs, metrics and AI
                                      tracing

  Deployment                          Docker initially; managed cloud
                                      services

  CI/CD                               GitHub Actions

  Infrastructure                      Terraform when deployment
                                      environment is selected
  -----------------------------------------------------------------------

Start as a modular monolith. Do not introduce microservices or
Kubernetes before scale and operational needs justify them.

------------------------------------------------------------------------

# 10. High-level system architecture

``` text
                 NEXT.JS WEB APP
                       |
                 FASTAPI BACKEND
                       |
       +---------------+----------------+
       |               |                |
       v               v                v
  TAX MODULE      FINANCE MODULE    DOCUMENT MODULE
       |               |                |
       +---------------+                |
                       |                |
                  POSTGRESQL       PRIVATE STORAGE
                       |
                TAX RULE REGISTRY
                       |
              CALCULATION SERVICES
                       |
                 SCENARIO ENGINE
                       |
             AI ORCHESTRATION LAYER
                       |
             RAG / QDRANT KNOWLEDGE
```

Suggested backend modules: - `identity` - `profiles` - `income` -
`expenses` - `tax` - `scenarios` - `registered_accounts` -
`investments` - `corporate` - `family` - `retirement` - `documents` -
`recommendations` - `knowledge_base` - `audit`

------------------------------------------------------------------------

# 11. Initial database model

Start with a normalized relational model. The following is a logical
inventory, not a final migration script.

  -----------------------------------------------------------------------
  Table                               Key fields/purpose
  ----------------------------------- -----------------------------------
  users                               Identity-provider subject, status,
                                      timestamps

  financial_profiles                  Province, household and planning
                                      preferences

  employment_profiles                 Employment type, compensation and
                                      benefits

  corporations                        Legal/business profile, fiscal year
                                      and ownership

  income_records                      Amount, type, date, source and tax
                                      year

  expense_records                     Amount, category, business-use
                                      percentage, receipt

  tax_rule_versions                   Jurisdiction, year, effective
                                      dates, source and approval

  tax_calculations                    Inputs snapshot, outputs, rule
                                      version and timestamp

  financial_scenarios                 Scenario type, assumptions and
                                      comparison group

  registered_accounts                 Owner, account type, institution
                                      and balance

  contribution_records                Amount, date, tax year and account

  investment_accounts                 Owner, registration type and
                                      provider

  investment_holdings                 Asset, units, market value and cost
                                      basis

  investment_transactions             Buys, sells, distributions and fees

  financial_goals                     Goal, target, date and priority

  recommendations                     Evidence, estimated impact,
                                      assumptions and status

  documents                           Storage key, type, extraction
                                      status and owner

  document_extractions                Candidate fields, confidence and
                                      user approval

  deadlines                           Jurisdiction, deadline type, tax
                                      year and source

  audit_logs                          Actor, action, object and timestamp
  -----------------------------------------------------------------------

Use tenant isolation and ownership checks on every financial record.
Keep audit logs append-only where practical.

------------------------------------------------------------------------

# 12. API outline

Example REST endpoints:

``` text
POST   /api/v1/profile
GET    /api/v1/profile

POST   /api/v1/income
GET    /api/v1/income?tax_year=2026

POST   /api/v1/tax/calculate/personal
POST   /api/v1/tax/calculate/corporate
POST   /api/v1/scenarios/compare
POST   /api/v1/scenarios/salary-dividend

GET    /api/v1/accounts
POST   /api/v1/accounts
POST   /api/v1/accounts/{id}/contributions
POST   /api/v1/accounts/{id}/withdrawals

GET    /api/v1/investments/portfolio
POST   /api/v1/investments/transactions
POST   /api/v1/investments/projections

POST   /api/v1/documents
POST   /api/v1/documents/{id}/extract
POST   /api/v1/documents/{id}/confirm

GET    /api/v1/recommendations
POST   /api/v1/assistant/chat

GET    /api/v1/deadlines
GET    /api/v1/reports/net-worth
GET    /api/v1/reports/tax-summary
```

All endpoints need authentication, authorization, input validation, rate
limits and audit logging. Use idempotency keys for financial record
creation where duplicate submissions are possible.

------------------------------------------------------------------------

# 13. UI information architecture

``` text
WEALTHPILOT CANADA
|
+-- Dashboard
|
+-- My Finances
|   +-- Financial Profile
|   +-- Income
|   +-- Expenses
|   +-- Assets & Liabilities
|   +-- Net Worth
|
+-- Tax Management
|   +-- Tax Calculator
|   +-- T4 vs Incorporation
|   +-- Sole Proprietor Comparison
|   +-- Salary vs Dividends
|   +-- Tax Opportunities
|   +-- Corporate Tax
|   +-- Tax Documents
|
+-- Savings & Investments
|   +-- TFSA
|   +-- RRSP
|   +-- FHSA
|   +-- RESP
|   +-- RDSP
|   +-- Non-Registered
|   +-- Corporate Investments
|   +-- Portfolio Analytics
|
+-- Planning
|   +-- Retirement
|   +-- Family
|   +-- Education
|   +-- Debt
|   +-- Financial Independence
|
+-- Business
|   +-- Corporate Profile
|   +-- Expenses
|   +-- Payroll
|   +-- Dividends
|   +-- Retained Earnings
|   +-- HST
|
+-- AI Assistant
|   +-- Ask a Question
|   +-- Tax Intelligence
|   +-- Scenario Explanations
|   +-- Financial Reports
|
+-- Settings
    +-- Security
    +-- Connected Accounts
    +-- Data & Privacy
```

------------------------------------------------------------------------

# 14. Security, privacy and compliance workstream

This product handles highly sensitive financial data. Security and
compliance are release blockers, not later enhancements.

Minimum controls: - TLS in transit and encryption at rest. - MFA and
secure account recovery. - Least-privilege access control. - Tenant
isolation and object-level authorization. - Secrets management; never
commit credentials. - Secure file scanning and private object storage. -
Audit trails for data access and changes. - Data retention and deletion
workflows. - Backups and tested restoration. - Security testing and
dependency scanning. - No use of customer financial data for model
training without explicit, informed consent. - Minimize SIN, account
numbers and other identifiers; avoid collecting them unless essential. -
Document consent and purpose for every external data connection.

Legal review should cover PIPEDA and applicable provincial privacy laws,
securities and investment-advice requirements,
tax-preparation/representation boundaries, consumer protection,
anti-spam obligations and any payment-card requirements.

Before personalized investment recommendations, portfolio management,
referrals or trade execution are offered, obtain specialist Canadian
regulatory advice. The regulatory outcome depends on the exact product
design and business model.

------------------------------------------------------------------------

# 15. External integrations

## MVP

-   Manual entry.
-   CSV import/export.
-   Secure document upload.
-   Downloadable reports.

## Later

Evaluate financial-data providers such as Plaid, Flinks or Yodlee, and
brokerage/investment data connections where supported. Confirm Canadian
institution coverage, contractual permissions, API capabilities, consent
requirements and commercial terms before committing.

Do not store bank passwords. Prefer authorized token-based connections
through approved providers.

------------------------------------------------------------------------

# 16. MVP scope and acceptance criteria

## MVP features

1.  User profile and Ontario tax residence.
2.  Tax-year selection and versioned rule registry.
3.  Federal and Ontario personal tax estimate.
4.  Payroll estimate for T4 employment.
5.  Sole-proprietor estimate.
6.  Incorporated contractor scenario.
7.  Salary/dividend/retained-earnings comparison.
8.  TFSA, RRSP and FHSA planning calculators.
9.  Basic income, expense and net-worth tracking.
10. Scenario comparison dashboard.
11. Source-linked explanations and downloadable report.
12. Audit log and secure user data separation.

## MVP acceptance criteria

-   Every calculation identifies the tax year and jurisdiction.
-   Every result includes inputs, assumptions, exclusions and rule
    version.
-   The same inputs and rule version reproduce the same result.
-   Boundary tests pass for all supported brackets and limits.
-   T4 and contractor scenarios use equivalent economic assumptions.
-   HST is not counted as business revenue or profit.
-   Salary and dividends are not treated as interchangeable.
-   Corporate and personal tax are both included in incorporated
    comparisons.
-   The application flags missing contribution-room data.
-   AI responses cite the underlying official sources and tax-engine
    outputs.
-   No recommendation is shown without eligibility conditions and
    limitations.
-   Users can export and delete their data through defined workflows.

------------------------------------------------------------------------

# 17. Delivery roadmap

Indicative roadmap for one experienced primary developer, with
professional tax/legal review and design support as needed.

  ------------------------------------------------------------------------
  Phase                 Work                           Indicative duration
  --------------------- --------------------- ----------------------------
  0                     Discovery, user                         1--2 weeks
                        stories, tax expert   
                        review and UX         
                        wireframes            

  1                     Repo, authentication,                      2 weeks
                        profile, database and 
                        audit foundation      

  2                     Versioned                               3--4 weeks
                        federal/Ontario tax   
                        engine and tests      

  3                     T4, sole proprietor                     2--3 weeks
                        and incorporated      
                        comparisons           

  4                     Salary/dividend and                     2--3 weeks
                        corporate cash-flow   
                        model                 

  5                     TFSA, RRSP and FHSA                        2 weeks
                        calculators           

  6                     Income/expense                             2 weeks
                        tracking and          
                        dashboard             

  7                     RAG knowledge base                      2--3 weeks
                        and grounded AI       
                        explanations          

  8                     Security, QA, CPA                       2--3 weeks
                        review and deployment 
  ------------------------------------------------------------------------

This is a planning estimate. Full national tax coverage, complex
corporate rules, external integrations and regulated investment features
require additional time.

------------------------------------------------------------------------

# 18. Build sequence: first 30 working days

## Week 1 --- Foundation

-   Create monorepo or clearly separated frontend/backend repositories.
-   Set up Next.js, FastAPI, PostgreSQL, SQLAlchemy and Alembic.
-   Implement authentication and user ownership.
-   Define tax-year and jurisdiction configuration.
-   Write initial user stories and wireframes.

## Week 2 --- Tax rules foundation

-   Create versioned tax-rule data structures.
-   Implement federal and Ontario bracket calculations using Decimal.
-   Implement basic credits, surtaxes and Ontario Health Premium as
    separate tested components.
-   Add CPP, CPP2 and EI modules using verified tax-year tables.
-   Create calculation result and assumptions schemas.

## Week 3 --- First comparison workflow

-   Build T4 salary calculator.
-   Build sole-proprietor calculator.
-   Build incorporated scenario inputs and corporate tax model.
-   Add salary expense, employer payroll cost and retained earnings.
-   Add warnings for unverified SBD/PSB assumptions.

## Week 4 --- User-facing MVP

-   Build side-by-side comparison UI.
-   Add RRSP, TFSA and FHSA planning screens.
-   Add saved scenarios and downloadable report.
-   Add test fixtures and regression suite.
-   Review sample cases with a Canadian CPA before showing results as
    production estimates.

------------------------------------------------------------------------

# 19. Suggested repository structure

``` text
wealthpilot-canada/
|
+-- apps/
|   +-- web/                  # Next.js application
|   +-- api/                  # FastAPI application
|
+-- packages/
|   +-- tax_engine/           # Deterministic tax calculations
|   +-- finance_engine/       # Cash flow and projections
|   +-- scenario_engine/      # Employment structure comparison
|   +-- rules_registry/       # Versioned tax/account rules
|   +-- ai_orchestration/     # LangGraph and RAG
|
+-- data/
|   +-- tax_rules/            # Reviewed rule data by year/jurisdiction
|   +-- source_registry/      # Official source metadata
|
+-- infrastructure/
|   +-- docker/
|   +-- terraform/
|
+-- docs/
|   +-- product/
|   +-- architecture/
|   +-- api/
|   +-- security/
|   +-- tax-methodology/
|
+-- tests/
|   +-- unit/
|   +-- integration/
|   +-- regression/
|   +-- scenario/
|
+-- README.md
```

------------------------------------------------------------------------

# 20. Key product risks and mitigations

  -----------------------------------------------------------------------
  Risk                                Mitigation
  ----------------------------------- -----------------------------------
  Incorrect tax rules                 Official-source registry, annual
                                      review, CPA sign-off and regression
                                      tests

  Stale contribution limits           Tax-year versioning and verified
                                      rule updates

  Misleading incorporation comparison Equivalent assumptions and combined
                                      personal/corporate tax model

  PSB/SBD misclassification           Risk questionnaire, conservative
                                      warnings and professional review

  Incorrect account room              User confirmation against CRA
                                      records; do not claim real-time CRA
                                      access

  AI hallucination                    Tool-based calculations,
                                      source-grounded RAG and refusal
                                      when evidence is missing

  Investment loss                     Scenario ranges, risk disclosure
                                      and no guaranteed-return claims

  Privacy breach                      Data minimization, encryption, MFA,
                                      audit and incident response

  Regulatory exposure                 Canadian legal review before
                                      personalized advice or execution

  Scope creep                         Ship the Ontario MVP before
                                      national expansion
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 21. Product decisions to keep explicit

1.  **Tax engine before AI:** calculation correctness is the foundation.
2.  **Ontario first, national-ready:** avoid building all provincial
    rules before validating the core product.
3.  **Planning before execution:** do not hold funds or place trades in
    the MVP.
4.  **Manual data first:** add financial integrations only after
    consent, coverage and provider terms are confirmed.
5.  **Explain every result:** users should be able to inspect
    assumptions and source rules.
6.  **Separate cash from tax deferral:** retained corporate earnings are
    not equivalent to personal after-tax cash.
7.  **Separate actuals from estimates:** imported/confirmed data must be
    visually distinct from projections.
8.  **Professional review:** tax and regulatory experts must review
    high-impact workflows before public launch.

------------------------------------------------------------------------

# 22. Launch checklist

### Product

-   [ ] Ontario user profile and tax-year selection.
-   [ ] T4, sole proprietor and incorporated comparison.
-   [ ] Salary/dividend scenario model.
-   [ ] TFSA, RRSP and FHSA calculators.
-   [ ] Income, expense and net-worth dashboard.
-   [ ] Scenario saving and report export.

### Tax accuracy

-   [ ] Official 2026 rule values verified.
-   [ ] Federal and Ontario calculations independently tested.
-   [ ] CPP/CPP2/EI values verified.
-   [ ] Corporate rates and SBD conditions verified.
-   [ ] PSB warnings reviewed by tax professional.
-   [ ] Historical rule versions reproducible.

### Security and privacy

-   [ ] MFA and access control.
-   [ ] Tenant isolation.
-   [ ] Encryption and secrets management.
-   [ ] Audit logging.
-   [ ] Data export/deletion process.
-   [ ] Privacy notice and consent flows.
-   [ ] Backup and recovery test.

### AI

-   [ ] AI cannot calculate tax without calling tax engine.
-   [ ] RAG retrieval filters jurisdiction and tax year.
-   [ ] Official citations shown.
-   [ ] Unsupported questions trigger uncertainty or escalation.
-   [ ] Extracted documents require user confirmation.

### Release

-   [ ] CPA/tax professional review.
-   [ ] Legal/regulatory review.
-   [ ] Security review.
-   [ ] Accessibility and usability testing.
-   [ ] Clear estimate and professional-advice disclaimers.

------------------------------------------------------------------------

# 23. Official reference starting points

Use these as the initial source registry. Verify the exact current-year
page and effective dates before implementing any numeric rule.

-   CRA individual tax rates:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets.html
-   CRA corporate tax rates:
    https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html
-   CRA RRSP information:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans.html
-   CRA TFSA information:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/tax-free-savings-account.html
-   CRA FHSA information:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/first-home-savings-account.html
-   CRA RESP information:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-education-savings-plans-resps.html
-   CRA RDSP information:
    https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-disability-savings-plan-rdsp.html
-   CRA payroll deductions:
    https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll.html
-   CRA business expenses:
    https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/business-expenses.html
-   CRA Personal Services Business:
    https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-income-tax-return/tax-implications-personal-services-business.html
-   Government of Ontario: https://www.ontario.ca/
-   Financial Consumer Agency of Canada:
    https://www.canada.ca/en/financial-consumer-agency.html
-   Ontario Securities Commission: https://www.osc.ca/
-   CIRO: https://www.ciro.ca/

------------------------------------------------------------------------

# 24. Recommended first development task

Start with a small, testable vertical slice rather than building every
screen at once:

**Build the Ontario 2026 T4 vs incorporated-contractor comparison.**

Deliver: 1. A profile form with province and tax year. 2. A T4 input
form. 3. An incorporated-contractor input form. 4. A versioned rules
registry. 5. A deterministic tax calculation package. 6. A side-by-side
comparison result. 7. A detailed calculation breakdown and assumptions.
8. Automated tests for every implemented rule.

Have the tax methodology reviewed before treating results as
production-grade. Once this workflow is accurate and understandable,
expand to sole proprietorship, registered accounts, investments and AI
explanations.

**The first milestone is not an AI chatbot. It is a trustworthy
financial calculation and comparison engine.**
