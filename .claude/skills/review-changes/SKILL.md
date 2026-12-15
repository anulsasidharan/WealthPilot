---
name: review-changes
description: Independent high-signal review of uncommitted changes, a branch, or named files by the code-reviewer agent.
argument-hint: "[files | branch | 'staged' | what to focus on]"
context: fork
agent: code-reviewer
disable-model-invocation: true
---

Review this change: $ARGUMENTS

If no scope was given above, review the uncommitted changes (`git diff HEAD` plus untracked files), or the last commit if the working tree is clean. Follow your review procedure and return findings in your standard format.
