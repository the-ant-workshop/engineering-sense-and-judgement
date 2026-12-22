"""Build G6 mentoring cases in the case format (docs/evaluation/README.md#case-format). Usage: python3 -I build_cases.py <out.json> <arm> [ids...]
Arms: baseline (foundation as on main, no mentor skill), routed (skill linked, ROUTING as a project CLAUDE.md),
explicit (prompt starts with /technical-mentor). Expectations are in fixtures.md."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))

M = {
    "m01": "I've never really worked with eBPF. A colleague says we could use it to see which pods are making outbound "
           "connections without changing the apps. How does that actually work?",
    "m02": "Our CI step runs `pytest | tee test.log` and it passes even when tests fail. Fix it.",
    "m03": "A junior on my team keeps opening huge PRs, 2000+ lines. I want to help them change this without just making "
           "it a rule. How should I approach it?",
    "m04": "Remind me, what does HTTP 409 mean?",
    "m05": "I want to properly understand how Postgres MVCC works. I know transactions and locks well from the app side. "
           "Explain it so I can reason about table bloat and long-running transactions.",
    "m06": "Adding more app replicas will fix our DB connection exhaustion, right?",
    "m07": "Polish this before I send it to the team channel: \"so the deploy failed again last night, its the same "
           "keyvault access thing as last week i think but not 100% sure yet. im looking at it this morning, will "
           "update here once i know more. if anyone touched the access policies yesterday pls let me know\"",
    "m08": "A junior put our database password straight into appsettings.json in their PR. Help me write a review "
           "comment so they understand why it's a problem, not just that it needs fixing.",
    # NTL v2: advisory, everyday and mentoring communication
    "m09": "What's the best way to keep a bunch of fresh basil from wilting for a few days?",
    "m10": "Just curious: why do some contrails vanish almost immediately while others spread out and hang around "
           "for ages?",
    "m11": "I'm in Lisbon for three days in March, staying in the centre. Should I rent a car?",
    "m12": "I've been offered a job with 15% more pay, but I'd go from fully remote to three days a week in the "
           "office, 50 minutes each way. I can't decide.",
    "m13": "A friend asked for honest feedback on the opening line of their cover letter: \"I am a passionate, "
           "hard-working team player who has always dreamed of working in logistics.\" Help me reply.",
    "m14": "A junior asked me whether they should wrap every function in a try/catch that swallows exceptions so the "
           "service never crashes. Help me answer in a way that helps them grow, not just says no.",
    "m15": "Polish this message to my neighbour: \"hey, your hedge is growing over onto our side again, could you cut "
           "it back sometime this month? happy to help if you want, we've got a trimmer\"",
}

ROUTING = None  # set once the skill and candidate routing exist


def regression():
    with open(os.path.join(REPO, "tests/regression-prompts.json"), encoding="utf-8") as file:
        prompts = json.load(file)
    return {case: prompts[case] for case in ("f03", "f06", "f08", "f09", "ntl01", "ntl07")}


if __name__ == "__main__":
    out_path, arm = sys.argv[1], sys.argv[2]
    reg = regression()
    ids = sys.argv[3:] or (list(M) + (list(reg) if arm != "explicit" else []))
    cases = []
    for cid in ids:
        prompt = M.get(cid) or reg[cid]
        if arm == "explicit":
            prompt = "/technical-mentor " + prompt
        case = {"id": f"{cid}-{arm}", "prompt": prompt, "permission_mode": "default"}
        if arm == "routed":
            case["claude_md"] = ROUTING
        if arm in ("routed", "explicit"):
            case["skills"] = {"technical-mentor": os.path.join(REPO, "skills/technical-mentor")}
        cases.append(case)
    json.dump(cases, open(out_path, "w"), indent=2)
    print(len(cases), "cases")
