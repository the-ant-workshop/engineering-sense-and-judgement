"""Copy run records into the repository with local paths redacted.
Usage: python3 -I export_runs.py <src_dir> <dest_dir> <scratch_root>"""
import json, os, re, sys

KEEP = ["id", "prompt", "model", "claude_code_version", "permission_mode", "has_project_claude_md",
        "available_tools", "skills_invoked", "tools_used", "tool_calls", "tool_results",
        "permission_denials", "result", "cost_usd", "duration_ms"]
src, dest, scratch = sys.argv[1], sys.argv[2], sys.argv[3]
home = os.path.expanduser("~")
os.makedirs(dest, exist_ok=True)


def redact(s):
    if isinstance(s, list):
        return [redact(x) for x in s]
    if isinstance(s, dict):
        return {k: redact(v) for k, v in s.items()}
    if not isinstance(s, str):
        return s
    # A case's own run directory becomes <run>, so committed records still show whether reads left it.
    s = re.sub(re.escape(scratch) + r"[^\s`'\")]*?/runs/[^/\s`'\")]+", "<run>", s)
    s = re.sub(re.escape(scratch) + r"[^\s`'\")]*", "<scratch>", s)
    # Models sometimes retype paths with small changes, so also redact any temp path that slipped through.
    s = re.sub(r"(/private)?/tmp/[^\s`'\")]*", "<scratch>", s)
    return s.replace(home, "~")


for name in sorted(os.listdir(src)):
    if name.endswith(".json"):
        rec = json.load(open(os.path.join(src, name)))
        json.dump({k: redact(rec.get(k)) for k in KEEP}, open(os.path.join(dest, name), "w"), indent=2, ensure_ascii=False)
