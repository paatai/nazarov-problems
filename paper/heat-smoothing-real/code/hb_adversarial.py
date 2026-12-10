"""Hostile audit B: adversarial local maximisation on small cubes (general real g, full Walsh basis).

Maximises over g in P^n_k (L-BFGS-B, analytic gradients, many structured starts):
  R1(g)   = sum_i ||D_i g||_p^p / ||g||_p^p         (Theorem 2.3: <= min(mk,n) for p=2m, m odd; Conjecture 4.1: <= k)
  RL(g)   = ||Delta g||_p / ||g||_p                 (Theorem 2.3: <= n^{1-1/p} min(mk,n)^{1/p})
Usage: nice -n 10 python3 hb_adversarial.py n p1,p2,.. [nstarts] [mode]   mode in {R1, RL, both}
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import time
import numpy as np
from scipy.optimize import minimize
from hb_common import popcounts, wht, flips, coeffs, from_coeffs

rng = np.random.default_rng(424242)


def make_R1(n, mask, p):
    fl = flips(n)
    N = 1 << n

    def f(c):
        cc = np.zeros(N)
        cc[mask] = c
        g = wht(cc)
        num = 0.0
        gnum = np.zeros(N)
        for F in fl:
            d = (g - g[F]) / 2
            ad = np.abs(d)
            num += np.sum(ad**p)
            gnum += ad ** (p - 1) * np.sign(d)
        den = np.sum(np.abs(g) ** p)
        gden = np.abs(g) ** (p - 1) * np.sign(g)
        grad_g = p * gnum / num - p * gden / den
        return -(np.log(num) - np.log(den)), -wht(grad_g)[mask]

    return f


def make_RL(n, mask, p):
    N = 1 << n
    pc = popcounts(n).astype(float)

    def f(c):
        cc = np.zeros(N)
        cc[mask] = c
        g = wht(cc)
        lg = wht(pc * cc)
        num = np.sum(np.abs(lg) ** p)
        den = np.sum(np.abs(g) ** p)
        gl = wht(np.abs(lg) ** (p - 1) * np.sign(lg)) * pc
        gd = wht(np.abs(g) ** (p - 1) * np.sign(g))
        grad = p * gl[mask] / num - p * gd[mask] / den
        return -(np.log(num) - np.log(den)), -grad

    return f


def starts(n, k, mask, nst):
    N = 1 << n
    pc = popcounts(n)
    X = 1 - 2 * ((np.arange(N)[:, None] >> np.arange(n)[None, :]) & 1)
    j = pc.astype(float)
    out = []
    M = mask.sum()
    for _ in range(nst):
        out.append(rng.standard_normal(M))
    # top level only
    c = np.zeros(N); top = pc == k; c[top] = rng.standard_normal(top.sum()); out.append(c[mask])
    # characters + noise
    for eps in [1e-3, 1e-2, 0.1, 0.3]:
        c = np.zeros(N); c[rng.choice(np.flatnonzero(pc == k))] = 1.0; c[mask] += eps * rng.standard_normal(M); out.append(c[mask])
    # reproducing kernel at a vertex; projection of random Boolean; projection of w_[n] * random low-degree
    v = np.zeros(N); v[0] = 1.0; out.append(coeffs(v)[mask])
    out.append(coeffs(rng.choice([-1.0, 1.0], size=N))[mask])
    wn = 1.0 - 2 * (pc % 2)
    h = wht(np.where(pc <= 2, rng.standard_normal(N), 0.0))
    out.append(coeffs(wn * h)[mask])
    # Chebyshev edge functions T_k(1-2j/lam)
    for lam in [2 / (1 - np.cos(np.pi / max(k, 1))), float(n), n / 2.0]:
        cc = np.zeros(k + 1); cc[k] = 1.0
        out.append(coeffs(np.polynomial.chebyshev.chebval(1 - 2 * j / lam, cc))[mask])
    # products
    for _ in range(3):
        S = rng.choice(n, size=k, replace=False)
        g = np.ones(N)
        for i in S:
            g *= rng.uniform(-0.5, 0.5) + X[:, i]
        out.append(coeffs(g)[mask])
    # sum of characters on disjoint sets (if possible)
    if k >= 1 and n // k >= 2:
        c = np.zeros(N)
        for b in range(n // k):
            S = sum(1 << i for i in range(b * k, (b + 1) * k))
            c[S] = rng.uniform(0.5, 1.5)
        out.append(c[mask])
    return out


def run(n, p, k, mode, nst):
    pc = popcounts(n)
    mask = pc <= k
    f = make_R1(n, mask, p) if mode == "R1" else make_RL(n, mask, p)
    best, bestc = -np.inf, None
    for c0 in starts(n, k, mask, nst):
        if np.max(np.abs(c0)) == 0:
            continue
        try:
            r = minimize(f, c0, jac=True, method="L-BFGS-B", options={"maxiter": 3000})
        except Exception:
            continue
        if np.isfinite(r.fun) and -r.fun > best:
            best, bestc = -r.fun, r.x
    return np.exp(best), bestc


def main():
    n = int(sys.argv[1])
    ps = [float(t) for t in sys.argv[2].split(",")]
    nst = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    mode = sys.argv[4] if len(sys.argv) > 4 else "both"
    for p in ps:
        m = p / 2
        modd = (abs(m - round(m)) < 1e-12) and (round(m) % 2 == 1)
        for k in range(1, n + 1):
            t0 = time.time()
            line = f"n={n} p={p:g} k={k}:"
            if mode in ("R1", "both"):
                v, _ = run(n, p, k, "R1", nst)
                line += f" max R1/k = {v / k:.5f}"
                if modd:
                    line += f", max R1/min(mk,n) = {v / min(round(m) * k, n):.5f}"
            if mode in ("RL", "both") and modd:
                v, _ = run(n, p, k, "RL", nst)
                v = v ** (1 / p)  # run() returns ||Lap g||_p^p / ||g||_p^p
                bnd = n ** (1 - 1 / p) * min(round(m) * k, n) ** (1 / p)
                line += f"; max ||Lap g||/||g|| = {v:.4f} vs bound {bnd:.4f} (ratio {v / bnd:.4f})"
            line += f"  [{time.time() - t0:.0f}s]"
            print(line, flush=True)


if __name__ == "__main__":
    main()
