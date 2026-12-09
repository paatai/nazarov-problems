"""Audit 2: refine R_p(1_B) at n = 1 and n = 5 (Table tab:ball) with finer t- and r-grids, reusing the helper functions of
constants_audit2.py (definitions only).  Output: ball_n5_refine_audit2.txt."""
import math
import numpy as np
src = open("constants_audit2.py").read()
ns = {}
exec(src[:src.index("# ---------------------------------------------------------------- A")], ns)
exec(src[src.index("def tgrid"):src.index("tab = {1:")], ns)
out = []
for n in [1, 5]:
    for (m1, m2, nr) in [(150, 220, 200), (300, 600, 400)]:
        ts = ns["tgrid"](1e-12, m1, m2)
        Rn = np.array([ns["Rt_ball"](n, t, nr=nr) ** n for t in ts])
        vals = [np.trapezoid(p * ts ** (p - 1) * Rn, ts) + ts[0] ** p * Rn[0] * p / (p - 1) for p in [1.5, 2.0, 4.0]]
        out.append(f"n={n} grid(m1={m1},m2={m2},nr={nr}): R_p(1_B) at p=1.5,2,4 = " + ", ".join(f"{v:.5g}" for v in vals))
        print(out[-1], flush=True)
open("ball_n5_refine_audit2.txt", "w").write("\n".join(out) + "\n")
