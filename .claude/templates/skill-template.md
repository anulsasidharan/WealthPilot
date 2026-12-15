---
name: <kebab-case-name>
description: <What it does and the concrete situations that should trigger it. Skills tend to under-trigger, so name the situations explicitly; this line is always in context, the body is loaded only when used.>
argument-hint: "<optional: what $ARGUMENTS should contain>"
# context: fork              # run in a fresh subagent; the body must then stand alone and pass $ARGUMENTS through
# agent: <agent-name>        # which agent runs a forked skill
# disable-model-invocation: true   # only the user can run it with /name (removes it from Claude's context)
# allowed-tools: Bash(python *)    # pre-approves tools for this turn only; it does NOT restrict tools
---
<!--
Checklist (delete this comment when done):
- Inline skills: do not set model or effort. Either one switches the model/effort for the turn,
  and prompt caches are per model, so that turn re-reads the conversation uncached.
- Keep SKILL.md short (under ~200 lines). Put long reference material in files next to it and
  say when to read them; put deterministic steps in scripts/ (cheaper and more reliable than
  having the model do arithmetic or parse logs).
- Explain why each step matters instead of writing ALWAYS/NEVER in capitals; current models follow
  instructions literally and over-apply emphatic rules.
-->

# <Title>

<Why this procedure exists, in one or two sentences.>

<Steps.>
