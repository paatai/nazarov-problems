"""Broom Br_n: hub o with n pendant bristles and a handle path o - z_1 - ... - z_L, L = ceil(n^lexp).
Profile: ceil(rho n) bristles at 1, hub at hub0, everything else 0.  rho is chosen with
M_{p1}(rho) < eps < M_{p2}(rho), where M_p(rho) = 1/(1 + ((1-rho)/rho)^{1/(p-1)}) is the p-mean of
a rho-fraction of ones (the hub's 'lock' value).

Usage: python3 broom.py SET n1,n2,.. R1,R2,.. [hub0|rho] [lexp] [tag-suffix]
p1 and p2 runs share seeds; ratio SE = paired ratio-estimator SE.
"""
import json
import math
import sys
import time

import numpy as np

import lpdyn as L
from broadcast import paired_ratio, wls_line

SETS_B = {
    "2_3_0.25": (2.0, 3.0, 0.25, 0.22),
    "1.5_4_0.25": (1.5, 4.0, 0.25, 0.30),
    "2_10_0.25": (2.0, 10.0, 0.25, 0.20),
    "2_3_0.1": (2.0, 3.0, 0.10, 0.07),
}


def lock(p, rho):
    return 1.0 / (1.0 + ((1.0 - rho) / rho) ** (1.0 / (p - 1.0)))


def broom_instance(n, Lh, rho, hub0):
    edges = [(0, i) for i in range(1, n + 1)] + [(0, n + 1)] + [(n + i, n + i + 1) for i in range(1, Lh)]
    N = n + Lh + 1
    ip, ix = L.graph(N, edges)
    f0 = np.zeros(N)
    f0[1:1 + math.ceil(rho * n)] = 1.0
    f0[0] = hub0
    return N, ip, ix, f0


def main():
    name = sys.argv[1]
    ns = [int(x) for x in sys.argv[2].split(",")]
    Rs = [int(x) for x in sys.argv[3].split(",")]
    p1, p2, eps, rho = SETS_B[name]
    hub0 = 0.0
    if len(sys.argv) > 4:
        hub0 = rho if sys.argv[4] == "rho" else float(sys.argv[4])
    lexp = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
    tag = f"{name}_hub{hub0:g}_L{lexp:g}" + (sys.argv[6] if len(sys.argv) > 6 else "")
    print(f"== broom {tag}: p1={p1} p2={p2} eps={eps} rho={rho} lock p1={lock(p1, rho):.4f} lock p2={lock(p2, rho):.4f}", flush=True)
    rows = []
    for n, R in zip(ns, Rs):
        Lh = math.ceil(n ** lexp)
        N, ip, ix, f0 = broom_instance(n, Lh, rho, hub0)
        seed0 = 9_000_000_000 + 1_000_000 * list(SETS_B).index(name) + 10 * n
        t0 = time.time()
        t1 = L.mc(ip, ix, f0, p1, eps, R, seed0)
        t2 = L.mc(ip, ix, f0, p2, eps, R, seed0)
        m1, s1 = L.summary(t1 / N)
        m2, s2 = L.summary(t2 / N)
        r, rs = paired_ratio(t2, t1)
        row = dict(n=n, L=Lh, N=N, R=R, Etau1_over_N=m1, se1=s1, Etau2_over_N=m2, se2=s2, ratio=r, ratio_se=rs,
                   min_tau2_over_N=float(t2.min() / N), max_tau2_over_N=float(t2.max() / N),
                   median_tau2_over_N=float(np.median(t2) / N), max_tau1_over_N=float(t1.max() / N),
                   tau1_over_N=(t1 / N).round(3).tolist() if R <= 40 else None,
                   tau2_over_N=(t2 / N).round(2).tolist() if R <= 40 else None, secs=time.time() - t0)
        rows.append(row)
        print(f"n={n:6d} L={Lh:5d} N={N:6d} R={R:4d}  Etau_p1/N={m1:.3f}+-{s1:.3f}  Etau_p2/N={m2:.2f}+-{s2:.2f} "
              f"(min {row['min_tau2_over_N']:.1f}, med {row['median_tau2_over_N']:.1f}, max {row['max_tau2_over_N']:.1f})  "
              f"ratio={r:.2f}+-{rs:.2f}  [{time.time()-t0:.0f}s]", flush=True)
    fit = None
    if len(rows) >= 3:
        x = [math.log(rw["n"]) for rw in rows]
        y = [math.log(rw["Etau2_over_N"]) for rw in rows]
        s = [rw["se2"] / rw["Etau2_over_N"] for rw in rows]
        b, bse, chi2 = wls_line(x, y, s)
        yr = [math.log(rw["ratio"]) for rw in rows]
        sr = [rw["ratio_se"] / rw["ratio"] for rw in rows]
        br, brse, chi2r = wls_line(x, yr, sr)
        fit = dict(log_Etau2_over_N=dict(slope=b[1], slope_se=bse[1], icpt=b[0], chi2=chi2),
                   log_ratio=dict(slope=br[1], slope_se=brse[1], icpt=br[0], chi2=chi2r), dof=len(rows) - 2)
        print(f"   log-log fit: E tau_p2/N ~ n^{b[1]:.3f}(+-{bse[1]:.3f}) chi2={chi2:.1f};  ratio ~ n^{br[1]:.3f}(+-{brse[1]:.3f}) chi2={chi2r:.1f} (dof {len(rows)-2})", flush=True)
    with open(f"results/broom_{tag}.json", "w") as fh:
        json.dump(dict(set=name, p1=p1, p2=p2, eps=eps, rho=rho, hub0=hub0, lexp=lexp,
                       lock=[lock(p1, rho), lock(p2, rho)], rows=rows, fit=fit), fh, indent=1)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
