---
description: Pick the next Pending task from docs/TASKS.md and plan it
---
1. Read `docs/TASKS.md`; choose the first `Pending ❌` task whose listed predecessors are `Completed ✅` (or the one in $ARGUMENTS). Work on its `feature/<repo-name>` branch.
2. Read the FR/NFR rows it cites in `docs/PRD.md` and the relevant sections of `docs/PROBLEM_STATEMENT.md`.
3. List scope: files, callers, tests, fixtures, docs to update. State assumptions; ask only if the choice changes the result.
4. Write a short plan and wait for approval before coding. Tests come with the change.
5. When finished, show the command output as evidence, set the task to `Completed ✅` in TASKS.md and update its phase count in the progress summary and run `/update-docs` if architecture, data or API changed.
