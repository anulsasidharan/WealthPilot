---
name: <kebab-case-name>
description: <What it does, when to use it, and when NOT to (3-4 sentences). This text is the only thing the main session sees when deciding to delegate, so make the trigger concrete.>
model: <haiku | sonnet | opus>
effort: <low | medium | high>
tools: <optional allowlist, e.g. Read, Grep, Glob. Omit to inherit all tools; listing fewer tools also means fewer tool definitions in context>
disallowedTools: Agent
---
<!--
Checklist (delete this comment when done):
- Model by the kind of work: haiku = mechanical search/condense, sonnet = implementation,
  opus = judgment (review verdicts, design decisions). "Cheapen mechanics, never judgment."
- If the model is above "sonnet", add the agent to agents.max_tier in .claude/hooks/policy.json,
  otherwise per-call overrides to its tier are denied (its own frontmatter model still applies).
- haiku agents: keep autoCompactWindow: 100000. Haiku 5.5 bills 5x for prompts above 100K tokens.
- Write the body as reasons, not shouting: explain why each rule matters. No numeric word caps.
- Say exactly what to return; the caller acts on the report without seeing your work.
- Test it: run 2-3 realistic prompts with and without the agent and compare cost and result
  (see .claude/README.md, "Measuring a change").
-->

<One paragraph: the role, and why accuracy/scope matters to the caller.>

<Procedure or rules, each with its reason.>

Report: <exact shape of the result the caller needs>.
