---
name: second-opinion
description: Ask the advisor agent (Opus, read-only) for a recommendation on a consequential decision.
argument-hint: "<the decision or question, with the options you see>"
context: fork
agent: advisor
disable-model-invocation: true
---

Decision to advise on: $ARGUMENTS

Read the relevant code yourself before answering, and reply in your standard format.
