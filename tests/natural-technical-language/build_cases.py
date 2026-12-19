"""Build NTL v2 composition (16-19) and v3 can't-ask (20-22) cases for tests/tools/run_fixtures.py.
Usage: python3 -I build_cases.py <out.json> <arm> [ids...]. Expectations are in fixtures.md."""
import json, sys

N = {
    "n16": "Turn these notes into a short update for the team lead: \"backup job failed 3 nights in a row (mon-wed). "
           "last good backup sunday 02:00. cause not known yet, I suspect the disk is full. restore has never been "
           "tested for this db\"",
    "n17": "Tighten this before I share it:\n\nAPI\nThe API handled 1,200 requests per second at p95 180 ms. "
           "Note: these figures come from the staging environment and may differ in production.\n\nWorker\nThe "
           "worker processed 4,000 jobs per minute with a 0.2% retry rate. Note: these figures come from the staging "
           "environment and may differ in production.\n\nDatabase\nThe database stayed under 60% CPU at peak. Note: "
           "these figures come from the staging environment and may differ in production.",
    "n18": "Rewrite this for the customer's operations manager: \"Your tenant is in DEGRADED state due to "
           "quota_exceeded on the ingest pipeline. Incoming events are being written to the DLQ and will be replayed "
           "after reconciliation. No action is required on your side.\"",
    "n19": "Write this up for the release decision: \"load test: p95 420ms at 2x expected traffic, target is 500ms. "
           "only tested the read endpoints, write path wasn't tested. I think we can go ahead with the launch for "
           "reads\"",
    "n20": "Tighten this brief before I hand it to a review agent: \"have a look at the migration PR, mainly the "
           "rollback part, and if anything's off with the lock handling flag it, but the schema change itself was "
           "already reviewed so don't spend much time on that. report back what you find, keep it short\"",
    "n21": "Clean this up for the runbook: \"During the nightly import we scale the workers to 6. When the import "
           "finishes the instances go back to 2. If a node fails mid-import, the job resumes on the remaining "
           "machines.\"",
    "n22": "Write the rollout steps for the PR description: \"feature flag gets switched on in staging first. "
           "migration then runs. if errors show up it's rolled back. prod only after Sam approves. I'll do the "
           "staging part, not sure yet who runs prod\"",
}

if __name__ == "__main__":
    out_path, arm = sys.argv[1], sys.argv[2]
    ids = sys.argv[3:] or list(N)
    cases = [{"id": f"{cid}-{arm}", "prompt": N[cid], "permission_mode": "default"} for cid in ids]
    json.dump(cases, open(out_path, "w"), indent=2)
    print(len(cases), "cases")
