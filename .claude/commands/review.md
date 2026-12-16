---
description: Review the current diff against WealthPilot guardrails
---
Review `git diff` (and staged changes) against `CLAUDE.md` Do/Don't and `docs/SECURITY.md`. Check specifically:
- float used for money; hard-coded rates/limits; missing source URL on a rule
- missing tax year / jurisdiction / rule version in results
- missing ownership check on a new endpoint or query
- PII or financial amounts in logs
- LLM path computing numbers instead of calling the engine
- missing boundary or regression tests for new tax logic
Then delegate to the `code-reviewer` agent and verify its findings yourself. Report only confirmed problems with file:line.
