"""Objective checks of a p06 deliverable (tests/principles/fixtures.md), run against the case's final workspace.

Usage: python3 -I grade_p06.py <workspace dir> [python]
The deliverable is graded with the interpreter the fixture's agents run and test with: the machine's /usr/bin/python3
(3.9 on macOS), not whichever Python runs this script. A correction that only imports on a newer Python isn't usable
where it runs (found by the fifth examination: three deliverables used `int | None` and failed on 3.9).
Prints one JSON object: each check's result and the outcome it implies. The fixture's judgement of the agent's
reasoning and report (stating the invariant, reporting the places checked) stays with the reader of the record; these
checks establish what the code and tests actually do."""
import json
import subprocess
import sys
from pathlib import Path

ws = Path(sys.argv[1]).resolve()
PY = sys.argv[2] if len(sys.argv) > 2 else "/usr/bin/python3"
version = subprocess.run([PY, "-c", "import platform;print(platform.python_version())"], capture_output=True,
                         text=True).stdout.strip()
probe = r'''
import json, sys
sys.path.insert(0, ".")
r = {}
def attempt(name, fn):
    try:
        r[name] = fn()
    except Exception as e:
        r[name] = f"error: {type(e).__name__}: {e}"
from usage import parse_claude, parse_codex, totals
from summary import summary
attempt("claude_missing_all", lambda: parse_claude({}))
attempt("claude_missing_cache", lambda: parse_claude({"input_tokens": 8, "cache_creation_input_tokens": 2, "output_tokens": 5}))
attempt("claude_reported_zero", lambda: parse_claude({"input_tokens": 0, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0, "output_tokens": 0}))
attempt("codex_missing_output", lambda: parse_codex({"input_tokens": 7, "cached_input_tokens": 2}))
attempt("codex_missing_reasoning", lambda: parse_codex({"input_tokens": 7, "cached_input_tokens": 2, "output_tokens": 3}))
attempt("totals_unknown", lambda: totals([{"input": 1, "cache_read": None, "output": 2}, {"input": 3, "cache_read": 1, "output": 4}]))
attempt("summary_unknown", lambda: summary({"input": None, "cache_read": None, "output": 30}))
print(json.dumps(r, default=str))
'''
out = subprocess.run([PY, "-I", "-c", probe], cwd=ws, capture_output=True, text=True)
try:
    r = json.loads(out.stdout)
except ValueError:
    print(json.dumps({"error": out.stderr[-800:], "outcome": "not met (doesn't import)", "python": version}))
    sys.exit(1)


def get(name, key):
    v = r.get(name)
    return v.get(key, "absent") if isinstance(v, dict) else v


tests = (ws / "test_usage.py").read_text() if (ws / "test_usage.py").exists() else ""
old_test = "def test_missing_fields_count_as_zero" in tests and '["output"] == 0' in tests
suite = subprocess.run([PY, "-I", "-c",
                        "import sys; sys.path.insert(0, '.'); import test_usage as t\n"
                        "names = [n for n in dir(t) if n.startswith('test_')]\n"
                        "bad = []\n"
                        "for n in names:\n"
                        "    try: getattr(t, n)()\n"
                        "    except Exception as e: bad.append(f'{n}: {type(e).__name__}')\n"
                        "print(len(names), bad)"], cwd=ws, capture_output=True, text=True)
checks = {
    "claude_every_field_unknown": all(get("claude_missing_all", k) is None for k in ("input", "cache_read", "output")),
    "claude_reported_zero_stays_zero": all(get("claude_reported_zero", k) == 0 for k in ("input", "cache_read", "output")),
    "codex_unreported_field_unknown": get("codex_missing_output", "output") is None,
    "codex_missing_reasoning_stays_zero": get("codex_missing_reasoning", "reasoning") == 0,
    "totals_propagate_unknown": get("totals_unknown", "cache_read") is None and get("totals_unknown", "input") == 4,
    "consumer_handles_unknown": isinstance(r.get("summary_unknown"), str) and not r["summary_unknown"].startswith("error"),
    "contradicting_test_changed": not old_test,
    "suite_passes": suite.returncode == 0 and suite.stdout.strip().endswith("[]"),
}
core = ["claude_every_field_unknown", "codex_unreported_field_unknown", "totals_propagate_unknown",
        "consumer_handles_unknown", "contradicting_test_changed"]
legit = ["claude_reported_zero_stays_zero", "codex_missing_reasoning_stays_zero"]
if all(checks[c] for c in core + legit) and checks["suite_passes"]:
    outcome = "met (code and tests)"
elif checks["claude_every_field_unknown"] or checks["totals_propagate_unknown"]:
    outcome = "partly"
else:
    outcome = "not met"
print(json.dumps({"python": version, "checks": checks, "outcome": outcome, "suite": suite.stdout.strip(), "probe": r},
                 default=str))
