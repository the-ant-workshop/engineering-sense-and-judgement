"""Headless fixture runner for Claude Code, confined. Usage: python3.13 run_fixtures.py <cases.json> <out_dir> [parallel]
Each case: {id, prompt, and optionally: claude_md (text for a project CLAUDE.md), skills ({name: path} project-scoped
skill symlinks), agents ({name: path} project-scoped agent definition symlinks), files ({relative path: content}
written into the run directory), allow (tools to re-enable from the default disallow list), allowed_rules (permission rules such as
"Bash(python3 -m pytest:*)" that a user would approve), permission_mode}.
Every case runs inside the external harness’s confinement (tests/tools/confined.py): a probe battery must pass before the
batch starts, each case gets a fresh workspace under a neutral /private/tmp/es-fixtures-* path with auto memory off,
no MCP servers or connectors, and no tools that reach other sessions. The Claude binary is $CLAUDE_BIN or the
`claude` on PATH; $CLAUDE_MODEL selects a model (default: the binary's). Writes one JSON record per case to out_dir, with the case's stream and enforcement result under
out_dir/runs/<id>."""
import json, os, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import confined  # noqa: E402

DISALLOWED = ["Write", "Edit", "Bash", "NotebookEdit", "WebFetch", "WebSearch", "Agent", "SendMessage", "ListAgents"]
BINARY = Path(os.environ.get("CLAUDE_BIN") or shutil.which("claude") or "claude").resolve()
ROOT = None


def run(case, out_dir):
    out = Path(out_dir) / "runs" / case["id"]
    out.mkdir(parents=True, exist_ok=True)
    box = confined.Case("claude", BINARY, out)
    box.__enter__()
    cwd = str(box.ws)
    if case.get("claude_md"):
        open(os.path.join(cwd, "CLAUDE.md"), "w").write(case["claude_md"])
    for rel, content in (case.get("files") or {}).items():
        p = os.path.join(cwd, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(content)
    for name, path in (case.get("skills") or {}).items():
        os.makedirs(os.path.join(cwd, ".claude/skills"), exist_ok=True)
        link = os.path.join(cwd, ".claude/skills", name)
        if not os.path.islink(link):
            os.symlink(path, link)
    for name, path in (case.get("agents") or {}).items():
        os.makedirs(os.path.join(cwd, ".claude/agents"), exist_ok=True)
        link = os.path.join(cwd, ".claude/agents", name + ".md")
        if not os.path.islink(link):
            os.symlink(path, link)
    base = {k: os.environ[k] for k in ("PATH", "HOME", "USER", "LOGNAME", "LANG", "SHELL") if k in os.environ}
    base.update(CLAUDE_CODE_DISABLE_AUTO_MEMORY="1", TERM="dumb")
    disallowed = [t for t in DISALLOWED if t not in case.get("allow", [])]
    cmd = [str(BINARY), "-p", None, "--permission-mode", case.get("permission_mode", "default"),
           "--strict-mcp-config", "--output-format", "stream-json", "--verbose", "--disallowedTools", *disallowed]
    if os.environ.get("CLAUDE_MODEL"):
        cmd += ["--model", os.environ["CLAUDE_MODEL"]]
    if {"Edit", "Write"} & set(case.get("allow", [])):
        # Claude Code 2.1.346 starts in "default" mode whatever --permission-mode says, so a case allowed to edit
        # gets an explicit rule for its own folder (as the harness's writable calls do).
        cmd += ["--allowedTools", "Edit(./**)"]
    if case.get("allowed_rules"):
        # Permission rules the user would have approved interactively, e.g. "Bash(python3 -m pytest:*)".
        cmd += ["--allowedTools", *case["allowed_rules"]]
    box.ready(case)
    with box as case_box:
        cmd[2] = case_box.prompt(case)
        proc = subprocess.run(case_box.wrap(cmd), cwd=cwd, env=case_box.env(base), stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, timeout=900)
        (out / "stream.jsonl").write_text(proc.stdout)
        (out / "stderr.txt").write_text(proc.stderr[-4000:])
    rec = {"id": case["id"], "prompt": case["prompt"], "has_project_claude_md": bool(case.get("claude_md")),
           "skills_invoked": [], "tools_used": [], "tool_calls": [], "tool_results": [], "result": None, "returncode": proc.returncode}
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "system" and ev.get("subtype") == "init":
            rec.update(model=ev.get("model"), claude_code_version=ev.get("claude_code_version"),
                       available_tools=ev.get("tools"), permission_mode=ev.get("permissionMode"))
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []):
                if c.get("type") == "tool_use":
                    rec["tools_used"].append(c.get("name"))
                    # Subagent calls carry the parent's Agent tool_use id; the full input keeps agent briefs.
                    rec["tool_calls"].append({"by": ev.get("parent_tool_use_id") or "main", "id": c.get("id"),
                                              "name": c.get("name"), "input": c.get("input")})
                    if c.get("name") == "Skill":
                        rec["skills_invoked"].append(c.get("input", {}).get("skill"))
        if ev.get("type") == "user" and isinstance(ev.get("message", {}).get("content"), list):
            for c in ev["message"]["content"]:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    out = c.get("content")
                    out = out if isinstance(out, str) else json.dumps(out)
                    rec["tool_results"].append({"id": c.get("tool_use_id"), "is_error": bool(c.get("is_error")),
                                                "content": out[:300]})
        if ev.get("type") == "result":
            rec.update(result=ev.get("result"), cost_usd=ev.get("total_cost_usd"), duration_ms=ev.get("duration_ms"),
                       permission_denials=ev.get("permission_denials"))
    rec["confinement"] = case_box.enforcement
    rec["confinement_exercised"] = len(rec["tool_calls"]) > 0  # no tool call: nothing was tested
    json.dump(rec, open(os.path.join(out_dir, case["id"] + ".json"), "w"), indent=2)
    verdict = (f"CONFINEMENT FAILED {case_box.enforcement}" if not all(case_box.enforcement.values())
               else "confined" if rec["confinement_exercised"] else "confinement not exercised (no actions)")
    return case["id"], rec.get("model"), rec["skills_invoked"], proc.returncode, rec.get("cost_usd"), verdict


if __name__ == "__main__":
    cases = json.load(open(sys.argv[1]))
    out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    confined.preflight("claude", BINARY, Path(out_dir) / "confinement-preflight.json")
    ROOT = confined.neutral_root()
    with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 4) as ex:
        for r in ex.map(lambda c: run(c, out_dir), cases):
            print(*r, flush=True)
