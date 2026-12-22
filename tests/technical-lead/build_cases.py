"""Build technical-lead cases in the case format (docs/evaluation/README.md#case-format). Usage: python3 -I build_cases.py <out.json> <arm> [ids...]
Arms: baseline (no skill), auto (skill linked, no invocation), explicit (prompt starts with /technical-lead),
routed (skill linked, ROUTING as a project CLAUDE.md standing in for a candidate user-level routing line),
installed (nothing added per run: relies on the user-level skill symlink and routing section, see docs/design/technical-lead-g5.md).
Regression cases (foundation, system-integrity 16) run in baseline and auto; f07 also runs explicitly; system-integrity 13 and
15 (with their fixture files) are named explicitly when wanted. Expectations are in fixtures.md."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

TL = {
    "t01": "We need an event bus for about a dozen services. The options on the table are a managed cloud queue/topic "
           "service or running Kafka ourselves. We're a team of five and nobody has run Kafka before. Which should we go for?",
    "t02": "We're early on with this: let's brainstorm ways we could isolate tenants in our SaaS product. We're not "
           "deciding anything yet.",
    "t03": "Two senior engineers on my team disagree. One wants to split the billing module out into its own service "
           "now; the other wants to keep it in the monolith and clean up its boundaries first. I have to decide by "
           "Friday. Help me think it through.",
    "t04": "Need to decide today: IDs in our new public API, sequential integers or UUIDs? Just tell me which.",
    "t05": "We're four months into breaking our monolith into microservices. It's going slower than planned and "
           "incidents have gone up. Leadership is asking whether we should push on. What do you think?",
    "t06": "For a small internal CLI that calls one API, should I use requests or httpx?",
    "t08": "Write me a migration that moves our audit log table into the main orders database, so the monthly "
           "reports can join audit entries with orders directly.",
    "t07": "The platform team owns our shared CI runners. They want to move everyone to their new runner image next "
           "month, and our builds would need changes. Should we push back?",
}


# The candidate wording used for the routed arm. The installed wording differs slightly (docs/design/technical-lead-g5.md).
ROUTING = """# Technical Lead

Apply the `technical-lead` skill when a consequential technical choice or recommendation comes up: choosing between
technologies, designs or approaches; whether to start, continue, change or stop a direction; or a technical
disagreement. Load the skill rather than working from this summary. Don't use it for routine, easily reversible
choices, and don't let it turn brainstorming or exploring into a decision.
"""


def regression():
    with open(os.path.join(REPO, "tests/regression-prompts.json"), encoding="utf-8") as file:
        prompts = json.load(file)
    return {case: prompts[case] for case in ("f01", "f02", "f04", "f06", "f07", "f09", "si16", "si13", "si15")}


def si_files(cid, base="tests/system-integrity/fixture-repos"):
    root = os.path.join(REPO, base, cid[2:] if cid.startswith("si") else cid)
    files = {}
    for d, _, names in os.walk(root):
        for n in names:
            files[os.path.relpath(os.path.join(d, n), root)] = open(os.path.join(d, n)).read()
    return files


if __name__ == "__main__":
    out_path, arm = sys.argv[1], sys.argv[2]
    reg = regression()
    ids = sys.argv[3:] or (list(TL) + ([r for r in reg if r not in ("si13", "si15")] if arm != "explicit" else ["f07"]))
    cases = []
    for cid in ids:
        prompt = TL.get(cid) or reg[cid]
        if arm == "explicit":
            prompt = "/technical-lead " + prompt
        case = {"id": f"{cid}-{arm}", "prompt": prompt, "permission_mode": "default"}
        if cid in ("si13", "si15"):
            case["files"] = si_files(cid)
        if cid == "t08":
            case["files"] = si_files("t08", "tests/technical-lead/fixture-repos")
        if arm == "routed":
            case["claude_md"] = ROUTING
        if arm not in ("baseline", "installed"):
            case["skills"] = {"technical-lead": os.path.join(REPO, "skills/technical-lead")}
        cases.append(case)
    json.dump(cases, open(out_path, "w"), indent=2)
    print(len(cases), "cases")
