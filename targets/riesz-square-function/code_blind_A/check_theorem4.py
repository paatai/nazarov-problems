"""Sanity test of Theorem 4(a),(c): Cantor measures (non-integer s) against a flat n-plane (integer s=n).

mu_N = uniform average of Gaussians of width sig_N at the level-N centres of a self-similar set (2^m corners in
R^m x {0} subset R^d, ratio lam, 2^m lam^s = 1).  A tree code (split a cluster unless size < th*distance) gives, for a
mu_N-random point x, a weighted point cloud representing mu_N at all scales as seen from x.
I_N = int |R^s mu_N|^2 dmu_N,   W_N = int int_0^oo (mu_N(B(x,r))/r^s)^2 dr/r dmu_N.
Expected: for the Cantor measures (s not an integer) both grow linearly in N with comparable slopes (4(a),(c));
for the flat plane (lam=1/2, s=m=2) W_N grows linearly but I_N stays bounded, so "s not an integer" is necessary.
"""
import numpy as np
from itertools import product
from scipy.special import hyp1f1, gamma
rng = np.random.default_rng(11)

def run(d, m, s, N, npts=160, th=0.16, smooth=0.25):
    lam = 2 ** (-m / s)
    E = np.array([list(e) + [0] * (d - m) for e in product([-1, 1], repeat=m)], float)
    a = s - 1; amp = 2 ** (-a / 2) * gamma((d - a) / 2) / gamma(d / 2) / d
    gg = np.linspace(0, 14, 4000); prof = hyp1f1(a / 2 + 1, d / 2 + 1, -gg ** 2 / 2)
    sN = smooth * lam ** N * (1 if lam < .49 else 2.2)
    rr = np.geomspace(sN / 6, 40 * d ** .5, 40 * N + 60); dl = np.log(rr[1] / rr[0])
    I = []; W = []
    for _ in range(npts):
        x = np.zeros(d)
        for k in range(N):
            x += lam ** k * (1 - lam) / 2 * E[rng.integers(len(E))]
        x += sN * rng.standard_normal(d)
        cl = np.zeros((1, d)); P = []; Wt = []
        for k in range(N + 1):
            size = lam ** k * m ** .5 / 2
            D = np.sqrt(((cl - x) ** 2).sum(1))
            fin = (size < th * D) | (k == N)
            P.append(cl[fin]); Wt.append(np.full(fin.sum(), 2.0 ** (-m * k)))
            if k < N:
                cl = (cl[~fin][:, None, :] + lam ** k * (1 - lam) / 2 * E[None]).reshape(-1, d)
        P = np.concatenate(P); Wt = np.concatenate(Wt)
        w = (x - P) / sN; nw = np.sqrt((w ** 2).sum(1))
        ker = np.where(nw < 14, np.interp(nw, gg, prof), prof[-1] * (14 / np.maximum(nw, 1e-9)) ** (s + 1))
        I.append(((w * (amp * sN ** (-s) * Wt * ker)[:, None]).sum(0) ** 2).sum())
        D = nw * sN; o = np.argsort(D); cs = np.concatenate([[0], np.cumsum(Wt[o])])
        M = cs[np.searchsorted(D[o], rr)]
        # below 3 sN use the smooth density instead of the point cloud
        dens = (Wt * np.exp(-nw ** 2 / 2)).sum() / (2 * np.pi) ** (d / 2) / sN ** d
        M = np.where(rr < 1.5 * sN, np.minimum(dens * np.pi ** (d / 2) / gamma(d / 2 + 1) * rr ** d, M.max()), M)
        W.append(dl * np.sum((M / rr ** s) ** 2))
    q = npts ** .5
    return np.mean(I), np.std(I) / q, np.mean(W), np.std(W) / q

for name, d, m, s in [("Cantor", 3, 3, 1.5), ("Cantor", 3, 3, 2.4), ("Cantor", 4, 4, 2.5), ("flat plane", 3, 2, 2.0)]:
    old = None
    for N in ([2, 4, 6, 8, 10] if name == "Cantor" else [2, 4, 6, 8]):
        i, ei, w, ew = run(d, m, s, N, npts=(3000 if name == "Cantor" else 700) if d < 4 else 1500, th=0.16 if m < 4 else 0.3)
        sl = "" if old is None else f"   slopes per generation: dI={(i-old[0])/2:+.3f} dW={(w-old[1])/2:+.3f}"
        old = (i, w)
        print(f"{name} d={d} s={s} N={N:2d}: I_N={i:8.3f}+-{ei:.2f}  W_N={w:8.3f}+-{ew:.2f}{sl}", flush=True)
