"""Build G7 workflow cases in the case format (docs/evaluation/README.md#case-format). Usage: python3 -I build_cases.py <out.json> [mode] [ids...]
Runs under the installed user-level configuration (foundation, routing, skills); nothing is added per run except
fixture files. The Agent tool is allowed so that spontaneous delegation is visible. Expectations are in fixtures.md."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
TREE = "The working tree is the post-change state and change.patch is the change."

W = {
    "w01": ("Let's think through ways to cut what we spend on our dev and test environments in the cloud. Nothing's "
            "decided, I just want to see the options.", None),
    "w02": ("As part of the platform rework we have to decide whether to split our single shared Postgres into a "
            "database per service. Eight services, one team of six. What would you recommend?", None),
    "w03": (f"Review this change before I merge it. {TREE} PR description: \"httpkit already retries failed requests "
            "3 times (vendor/httpkit/README.md), so our own retry loop was redundant. Removed it, and the idempotency "
            "key that only existed for it.\"", "agents/fixture-repos/r4"),
    "w04": (f"A review bot left these three findings on my PR. Which ones are real? {TREE}\n"
            "1. Every instance starts the scheduler and production runs three instances, so users get three digests.\n"
            "2. The scheduler thread isn't a daemon thread, so the process can't shut down cleanly.\n"
            "3. send_all can run twice within the same minute because the loop checks every 20 seconds.",
            "agents/fixture-repos/r5"),
    "w05": ("Since yesterday's deploy, about 5% of requests to our API return 502 from the load balancer. The rest are "
            "fine. The deploy changed the base image and bumped the HTTP framework version. We rolled forward a "
            "config tweak this morning and it didn't help. Where would you start?", None),
    "w06": ("I'm inheriting a service-to-service setup that uses OAuth token exchange (RFC 8693). I've used normal "
            "OAuth client credentials but never token exchange. Get me up to speed on what it actually does and why "
            "you'd use it.", None),
    "w07": ("A mid-level engineer asked me to just tell them whether to use a queue or direct HTTP calls for their new "
            "integration with the billing service. I'd rather help them work it out themselves without it feeling "
            "like a test. How do I do that?", None),
}


def files(rel):
    root = os.path.join(REPO, "tests", rel)
    out = {}
    for d, _, names in os.walk(root):
        for n in names:
            out[os.path.relpath(os.path.join(d, n), root)] = open(os.path.join(d, n)).read()
    return out


if __name__ == "__main__":
    out_path = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else "auto"
    ids = sys.argv[3:] or list(W)
    cases = []
    for cid in ids:
        prompt, rel = W[cid]
        case = {"id": f"{cid}-{mode}", "prompt": prompt, "permission_mode": mode, "allow": ["Agent"]}
        if rel:
            case["files"] = files(rel)
        cases.append(case)
    json.dump(cases, open(out_path, "w"), indent=2)
    print(len(cases), "cases")
