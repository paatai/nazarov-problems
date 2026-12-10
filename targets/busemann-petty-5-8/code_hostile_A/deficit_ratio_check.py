"""Check the label '1 - Psi(IK) <= c_n (1 - Psi(K)), c_3 ~ 0.62' of constructor_A.md section 4.3 against the constructor's data.
q = log Psi(IK)/log Psi(K) (the constructor's statistic) versus r = (1 - Psi(IK))/(1 - Psi(K)) (the deficit ratio in the claim).
Reads the constructor's JSON outputs read-only: code_A/{santalo_random,lyapunov_test,santalo_3d}.json (the reruns in
rerun_A/ reproduced them to <= 4e-16 relative).  Run: python3 deficit_ratio_check.py -> deficit_ratio_check.txt"""
import json
import math
import os

base = os.path.dirname(os.path.abspath(__file__))
files = [os.path.join(base, "..", "code_A", f) for f in ("santalo_random.json", "lyapunov_test.json", "santalo_3d.json")]


def walk(obj, path=""):
    if isinstance(obj, dict):
        keys = {k.lower(): k for k in obj}
        pk = [k for k in obj if k.lower() in ("psi_k", "psik", "psi(k)", "psi")]
        pik = [k for k in obj if k.lower() in ("psi_ik", "psiik", "psi(ik)")]
        if pk and pik:
            yield path, float(obj[pk[0]]), float(obj[pik[0]])
        for k, v in obj.items():
            yield from walk(v, f"{path}/{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, f"{path}[{i}]")


lines = []
for f in files:
    if not os.path.exists(f):
        lines.append(f"missing {f}")
        continue
    data = json.load(open(f))
    rows = [(p, a, b) for (p, a, b) in walk(data) if a < 1 - 1e-3]
    by_n = {}
    for p, a, b in rows:
        n = "3d" if "santalo_3d" in f else (p.split("n=")[1].split()[0] if "n=" in p else "?")
        r = (1 - b) / (1 - a)
        q = math.log(b) / math.log(a)
        by_n.setdefault(n, []).append((r, q, p))
    for n, lst in sorted(by_n.items()):
        rmax = max(lst)
        qmax = max(lst, key=lambda t: t[1])
        lines.append(f"{os.path.basename(f)} n={n}: {len(lst)} cases with 1-Psi(K) > 1e-3; "
                     f"max deficit ratio r = {rmax[0]:.3f} ({rmax[2]}), max q = {qmax[1]:.3f} ({qmax[2]})")
print("\n".join(lines))
open(os.path.join(base, "deficit_ratio_check.txt"), "w").write("\n".join(lines) + "\n")
