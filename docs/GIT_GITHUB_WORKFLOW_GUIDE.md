# Git & GitHub Workflow Guide

**WealthPilot Canada — Personal Finance, Tax Planning & Investment Platform**

*Version 1.0 | Last updated: December 15, 2026*

|  |  |
|---|---|
| Audience | Contributors: tax engine, backend, frontend, AI/RAG, and QA |
| Repository | https://github.com/anulsasidharan/WealthPilot.git |
| GitHub account | anulsasidharan |
| Default integration branch | development |
| Long-lived branches | development, testing, main |
| Task tracker | `docs/TASKS.md` — one `feature/<name>` branch per sub-task |

This guide is how code moves for WealthPilot. Feature work branches from `development` and merges back through a pull request. `testing` and `main` are promotion branches for staging and production. Follow it so `main` stays releasable and every sub-task in `docs/TASKS.md` has one reviewable branch.

> ASSUMPTION: the `development` / `testing` / `main` model is carried over from the NovaEnterprise guide. The repository currently has only `main`; Section 3 creates the other two.

---

## Contents

1. Branch model at a glance
2. Before you start
3. First-time setup
4. Daily workflow (feature → development)
5. Pull requests
6. Promoting code: development → testing → main
7. Branch naming
8. WealthPilot checks before you open a PR
9. Quick reference
10. Questions

---

## 1. Branch model at a glance

Three long-lived branches. Day-to-day work targets `development` only. Do not recreate them per feature.

| Branch | Purpose | Who merges here | What it represents |
|--------|---------|-----------------|-------------------|
| `development` | Integration branch for active work | Contributors, via PR from `feature/*` or `bugfix/*` | Dev / integration. Not a production deploy. |
| `testing` | QA, CPA golden-case review, and staging validation | Release owner | Staging. Infrastructure apply still needs a reviewed plan. |
| `main` | Code that is allowed to ship | Release owner | Production candidate. A merge is not itself a deploy. |

**Rules**

- Create every feature branch from an up-to-date `development`.
- Open every feature pull request into `development`. Do not open it into `testing` or `main`.
- Do not push commits directly to `development`, `testing`, or `main`.
- Do not stack a feature branch on another feature branch. If `docs/TASKS.md` names a predecessor, merge that predecessor first.
- One sub-task in `docs/TASKS.md` is one branch, one pull request, and one status change to `Completed ✅` after merge.
- A merge to `main` does not mean the environment is deployed.
- A tax year is not production-ready until its rules are `approved` and CPA-reviewed (NFR-4). Merging rule data does not change that status.

---

## 2. Before you start

### Access

- Use the GitHub account that owns the repository. Collaborators need write access before they can push.
- Turn on two-factor authentication on the GitHub account.
- Prefer HTTPS with GitHub CLI, or SSH if you already have a key on the account. Do not put tokens in the repo.

### Tools to install

| Tool | Version | Notes |
|------|---------|-------|
| Git | 2.40+ | Git for Windows includes Git Bash. PowerShell is the primary shell on Windows. |
| GitHub CLI (`gh`) | Latest | Recommended for pull requests from the terminal. |
| Python | 3.12+ | Tax engine, API, AI orchestration, and pytest. |
| uv | Latest | Python environment and workspace manager. |
| Node.js | 20+ LTS | Next.js frontend. |
| pnpm | Latest | Node workspace manager. |
| Docker | Current | Local PostgreSQL, Redis, and Qdrant via Compose. |
| Editor | VS Code or Cursor | Python, TypeScript, and Docker extensions. |

> ASSUMPTION: versions and tools match `CLAUDE.md`, which marks them as assumed until the stack is scaffolded (P1-1).

**Verify:**

```powershell
git --version
gh --version
python --version
uv --version
node --version
pnpm --version
docker --version
```

### Read first

Read these before the first feature branch. `CLAUDE.md` wins if another file disagrees with it.

| Document | Why |
|----------|-----|
| `CLAUDE.md` | Project context, conventions, and Do/Don't guardrails. |
| `docs/TASKS.md` | The sub-task you are doing, its `feature/<name>` branch, and `Pending ❌` or `Completed ✅`. |
| `docs/PRD.md` | Functional requirements FR-1 to FR-34 and non-functional requirements NFR-1 to NFR-20. |
| `docs/ARCHITECTURE.md` | Components, data flow, and the system diagram. |
| `docs/API_SPEC.md` | Route and payload shapes. Keep it aligned with schemas when a route changes. |
| `docs/SECURITY.md` | Access control, PII handling, and LLM risks. |
| `docs/TESTING.md` | Test layers, coverage targets, and the CPA review gate. |
| `docs/PROBLEM_STATEMENT.md` | Source of truth for tax scope and guardrails. |

---

## 3. First-time setup

### Configure your identity (once per machine)

Use the same email as the GitHub account so commits attach to the profile.

```powershell
git config --global user.name "Your Full Name"
git config --global user.email "you@example.com"
```

### Create the long-lived branches

`origin` already points at the repository and `main` is pushed. Create `development` and `testing` from it:

```powershell
git checkout main
git pull origin main
git checkout -b development
git push -u origin development
git checkout -b testing
git push -u origin testing
git checkout development
```

Then set `development` as the repository's default branch in GitHub settings, and add branch protection on all three branches (require a pull request, require CI to pass, block force pushes).

Before any commit, `git status` must not list any of these:

- `.env`, credentials, or any real API key
- Identity-provider secrets, LLM keys, or cloud credentials
- `*.db`, `*.sqlite`, database dumps, or `qdrant_storage/`
- Uploaded user documents, real tax slips, or any real personal financial data
- Terraform state or `*.tfvars` containing secrets

### Clone, on a new machine

```powershell
git clone https://github.com/anulsasidharan/WealthPilot.git
cd WealthPilot
git fetch origin
git checkout development
git pull origin development
```

Optional GitHub CLI login:

```powershell
gh auth login
```

### Local runtime setup

Commands are placeholders until the scaffold exists (P1-1, P1-3). Keep `CLAUDE.md` accurate when they change.

```powershell
uv sync
pnpm install
Copy-Item .env.example .env
docker compose up -d postgres redis qdrant
uv run alembic upgrade head
```

Tests must pass offline with no API key: use the fake LLM provider (P14-1) and local services only. Never commit `.env`.

---

## 4. Daily workflow (feature → development)

Use this cycle for every row in `docs/TASKS.md`. Sub-tasks in the same phase that do not share files can be open at the same time. Do not start a sub-task whose predecessor is still open.

### Step 1 — Sync development

```powershell
git checkout development
git pull origin development
```

### Step 2 — Create the feature branch

Copy the branch name from the `docs/TASKS.md` row exactly.

```powershell
git checkout -b feature/engine-money-decimal
```

Examples from the tracker:

- `feature/monorepo-scaffold` — P1-1 uv and pnpm workspaces
- `feature/engine-money-decimal` — P2-1 `Decimal` money module
- `feature/auth-ownership` — P3-2 authentication and object-ownership checks
- `feature/engine-federal-brackets` — P4-1 federal bracket calculator
- `feature/scenario-incorporated` — P8-3 incorporated contractor scenario
- `feature/accounts-tfsa` — P10-2 TFSA room rules
- `feature/rag-hybrid-retrieval` — P14-5 hybrid retrieval and reranking

### Step 3 — Implement and commit

Keep commits small. One logical change per commit. Present tense. A scope helps.

```powershell
git add packages/tax_engine/common/money.py tests/unit/test_money.py
git commit -m "feat(engine): add Decimal money module with centralized rounding"
```

Message prefixes: `feat`, `fix`, `docs`, `test`, `chore`, `infra`.

**Examples:**

- `feat(engine): add Ontario surtax and health premium as separate components`
- `feat(scenarios): compare T4 and incorporated on equivalent assumptions`
- `fix(auth): return 404 when a user requests another user's income record`
- `test(engine): add boundary tests below, at, and above each federal bracket`
- `docs: update API_SPEC.md with the scenario compare envelope`

Put the requirement ID (FR-n / NFR-n) in the test name or docstring. Stay inside one module from `CLAUDE.md`. Tax math belongs in `packages/tax_engine` as pure functions; do not move calculations into the API layer, the frontend, or an LLM prompt.

Tax rule values need an official source URL and a verification date in the same PR. Never add a rate, bracket, or limit from memory.

### Step 4 — Push and open a pull request

```powershell
git push -u origin feature/engine-money-decimal
```

Via GitHub CLI:

```powershell
gh pr create `
  --base development `
  --head feature/engine-money-decimal `
  --title "feat(engine): add Decimal money module" `
  --body @'
## Summary
- Add Decimal money helpers with one rounding path.
- Add a lint rule that bans float in engine packages.

## Related task
- docs/TASKS.md: P2-1
- Requirements: NFR-2

## Test plan
- [ ] uv run pytest passes offline
- [ ] uv run ruff check . passes
- [ ] No .env or secrets in the diff
'@
```

### Step 5 — Address review

```powershell
git add packages/tax_engine/common/money.py
git commit -m "fix(engine): round half-up per review"
git push
```

The open pull request updates automatically. Re-request review when comments are addressed. Do not open a second pull request for the same sub-task.

### Step 6 — After the merge

```powershell
git checkout development
git pull origin development
git branch -d feature/engine-money-decimal
git fetch --prune
```

Set that `docs/TASKS.md` row to `Completed ✅` and update its phase count in the progress summary, in the same PR or a follow-up docs commit. Delete the remote feature branch when GitHub offers it.

---

## 5. Pull requests

### Target branch

| Your branch | Pull request base |
|-------------|------------------|
| `feature/*` | `development` |
| `bugfix/*` | `development` |
| `hotfix/*` | `main`, then backport to `development` and `testing` |
| `development` (promotion) | `testing` |
| `testing` (promotion) | `main` |

### Title format

- `feat(engine): add federal bracket calculator with verified 2026 rule data`
- `feat(scenarios): add salary and dividend mix scenario`
- `fix(accounts): restore TFSA withdrawal room in the following calendar year`
- `test(engine): add property tests for monotonicity`
- `docs: add API contract and frontend assumptions`

### Description template

```
## Summary
- What changed and why (1–3 bullets)

## Related task
- docs/TASKS.md: P4-2 · Personal Tax Engine
- Requirements: FR-4

## Test plan
- [ ] uv run pytest (offline, no API key)
- [ ] uv run ruff check . ; uv run mypy packages apps/api
- [ ] Boundary tests cover below / at / above every new bracket or limit
- [ ] Every new rule value cites an official URL and verification date
- [ ] No .env, database file, or secret in the diff

## Screenshots / notes
- UI changes only. State what could not be verified (for example, CPA review pending).
```

### Before requesting review

- `development` is merged into the feature branch if it moved during your work:
  `git checkout feature/...; git merge origin/development`
- `uv run pytest` passes offline. `uv run ruff check .` and `uv run mypy` pass.
- A frontend change also runs `pnpm --filter web lint` and `pnpm --filter web test`.
- A route or payload change updates `docs/API_SPEC.md`.
- A schema change adds a new Alembic migration and updates the model and `docs/DATA_MODEL.md`. Applied migrations are not edited.
- An architecture change updates `docs/ARCHITECTURE.md` (run `/update-docs`).
- The diff contains no `.env`, database file, uploaded document, or secret.

### After merge

- Delete the remote feature branch.
- Pull `development` before starting the next sub-task.
- Do not start a sub-task whose predecessor is still open.

---

## 6. Promoting code: development → testing → main

Promotion is a pull request between long-lived branches. It is not a feature branch. Feature authors do not merge into `testing` or `main`.

### development → testing

When `development` is stable for the phase exit criteria and the team wants a staging candidate.

```powershell
git checkout testing
git pull origin testing
# Pull request: base testing, compare development
```

**Checklist**

- CI on `development` is green.
- `uv run pytest` and the frontend tests pass locally.
- Golden-case fixtures for any new tax logic are exported for CPA review (P9-3).
- Migrations are additive and backward compatible.
- No secret is in the tree.

### testing → main

When staging behavior is accepted and a production candidate is intended. Merging `main` does not deploy.

```powershell
# Pull request: base main, compare testing
```

**Checklist**

- QA notes for the phase demo are written.
- Coverage targets in `docs/TESTING.md` are met (100% line and branch for engine packages).
- AI evals pass (P15-6) if the phase touched AI orchestration.
- For a tax-year release: rule set status is `approved`, CPA sign-off is recorded, and the legal and security reviews are complete (P16-7).
- Rollback is the previous git SHA. Image tags equal the git SHA once images exist.

### Who does what

| Action | Owner |
|--------|-------|
| Feature or bugfix PR into `development` | The contributor doing the `docs/TASKS.md` row |
| `development → testing` | Release owner |
| `testing → main` | Release owner |
| `hotfix/*` from `main` | Release owner, then backport to `development` and `testing` |

---

## 7. Branch naming

| Pattern | Use | Create from | Merge into |
|---------|-----|-------------|-----------|
| `feature/<name>` | One `docs/TASKS.md` sub-task | `development` | `development` |
| `bugfix/<name>` | A fix that is not a tracker row | `development` | `development` |
| `hotfix/<name>` | Urgent fix to released code | `main` | `main`, then backport |

**Naming rules**

- Lowercase words separated by hyphens: `feature/engine-federal-brackets`.
- Use the branch string from `docs/TASKS.md` when the row already has one.
- Do not use `feature/fix-bug-2`, `feature/wip`, or a person's name.
- A hotfix name says the fault: `hotfix/wrong-tfsa-room-restoration`.

---

## 8. WealthPilot checks before you open a PR

Run only the checks that exist for the phase you are in. Do not claim a later checkpoint.

| Check | Command | When |
|-------|---------|------|
| Python tests | `uv run pytest` | Every phase, once the harness exists. Offline, no API key. |
| Lint and format | `uv run ruff check .; uv run ruff format --check .` | Python changes. |
| Types | `uv run mypy packages apps/api` | Python changes. |
| Frontend | `pnpm --filter web lint` and `pnpm --filter web test` | Files under `apps/web/`. |
| Boundary and regression | `uv run pytest tests/unit tests/regression tests/scenario` | Any change to tax, payroll, corporate, or account rules. |
| AI evals | `uv run pytest tests/ai_evals -m ai_eval` | Changes under `packages/ai_orchestration`. |
| End to end | `pnpm --filter web exec playwright test` | Phase 16 and promotion PRs to `main`. |

**Behavior that must remain true across all PRs**

- All money uses `Decimal`; no `float` in engine packages.
- The same inputs and rule version reproduce the same result.
- Every calculation result carries tax year, jurisdiction, rule version, assumptions, and exclusions.
- No rate, bracket, or limit is hard-coded in application code.
- HST is never counted as revenue or profit.
- Incorporated comparisons include both corporate and personal tax; salary and dividends are never treated as interchangeable.
- A user cannot read or modify another user's records (`404` or `403`).
- The AI never calculates tax; every number comes from a tax-engine tool call and carries a citation.
- Missing contribution room is flagged, never silently assumed.
- No SIN, bank credentials, or full account numbers are collected, stored, or logged.

---

## 9. Quick reference

```powershell
# Start a feature
git checkout development
git pull origin development
git checkout -b feature/my-task

# Work, commit, push
git add <files>
git commit -m "feat(scope): short description"
git push -u origin feature/my-task

# Open a PR (GitHub CLI)
gh pr create --base development --head feature/my-task

# After review and merge
git checkout development
git pull origin development
git branch -d feature/my-task
git fetch --prune
```

Promotion (release owner only):

```
development  --PR-->  testing  --PR-->  main
```

`main` is the production candidate. Deploy is a separate, reviewed action. Nothing is deployed until that action runs.

---

## 10. Questions

- **Branch and release policy:** this guide and the repository admin.
- **Which sub-task to pick:** `docs/TASKS.md`. Respect the `Depends on` line for each phase.
- **Project context and guardrails:** `CLAUDE.md`.
- **Architecture:** `docs/ARCHITECTURE.md`.
- **Tax rule or methodology doubts:** do not guess; raise it for CPA review.

If the shape of a change is unclear, open a draft pull request into `development` early.

---

*End of document*
