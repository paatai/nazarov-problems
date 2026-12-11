"""Constructor L, scratch numerics (evidence only).

(1) Recompute, in 50-digit arithmetic, the worst random case of hm_test.py (trial 1271).
(2) More extreme random tests of (HM): clustered points, weights over e^{+-12}, beta near 0 and 1, n up to 200.
"""
import numpy as np
import mpmath as mp
from hm_test import eta_of, worst_increase

mp.mp.dps = 50


def psi_mp(z, b):
    z = z - mp.floor(z)
    return b * (mp.zeta(1 + b, z) + mp.zeta(1 + b, 1 - z))


def eta_mp(q, c, b):
    n = len(q)
    q = [mp.mpf(float(x)) for x in q]
    c = [mp.mpf(float(x)) for x in c]
    b = mp.mpf(b)
    W = mp.matrix(n, n)
    for s in range(n):
        for t in range(n):
            if s != t:
                W[s, t] = c[s] * c[t] * psi_mp(q[s] - q[t], b)
    idx = list(range(2, n))
    A = mp.matrix(n - 2, n - 2)
    rhs = mp.matrix(n - 2, 1)
    for i, s in enumerate(idx):
        A[i, i] = sum(W[s, t] for t in range(n))
        for j, t in enumerate(idx):
            if t != s:
                A[i, j] = -W[s, t]
        rhs[i] = W[s, 1]
    x = mp.lu_solve(A, rhs)
    eta = [mp.mpf(0), mp.mpf(1)] + [x[i] for i in range(n - 2)]
    seq = eta[1:] + [mp.mpf(0)]
    return max(seq[i + 1] - seq[i] for i in range(len(seq) - 1))


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    for trial in range(3000):
        n = int(rng.integers(3, 60))
        b = float(rng.uniform(0.05, 0.95))
        kind = trial % 3
        if kind == 0:
            q = np.sort(rng.uniform(0, 1, n))
        elif kind == 1:
            q = np.sort(np.concatenate([rng.uniform(0, 0.05, n // 2), rng.uniform(0, 1, n - n // 2)]))
        else:
            q = np.sort(rng.beta(0.3, 0.3, n))
        q = q - q[0]
        if np.min(np.diff(np.concatenate([q, [1.0]]))) < 1e-9:
            continue
        c = np.exp(rng.uniform(-6, 6, n))
        r = int(rng.integers(0, n))
        q = np.roll(q, -r); q[q < q[0]] += 1; q = q - q[0]
        c = np.roll(c, -r)
        if trial == 1271:
            print(f"trial 1271 (n={n}, beta={b:.3f}): double precision max increase {worst_increase(eta_of(q, c, b)):+.3e}; "
                  f"50 digits: {mp.nstr(eta_mp(q, c, b), 5)}", flush=True)
            break
    rng = np.random.default_rng(11)
    worst = -np.inf
    for trial in range(1500):
        n = int(rng.integers(3, 200))
        b = float(rng.choice([0.02, 0.1, 0.5, 0.9, 0.98]))
        nc = int(rng.integers(1, 5))
        centers = rng.uniform(0, 1, nc)
        widths = 10.0 ** rng.uniform(-4, 0, nc)
        q = np.mod(np.concatenate([centers[i] + widths[i] * rng.uniform(0, 1, n // nc + 1) for i in range(nc)])[:n], 1.0)
        q = np.sort(q); q = q - q[0]
        if len(q) < 3 or np.min(np.diff(np.concatenate([q, [1.0]]))) < 1e-10:
            continue
        c = np.exp(rng.uniform(-12, 12, len(q)))
        e = eta_of(q, c, b)
        wi = worst_increase(e)
        worst = max(worst, wi)
    print(f"extreme random configurations (1500 trials): max increase = {worst:+.3e}", flush=True)
