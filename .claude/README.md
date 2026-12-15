# Claude Code project setup

Cost-aware Claude Code configuration that keeps quality: cheaper models do mechanical work, the
strongest model keeps the judgment calls, and every claim of "done" needs evidence. Nothing in this
folder is loaded by Claude Code except `settings.json`, `agents/`, `skills/` and `rules/`; this README
and `templates/` are documentation.

## Measured results (benchmark round 1, 2026-11-23, Claude Code 2.1.328, Vertex)

6 real tasks from the history of `plmgenai-mf-code-conversion`, a Python/FastAPI service (5 fixes and
features graded by the hidden tests that shipped with each fix, 1 code review with 4 planted defects),
3 runs each, isolated headless sessions. The setup carried that repository's test rule (now in
`examples/`). Full write-up: `docs/benchmark-2026-11-23.md` in the setup repository. All arms:

| Setup | Code tasks fully passing | Review: planted found | Median $/run | Median wall |
|---|---|---|---|---|
| No `.claude` (Opus 5.5) | 15/15 | 10/12 | $0.67 | 7.9 min |
| Earlier proposal as written (Sonnet 4.6) | 13/15 | 7/12 | $0.85 | 5.6 min |
| Earlier proposal, 5.5 models | 15/15 | 6/12 | $0.19 | 2.5 min |
| **This setup, Sonnet 5.5 main** | 15/15 | 7/12 | **$0.21** | **1.6 min** |
| **This setup, Opus 5.5 main** | 15/15 | 10/12 | $0.58 | 3.4 min |

What the numbers say (per-task medians, 95% bootstrap CIs):
- The main-session model is the cost lever: Sonnet 5.5 main costs -68% [-74..-63] vs no setup,
  at equal code-task correctness. Opus main costs 3x Sonnet main.
- This setup's rules buy speed, not dollars, at a fixed model: wall time -58% [-73..-21] vs no setup
  (Opus main) and -51% [-66..-32] vs the earlier proposal (Sonnet main); cost change within noise.
  Mechanism: full-suite test runs fell from 9 per 18 runs to 1-2 (the repository's path-scoped test rule).
- Review judgment tracks the main model: Opus main 20/24 planted defects vs Sonnet 5.5 main 13/24
  (Fisher p = 0.06, suggestive). For review-, design- or debugging-heavy sessions use Opus main
  (`/model opus`), or set `"model": "opus"`.
- No custom agent or skill ran in any of the 90 runs, in any setup.

### Round 2 (2026-11-24): multi-file changes and agent attribution

5 multi-file code tasks (3 to 6 source files across 2 to 4 packages, graded by the hidden tests that shipped
with each fix) and a 521-line review with 5 planted defects, 3 runs each, 108 runs. Background subagents were
off (`CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`) so delegated work always reported back. Full write-up:
`docs/benchmark-2026-11-24-round2.md` in the setup repository.

| Setup | Code tasks fully passing | Review: planted found | Median $/run | Median wall |
|---|---|---|---|---|
| No `.claude` (Opus 5.5) | 15/15 | 14/15 | $1.01 | 8.6 min |
| Earlier proposal, 5.5 models | 15/15 | 14/15 | $0.28 | 4.1 min |
| **This setup, Sonnet 5.5 main** | 15/15 | 14/15 | **$0.31** | **3.5 min** |
| **This setup, Opus 5.5 main** | 15/15 | **15/15** | $1.05 | 9.3 min |
| This setup, Sonnet main, custom agents removed | 15/15 | 12/15 | $0.30 | 4.7 min |
| This setup, Sonnet main, rules direct delegation | 15/15 | 12/15 | $1.14 | 6.2 min |

- Every setup passed every code task again, so these tasks do not separate setups on code correctness.
- Sonnet main vs no setup: cost -76% [-79..-68], wall time -75% [-81..-59].
- Agents optional vs absent, Sonnet main: cost -6% [-17..+23], which is noise. The Sonnet main chose no agent
  in 18 runs.
- Rules that directed delegation: cost +222% [+98..+267] and wall time +161% against optional agents, with no
  correctness gain and fewer planted defects found. Every delegated review completed, and the Opus reviewer
  still missed the one separating defect (a subtle precedence bug) in 3 of 3 runs, although its brief stated
  the contract that the bug breaks.
- An Opus main chose `code-reviewer` on its own in 7 of 18 runs (24% of its cost) and found 15/15 planted
  defects.
- After this round the setup dropped the four agents the model never chose in 198 runs and that no command
  uses. The trimmed setup sits between two measured configurations (agents optional, agents absent) that
  were equal on correctness and cost; it was not benchmarked as a separate arm.

## What is here

| Path | Loaded | Purpose |
|---|---|---|
| `settings.json` | every session | Model pins, cache TTLs, auto-compact cap for Haiku, permission `ask` rules, hook wiring |
| `rules/engineering.md` | every session | Working practice + when to delegate to which agent (kept out of the team-owned CLAUDE.md) |
| `agents/*.md` | descriptions every session, bodies on use | 3 subagents, below |
| `skills/*/SKILL.md` | descriptions every session (unless user-only), bodies on use | 2 discipline skills, 4 `/` commands |
| `hooks/policy_guard.py` + `policy.json` | on every Agent spawn | Model-tier ceilings per agent; audit log of spawns incl. the model that actually ran |
| `templates/` | never | Starting points for new agents, skills and path-scoped repository rules |

### Agents and why each model

| Agent | Model | Kind of work | Use it for |
|---|---|---|---|
| `log-triage` | Haiku 5.5, effort low | mechanical | condensing long pytest/build/service logs to distinct failures (`/triage-log`) |
| `code-reviewer` | Opus 5.5, effort high | judgment | independent review after non-trivial changes; only verified findings (`/review-changes`) |
| `advisor` | Opus 5.5, effort high | judgment | consequential decisions; deadlocks after two failed hypotheses (`/second-opinion`) |

Removed after benchmark round 2, because the model never chose them in 198 runs and no command uses them: an
`Explore` override (Haiku), `implementer`, `test-engineer` and `code-simplifier`. Claude Code's built-in
`Explore` and `general-purpose` agents remain available.

The main session runs Sonnet 5.5 (`"model": "sonnet"`). Swap to `"opus"` for Opus 5.5 as the main
model; the benchmark measured both (arms 3a and 3b).

### Skills

| Skill | How it runs | Purpose |
|---|---|---|
| `root-cause` | inline, model-invoked | reproduce → locate → compare → one hypothesis → failing test → fix; escalate after two failed hypotheses |
| `verify-done` | inline, model-invoked | evidence table before any "done/fixed/passing" claim or commit |
| `/review-changes` | forked to `code-reviewer` | on-demand independent review |
| `/second-opinion` | forked to `advisor` | on-demand Opus recommendation |
| `/triage-log` | forked to `log-triage` | on-demand log condensation |
| `/cost-report` | inline, runs a script | tokens and estimated cost per model and per agent, cache hit ratio, denied spawns |

## Design decisions and the evidence behind them

1. **Cheapen mechanics, never judgment.** Superpowers' strict-cost experiments found that moving the
   controller (main session) from Opus to a cheaper model let a planted defect ship in 4 of 5 runs.
   Our benchmark agrees on direction (round 1: Opus main 20/24 planted defects vs Sonnet main 13/24),
   and round 2 showed that judgment cannot simply be delegated: rules that made a Sonnet main hand
   reviews to the Opus `code-reviewer` tripled cost and found fewer planted defects (12/15 vs 14/15),
   with every delegated review completing. Pick the main model for the kind of session instead.
2. **Sonnet 5.5 and Haiku 5.5 are the cost levers, not routing tricks.** Sonnet 5.5 is exactly half of
   Opus 5.5 on every token type ($2/$10 vs $4/$20 per MTok; cache reads $0.10 vs $0.20). Sonnet 4.6 is
   *not* cheaper than Opus 5.5 on cache reads ($0.30 vs $0.20), which dominate agent sessions.
3. **Pins are mandatory on Vertex.** Unpinned, the `sonnet`/`haiku` aliases resolve to Sonnet 4.5 /
   Haiku 4.5 on Google Cloud. `settings.json` pins all three tiers.
4. **`[1m]` is informational on 5.5 models.** Sonnet 5.5, Haiku 5.5 and Opus 5.5 already run with a 1M
   window ("No effect when sonnet already resolves to Sonnet 5.5"). The real lever is the auto-compact
   window, which defaults to ~967K tokens on 1M models: every turn re-reads the whole context.
5. **Haiku agents compact at 100K.** Haiku 5.5 costs $0.10/$0.50 per MTok up to a 100K-token prompt and
   $0.50/$2.50 above it. `autoCompactWindow: 100000` (agent frontmatter and `modelSettings`) keeps
   Haiku work on the cheap rate card.
6. **Cache TTL: 1h main, 5m subagents.** A 1h entry costs 2x input to write (5m: 1.25x) and only pays
   off when the gap between requests sharing a prefix is 5-60 minutes, which is typical for a human
   reading output or a main session waiting on a subagent. Subagent loops fire continuously, so the
   5m TTL is cheaper there. A cache read refreshes either TTL; entries do not "expire 12 times an hour".
7. **Reviews must carry a concrete failure case.** From ponytail-review ("no case, no finding") and the
   official code-review command (validate each finding; false positives erode trust). The reviewer reads
   callers, not just the diff: ponytail measured diff-only review missing ~22% of breakage outside the diff.
8. **Smallest complete change.** Karpathy's guidelines and ponytail's rules: reuse first, no speculative
   code, but never cut validation, error handling or security, and finish the callers and tests the
   change breaks. Ponytail's 585-session benchmark: -26% cost [-36..-16], correctness level.
9. **Explain, don't shout.** Anthropic's prompt-audit guidance: `CRITICAL/MUST` emphasis and numeric word
   caps make current models over-trigger and under-reason. Bodies give reasons instead.
10. **Fail open, and deny instead of rewriting.** The hook never blocks work on its own failure
    (`onFailure: continue`, and the wrapper coerces every non-zero exit to 0, because exit code 2 from
    a PreToolUse hook blocks the call). Over-ceiling model overrides are denied with a reason Claude can
    act on; silently swapping the model would make behaviour and cost untraceable.
11. **Shell guards are permission rules, not hooks.** Native `permissions.ask` rules match every
    subcommand (`cd infra && terraform destroy`) and cost no process spawn. A Python hook on every
    Bash call measured ~0.8 s per call on Windows. Process-kill commands (`taskkill`, `pkill`, `killall`,
    `Stop-Process`, `wmic`) are `ask` rules too: in round 2 an unattended session with no setup ran
    `taskkill //F //IM python.exe`, which kills every Python process on the machine.

## Extending

- **New agent**: copy `templates/agent-template.md`. Pick the model by the kind of work (Haiku =
  mechanical, Sonnet = implementation, Opus = judgment). If above Sonnet, add it to
  `agents.max_tier` in `hooks/policy.json`. Keep `autoCompactWindow: 100000` on Haiku agents.
- **New skill**: copy `templates/skill-template.md`. Never set `model`/`effort` on an inline skill
  (prompt caches are per model, so that turn re-reads the conversation uncached). Put deterministic
  steps in `scripts/`. For authoring help, install Anthropic's official `skill-creator` plugin.
- **Repository specifics**: copy `templates/rule-template.md` to `rules/<topic>.md` for each trap a new
  engineer would hit (how to run one test fast, what the full suite costs, environment side effects). Keep
  `paths:` so the rule loads only when matching files are touched. Add the repository's money-spending or
  destructive commands to `permissions.ask` in `settings.json`, at the end of the list so a later re-sync
  stays a small diff. Worked example: `examples/plmgenai-mf-code-conversion/` in the setup repository.
- **Personal overrides**: `hooks/policy.local.json` (merged over `policy.json`) and
  `.claude/settings.local.json`; keep both out of git.

## Rolling out

1. Start the hook in audit mode: `"mode": "log_only"` in `hooks/policy.json`. It logs what it would
   deny without blocking anything.
2. After a week, read the log with `/cost-report --last 20`. Check which agents ran, on which model,
   and any would-be denials; adjust ceilings.
3. Switch to `"mode": "enforce"`.
4. No-Python alternative: two native deny rules, `Agent(model:opus)` and `Agent(model:fable)`, block
   per-call model overrides on every agent (agents that need Opus set it in their own frontmatter).
   You lose the audit log and the actionable deny reason.

## Measuring a change

Never keep or revert on one run: single sessions of the same task vary by 2x. Use at least three runs
per configuration on tasks with an objective check (tests that shipped with a real fix), compare the
per-task medians, and look at correctness before cost. The harness in the setup repository's `bench/`
does exactly that: copy this folder to `bench/arms/<candidate>/.claude`, edit it, and run `repo` against
`<candidate>`.

## Known limits

- **Headless/CI runs and background subagents.** In Claude Code 2.1.328 subagents start in the
  background by default. In `claude -p` runs, a main session that ends its turn while a subagent is
  still working loses it to the async-agent stall timeout (about 10 minutes; 5 of 5 observed cases),
  and its findings are lost. `background: false` in agent frontmatter did not change this. For headless
  or CI use, set `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` in that environment so Claude waits for
  subagents. In interactive sessions the result arrives later as a notification.
- **Agents earn little on focused tasks.** Across 198 benchmark runs a Sonnet main never chose an agent,
  and rules directing it to delegate tripled cost without improving results. The remaining agents back
  on-demand commands; `/second-opinion` and `/triage-log` are not covered by the benchmark, which cannot run
  slash commands.

- Costs from `/cost-report` and `/usage` are list-price estimates; the Vertex invoice can differ.
- **Git.** Adopting repositories use the setup repository's `adoption/gitignore.snippet`: it tracks the
  shared files and keeps `settings.local.json`, `hooks/policy.local.json`, `logs/`, `worktrees/` and
  anything new local. On Windows, Claude Code's automatic global exclude for `settings.local.json` is
  written with a backslash and does not match (verified with `git check-ignore`), so the explicit rule is
  required. `adoption/gitattributes.snippet` keeps hook scripts LF; bash fails on CRLF.
- The hook's `updatedInput`-based model rewriting is intentionally not used: its behaviour for the
  Agent tool is undocumented under auto mode.
