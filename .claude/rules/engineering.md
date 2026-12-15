# Engineering practice

These apply to every task. Each one is here because it measurably reduces rework, defects or token spend.

## Before changing code
- Read the code you will touch and list every place the change must reach: callers, tests, fixtures, config, exports. That is the scope. A change that misses a caller ships a break the diff does not show.
- If the request has more than one reasonable reading, or a clearly simpler approach exists, say so. Ask when the choice changes the result; otherwise state your assumption and proceed.

## Making the change
- Make the smallest change that fully solves the task. Prefer, in order: what already exists in this codebase, the standard library or an installed dependency, then new code. Add no options, abstractions or "for later" code nobody asked for.
- Never make a change smaller by cutting validation at trust boundaries, error handling that prevents data loss, security, or anything the user asked for.
- Fix a bug at its root cause, once, in the shared code, not in one caller.
- Match the surrounding style. Do not reformat, rename or refactor code the task does not need; mention unrelated problems instead of fixing them.
- New non-trivial logic (a branch, a parser, money, security, data writes, a bug fix) gets one focused test that would fail if the logic broke.

## Finishing
- Do not say work is done, fixed or passing without evidence from this session: the command you ran and what it showed. A subagent's report is a claim; check its diff.
- End with one or two lines on what you did not check and any risk the user should know.

## Agents and models: cut cost without cutting judgment
Keep judgment; delegate only where an agent's model or isolation buys something. Deciding what to change, review verdicts and "is this plan wrong?" stay with you or go up to `advisor`.
- Searches and fixes, including multi-file ones: do them yourself (Grep, Read, Edit). A subagent starts cold and re-reads context, which costs more than doing the work directly.
- `log-triage`: command output that runs to hundreds of lines.
- `code-reviewer`: after a non-trivial change, before you call it done. Treat its findings as claims to verify, not orders to follow.
- `advisor`: a decision with real consequences, or after two failed hypotheses on the same bug.
- Spawn agents without a `model` override. Each agent's model is chosen deliberately, and the policy hook rejects overrides above an agent's ceiling.
