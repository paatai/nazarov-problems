"""Paper audit 2 (version 3): compare the rerun of run_rho.py with the stored output, ignoring timing fields.
Usage: python3 a2v3_compare_run_rho.py > a2v3_compare_run_rho.txt
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
stored = open(os.path.join(HERE, "..", "code", "run_rho.txt")).read().splitlines()
rerun = open(os.path.join(HERE, "a2v3_rerun_run_rho.txt")).read().splitlines()
print("lines: stored", len(stored), "rerun", len(rerun))
records = diffs = 0
for x, y in zip(stored, rerun):
    if x.startswith("{"):
        records += 1
        dx, dy = json.loads(x), json.loads(y)
        dx.pop("sec", None)
        dy.pop("sec", None)
        if dx != dy:
            diffs += 1
            print("DIFF", dx, dy)
    elif x != y:
        print("non-record line differs:", repr(x), "vs", repr(y))
print("records:", records, " records differing outside the 'sec' field:", diffs)

inf = [json.loads(x) for x in stored if x.startswith("{") and json.loads(x)["norm"] == "inf"]
euc = [json.loads(x) for x in stored if x.startswith("{") and json.loads(x)["norm"] == "2"]
print("l^inf: max |min_ray - gamma| =", max(abs(r["min_ray_minus_gamma"]) for r in inf), "over", len(inf), "records")
print("l^2:   min, max of (min_ray - gamma) =", min(r["min_ray_minus_gamma"] for r in euc),
      max(r["min_ray_minus_gamma"] for r in euc), "over", len(euc), "records")
print("lambdas:", sorted({r["lam"] for r in inf + euc}), " dimensions:", sorted({r["n"] for r in inf + euc}))
