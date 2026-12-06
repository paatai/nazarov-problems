"""Task 2: star K_{1,n} (n leaves, N = n+1 vertices), f0 = 1 at one leaf, 0 elsewhere (NOTE.md sec. 2).
Case A: eps = 1/4, p2 = 1 + 3 ln n.   Case B: p2 = 3, eps = n^{-1/2}/4.   p1 = 2 in both.
Uses the grouped (exact in law) star simulator. Usage: python3 star_example.py [R]"""
import sys, json, time
import numpy as np
import lpdyn as L

R = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
ns = [100, 300, 1000, 3000, 10000, 30000, 100000]
TMAX = np.int64(4_000_000_000)


def run(n, p, eps, base):
    seeds = np.arange(base, base + R, dtype=np.int64)
    t = L.star_many(n, 0.0, np.array([0.0, 1.0]), np.array([n - 1, 1], np.int64), float(p), float(eps), TMAX, seeds)
    assert np.all(t >= 0)
    return t


rows = []
for case in ["A", "B"]:
    for i, n in enumerate(ns):
        N = n + 1
        if case == "A":
            p2, eps = 1.0 + 3.0 * np.log(n), 0.25
        else:
            p2, eps = 3.0, 0.25 / np.sqrt(n)
        vmin = 1.0 / (1.0 + (n - 1) ** (1.0 / (p2 - 1.0)))
        t0 = time.time()
        base = 10 ** 9 * (1 if case == "A" else 2) + 10 ** 7 * i
        t1 = run(n, 2.0, eps, base)
        t2 = run(n, p2, eps, base + 5 * 10 ** 6)
        m1, s1 = L.summary(t1 / N)
        m2, s2 = L.summary(t2 / N)
        r, sr = L.ratio_se(m2, s2, m1, s1)
        long_frac = float(np.mean(t2 > 3 * N))
        cond = float(np.mean(t2[t2 > 3 * N]) / (N * np.log(n))) if long_frac > 0 else float("nan")
        row = dict(case=case, n=n, N=N, p2=p2, eps=eps, vmin=vmin, R=R, Etau2_over_N=m1, se2=s1,
                   Etaup2_over_N=m2, sep2=s2, ratio=r, ratio_se=sr,
                   Etaup2_over_NlnN=m2 / np.log(n), frac_tau_gt_3N=long_frac,
                   cond_mean_over_Nlnn_given_gt3N=cond, secs=time.time() - t0)
        rows.append(row)
        print(f"{case} n={n:6d} p2={p2:6.2f} eps={eps:.5f} vmin={vmin:.4f}  Etau2/N={m1:.4f}+-{s1:.4f}  "
              f"Etau_p2/N={m2:.3f}+-{s2:.3f}  ratio={r:.3f}+-{sr:.3f}  /ln n={m2/np.log(n):.3f}  "
              f"P(tau>3N)={long_frac:.3f}  [{time.time()-t0:.0f}s]", flush=True)

fits = {}
for case in ["A", "B"]:
    rr = [x for x in rows if x["case"] == case]
    x = np.log([z["n"] for z in rr])
    y = np.array([z["ratio"] for z in rr])
    w = 1.0 / np.array([z["ratio_se"] for z in rr]) ** 2
    X = np.stack([np.ones_like(x), x], 1)
    cov = np.linalg.inv(X.T @ (w[:, None] * X))
    beta = cov @ (X.T @ (w * y))
    chi2 = float(np.sum(w * (y - X @ beta) ** 2))
    fits[case] = dict(model="ratio = a + b ln n (WLS)", a=beta[0], a_se=np.sqrt(cov[0, 0]), b=beta[1],
                      b_se=np.sqrt(cov[1, 1]), chi2=chi2, dof=len(rr) - 2)
    print(case, fits[case])
with open("results/star_example.json", "w") as fh:
    json.dump(dict(rows=rows, fits=fits), fh, indent=1)
