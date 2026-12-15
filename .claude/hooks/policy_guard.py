"""Claude Code policy hook: model-tier ceilings for subagent spawns and an audit log of
every spawn with the model that actually ran.

Wired in .claude/settings.json for PreToolUse(Agent) and PostToolUse(Agent). Shell-command
guards are deliberately NOT here: native permission rules (permissions.ask/deny) cost no
process spawn and match every subcommand, which a hook cannot do as reliably.
Policy lives in policy.json next to this file; policy.local.json (gitignored) overrides it
per developer. Stdlib only, Python 3.8+.

Design rules:
  * Fail open. Unreadable input, a broken policy file or an internal error exits 0 with no
    decision, so a policy problem never blocks development work. settings.json also sets
    onFailure=continue, which covers a missing interpreter.
  * Deny, never silently rewrite. A denied call carries a reason Claude can act on. Swapping
    the model behind Claude's back would make behaviour and cost impossible to reason about.
  * Privacy. Prompts are never logged, only their length.
"""
from __future__ import annotations

import copy
import datetime as _dt
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, TextIO, Tuple

TIERS: Dict[str, int] = {"haiku": 1, "sonnet": 2, "opus": 3, "fable": 4}
AGENT_TOOLS = ("Agent", "Task")  # "Task" is the tool's older name

DEFAULT_POLICY: Dict[str, Any] = {
    "mode": "enforce",  # "enforce" | "log_only"
    "agents": {
        "default_max_tier": "sonnet",
        "max_tier": {},  # agent name -> tier name
        "deny_hint": "Spawn it without a model override; its definition already sets the right model.",
    },
    "log": {"enabled": True, "path": ".claude/logs/policy-events.jsonl", "max_bytes": 5_000_000},
}

Decision = Tuple[Optional[str], str]  # (None | "ask" | "deny", reason)


def tier_of(model: str) -> Optional[int]:
    """Tier of a model alias or ID ('opus', 'claude-sonnet-5-5[1m]'); None if unknown."""
    lowered = model.lower()
    for name, tier in TIERS.items():
        if name in lowered:
            return tier
    return None


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Return base updated by override; nested dicts merge, everything else is replaced."""
    merged = copy.deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = deep_merge(merged[key], value)
        else:
            merged[key] = copy.deepcopy(value)
    return merged


def load_policy(hooks_dir: Path) -> Tuple[Dict[str, Any], List[str]]:
    """Defaults, then policy.json, then policy.local.json. Bad files are skipped with a warning."""
    policy = copy.deepcopy(DEFAULT_POLICY)
    warnings: List[str] = []
    for name in ("policy.json", "policy.local.json"):
        path = hooks_dir / name
        if not path.is_file():
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("top level must be a JSON object")
            policy = deep_merge(policy, data)
        except (OSError, ValueError) as exc:
            warnings.append(f"{name} ignored: {exc}")
    return policy, warnings


def _agent_ceiling(agent: str, agents_cfg: Dict[str, Any]) -> str:
    max_tier = agents_cfg.get("max_tier") or {}
    candidates = [agent]
    if ":" in agent:  # plugin-scoped name, e.g. "my-plugin:reviewer"
        candidates.append(agent.rsplit(":", 1)[1])
    for name in candidates:
        if name in max_tier:
            return str(max_tier[name])
    return str(agents_cfg.get("default_max_tier", "sonnet"))


def decide_agent(tool_input: Dict[str, Any], policy: Dict[str, Any]) -> Decision:
    """Deny a per-call model override above the agent's ceiling. No override -> no decision."""
    agent = str(tool_input.get("subagent_type") or "general-purpose").strip()
    requested = str(tool_input.get("model") or "").strip()
    if not requested:
        return None, "no model override"
    requested_tier = tier_of(requested)
    if requested_tier is None:
        return None, f"unknown model {requested!r}; not enforced"
    agents_cfg = policy.get("agents") or {}
    ceiling_name = _agent_ceiling(agent, agents_cfg)
    ceiling = TIERS.get(ceiling_name.lower())
    if ceiling is None:
        return None, f"invalid ceiling {ceiling_name!r} for {agent!r}; not enforced"
    if requested_tier <= ceiling:
        return None, "within ceiling"
    hint = str(agents_cfg.get("deny_hint") or "").strip()
    reason = (f"Model '{requested}' is above the '{ceiling_name}' ceiling for agent '{agent}'. "
              f"{hint}").strip()
    return "deny", reason



def append_log(project_dir: Path, log_cfg: Dict[str, Any], record: Dict[str, Any]) -> None:
    """Append one JSON line; rotate to <file>.1 past max_bytes. Never raises."""
    if not log_cfg.get("enabled", True):
        return
    try:
        path = project_dir / str(log_cfg.get("path") or DEFAULT_POLICY["log"]["path"])
        path.parent.mkdir(parents=True, exist_ok=True)
        max_bytes = int(log_cfg.get("max_bytes") or 0)
        if max_bytes > 0 and path.is_file() and path.stat().st_size > max_bytes:
            os.replace(path, path.with_name(path.name + ".1"))
        with path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    except (OSError, ValueError, TypeError):
        pass


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _emit(stdout: TextIO, decision: str, reason: str) -> None:
    stdout.write(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}))


def run(event: Dict[str, Any], hooks_dir: Path, env: Dict[str, str],
        stdout: TextIO, stderr: TextIO) -> int:
    hook = event.get("hook_event_name")
    tool = event.get("tool_name")
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        tool_input = {}
    if tool not in AGENT_TOOLS or hook not in ("PreToolUse", "PostToolUse"):
        return 0

    policy, warnings = load_policy(hooks_dir)
    enforce = str(policy.get("mode", "enforce")).lower() != "log_only"
    project_dir = Path(env.get("CLAUDE_PROJECT_DIR") or event.get("cwd") or ".")
    record: Dict[str, Any] = {
        "ts": _now(), "event": hook, "tool": tool,
        "session_id": event.get("session_id"), "tool_use_id": event.get("tool_use_id"),
        "agent_id": event.get("agent_id"), "caller_agent_type": event.get("agent_type"),
    }
    decision: Optional[str] = None
    reason = ""

    if hook == "PostToolUse":
        response = event.get("tool_response")
        response = response if isinstance(response, dict) else {}
        record.update({
            "subagent_type": tool_input.get("subagent_type") or "general-purpose",
            "requested_model": tool_input.get("model"),
            "resolved_model": response.get("resolvedModel"),
            "status": response.get("status"),
        })
        for key in ("totalDurationMs", "totalTokens", "totalToolUseCount", "usage"):
            if key in response:
                record[key] = response[key]
        append_log(project_dir, policy.get("log") or {}, record)
    else:
        decision, reason = decide_agent(tool_input, policy)
        record.update({
            "subagent_type": tool_input.get("subagent_type") or "general-purpose",
            "requested_model": tool_input.get("model"),
            "description": str(tool_input.get("description") or "")[:200],
            "prompt_chars": len(str(tool_input.get("prompt") or "")),
            "decision": decision or "allow", "reason": reason, "enforced": bool(decision and enforce),
        })
        append_log(project_dir, policy.get("log") or {}, record)

    for warning in warnings:
        stderr.write(f"policy_guard: {warning}\n")
    if decision and enforce:
        _emit(stdout, decision, reason)
    return 0


def main(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout, stderr: TextIO = sys.stderr,
         env: Optional[Dict[str, str]] = None, hooks_dir: Optional[Path] = None) -> int:
    try:
        raw = stdin.read()
        event = json.loads(raw) if raw.strip() else None
        if not isinstance(event, dict):
            return 0
        return run(event, hooks_dir or Path(__file__).resolve().parent,
                   dict(os.environ) if env is None else env, stdout, stderr)
    except Exception as exc:  # fail open: a policy bug must never block work
        stderr.write(f"policy_guard: internal error ignored ({type(exc).__name__}: {exc})\n")
        return 0


if __name__ == "__main__":
    sys.exit(main())
