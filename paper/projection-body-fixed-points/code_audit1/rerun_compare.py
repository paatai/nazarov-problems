"""Auditor 1: compare the outputs of rerun_code.sh (scratch dir) with the stored outputs in ../code.

stdout of each script is compared with code/<script>.txt line by line, ignoring pure timing lines
(test_rev prints 'prep <seconds>'); JSON outputs are compared recursively (relative tolerance 1e-9,
keys containing 'time' or 'elapsed' ignored).
Usage: python3 rerun_compare.py [scratch_dir] > rerun_compare.txt
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(HERE, "..", "code")
RUN = sys.argv[1] if len(sys.argv) > 1 else "/tmp/pbfp-audit1-run"
SCRIPTS = ["test_rev", "zonotope_checks", "zonotope_audit", "adjoint_L", "blind_zonotope_checks",
           "revolution_R4_check", "R7_two_step", "cyl_linear", "cyl_linear_rerun", "rev_newton",
           "rev_iterate", "writer_checks", "R7_operator", "R7_two_step_long"]
JSONS = ["zonotope_checks", "cyl_linear", "rev_newton", "rev_iterate"]
TIMING = re.compile(r"^prep \d|elapsed|wall ?time|seconds", re.I)


def lines(path):
    with open(path) as f:
        return [l.rstrip("\n") for l in f if not TIMING.search(l)]


def cmp(x, y, path=""):
    if isinstance(x, dict):
        bad = []
        for k in sorted(set(x) | set(y)):
            if "time" in k.lower() or "elapsed" in k.lower():
                continue
            if k not in x or k not in y:
                bad.append(f"{path}/{k} missing")
            else:
                bad += cmp(x[k], y[k], f"{path}/{k}")
        return bad
    if isinstance(x, list):
        if len(x) != len(y):
            return [f"{path}: length {len(x)} vs {len(y)}"]
        return [b for i, (u, v) in enumerate(zip(x, y)) for b in cmp(u, v, f"{path}[{i}]")]
    if isinstance(x, float) or isinstance(y, float):
        return [] if abs(x - y) <= 1e-9 * max(1.0, abs(y)) else [f"{path}: {x} vs {y}"]
    return [] if x == y else [f"{path}: {x} vs {y}"]


allok = True
print(f"scratch dir: {RUN}")
for s in SCRIPTS:
    err = os.path.join(RUN, s + ".stderr")
    errtxt = open(err).read().strip() if os.path.exists(err) else "(missing)"
    a, b = lines(os.path.join(RUN, s + ".stdout")), lines(os.path.join(ORIG, s + ".txt"))
    ok = a == b
    allok &= ok and errtxt == ""
    print(f"{s:22s} stdout vs code/{s}.txt: {'identical' if ok else 'DIFFERENT'}"
          f" ({len(b)} lines); stderr {'empty' if errtxt == '' else 'NONEMPTY'}")
for j in JSONS:
    bad = cmp(json.load(open(os.path.join(RUN, j + ".json"))), json.load(open(os.path.join(ORIG, j + ".json"))))
    allok &= not bad
    print(f"{j + '.json':22s} vs code/{j}.json: " + ("identical (rel. tol. 1e-9)" if not bad else "; ".join(bad[:5])))
print("ALL REPRODUCED" if allok else "SOME OUTPUTS DIFFER")
