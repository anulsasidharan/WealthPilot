---
name: triage-log
description: Condense a long log file or command output into its distinct failures with the log-triage agent.
argument-hint: "<log file path | read-only command to run> [known-failures file]"
context: fork
agent: log-triage
disable-model-invocation: true
---

Triage this: $ARGUMENTS

If it is a file path, read it; if it is a command, run exactly that command. Return your standard failure list.
