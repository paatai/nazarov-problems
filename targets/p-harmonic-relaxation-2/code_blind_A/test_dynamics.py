# Curated by Paata Ivanisvili
"""Monte Carlo tests of the random dynamics on small graphs.

Prints the ratios
  Theorem 1/1' : E tau / (n^3 D^theta log(1/eps))                    (p >= 2)
  Theorem 2    : E tau / (n^(2p/(p-1)) eps^(-(2-p)/(p-1)))           (1 < p < 2)
  Theorem 4    : E tau / (n (t_B log(1/eps) + log n)), E tau / (n (t_B + log n))
  Theorem 6    : E T / (n^beta_p log(1/eps))
"""
import sys
import numpy as np
from prelax import Graph, solve, path, lollipop, random_graph, M_one
from test_elliptic import chain_with_clique, theta


def tau(G, f0, h, p, eps, rng, tmax=10 ** 7):
    f = f0.copy()
    n = G.n
    t = 0
    bad = np.abs(f - h)[:n] > eps
    nb = bad.sum()
    while nb > 0 and t < tmax:
        us = rng.integers(0, n, 4096)
        for u in us:
            t += 1
            y = M_one(G, f, u, p, 50)
            f[u] = y
            b = abs(y - h[u]) > eps
            if b != bad[u]:
                bad[u] = b
                nb += 1 if b else -1
                if nb == 0:
                    break
    return t


def hitting(G):
    n = G.n
    A = np.eye(n)
    for u in range(n):
        d = len(G.nb[u])
        for v in G.nb[u]:
            if v < n:
                A[u, v] -= 1.0 / d
    return np.linalg.solve(A, np.ones(n)).max()


def consensus(n, edges, f0, p, eps, rng):
    G = Graph(n, n, edges)
    f = f0.copy()
    t = 0
    while f.max() - f.min() > eps:
        for u in rng.integers(0, n, 8):
            f[u] = M_one(G, f, u, p, 50)
            t += 1
            if f.max() - f.min() <= eps:
                break
    return t


def main():
    rng = np.random.default_rng(3)
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    print("Theorems 1, 1' (p >= 2): largest mean ratio")
    for p in (2.0, 2.4, 3.0, 5.0):
        out = []
        for n in (1, 2, 4, 7, 10):
            big = 0
            graphs = [path(n)]
            if n >= 4:
                graphs += [lollipop(n, n // 2 + 1), chain_with_clique(n, n // 2)]
            graphs += [random_graph(rng, n, 3, 0.3, 0.1) for _ in range(2)]
            for G in graphs:
                for kind in range(2):
                    b = rng.random(G.N - n) if kind else np.zeros(G.N - n)
                    h = solve(G, b, p)[0]
                    f0 = h.copy()
                    f0[:n] = 1.0 if kind == 0 else rng.integers(0, 2, n)
                    for eps in (0.5, 0.05):
                        m = np.mean([tau(G, f0, h, p, eps, rng) for _ in range(reps)])
                        big = max(big, m / (n ** 3 * G.D ** theta(p) * np.log(1 / eps)))
            out.append("n=%d: %.2f" % (n, big))
        print("  p=%.1f " % p, "  ".join(out), flush=True)
    print("Theorem 2 (1 < p < 2): largest mean ratio")
    for p in (1.5, 1.8):
        out = []
        for n in (1, 2, 3, 5):
            big = 0
            graphs = [random_graph(rng, n, 3, 0.5, 0.3) for _ in range(3)] + [path(n)]
            for G in graphs:
                b = rng.integers(0, 2, G.N - n).astype(float)
                h = solve(G, b, p, tol=1e-13)[0]
                f0 = h.copy()
                f0[:n] = rng.integers(0, 2, n)
                for eps in (0.5, 0.1, 0.02):
                    m = np.mean([tau(G, f0, h, p, eps, rng) for _ in range(reps)])
                    big = max(big, m / (n ** (2 * p / (p - 1)) * eps ** (-(2 - p) / (p - 1))))
            out.append("n=%d: %.2f" % (n, big))
        print("  p=%.1f " % p, "  ".join(out), flush=True)
    print("Theorem 4 (p = 2): upper ratio max, lower ratio min (f0 = 1 on I, 0 on B, eps = 1/2)")
    up, lo = 0, 9e9
    for _ in range(12):
        n = int(rng.integers(1, 13))
        G = random_graph(rng, n, int(rng.integers(1, 4)), rng.choice([0, 0.2, 1.0]), rng.choice([0, 0.3]))
        tB = hitting(G)
        f0 = np.ones(G.N)
        f0[n:] = 0
        h = np.zeros(G.N)
        for eps in (0.5, 0.05):
            m = np.mean([tau(G, f0, h, 2.0, eps, rng) for _ in range(4 * reps)])
            up = max(up, m / (n * (tB * np.log(1 / eps) + np.log(n))))
            if eps == 0.5:
                lo = min(lo, m / (n * (tB + np.log(n))))
    print("  upper %.2f   lower %.2f" % (up, lo), flush=True)
    print("Theorem 6 (consensus): largest mean ratio")
    for p in (1.5, 2.0, 2.5, 3.0, 5.0):
        beta = max(3.0, 2 * p / (p - 1))
        out = []
        for n in (2, 3, 5, 8):
            big = 0
            for kind in range(3):
                if kind == 0:
                    E = [(i, i + 1) for i in range(n - 1)]
                elif kind == 1:
                    m = n // 2 + 1
                    E = [(i, j) for i in range(m) for j in range(i)] + [(i, i + 1) for i in range(m - 1, n - 1)]
                else:
                    E = [(i, i + 1) for i in range(n - 1)] + [(i, j) for i in range(n) for j in range(i) if rng.random() < 0.3]
                f0 = (np.arange(n) >= n / 2).astype(float)
                for eps in (0.5, 0.05):
                    m = np.mean([consensus(n, E, f0, p, eps, rng) for _ in range(reps)])
                    big = max(big, m / (n ** beta * np.log(1 / eps)))
            out.append("n=%d: %.2f" % (n, big))
        print("  p=%.1f " % p, "  ".join(out), flush=True)


if __name__ == "__main__":
    main()
