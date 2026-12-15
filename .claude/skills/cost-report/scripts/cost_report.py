"""Token usage and estimated cost of Claude Code sessions, per model and per agent.

Reads session transcripts under <config>/projects/<encoded project path>/ (config = CLAUDE_CONFIG_DIR
or ~/.claude), including subagent transcripts in <session>/subagents/, and the policy hook's
event log (.claude/logs/policy-events.jsonl). Stdlib only, Python 3.8+.

Costs are estimates at Anthropic first-party list prices (per million tokens, 2026-11). Vertex AI,
Bedrock and Foundry bill separately and may differ; pass --pricing FILE to use your own rates:
  {"claude-sonnet-5-5": {"input": 2.0, "output": 10.0, "cache_read_mult": 0.05}, ...}

Usage:
  python cost_report.py                       # most recent session of this project
  python cost_report.py --last 5              # five most recent sessions, aggregated
  python cost_report.py --session <id>        # one session
  python cost_report.py --all --json          # everything, machine-readable
  python cost_report.py --transcript-dir <dir> --session <id>   # explicit location
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

# model key -> (input $/MTok, output $/MTok, cache-read multiplier of input)
PRICES: Dict[str, Dict[str, float]] = {
    "claude-fable-5-2": {"input": 8.0, "output": 40.0, "cache_read_mult": 0.025},
    "claude-fable-5-1": {"input": 10.0, "output": 50.0, "cache_read_mult": 0.025},
    "claude-fable-5": {"input": 10.0, "output": 50.0, "cache_read_mult": 0.1},
    "claude-opus-5-5": {"input": 4.0, "output": 20.0, "cache_read_mult": 0.05},
    "claude-opus-5": {"input": 5.0, "output": 25.0, "cache_read_mult": 0.1},
    "claude-opus-4-8": {"input": 5.0, "output": 25.0, "cache_read_mult": 0.1},
    "claude-opus-4-7": {"input": 5.0, "output": 25.0, "cache_read_mult": 0.1},
    "claude-opus-4-6": {"input": 5.0, "output": 25.0, "cache_read_mult": 0.1},
    "claude-sonnet-5-5": {"input": 2.0, "output": 10.0, "cache_read_mult": 0.05},
    "claude-sonnet-5": {"input": 2.0, "output": 10.0, "cache_read_mult": 0.1},
    "claude-sonnet-4-6": {"input": 3.0, "output": 15.0, "cache_read_mult": 0.1},
    "claude-sonnet-4-5": {"input": 3.0, "output": 15.0, "cache_read_mult": 0.1},
    # Haiku 5.5 has two rate cards, chosen per request by prompt length (input + cache).
    "claude-haiku-5-5": {"input": 0.10, "output": 0.50, "cache_read_mult": 0.1,
                         "long_threshold": 100_000, "long_input": 0.50, "long_output": 2.50},
    "claude-haiku-4-5": {"input": 1.0, "output": 5.0, "cache_read_mult": 0.1},
}
WRITE_MULT = {"5m": 1.25, "1h": 2.0}
TOKEN_FIELDS = ("input", "output", "cache_read", "cache_write_5m", "cache_write_1h")


def encode_project(path: Path) -> str:
    return re.sub(r"[^A-Za-z0-9]", "-", str(path.resolve()))


def normalise_model(model: str) -> str:
    m = model.lower().split("[", 1)[0].split("@", 1)[0]
    m = re.sub(r"-\d{8}$", "", m)  # dated snapshot suffix, e.g. claude-haiku-4-5-20251001
    return m.split(".")[-1] if m.startswith(("us.", "eu.", "apac.", "global.", "anthropic.")) else m


def price_for(model: str, prices: Dict[str, Dict[str, float]]) -> Optional[Dict[str, float]]:
    m = normalise_model(model)
    for key in sorted(prices, key=len, reverse=True):  # longest key first: opus-5-5 before opus-5
        if key in m:
            return prices[key]
    return None


def usage_tokens(usage: Dict[str, Any]) -> Dict[str, int]:
    cc = usage.get("cache_creation") or {}
    w1h = int(cc.get("ephemeral_1h_input_tokens") or 0)
    w5m = int(cc.get("ephemeral_5m_input_tokens") or 0)
    total_write = int(usage.get("cache_creation_input_tokens") or 0)
    if w1h + w5m == 0 and total_write:  # older transcripts: no TTL split, assume 5m
        w5m = total_write
    return {"input": int(usage.get("input_tokens") or 0), "output": int(usage.get("output_tokens") or 0),
            "cache_read": int(usage.get("cache_read_input_tokens") or 0),
            "cache_write_5m": w5m, "cache_write_1h": w1h}


def request_cost(tokens: Dict[str, int], price: Optional[Dict[str, float]]) -> Optional[float]:
    if price is None:
        return None
    pin, pout = price["input"], price["output"]
    prompt = tokens["input"] + tokens["cache_read"] + tokens["cache_write_5m"] + tokens["cache_write_1h"]
    if "long_threshold" in price and prompt > price["long_threshold"]:
        pin, pout = price["long_input"], price["long_output"]
    return (tokens["input"] * pin + tokens["output"] * pout
            + tokens["cache_read"] * pin * price["cache_read_mult"]
            + tokens["cache_write_5m"] * pin * WRITE_MULT["5m"]
            + tokens["cache_write_1h"] * pin * WRITE_MULT["1h"]) / 1e6


def read_messages(path: Path) -> Dict[str, Dict[str, Any]]:
    """One record per API message id; a message is written as several transcript entries."""
    out: Dict[str, Dict[str, Any]] = {}
    try:
        handle = path.open(encoding="utf-8")
    except OSError:
        return out
    with handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if not isinstance(entry, dict) or entry.get("type") != "assistant":
                continue
            msg = entry.get("message") or {}
            usage, model, mid = msg.get("usage"), msg.get("model"), msg.get("id")
            if not (isinstance(usage, dict) and model and mid) or model == "<synthetic>":
                continue
            tokens = usage_tokens(usage)
            prev = out.get(mid)
            if prev is None or tokens["output"] >= prev["tokens"]["output"]:
                out[mid] = {"model": model, "tokens": tokens, "sidechain": bool(entry.get("isSidechain"))}
    return out


def session_files(project_dir: Path, session_id: str) -> List[Tuple[str, Path]]:
    """(agent label, transcript) pairs: the main session plus each subagent transcript."""
    files: List[Tuple[str, Path]] = []
    main = project_dir / f"{session_id}.jsonl"
    if main.is_file():
        files.append(("main", main))
    sub_dir = project_dir / session_id / "subagents"
    for transcript in sorted(sub_dir.glob("*.jsonl")) if sub_dir.is_dir() else []:
        label = "subagent"
        meta = transcript.with_name(transcript.stem + ".meta.json")
        try:
            label = json.loads(meta.read_text(encoding="utf-8")).get("agentType") or label
        except (OSError, ValueError):
            pass
        files.append((label, transcript))
    return files


def summarise(project_dir: Path, session_ids: Iterable[str],
              prices: Dict[str, Dict[str, float]]) -> Dict[str, Any]:
    by_model: Dict[str, Dict[str, Any]] = defaultdict(lambda: {**{f: 0 for f in TOKEN_FIELDS}, "requests": 0, "cost": 0.0})
    by_agent: Dict[str, Dict[str, Any]] = defaultdict(lambda: {"requests": 0, "cost": 0.0, "models": Counter(), "transcripts": 0})
    unpriced: Counter = Counter()
    seen: set = set()
    sessions = list(session_ids)
    for sid in sessions:
        for label, path in session_files(project_dir, sid):
            by_agent[label]["transcripts"] += 1
            for mid, rec in read_messages(path).items():
                if mid in seen:  # same message can appear in main (sidechain) and subagent files
                    continue
                seen.add(mid)
                agent = label if label != "main" or not rec["sidechain"] else "sidechain"
                model = normalise_model(rec["model"])
                cost = request_cost(rec["tokens"], price_for(rec["model"], prices))
                row = by_model[model]
                row["requests"] += 1
                for f in TOKEN_FIELDS:
                    row[f] += rec["tokens"][f]
                if cost is None:
                    unpriced[model] += 1
                else:
                    row["cost"] += cost
                    by_agent[agent]["cost"] += cost
                by_agent[agent]["requests"] += 1
                by_agent[agent]["models"][model] += 1
    totals = {f: sum(r[f] for r in by_model.values()) for f in TOKEN_FIELDS}
    prompt_total = totals["input"] + totals["cache_read"] + totals["cache_write_5m"] + totals["cache_write_1h"]
    return {
        "project_dir": str(project_dir), "sessions": sessions,
        "by_model": {k: dict(v) for k, v in sorted(by_model.items())},
        "by_agent": {k: {**v, "models": dict(v["models"])} for k, v in sorted(by_agent.items())},
        "totals": {**totals, "cost": round(sum(r["cost"] for r in by_model.values()), 6),
                   "cache_hit_ratio": round(totals["cache_read"] / prompt_total, 4) if prompt_total else None},
        "unpriced_models": dict(unpriced),
    }


def policy_summary(log_path: Path, session_ids: Iterable[str]) -> Optional[Dict[str, Any]]:
    if not log_path.is_file():
        return None
    wanted = set(session_ids)
    spawns: Counter = Counter()
    resolved: Dict[str, Counter] = defaultdict(Counter)
    denied: List[str] = []
    for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if wanted and rec.get("session_id") not in wanted:
            continue
        agent = rec.get("subagent_type") or "?"
        if rec.get("event") == "PreToolUse":
            spawns[agent] += 1
            if rec.get("decision") == "deny":
                denied.append(f"{agent} requested {rec.get('requested_model')}"
                              + ("" if rec.get("enforced") else " (log_only)"))
        elif rec.get("event") == "PostToolUse" and rec.get("resolved_model"):
            resolved[agent][rec["resolved_model"]] += 1
    return {"spawns": dict(spawns), "resolved_models": {k: dict(v) for k, v in resolved.items()}, "denied": denied}


def fmt_tokens(n: int) -> str:
    return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.1f}K" if n >= 1e3 else str(n)


def render(report: Dict[str, Any]) -> str:
    lines = [f"Sessions: {len(report['sessions'])}  ({report['project_dir']})", "",
             f"{'model':22} {'reqs':>5} {'input':>8} {'output':>8} {'cache rd':>9} {'wr 5m':>8} {'wr 1h':>8} {'est $':>9}"]
    for model, r in report["by_model"].items():
        lines.append(f"{model:22} {r['requests']:>5} {fmt_tokens(r['input']):>8} {fmt_tokens(r['output']):>8} "
                     f"{fmt_tokens(r['cache_read']):>9} {fmt_tokens(r['cache_write_5m']):>8} "
                     f"{fmt_tokens(r['cache_write_1h']):>8} {r['cost']:>9.4f}")
    t = report["totals"]
    hit = f"{t['cache_hit_ratio']:.1%}" if t["cache_hit_ratio"] is not None else "n/a"
    lines += [f"{'TOTAL':22} {'':>5} {fmt_tokens(t['input']):>8} {fmt_tokens(t['output']):>8} "
              f"{fmt_tokens(t['cache_read']):>9} {fmt_tokens(t['cache_write_5m']):>8} "
              f"{fmt_tokens(t['cache_write_1h']):>8} {t['cost']:>9.4f}",
              f"Cache hit ratio (cache reads / all prompt tokens): {hit}", "", "By agent:"]
    for agent, a in sorted(report["by_agent"].items(), key=lambda kv: -kv[1]["cost"]):
        models = ", ".join(f"{m} x{n}" for m, n in a["models"].items())
        lines.append(f"  {agent:22} ${a['cost']:.4f}  {a['requests']} requests  [{models}]")
    if report["unpriced_models"]:
        lines.append(f"Unpriced models (excluded from $): {report['unpriced_models']}  -> use --pricing")
    policy = report.get("policy")
    if policy:
        lines += ["", f"Agent spawns (policy log): {policy['spawns'] or 'none'}"]
        if policy["resolved_models"]:
            lines.append(f"Models that actually ran: {policy['resolved_models']}")
        lines.append(f"Denied spawns: {policy['denied'] or 'none'}")
    lines.append("\nEstimates at list prices; your provider invoice may differ.")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sel = ap.add_mutually_exclusive_group()
    sel.add_argument("--session", help="session id")
    sel.add_argument("--last", type=int, help="aggregate the N most recent sessions")
    sel.add_argument("--all", action="store_true", help="aggregate every session")
    ap.add_argument("--project", default=os.environ.get("CLAUDE_PROJECT_DIR") or ".", help="project root")
    ap.add_argument("--transcript-dir", help="transcript directory (default: derived from --project)")
    ap.add_argument("--pricing", help="JSON file with per-model rates, merged over the built-in table")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)

    prices = dict(PRICES)
    if args.pricing:
        try:
            prices.update(json.loads(Path(args.pricing).read_text(encoding="utf-8")))
        except (OSError, ValueError) as exc:
            print(f"cost_report: cannot read pricing file: {exc}", file=sys.stderr)
            return 2
    project = Path(args.project)
    config = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    tdir = Path(args.transcript_dir) if args.transcript_dir else config / "projects" / encode_project(project)
    if not tdir.is_dir():
        print(f"cost_report: no transcripts found at {tdir}", file=sys.stderr)
        return 1
    ordered = [p.stem for p in sorted(tdir.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)]
    if args.session:
        ids = [args.session]
    elif args.all:
        ids = ordered
    else:
        ids = ordered[: max(args.last or 1, 1)]
    if not ids:
        print(f"cost_report: no sessions in {tdir}", file=sys.stderr)
        return 1
    report = summarise(tdir, ids, prices)
    report["policy"] = policy_summary(project / ".claude" / "logs" / "policy-events.jsonl", ids)
    print(json.dumps(report, indent=2, default=str) if args.json else render(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
