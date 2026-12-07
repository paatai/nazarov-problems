"""Evidence only: collision counts of two independent walks started uniformly on
Lambda_n = {|y|_1 <= n, |y|_1 = n mod 2} in Z^3, for (i) simple random walks and
(ii) the drifted walks of Theorem D (random direction omega uniform in the unit
ball, speed profile v_s = vbar (1 + s/s_*)^(-d/(d+2)), s_* = n/vbar).

Collisions are counted at times n+1, ..., n+T with T = K*s_* (same K for all n),
so the drifted count should scale like n^(1-d) and the plain count like n^(2-d).
"""
import sys
import numpy as np

d = 3


def sample_lambda(n, m, rng):
    out = np.empty((0, d), dtype=np.int64)
    while out.shape[0] < m:
        y = rng.integers(-n, n + 1, size=(4 * m, d))
        l1 = np.abs(y).sum(axis=1)
        ok = (l1 <= n) & ((l1 - n) % 2 == 0)
        out = np.vstack([out, y[ok]])
    return out[:m]


def sample_ball(m, rng):
    g = rng.standard_normal((m, d))
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    return g * rng.random((m, 1)) ** (1.0 / d)


def steps(m, omega, v, rng):
    """One step for each of m walkers: law p^{omega,v}(+-e_i) = (1 +- d v omega_i)/(2d)."""
    i = rng.integers(0, d, size=m)
    if omega is None:
        p_plus = np.full(m, 0.5)
    else:
        p_plus = 0.5 * (1.0 + d * v * omega[np.arange(m), i])
    sign = np.where(rng.random(m) < p_plus, 1, -1)
    st = np.zeros((m, d), dtype=np.int64)
    st[np.arange(m), i] = sign
    return st


def run(n, m, vbar, K, drift, rng):
    s_star = n / vbar
    T = int(K * s_star)
    x = sample_lambda(n, m, rng)
    xp = sample_lambda(n, m, rng)
    om = sample_ball(m, rng) if drift else None
    omp = sample_ball(m, rng) if drift else None
    L = np.zeros(m, dtype=np.int64)
    for s in range(1, T + 1):
        v = vbar * (1.0 + s / s_star) ** (-d / (d + 2.0))
        x += steps(m, om, v, rng)
        xp += steps(m, omp, v, rng)
        L += np.all(x == xp, axis=1)
    return L.mean(), L.std() / np.sqrt(m), (L > 0).mean(), T


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    ns = [int(a) for a in sys.argv[2].split(",")] if len(sys.argv) > 2 else [4, 6, 8, 11, 16]
    vbar, K = 1.0 / (2 * d), 20.0
    rng = np.random.default_rng(12345)
    print("# d=%d vbar=%.4f K=%.1f pairs=%d" % (d, vbar, K, m))
    print("# n  T  mode  E[L]  se(E[L])  P(L>0)")
    for n in ns:
        for drift in (False, True):
            EL, se, p, T = run(n, m, vbar, K, drift, rng)
            print("%d %d %s %.6f %.6f %.5f" % (n, T, "drift" if drift else "plain", EL, se, p), flush=True)


if __name__ == "__main__":
    main()
