---
name: cost-report
description: Token usage and estimated cost of this project's Claude Code sessions, per model and per agent, with cache hit ratio and denied agent spawns.
argument-hint: "[--session ID | --last N | --all] [--json]"
disable-model-invocation: true
allowed-tools: Bash(python *), Bash(python3 *), Bash(py *)
---

Run this from the project root and show its output unchanged:

`python .claude/skills/cost-report/scripts/cost_report.py $ARGUMENTS`

Then add at most three observations: the largest cost driver, the cache hit ratio, and any denied or unexpected agent spawns. Mention that the figures are estimates at list prices (the provider invoice may differ) and that `/usage` shows the live totals for the current session.
