"""Convert raw `claude -p --output-format stream-json --verbose` streams (*.jsonl) into run records in the historical
runners' record format (docs/evaluation/README.md#case-format), for runs that drive the CLI directly (for example `--agent` isolation checks).
Usage: python3 -I convert_streams.py <streams_dir> <out_dir>. Fill in each record's prompt, then redact with export_runs.py."""
import json, os, sys

src, out = sys.argv[1], sys.argv[2]
for name in sorted(os.listdir(src)):
    if not name.endswith(".jsonl"): continue
    rec = {"id": "iso-" + name[:-6], "prompt": None, "tool_calls": [], "tool_results": [], "result": None}
    raw = open(os.path.join(src, name)).read()
    for line in raw.splitlines():
        try: ev = json.loads(line)
        except ValueError: continue
        if not isinstance(ev, dict): continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            rec.update(model=ev.get("model"), claude_code_version=ev.get("claude_code_version"),
                       available_tools=ev.get("tools"), permission_mode=ev.get("permissionMode"))
        m = ev.get("message")
        if isinstance(m, dict) and isinstance(m.get("content"), list):
            for c in m["content"]:
                if not isinstance(c, dict): continue
                if c.get("type") == "tool_use":
                    rec["tool_calls"].append({"by": ev.get("parent_tool_use_id") or "main", "id": c.get("id"), "name": c.get("name"), "input": c.get("input")})
                if c.get("type") == "tool_result":
                    o = c.get("content"); o = o if isinstance(o, str) else json.dumps(o)
                    rec["tool_results"].append({"id": c.get("tool_use_id"), "is_error": bool(c.get("is_error")), "content": o[:300]})
        if ev.get("type") == "result":
            rec.update(result=ev.get("result"), cost_usd=ev.get("total_cost_usd"), duration_ms=ev.get("duration_ms"), permission_denials=ev.get("permission_denials"))
    if rec["result"] is None and not rec["tool_calls"]:
        rec["result"] = "CLI output: " + raw.strip()[:300]
    json.dump(rec, open(os.path.join(out, rec["id"] + ".json"), "w"), indent=2)
    print(rec["id"], rec.get("permission_mode"), len(rec["tool_results"]), "results")
