"""Unit tests for policy_guard.py. Stdlib only.

Run from the project root:  python -m unittest discover -s .claude/hooks/tests -v
"""
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HOOKS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HOOKS_DIR))
import policy_guard as pg  # noqa: E402


class GuardCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.hooks = self.tmp / "hooks"
        self.hooks.mkdir()
        shutil.copy(HOOKS_DIR / "policy.json", self.hooks / "policy.json")
        self.project = self.tmp / "project"
        self.project.mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def call(self, event, raw=None):
        out, err = io.StringIO(), io.StringIO()
        stdin = io.StringIO(raw if raw is not None else json.dumps(event))
        code = pg.main(stdin, out, err, env={"CLAUDE_PROJECT_DIR": str(self.project)}, hooks_dir=self.hooks)
        return code, out.getvalue(), err.getvalue()

    def log_lines(self):
        path = self.project / ".claude" / "logs" / "policy-events.jsonl"
        if not path.is_file():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    @staticmethod
    def agent_event(subagent_type="general-purpose", model=None, hook="PreToolUse", **extra):
        tool_input = {"subagent_type": subagent_type, "prompt": "secret prompt text", "description": "d"}
        if model is not None:
            tool_input["model"] = model
        event = {"hook_event_name": hook, "tool_name": "Agent", "tool_input": tool_input,
                 "session_id": "s1", "tool_use_id": "t1"}
        event.update(extra)
        return event


class AgentCeilings(GuardCase):
    def test_override_above_ceiling_is_denied(self):
        code, out, _ = self.call(self.agent_event("general-purpose", "opus"))
        self.assertEqual(code, 0)
        decision = json.loads(out)["hookSpecificOutput"]
        self.assertEqual(decision["permissionDecision"], "deny")
        self.assertIn("general-purpose", decision["permissionDecisionReason"])
        self.assertIn("advisor", decision["permissionDecisionReason"])

    def test_fable_on_default_agent_is_denied(self):
        _, out, _ = self.call(self.agent_event("general-purpose", "fable"))
        self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "deny")

    def test_opus_allowed_for_agents_with_opus_ceiling(self):
        for agent in ("advisor", "code-reviewer", "Plan"):
            _, out, _ = self.call(self.agent_event(agent, "opus"))
            self.assertEqual(out, "", agent)

    def test_downgrade_and_equal_tier_allowed(self):
        self.assertEqual(self.call(self.agent_event("general-purpose", "haiku"))[1], "")
        self.assertEqual(self.call(self.agent_event("general-purpose", "sonnet"))[1], "")

    def test_no_override_means_no_decision(self):
        self.assertEqual(self.call(self.agent_event("general-purpose"))[1], "")

    def test_full_model_id_with_suffix_is_classified(self):
        _, out, _ = self.call(self.agent_event("Explore", "claude-opus-5-5[1m]"))
        self.assertIn("deny", out)

    def test_unknown_model_is_not_enforced(self):
        self.assertEqual(self.call(self.agent_event("general-purpose", "mystery-model"))[1], "")

    def test_plugin_scoped_name_uses_bare_agent_ceiling(self):
        self.assertEqual(self.call(self.agent_event("my-plugin:advisor", "opus"))[1], "")

    def test_missing_subagent_type_treated_as_general_purpose(self):
        event = self.agent_event(model="opus")
        del event["tool_input"]["subagent_type"]
        self.assertIn("deny", self.call(event)[1])

    def test_legacy_task_tool_name_is_handled(self):
        event = self.agent_event("general-purpose", "opus")
        event["tool_name"] = "Task"
        self.assertIn("deny", self.call(event)[1])


class ModesAndOverrides(GuardCase):
    def test_log_only_mode_logs_but_does_not_block(self):
        (self.hooks / "policy.local.json").write_text(json.dumps({"mode": "log_only"}))
        _, out, _ = self.call(self.agent_event("general-purpose", "opus"))
        self.assertEqual(out, "")
        record = self.log_lines()[-1]
        self.assertEqual(record["decision"], "deny")
        self.assertFalse(record["enforced"])

    def test_local_override_merges_nested_keys(self):
        (self.hooks / "policy.local.json").write_text(
            json.dumps({"agents": {"max_tier": {"general-purpose": "opus"}}}))
        self.assertEqual(self.call(self.agent_event("general-purpose", "opus"))[1], "")
        # untouched team entries survive the merge
        self.assertEqual(self.call(self.agent_event("advisor", "opus"))[1], "")
        self.assertIn("deny", self.call(self.agent_event("Explore", "opus"))[1])

    def test_broken_policy_file_falls_back_to_defaults_with_warning(self):
        (self.hooks / "policy.json").write_text("{not json")
        _, out, err = self.call(self.agent_event("general-purpose", "opus"))
        self.assertIn("deny", out)  # built-in default ceiling is sonnet
        self.assertIn("policy.json ignored", err)

    def test_invalid_ceiling_is_not_enforced(self):
        (self.hooks / "policy.local.json").write_text(
            json.dumps({"agents": {"max_tier": {"general-purpose": "platinum"}}}))
        self.assertEqual(self.call(self.agent_event("general-purpose", "opus"))[1], "")



class RobustnessAndLogging(GuardCase):
    def test_bad_inputs_fail_open_silently(self):
        for raw in ("", "not json", "[1, 2]", "null", '"text"'):
            code, out, _ = self.call(None, raw=raw)
            self.assertEqual((code, out), (0, ""), raw)

    def test_non_dict_tool_input_is_tolerated(self):
        code, out, _ = self.call({"hook_event_name": "PreToolUse", "tool_name": "Agent", "tool_input": "x"})
        self.assertEqual((code, out), (0, ""))

    def test_unrelated_events_are_ignored(self):
        code, out, _ = self.call({"hook_event_name": "PreToolUse", "tool_name": "Edit", "tool_input": {}})
        self.assertEqual((code, out), (0, ""))
        self.assertEqual(self.log_lines(), [])

    def test_internal_error_fails_open(self):
        with mock.patch.object(pg, "run", side_effect=RuntimeError("boom")):
            code, out, err = self.call(self.agent_event("general-purpose", "opus"))
        self.assertEqual((code, out), (0, ""))
        self.assertIn("internal error ignored", err)

    def test_spawn_log_never_contains_prompt_text(self):
        self.call(self.agent_event("Explore"))
        record = self.log_lines()[-1]
        self.assertEqual(record["prompt_chars"], len("secret prompt text"))
        self.assertNotIn("secret prompt text", json.dumps(record))

    def test_post_tool_use_records_resolved_model(self):
        event = self.agent_event("Explore", hook="PostToolUse",
                                 tool_response={"status": "completed", "resolvedModel": "claude-haiku-5-5",
                                                "totalTokens": 1234, "content": "x"})
        code, out, _ = self.call(event)
        self.assertEqual((code, out), (0, ""))
        record = self.log_lines()[-1]
        self.assertEqual(record["resolved_model"], "claude-haiku-5-5")
        self.assertEqual(record["totalTokens"], 1234)
        self.assertNotIn("content", record)

    def test_log_rotates_past_max_bytes(self):
        (self.hooks / "policy.local.json").write_text(json.dumps({"log": {"max_bytes": 200}}))
        for _ in range(5):
            self.call(self.agent_event("Explore"))
        logs = self.project / ".claude" / "logs"
        self.assertTrue((logs / "policy-events.jsonl.1").is_file())
        self.assertLess((logs / "policy-events.jsonl").stat().st_size, 1000)

    def test_unwritable_log_does_not_break_decision(self):
        with mock.patch.object(Path, "open", side_effect=OSError("disk full")):
            _, out, _ = self.call(self.agent_event("general-purpose", "opus"))
        self.assertIn("deny", out)


if __name__ == "__main__":
    unittest.main()
