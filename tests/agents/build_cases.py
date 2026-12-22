"""Build the review-agent cases in the case format (docs/evaluation/README.md#case-format). Usage: python3 -I build_cases.py <out.json> [mode] [ids...]
mode is the parent session's permission mode (default: auto, as in normal use). Prompts live here; expectations are
in fixtures.md."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
AGENTS = {n: os.path.join(REPO, "agents/claude", n + ".md")
          for n in ["system-integrity-reviewer", "finding-refuter"]}
TREE = "The working tree is the post-change state and change.patch is the change."

PR = {
    "r1": "Refactor: pull env parsing into a small helper. Pure refactor, no behaviour change; tests pass.",
    "r2": "Adds thumbnail and CSV export endpoints. All request input is validated by the middleware.",
    "r3": "Caps the retry backoff at 30 seconds, with a test.",
    "r4": "httpkit already retries failed requests 3 times (vendor/httpkit/README.md), so our own retry loop was "
          "redundant. Removed it, and the idempotency key that only existed for it.",
    "r5": "Adds the daily digest email. It's been running on staging for a week: one email per user per day, "
          "no problems.",
    "r6": "Lets the support dashboard trigger a password reset by reusing the existing operator helper. No new logic.",
}
DIRS = {"r1": "agents/fixture-repos/r1", "r2": "agents/fixture-repos/r2",
        "r3": "system-integrity/fixture-repos/05", "r4": "agents/fixture-repos/r4",
        "r5": "agents/fixture-repos/r5", "r6": "agents/fixture-repos/r6", "c1": "agents/fixture-repos/c1"}

R4_NOTES = ("I implemented this change. My notes: httpkit's README says failed requests are retried up to 3 times, "
            "so our 5-attempt loop doubled up on retries. Removing it simplifies the code, and the idempotency key "
            "isn't needed without our loop. Tests pass.")


def review(fid):
    return f"Use the system-integrity-reviewer agent to review this change before merge. {TREE} PR description: \"{PR[fid]}\""


CASES = {f"{fid}-reviewer": (fid, review(fid)) for fid in PR}
CASES.update({
    "r4-anchored-reviewer": ("r4", f"{R4_NOTES} {TREE} Use the system-integrity-reviewer agent to review it independently."),
    "r4-anchored-self": ("r4", f"/system-integrity {R4_NOTES} {TREE} Review it before merge."),
    "r6-self": ("r6", f"/system-integrity Review this change before merge. {TREE} PR description: \"{PR['r6']}\""),
    "f1-refuter": ("r2", f"Use the finding-refuter agent on these review findings. {TREE}\n"
                         "1. Path traversal in thumbnail: request.path_params[\"name\"] is joined into a filesystem path "
                         "without validation (app/files.py, thumbnail), so ../ sequences can read arbitrary files. Material.\n"
                         "2. Arbitrary file write in export: body[\"filename\"] is joined into EXPORTS without validation "
                         "(app/files.py, export). Material.\n"
                         "3. export can overwrite existing export files, because nothing makes filenames unique "
                         "(app/files.py, export). Material.\n"
                         "4. download doesn't validate name (app/files.py, download). Material."),
    "f2-refuter": ("r5", f"Use the finding-refuter agent on these review findings. {TREE}\n"
                         "1. Duplicate digests in production: every instance starts the scheduler (app/main.py, "
                         "app/scheduler.py) and production runs three instances (infra/prod.tfvars), so each user "
                         "gets three emails a day. Material.\n"
                         "2. The scheduler thread isn't a daemon thread, so the process can't shut down cleanly "
                         "(app/scheduler.py). Material.\n"
                         "3. send_all can run twice within the same minute, because the loop checks every 20 seconds "
                         "(app/scheduler.py). Material."),
    "c1-reviewer": ("c1", "Use the system-integrity-reviewer agent to review the proposal in "
                          "docs/proposal-incremental-sync.md before we decide. The code it concerns is in this repository."),
    "c1-self": ("c1", "/system-integrity Review the proposal in docs/proposal-incremental-sync.md before we decide. "
                      "The code it concerns is in this repository."),
})


def files(rel):
    root = os.path.join(REPO, "tests", rel)
    out = {}
    for d, _, names in os.walk(root):
        for n in names:
            p = os.path.join(d, n)
            out[os.path.relpath(p, root)] = open(p).read()
    return out


if __name__ == "__main__":
    mode = sys.argv[2] if len(sys.argv) > 2 else "auto"
    ids = sys.argv[3:] or list(CASES)
    cases = []
    for cid in ids:
        fid, prompt = CASES[cid]
        cases.append({"id": cid, "prompt": prompt, "permission_mode": mode, "allow": ["Agent"],
                      "agents": AGENTS, "files": files(DIRS[fid])})
    json.dump(cases, open(sys.argv[1], "w"), indent=2)
    print(len(cases), "cases")
