"""Sanity checks for R1 and R2(a) on discrete 1-periodic equilibria.

Phi_1(y) = zeta(b,y) - zeta(b,1-y) on (0,1); V(z) = -(zeta(b-1,z)+zeta(b-1,1-z))/(1-b) (+const), V' = -Phi_1.
Checks: X, X^+, X^- <= W at all points; the decomposition
  sum_{ordered pairs} c c Phi_1(delta) Delta_T = int X dmu_c + int X^+ dmu^+ + int X^- dmu^-
for random T in the rearrangement class with jumps at the atoms; and I(T) >= I(id).
Numerics are evidence only.
"""
import numpy as np
from mpmath import zeta, mpf
from scipy.optimize import minimize

rng = np.random.default_rng(1)


def Phi1(y, b):
    y = y % 1.0
    if y == 0.0 or y == 0.5:
        return 0.0
    return float(zeta(b, y) - zeta(b, 1 - y))


def V(z, b):
    z = z % 1.0
    if z == 0.0:
        return float(-2 * zeta(b - 1, 1) / (1 - b))
    return float(-(zeta(b - 1, z) + zeta(b - 1, 1 - z)) / (1 - b))


def energy(q, c, b):
    n = len(q)
    return 0.5 * sum(c[r] * c[s] * V(q[r] - q[s], b) for r in range(n) for s in range(n))


def equilibrium(c, b):
    n = len(c)
    # parametrize gaps by softmax to stay in Omega_n, q_0 = 0
    def qs(x):
        g = np.exp(x - x.max()); g = g / g.sum()
        return np.concatenate([[0.0], np.cumsum(g)[:-1]])
    res = minimize(lambda x: energy(qs(x), c, b), np.zeros(n), method="Nelder-Mead",
                   options=dict(xatol=1e-11, fatol=1e-14, maxiter=20000, maxfev=40000))
    q = qs(res.x)
    return q


def arc(u, v):
    """left end l, length d of the short arc between u and v on T (d in [0,1/2])."""
    z = (u - v) % 1.0
    if z < 0.5:
        return v % 1.0, z   # arc from v to v+z
    return u % 1.0, 1.0 - z  # arc from u to u+1-z


def in_open(p, l, d):
    t = (p - l) % 1.0
    return 0 < t < d


def straddle(p, q, c, b, kind):
    tot = 0.0
    n = len(q)
    for r in range(n):
        for s in range(n):
            if r == s:
                continue
            l, d = arc(q[r], q[s])
            if d == 0.0 or d == 0.5:
                continue
            t = (p - l) % 1.0
            eps = 1e-12
            if t > 1 - eps:
                t = 0.0
            at_l = abs(t) < eps
            at_r = abs(t - d) < eps
            inside = (t > eps) and (t < d - eps)
            ok = {"open": inside, "plus": inside or at_l, "minus": inside or at_r}[kind]
            if ok:
                tot += c[r] * c[s] * abs(Phi1(q[r] - q[s], b))
    return tot


def run(c, b):
    c = np.array(c, float)
    n = len(c)
    q = equilibrium(c, b)
    E = [sum(c[s] * Phi1(q[r] - q[s], b) for s in range(n)) for r in range(n)]
    W = sum(c[r] * c[s] * abs(Phi1(q[r] - q[s], b)) * min((q[r] - q[s]) % 1, 1 - (q[r] - q[s]) % 1)
            for r in range(n) for s in range(n))
    # X is piecewise constant: evaluate at midpoints of gaps and at atoms
    pts = list(q) + [0.5 * (q[r] + (q[(r + 1) % n] + (1 if r == n - 1 else 0))) for r in range(n)]
    worst = max(max(straddle(p, q, c, b, k) for k in ("open", "plus", "minus")) - W for p in pts)
    gapX = [straddle(0.5 * (q[r] + (q[(r + 1) % n] + (1 if r == n - 1 else 0))), q, c, b, "open") for r in range(n)]
    # random T: values T(q_r-) <= T(q_r) <= T(q_r+) <= T(q_{r+1}-) ..., total increase 1 per period
    out = []
    for trial in range(5):
        incr = rng.dirichlet(np.ones(3 * n) * 0.7)   # [jm_r, jp_r, cont_r] per particle/gap
        jm, jp, cont = incr[0::3], incr[1::3], incr[2::3]
        # T(q_r) values: start T(q_0-) = 0
        Tq = np.zeros(n); Tm = np.zeros(n); Tp = np.zeros(n)
        cur = 0.0
        for r in range(n):
            Tm[r] = cur; cur += jm[r]; Tq[r] = cur; cur += jp[r]; Tp[r] = cur; cur += cont[r]
        # LHS: sum over ordered pairs Phi_1(delta)*Delta_T with lifts
        lhs = 0.0
        for r in range(n):
            for s in range(n):
                if r == s:
                    continue
                z = (q[r] - q[s]) % 1.0
                if z < 0.5:
                    lo, hi = s, r
                else:
                    lo, hi = r, s
                d = min(z, 1 - z)
                DT = (Tq[hi] - Tq[lo]) % 1.0 if hi != lo else 0.0
                lhs += c[r] * c[s] * Phi1(d, b) * DT
        rhs = sum(gapX[r] * cont[r] for r in range(n)) + sum(
            straddle(q[r], q, c, b, "plus") * jp[r] + straddle(q[r], q, c, b, "minus") * jm[r] for r in range(n))
        Iid = energy(q, c, b)
        IT = energy(Tq, c, b)
        out.append((lhs - rhs, lhs - W, IT - Iid))
    return dict(maxE=max(abs(e) for e in E), W=W, worst_X_minus_W=worst, trials=out)


if __name__ == "__main__":
    for b in (0.3, 0.7):
        for c in ([1, 2, 3], [1, 0.2, 5, 0.7], [1, 1, 1, 4, 0.5]):
            r = run(c, b)
            print(f"beta={b} c={c} max|E(q_r)|={r['maxE']:.2e} W={r['W']:.6f} max(X^*-W)={r['worst_X_minus_W']:.2e}")
            for t in r["trials"]:
                print(f"   identity err={t[0]:.2e}  lhs-W={t[1]:.4f} (<=0)  I(T)-I(id)={t[2]:.5f} (>=0)")
