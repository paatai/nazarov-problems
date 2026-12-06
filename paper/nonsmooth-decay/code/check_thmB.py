"""Numerical evidence for Theorem B (Section 4) of the paper, on a diagonal model.

lambda_0 = 1, lambda_k = 4^-k (k = 1..K), b_k = 4 lambda_k / 3; window J_0 = [2/3, 4/3] carries the clock vector
e_0, window J_k = [b_k/2, b_k] (case P) or [-b_k, -b_k/2] (case N) carries e_k.  In the model each window is
spanned by three eigenvectors with eigenvalues at the two endpoints and at 3/4 of the window (the spectral measure
of e_k is spread over the window: e_k = (1,1,1)/sqrt 3 in that eigenbasis).
Case P: t0 = 2 b_1, shells [t0 - 2b_k, t0 - b_k], x = a e^{-t/A0} e_0 + sum_k Lam b_k Z_{b_k/alpha}((t - s_k)/b_k).
Case N: t0 = 1, shells [t0 + b_k, t0 + 2b_k], anti-causal responses Lam b_k Z_{b_k/|alpha|}((t0 + 2b_k - t)/b_k).
Lam = gamma0 a e^{-T/c0} / (m1 d0) with T = t0 (P) or T = t0 + 2 b_1 (N).  The paper proves chord ratio <= gamma0,
||x(t)|| <= (8/7) a e^{-3t/4} <= eps e^{-3t/4} (a = eps/2) and ||x(t0 +- h) - x(t0)|| >= c1 h sqrt(K(h)), c1 = (1 - e^-1) Lam q_*,
K(h) = #{k : b_k >= 2h}, q_* = 4 e^-4 int psi.  Evidence only.
Run:  python3 check_thmB.py > check_thmB_output.txt
"""
import numpy as np

from bump import Response, m1, psi

rng = np.random.default_rng(4)
K = 18
a = 0.5
lam0 = 1.0
c0, d0 = 2 * lam0 / 3, 4 * lam0 / 3
k = np.arange(1, K + 1)
b = (4.0 / 3.0) * 4.0 ** (-k)
fr = np.array([0.5, 0.75, 1.0])           # alpha / b_k (case P) or |alpha| / b_k (case N)
alpha0 = np.array([c0, lam0, d0])
resp = {f: Response(1.0 / f) for f in fr}  # rho = b_k / |alpha| = 1 / f
qstar = 4 * np.exp(-4.0) * 0.00702985840660966
w = 1 / np.sqrt(3.0)


def build(case, gamma0):
    if case == "P":
        t0 = 2 * b[0]
        T = t0
    else:
        t0 = 1.0
        T = t0 + 2 * b[0]
    Lam = gamma0 * a * np.exp(-T / c0) / (m1 * d0)

    def arg(t):
        t = np.asarray(t, dtype=float)[:, None]
        return (t - (t0 - 2 * b)) / b if case == "P" else (t0 + 2 * b - t) / b

    def x(t):
        s = arg(t)
        cols = [w * a * np.exp(-np.asarray(t)[:, None] / alpha0[None, :])]
        cols += [w * Lam * b[None, :] * resp[f].Z(s) for f in fr]
        return np.hstack(cols)

    def xdiff(t1, t2):
        s1, s2 = arg(t1), arg(t2)
        t1 = np.asarray(t1)[:, None]
        t2 = np.asarray(t2)[:, None]
        cols = [-w * a * np.exp(-t1 / alpha0[None, :]) * np.expm1(-(t2 - t1) / alpha0[None, :])]
        cols += [w * Lam * b[None, :] * resp[f].diff(s1, s2) for f in fr]
        return np.hstack(cols)

    def g(t):
        s = arg(t)
        return np.hstack([np.zeros((len(t), 3))] + [w * Lam * b[None, :] * psi(s) for f in fr])

    def Ax(t):
        s = arg(t)
        sign = 1.0 if case == "P" else -1.0
        cols = [w * a * alpha0[None, :] * np.exp(-np.asarray(t)[:, None] / alpha0[None, :])]
        cols += [w * Lam * b[None, :] * resp[f].Z(s) * sign * f * b[None, :] for f in fr]
        return np.hstack(cols)

    return t0, T, Lam, x, xdiff, g, Ax


for case in ["P", "N"]:
    for gamma0 in [0.25, 1.0]:
        t0, T, Lam, x, xdiff, g, Ax = build(case, gamma0)
        print(f"=== case {case}, gamma0 = {gamma0}: t0 = {t0:.6f}, Lam = {Lam:.6e}, K = {K} windows ===")
        ts = np.concatenate([rng.uniform(0.01, 3.0, 300), t0 + 2.0 ** (-rng.uniform(1, 10, 50)),
                             t0 - 2.0 ** (-rng.uniform(1, 10, 50))])
        ts = ts[(ts > 0.005) & (np.abs(ts - t0) > 1e-3)]
        h = 1e-5 * np.minimum(0.1, np.abs(ts - t0))
        res = (Ax(ts + h) - Ax(ts - h)) / (2 * h[:, None]) + x(ts) - g(ts)
        print(f"max relative residual of (Ax)' + x - g at {len(ts)} times: "
              f"{(np.linalg.norm(res, axis=1) / (a + Lam)).max():.2e}")

        pts = np.concatenate([rng.uniform(0, 3, 40000), t0 - 2.0 ** (-rng.uniform(0, 36, 40000)),
                              t0 + 2.0 ** (-rng.uniform(0, 36, 40000))])
        s = rng.choice(pts, 120000)
        t = rng.choice(pts, 120000)
        lo, hi = np.minimum(s, t), np.maximum(s, t)
        keep = hi - lo > 1e-15
        lo, hi = lo[keep], hi[keep]
        ratio = np.linalg.norm(g(lo) - g(hi), axis=1) / np.linalg.norm(xdiff(lo, hi), axis=1)
        print(f"max chord ratio over {len(lo)} pairs: {ratio.max():.6f}   (proved bound gamma0 = {gamma0})")

        tt = np.concatenate([np.linspace(0, 12, 12001), t0 - 2.0 ** (-np.arange(1, 37)), t0 + 2.0 ** (-np.arange(1, 37))])
        tt = tt[tt >= 0]
        size = np.linalg.norm(x(tt), axis=1) * np.exp(3 * tt / (4 * lam0))
        print(f"max ||x(t)|| e^(3t/4) = {size.max():.6f}   (proved bound (8/7) a = {8 * a / 7:.4f})")

        c1 = (1 - np.exp(-1)) * Lam * qstar
        print("  h        ||x(t0-h)-x(t0)||/h  ||x(t0+h)-x(t0)||/h  c1 sqrt(K(h))   shell part (left)")
        worst = np.inf
        for kk in [3, 6, 10, 14, 18, 22, 26, 30, 34]:
            hh = 2.0 ** (-kk)
            dl = xdiff(np.array([t0 - hh]), np.array([t0]))
            dr = xdiff(np.array([t0]), np.array([t0 + hh]))
            Kh = int(np.sum(b >= 2 * hh))
            lb = c1 * np.sqrt(Kh)
            worst = min(worst, np.linalg.norm(dl) / hh / max(lb, 1e-300), np.linalg.norm(dr) / hh / max(lb, 1e-300))
            print(f"  2^-{kk:<3d}  {np.linalg.norm(dl) / hh:.6e}        {np.linalg.norm(dr) / hh:.6e}        "
                  f"{lb:.4e}     {np.linalg.norm(dl[0, 3:]) / hh:.6e}")
        print(f"  min of increment quotient / (c1 sqrt K(h)) over the table: {worst:.2f} (>= 1)\n")
