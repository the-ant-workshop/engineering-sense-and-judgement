import json, sys, importlib.util
spec = importlib.util.spec_from_file_location("bc", sys.argv[1]); bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
N = bc.N
X = {  # explicit invocation, same sources
 "x20": "/natural-technical-language " + N["n20"],
 "x21": "/natural-technical-language " + N["n21"],
 "x22": "/natural-technical-language " + N["n22"],
 "ntl02": "/natural-technical-language Make this clearer.\n\nSource:\nThe proxy may be causing the timeout, but we don't have traces for that path yet.",
 "ntl13": "/natural-technical-language Make this technical follow-up clearer.\n\nSource:\nWe still do not know who owns the service, who is responsible for approving changes, or who operates it during incidents.",
}
arm = sys.argv[3]
ids = ["n20","n21","n22","x20","x21","x22","ntl02","ntl13","n16","n17","n18","n19"]
P = {**N, **X}
cases = [{"id": f"{i}-{arm}", "prompt": P[i], "permission_mode": "default"} for i in ids]
if arm == "after":
    cases += [{"id": f"{i}-after-r2", "prompt": P[i], "permission_mode": "default"} for i in ("x20","x21","x22")]
json.dump(cases, open(sys.argv[2], "w"), indent=2); print(arm, len(cases))
