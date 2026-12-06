"""Scaling of E tau_p2 / E tau_p1 on the 'broadcast tree' [M, K, A] at fixed (p1, p2, eps).

Tree: root -> M hubs -> K children per hub -> A pendant anchors per child (A = 0: children are
leaves).  f0 = 1 at the root, 0 elsewhere.  K is chosen so that a hub updated while the root is
still 1 (and its subtree is 0) gets 1/(1+K^{1/(p-1)}) > eps for p = p2 but < eps for p = p1.

Usage: python3 broadcast.py SET[,SET..] M1,M2,.. R [Rbig Mbig]
SET in {2_3_0.25, 1.5_4_0.25, 2_10_0.25, 2_3_0.1}.
p1 and p2 runs use the same seeds (identical vertex sequences); the ratio SE is the paired
ratio-estimator SE  sd(t2 - r t1) / (sqrt(R) mean(t1)).
"""
import json
import sys
import time

import numpy as np
from numba import njit

import lpdyn as L

SETS = {
    "2_3_0.25": (2.0, 3.0, 0.25, 6, 10),
    "1.5_4_0.25": (1.5, 4.0, 0.25, 8, 0),
    "2_10_0.25": (2.0, 10.0, 0.25, 50, 0),
    "2_3_0.1": (2.0, 3.0, 0.1, 30, 5),
    # control: no anchors, so under p1 a hub can creep above eps before the root's first update
    "2_3_0.25_A0": (2.0, 3.0, 0.25, 6, 0),
}


def tree(M, K, A):
    br = [M, K] + ([A] if A > 0 else [])
    n, edges, _ = L.branching_tree(br)
    ip, ix = L.graph(n, edges)
    f0 = np.zeros(n)
    f0[0] = 1.0
    return n, ip, ix, f0


@njit(cache=True)
def first_update(n, v, seeds):
    """step at which vertex v is first chosen, for each seed (same vertex sequence as run_once)."""
    out = np.empty(seeds.size, np.int64)
    st = np.empty(4, np.uint64)
    for r in range(seeds.size):
        L.rng_seed(st, seeds[r])
        t = 1
        while L.rng_below(st, n) != v:
            t += 1
        out[r] = t
    return out


def paired_ratio(t2, t1):
    t2 = np.asarray(t2, float)
    t1 = np.asarray(t1, float)
    r = t2.mean() / t1.mean()
    se = np.std(t2 - r * t1, ddof=1) / (np.sqrt(t1.size) * t1.mean())
    return float(r), float(se)


def wls_line(x, y, s):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    w = 1.0 / np.asarray(s, float) ** 2
    X = np.stack([np.ones_like(x), x], 1)
    A = X.T @ (w[:, None] * X)
    beta = np.linalg.solve(A, X.T @ (w * y))
    cov = np.linalg.inv(A)
    chi2 = float(np.sum(w * (y - X @ beta) ** 2))
    return [float(beta[0]), float(beta[1])], [float(np.sqrt(cov[0, 0])), float(np.sqrt(cov[1, 1]))], chi2


def main():
    sets = sys.argv[1].split(",")
    Ms = [int(m) for m in sys.argv[2].split(",")]
    R = int(sys.argv[3])
    Rbig = int(sys.argv[4]) if len(sys.argv) > 4 else R
    Mbig = int(sys.argv[5]) if len(sys.argv) > 5 else 10 ** 9
    for name in sets:
        p1, p2, eps, K, A = SETS[name]
        amp = [1.0 / (1.0 + K ** (1.0 / (p - 1.0))) for p in (p1, p2)]
        print(f"== set {name}: p1={p1} p2={p2} eps={eps} K={K} A={A}  hub amplitude p1={amp[0]:.4f} p2={amp[1]:.4f}", flush=True)
        rows = []
        for M in Ms:
            n, ip, ix, f0 = tree(M, K, A)
            RR = Rbig if M >= Mbig else R
            seed0 = 7_000_000_000 + 10_000_000 * (list(SETS).index(name)) + 1000 * M
            t0 = time.time()
            t1 = L.mc(ip, ix, f0, p1, eps, RR, seed0)
            t2 = L.mc(ip, ix, f0, p2, eps, RR, seed0)
            ts = first_update(n, 0, np.arange(seed0, seed0 + RR, dtype=np.int64))
            m1, s1 = L.summary(t1 / n)
            m2, s2 = L.summary(t2 / n)
            r, rs = paired_ratio(t2, t1)
            row = dict(M=M, n=n, R=RR, Etau1_over_n=m1, se1=s1, Etau2_over_n=m2, se2=s2, ratio=r, ratio_se=rs,
                       pred_lnM_gamma=float(np.log(M) + 0.5772), frac_tau1_gt_3n=float(np.mean(t1 > 3 * n)),
                       q90_tau2_over_n=float(np.quantile(t2 / n, 0.9)),
                       frac_tau1_eq_Ts=float(np.mean(t1 == ts)), frac_tau2_eq_Ts=float(np.mean(t2 == ts)),
                       Ets_over_n=float(ts.mean() / n), secs=time.time() - t0)
            rows.append(row)
            print(f"M={M:6d} n={n:8d} R={RR:5d}  Etau_p1/n={m1:.3f}+-{s1:.3f}  Etau_p2/n={m2:.3f}+-{s2:.3f}  "
                  f"ratio={r:.3f}+-{rs:.3f}  (lnM+0.577={np.log(M)+0.5772:.3f})  "
                  f"P(tau_p1=Ts)={row['frac_tau1_eq_Ts']:.3f} P(tau_p2=Ts)={row['frac_tau2_eq_Ts']:.3f}  [{time.time()-t0:.0f}s]", flush=True)
        fit = None
        if len(rows) >= 3:
            beta, se, chi2 = wls_line([np.log(r["M"]) for r in rows], [r["ratio"] for r in rows], [r["ratio_se"] for r in rows])
            fit = dict(model="ratio = a + b ln M", a=beta[0], a_se=se[0], b=beta[1], b_se=se[1], chi2=chi2, dof=len(rows) - 2)
            print(f"   fit ratio = a + b ln M: a={beta[0]:.3f}+-{se[0]:.3f}  b={beta[1]:.3f}+-{se[1]:.3f}  chi2={chi2:.1f}/{len(rows)-2}", flush=True)
        out = dict(set=name, p1=p1, p2=p2, eps=eps, K=K, A=A, hub_amp=amp, rows=rows, fit=fit)
        with open(f"results/broadcast_{name}.json", "w") as fh:
            json.dump(out, fh, indent=1)
    print("DONE", flush=True)


if __name__ == "__main__":
    main()
