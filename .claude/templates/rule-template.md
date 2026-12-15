---
# Copy to .claude/rules/<topic>.md in the adopting repository and fill in.
# `paths` makes the rule load only when Claude reads or edits a matching file, so it costs nothing in
# sessions that never touch those files. Remove `paths` only for guidance every session needs.
paths:
  - "src/test/**"
  - "**/*Test.java"
---
# <What this rule covers, e.g. "Running and writing tests in this repo">

Write only what a capable engineer new to this repository would get wrong. Each line should name the
trap and why it matters; skip anything the code, the build file or CLAUDE.md already makes obvious.

- How to run one test or one module quickly (exact command, working directory, interpreter or JDK).
- What the full suite costs (time, known failures) and when it is worth running.
- Environment traps: required env vars, files tests write outside the repo, network or cloud access.
- Conventions a reviewer will reject: fixtures to reuse, fakes to import instead of hand-written secrets.
