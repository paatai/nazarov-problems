"""Summaries of the broom simulations produced by broom_sim (numerical evidence only).

usage: python3 analyze.py [summary.json]   (reads out/*.txt written by runjob.sh)
"""
import glob
import json
import math
import os
import sys

import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")


def load(tag, n, mode):
    rows = []
    for f in sorted(glob.glob(f"{OUT}/{tag}_n{n}_{mode}_r*.txt")):
        if f.endswith(".part"):
            continue
        d = np.loadtxt(f, comments="#", ndmin=2)
        if d.size:
            rows.append(d)
    if not rows:
        return None
    d = np.vstack(rows)
    d = d[np.argsort(d[:, 0])]
    assert len(np.unique(d[:, 0])) == len(d), "duplicate runs"
    return d


def sizes(n):
    L = math.isqrt(n - 1) + 1 if n > 1 else 1
    while (L - 1) * (L - 1) >= n:
        L -= 1
    while L * L < n:
        L += 1
    return L, n + L + 1, (22 * n + 99) // 100


def paired_ratio(t3, t2):
    r = t3.mean() / t2.mean()
    se = np.std(t3 - r * t2, ddof=1) / (np.sqrt(t2.size) * t2.mean())
    return float(r), float(se)


def wls_line(x, y, s):
    x, y, w = np.asarray(x, float), np.asarray(y, float), 1.0 / np.asarray(s, float) ** 2
    X = np.stack([np.ones_like(x), x], 1)
    A = X.T @ (w[:, None] * X)
    beta = np.linalg.solve(A, X.T @ (w * y))
    cov = np.linalg.inv(A)
    return float(beta[1]), float(np.sqrt(cov[1, 1])), float(np.sum(w * (y - X @ beta) ** 2))


def summarize(tag, ns, mode="full"):
    res = []
    for n in ns:
        d = load(tag, n, mode)
        if d is None:
            continue
        L, N, k = sizes(n)
        t2, t3 = d[:, 1], d[:, 2]
        R = len(d)
        row = dict(n=n, L=L, N=N, k=k, runs=R)
        a2 = t2 / N
        row.update(Etau2=float(a2.mean()), se2=float(a2.std(ddof=1) / np.sqrt(R)))
        hm = d[:, 3]
        row.update(hub_gt_0233=int((hm > 0.233).sum()), hub_max=float(hm.max()),
                   tau2_gt_T1=int((d[:, 4] == 0).sum()))
        A = d[:, 6] == 1
        row.update(nA=int(A.sum()), A_tau3_gt_T=int((d[A, 7] == 1).sum()),
                   A_zLT_zero=int(((d[:, 8] == 0) & A).sum()), A_frac=float(A.mean()))
        if mode == "full":
            a3 = t3 / N
            r, rs = paired_ratio(t3, t2)
            row.update(Etau3=float(a3.mean()), se3=float(a3.std(ddof=1) / np.sqrt(R)), med3=float(np.median(a3)),
                       min3=float(a3.min()), max3=float(a3.max()), ratio=r, ratio_se=rs,
                       frac_slow=float((a3 > 4 * a2.mean()).mean()),
                       frac_below_tenth_median=float((a3 < 0.1 * np.median(a3)).mean()),
                       gtT=float((d[:, 7] == 1).mean()))
        res.append(row)
    return res


def fits(rows, nmin=0, nmax=10**9):
    rr = [r for r in rows if nmin <= r["n"] <= nmax and "Etau3" in r]
    if len(rr) < 3:
        return None
    x = [math.log(r["n"]) for r in rr]
    b3 = wls_line(x, [math.log(r["Etau3"]) for r in rr], [r["se3"] / r["Etau3"] for r in rr])
    br = wls_line(x, [math.log(r["ratio"]) for r in rr], [r["ratio_se"] / r["ratio"] for r in rr])
    return dict(n_range=[rr[0]["n"], rr[-1]["n"]], Etau3_slope=b3[0], Etau3_slope_se=b3[1], Etau3_chi2=b3[2],
                ratio_slope=br[0], ratio_slope_se=br[1], ratio_chi2=br[2], dof=len(rr) - 2)


if __name__ == "__main__":
    ns = [250, 1000, 4000, 16000, 64000]
    out = {}
    for tag in ("main", "var"):
        rows = summarize(tag, ns)
        out[tag] = dict(rows=rows, fit=fits(rows), fit_le16000=fits(rows, nmax=16000))
        print(f"== {tag}")
        for r in rows:
            print(f"n={r['n']:6d} L={r['L']:4d} runs={r['runs']:6d} Etau2/N={r['Etau2']:.3f}+-{r['se2']:.3f} "
                  f"Etau3/N={r['Etau3']:.2f}+-{r['se3']:.2f} med={r['med3']:.1f} ratio={r['ratio']:.2f}+-{r['ratio_se']:.2f} "
                  f"slow={r['frac_slow']:.3f} <med/10={r['frac_below_tenth_median']:.4f} | hub>0.233: {r['hub_gt_0233']} "
                  f"(max {r['hub_max']:.4f}) tau2>T1: {r['tau2_gt_T1']} | A: {r['nA']} ({r['A_frac']:.3f}) "
                  f"tau3>T|A: {r['A_tau3_gt_T']} zL_T=0|A: {r['A_zLT_zero']}")
        print("fit:", out[tag]["fit"])
        print("fit n<=16000:", out[tag]["fit_le16000"])
    rows = summarize("main", [256000, 1000000], mode="trunc")
    out["trunc"] = rows
    for r in rows:
        print(f"trunc n={r['n']} runs={r['runs']} Etau2/N={r['Etau2']:.3f}+-{r['se2']:.3f} hub>0.233: {r['hub_gt_0233']} "
              f"(max {r['hub_max']:.4f}) tau2>T1: {r['tau2_gt_T1']} | A: {r['nA']} tau3>T|A: {r['A_tau3_gt_T']} "
              f"zL_T=0|A: {r['A_zLT_zero']}")
    if len(sys.argv) > 1:
        json.dump(out, open(sys.argv[1], "w"), indent=1)
