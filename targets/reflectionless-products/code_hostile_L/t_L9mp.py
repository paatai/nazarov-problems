"""Hostile audit L: re-run the generator of t_L9.py, keep the 6 trials with the most negative double-precision relative change of
an external gap under merging, and recompute both equilibria by Newton's method in mpmath (40 digits) from the double solution."""
import sys
import numpy as np
import mpmath as mp
from core import equilibrium
from t_L9 import merge

mp.mp.dps = 40


def eq_mp(c, gaps, b, iters=8):
    n = len(c)
    bb = mp.mpf(b)
    cm = [mp.mpf(float(x)) for x in c]
    q = [mp.mpf(0)]
    for x in gaps[:-1]:
        q.append(q[-1] + mp.mpf(float(x)))
    for it in range(iters):
        F = [mp.mpf(0)] * n
        J = mp.matrix(n - 1, n - 1)
        for s in range(n):
            for t in range(n):
                if s == t:
                    continue
                d = q[s] - q[t]
                y = d - mp.floor(d)
                ph = mp.zeta(bb, y) - mp.zeta(bb, 1 - y)
                ps = bb * (mp.zeta(1 + bb, y) + mp.zeta(1 + bb, 1 - y))
                F[s] += cm[t] * ph
                if s >= 1:
                    J[s - 1, s - 1] -= cm[t] * ps
                    if t >= 1:
                        J[s - 1, t - 1] += cm[t] * ps
        rhs = mp.matrix([-F[s] for s in range(1, n)])
        dq = mp.lu_solve(J, rhs)
        for s in range(1, n):
            q[s] += dq[s - 1]
        res = max(abs(x) for x in F)
    g = [q[s + 1] - q[s] for s in range(n - 1)] + [1 + q[0] - q[n - 1]]
    return g, res


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 11
    ntrial = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    rng = np.random.default_rng(seed)
    recs = []
    for trial in range(ntrial):
        b = float(rng.choice([0.1, 0.5, 0.9, 0.97]))
        n = int(rng.integers(3, 22))
        style = trial % 3
        if style == 0:
            c = np.exp(rng.uniform(-4, 4, n))
        elif style == 1:
            c = np.ones(n)
            c[rng.integers(0, n, size=max(1, n // 6))] = 10.0 ** rng.uniform(1, 3)
        else:
            c = 10.0 ** rng.choice([-3, 0, 3], n)
        c = c / c.sum()
        g, res, _ = equilibrium(c, b, tol=1e-11, maxit=300)
        r = int(rng.integers(0, n))
        c2, g2, cm = merge(c, g, r)
        gm, resm, _ = equilibrium(cm, b, tol=1e-11, maxit=300)
        if style == 1:  # consume the same random numbers as t_L9 (L.3 block test)
            units = np.isclose(c, c.min())
            for start in range(n):
                p = 0
                while p < n - 1 and units[(start + p) % n]:
                    p += 1
                if p >= 2 and not units[(start - 1) % n]:
                    rng.integers(2, p + 1)
                    break
        if n >= 4:
            rel = (gm[1:n - 2] - g2[2:n - 1]) / g2[2:n - 1]
            recs.append((rel.min(), trial, b, c2, g2, cm, gm))
    recs.sort(key=lambda x: x[0])
    for relmin, trial, b, c2, g2, cm, gm in recs[:6]:
        G2, r2 = eq_mp(c2, g2, b)
        GM, rm = eq_mp(cm, gm, b)
        n = len(c2)
        relmp = min((GM[k - 1] - G2[k]) / G2[k] for k in range(2, n - 1))
        print(f"trial {trial} beta={b} n={n}: double min rel change {relmin:+.3e} -> 40 digits {mp.nstr(relmp, 5)} "
              f"(residuals {mp.nstr(r2, 2)}, {mp.nstr(rm, 2)})", flush=True)
