# Curated by Paata Ivanisvili
"""Tests of auxiliary statements of the reconstruction.

1. Averaging lemma: sum phi(a_z) = 0, sum phi(a_z + Y - X_z) = 0, q_z ~ (1+|a_z|)^(p-2)
   ==>  exp(kappa (Y - 1/4)) <= sum q_z exp(kappa X_z)   for a constant kappa = kappa(p).
   We search for violations by random sampling followed by a random local search.
2. Lollipop: deterministic lower bound for every order of updates (random, cyclic, greedy orders).
"""
import sys
import time
import numpy as np
from prelax import lollipop, M_one


def phi(x, p):
    return np.sign(x) * np.abs(x) ** (p - 1)


def root(vals, p):
    """y with sum phi(y - vals) = 0"""
    lo, hi = vals.min(), vals.max()
    for _ in range(100):
        m = 0.5 * (lo + hi)
        if phi(m - vals, p).sum() > 0:
            hi = m
        else:
            lo = m
    return 0.5 * (lo + hi)


def gap(a, X, p, kappa):
    """Y - (1/kappa) log sum q exp(kappa X);  the lemma says gap <= 1/4"""
    a = a - root(a, p) if abs(phi(a, p).sum()) > 0 else a
    q = (1 + np.abs(a)) ** (p - 2)
    q = q / q.sum()
    Y = -root(a - X, p)
    m = X.max()
    return Y - (m + np.log((q * np.exp(kappa * (X - m))).sum()) / kappa)


def search(p, kappa, rng, tmax):
    t0 = time.time()
    best = -1
    while time.time() - t0 < tmax:
        d = int(rng.choice([1, 2, 3, 5, 10, 40, 200]))
        a = rng.choice([-1, 1], d) * 10 ** rng.uniform(-3, 3, d) * rng.choice([0, 1], d, p=[0.3, 0.7])
        X = rng.choice([-1, 1], d) * 10 ** rng.uniform(-3, 2, d) * rng.choice([0, 1], d, p=[0.3, 0.7])
        g = gap(a, X, p, kappa)
        for _ in range(60):
            a2 = a * np.exp(rng.normal(0, 0.3, d)) + rng.normal(0, 0.05, d) * (rng.random() < 0.5)
            X2 = X * np.exp(rng.normal(0, 0.3, d)) + rng.normal(0, 0.05, d) * (rng.random() < 0.5)
            g2 = gap(a2, X2, p, kappa)
            if g2 > g:
                a, X, g = a2, X2, g2
        best = max(best, g)
    return best


def lollipop_orders(p, n, sweeps, rng, order):
    """returns min over the clique (without the attachment vertex) after the updates"""
    m = (n + 1) // 2
    G = lollipop(n, m)
    f = np.ones(G.N)
    f[n:] = 0.0
    for s in range(sweeps):
        if order == "random":
            seq = rng.integers(0, n, n)
        elif order == "cyclic-from-boundary":
            seq = list(range(n - 1, m - 1, -1)) + [0] + list(range(1, m))
        else:  # greedy: always the vertex with the largest decrease
            seq = None
        if seq is not None:
            for u in seq:
                f[u] = M_one(G, f, u, p)
        else:
            for _ in range(n):
                dec = [f[u] - M_one(G, f, u, p) for u in range(n)]
                u = int(np.argmax(dec))
                f[u] = M_one(G, f, u, p)
    return f[1:m].max(), m, n - m + 1


def main():
    rng = np.random.default_rng(7)
    T = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    print("averaging lemma: largest value found of Y - log-mean-exp (claim: <= 1/4 for kappa large)")
    for p in (1.2, 1.5, 1.8, 2.0, 2.5, 3.0, 4.0, 6.0):
        row = []
        for kappa in (5, 20, 80):
            row.append("kappa=%d: %.3f" % (kappa, search(p, kappa, rng, T)))
        print("  p=%.1f  " % p, "   ".join(row), flush=True)
    print("lollipop: (1 - max clique value) * n^((p+1)/(p-1)) / sweeps   (claim: bounded, every order)")
    for p in (2.0, 2.5, 3.0):
        for order in ("random", "cyclic-from-boundary", "greedy"):
            row = []
            for n in (8, 12, 16, 24):
                if order == "greedy" and n > 12:
                    continue
                sw = 40 if order != "greedy" else 15
                v, m, l = lollipop_orders(p, n, sw, rng, order)
                row.append("n=%d: %.2f" % (n, (1 - v) * n ** ((p + 1) / (p - 1)) / sw))
            print("  p=%.1f %-22s" % (p, order), "  ".join(row), flush=True)


if __name__ == "__main__":
    main()
