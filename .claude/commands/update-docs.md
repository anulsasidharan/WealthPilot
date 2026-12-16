---
description: Sync docs with code after architecture, data or API changes
---
1. Inspect `git diff` and recent commits for changes to modules, tables, endpoints, commands or decisions.
2. Update only the affected doc: `ARCHITECTURE.md`, `DATA_MODEL.md`, `API_SPEC.md`, `TESTING.md`, `SECURITY.md`, `ROADMAP.md`/`TASKS.md`, and the commands block in `CLAUDE.md`.
3. Add an ADR to `DECISIONS.md` for any new decision; do not repeat content across files, link instead.
4. Keep `CLAUDE.md` under ~150 lines and every `@` import resolving.
5. Report what changed and anything left as an open question.
