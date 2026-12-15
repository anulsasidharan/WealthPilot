---
name: verify-done
description: Evidence check before any claim that work is complete. Use right before saying a task is done, fixed, passing or ready, before committing or opening a pull request, and whenever a subagent reports success. A claim without fresh evidence is the main way broken work gets shipped as finished.
---

# Verify before claiming done

For each claim you are about to make: name the command that proves it, run it now (after your last edit), read the result (exit code, failure count, the actual output), then state the claim together with that evidence, or state the real status.

| Claim | Evidence that counts | Not enough |
|---|---|---|
| Tests pass | Test command output with 0 failures, run after the last edit | An earlier run; "should pass" |
| Bug fixed | The original reproduction now behaves correctly, and a test for it fails without the fix | The code changed |
| A regression test is real | It failed before the fix (or with the fix reverted) and passes after | It passes once |
| Nothing else broke | The neighbouring tests pass; for suite-wide claims, failures compared against a baseline from a clean tree | A raw failure count |
| A subagent did the work | `git diff` shows the change and you checked it against the request | The subagent's summary |
| Requirements met | Each requirement in the request checked off one by one | Tests passing |

Then report in three short parts: what you verified (with the command), what you did not verify and why, and any remaining risk.
