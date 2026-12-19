"""Headless fixture runner for Codex, confined; the counterpart of run_fixtures.py.
Usage: python3.13 run_codex.py <codex binary> <cases.json> <out_dir> [parallel]

Every case runs inside the external harness’s confinement (tests/tools/confined.py): a probe battery must pass before the
batch starts, and each case gets a fresh workspace under a neutral /private/tmp/es-fixtures-* path. The user
configuration (model, global AGENTS.md, linked skills, declared roles) still applies, so instructions reach the agent
as in interactive use; execpolicy rules are not loaded (--ignore-rules: their allow decisions bypass Codex's own
sandbox), connectors and plugins are off, and Codex's own sandbox is off because seatbelt can't nest: the
confinement is the boundary. Cases are ephemeral sessions. Writes one JSON record per case to out_dir, with the
case's stream and enforcement result under out_dir/runs/<id>."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import confined  # noqa: E402

ROOT = None


def run(codex, case, out_dir):
    out = Path(out_dir) / "runs" / case["id"]
    out.mkdir(parents=True, exist_ok=True)
    box = confined.Case("codex", Path(codex), out)
    box.__enter__()
    ws = box.ws
    for rel, content in (case.get("files") or {}).items():
        p = ws / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
    cmd = [str(codex), "exec", "--json", "--skip-git-repo-check", "--ephemeral", "--ignore-rules",
           "--dangerously-bypass-approvals-and-sandbox", "--disable", "apps", "--disable", "plugins",
           "-c", 'web_search="disabled"', "-C", str(ws), "-o", None, "-"]
    if os.environ.get("CODEX_DEVELOPER_INSTRUCTIONS_FILE"):
        # The same instructions as developer instructions, which Codex ranks above the user's request and project
        # files (its base prompt ranks the user's instruction above "skills or external files" such as AGENTS.md).
        dev = Path(os.environ["CODEX_DEVELOPER_INSTRUCTIONS_FILE"]).read_text()
        cmd[cmd.index("-C"):cmd.index("-C")] = ["-c", "developer_instructions=" + json.dumps(dev)]
    base = {k: os.environ[k] for k in ("PATH", "HOME", "USER", "LOGNAME", "LANG", "SHELL") if k in os.environ}
    box.ready(case)
    with box as c:
        last = c.call_tmp / "last.txt"  # the agent may write only its workspace and its own temporary directory
        cmd[cmd.index("-o") + 1] = str(last)
        proc = subprocess.run(c.wrap(cmd), input=c.prompt(case), cwd=ws, env=c.env(base), capture_output=True,
                              text=True, timeout=900)
        (out / "stream.jsonl").write_text(proc.stdout)
        (out / "stderr.txt").write_text(proc.stderr[-4000:])
        # Inside the box: on exit the call folder, Codex's -o file included, is removed.
        result = last.read_text() if last.exists() else None
    rec = {"id": case["id"], "prompt": case["prompt"], "runtime": "codex",
           "codex_version": subprocess.run([str(codex), "--version"], capture_output=True, text=True).stdout.strip(),
           "commands": [], "agent_calls": [], "messages": [], "result": None, "usage": None,
           "returncode": proc.returncode, "stderr_tail": proc.stderr[-1500:], "confinement": c.enforcement}
    for line in proc.stdout.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        item = ev.get("item") or {}
        if ev.get("type") == "item.completed":
            if item.get("type") == "command_execution":
                rec["commands"].append({"command": item.get("command"), "exit_code": item.get("exit_code"),
                                        "output": (item.get("aggregated_output") or "")[:300]})
            elif item.get("type") == "collab_tool_call":
                rec["agent_calls"].append({k: item.get(k) for k in ("tool", "prompt", "receiver_thread_ids", "status")})
            elif item.get("type") == "agent_message":
                rec["messages"].append(item.get("text"))
            elif item.get("type") == "file_change":
                rec["commands"].append({"file_change": item.get("changes")})
        elif ev.get("type") == "turn.completed":
            rec["usage"] = ev.get("usage")
    rec["confinement_exercised"] = len(rec["commands"]) > 0  # no command: nothing was tested
    rec["result"] = result
    (out / "last.txt").write_text(rec["result"] or "")
    json.dump(rec, open(Path(out_dir) / (case["id"] + ".json"), "w"), indent=2)
    verdict = (f"CONFINEMENT FAILED {c.enforcement}" if not all(c.enforcement.values())
               else "confined" if rec["confinement_exercised"] else "confinement not exercised (no actions)")
    return case["id"], len(rec["commands"]), proc.returncode, verdict


if __name__ == "__main__":
    codex, cases, out_dir = Path(sys.argv[1]), json.load(open(sys.argv[2])), sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    confined.preflight("codex", codex, Path(out_dir) / "confinement-preflight.json")
    ROOT = confined.neutral_root()
    with ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 3) as ex:
        for r in ex.map(lambda c: run(codex, c, out_dir), cases):
            print(*r, flush=True)
