---
name: root-cause
description: Root-cause-first debugging. Use whenever a test fails, a bug or regression is reported, behaviour or output is unexpected, or a previous fix did not work, before proposing or making any fix. Especially when the cause seems obvious or time is short; guessed fixes are the most common source of rework.
---

# Debug: find the root cause before fixing

A fix made before the cause is known usually treats a symptom, and the real defect comes back somewhere else. Work through these steps in order.

1. **Reproduce.** Get the exact error, stack trace, input and command, and run it. If it does not reproduce reliably, gather more evidence (logs, the failing input, environment differences) instead of guessing.
2. **Locate.** Read the whole error. Trace the bad value backwards to where it is first wrong, which is often not where it crashes. Check what changed recently (`git log -p` / `git diff` on the files involved). In multi-layer flows (API → service → storage, job → handler → agent) find the boundary where good input becomes bad output, adding temporary logging at each boundary if needed.
3. **Compare.** Find similar code in this repo that works, and list every difference from the broken path.
4. **Hypothesise and test.** State one cause with its evidence ("X causes this because Y"). Test it with the smallest possible change or probe, one variable at a time.
5. **Fix with a test.** Write a test that fails for the reported reason. Fix the root cause once, in the shared code. Show the new test passing and the neighbouring tests still passing.

## When to stop and change approach
- A hypothesis that fails is information: form the next one from the new evidence. Do not stack fixes on top of a failed one.
- After two failed hypotheses, or three fixes that did not hold, stop and ask the `advisor` agent, giving it the evidence so far. Repeated failures usually mean the mental model of the system is wrong, not the last edit.
- If the cause is truly external (timing, environment, an upstream service), say so with the evidence, then make the failure visible (a log with context, a clear error) rather than hiding it.
- Remove temporary logging and probes before you finish.
