#!/usr/bin/env bash
# Run a hook script from this directory with the first usable Python, passing stdin through.
# Usage (from settings.json): bash "$CLAUDE_PROJECT_DIR/.claude/hooks/run_python.sh" policy_guard.py
#
# Always fails open (exit 0). Exit code 2 from a PreToolUse hook BLOCKS the tool call, and Python
# itself exits 2 when it cannot open the script, so any non-zero status is reported on stderr and
# converted to 0: a missing interpreter, a bad path or a crash must never block development work.
# The Windows Store "python3" alias is skipped: it is a stub that opens the Store.
self="${0//\\//}"            # Windows paths may arrive with backslashes
script="${self%/*}/$1"
shift
if [ ! -f "$script" ]; then
  echo "claude hooks: $script not found; hook skipped" >&2
  exit 0
fi
for candidate in python3 python py; do
  path="$(command -v "$candidate" 2>/dev/null)" || continue
  case "$path" in *WindowsApps*) continue ;; esac
  "$path" -I "$script" "$@"
  rc=$?
  [ "$rc" -eq 0 ] || echo "claude hooks: $(basename "$script") exited $rc; ignored" >&2
  exit 0
done
echo "claude hooks: no Python interpreter found; $(basename "$script") skipped" >&2
exit 0
