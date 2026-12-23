# Curated by Paata Ivanisvili
"""Numerical test of the elliptic estimate.

p >= 2:    ratio = max(G - h) / (eta n^2 D^theta),        eta = 1, boundary data of many scales
1 < p < 2: ratio = max(G - h) / (eta^(p-1) n^p D + eta),  osc h <= 1, only if max(G-h) <= 1
where G = M G + eta on I, G = h on B.
"""
import sys
import time
import numpy as np
from prelax import Graph, solve, lollipop, path, random_graph


def theta(p):
    return max(0.0, (3 - p) / (p - 1))


def chain_with_clique(n, m):
    """boundary - path - clique (vertex 0) ; clique vertex 1 - path - boundary"""
    k = n - m
    k1 = k // 2
    E = [(i, j) for i in range(m) for j in range(i + 1, m)]
    prev = 0
    for v in range(m, m + k1):
        E.append((prev, v))
        prev = v
    E.append((prev, n))
    prev = 1
    for v in range(m + k1, n):
        E.append((prev, v))
        prev = v
    E.append((prev, n + 1))
    return Graph(n, n + 2, E)


def main():
    rng = np.random.default_rng(12345)
    t0 = time.time()
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
    ps = [2.0, 2.2, 2.5, 3.0, 4.0]
    best = {p: (0, None) for p in ps}
    cnt = 0
    fails = 0
    only_small_p = len(sys.argv) > 2 and sys.argv[2] == "small-p"
    # structured graphs
    for p in ([] if only_small_p else ps):
        for n in (4, 8, 16, 32):
            for G, name in ((path(n), "path"), (lollipop(n, max(2, n // 2)), "lollipop"),
                            (chain_with_clique(n, max(2, n // 2)), "chain-clique")):
                nb = G.N - n
                for amp in (0.0, 1.0, 100.0, 1e4):
                    b = amp * np.arange(nb, dtype=float)
                    h, r1, _ = solve(G, b, p, 0.0)
                    g, r2, _ = solve(G, b, p, 1.0, f0=h[:n])
                    q = (g - h)[:n].max() / (n ** 2 * G.D ** theta(p))
                    cnt += 1
                    if not np.isfinite(q) or r2 > 1e-6:
                        fails += 1
                        continue
                    if q > best[p][0]:
                        best[p] = (q, (name, n, amp, round(G.D, 2)))
    print("structured graphs:", cnt, "solves, not converged:", fails, flush=True)
    for p in ps:
        print("  p=%.2f  largest ratio %.4f at %s" % (p, *best[p]))
    # random graphs, boundary data with many scales
    best = {p: (0, None) for p in ps}
    cnt = fails = 0
    while time.time() - t0 < budget * 0.6 and not only_small_p:
        n = int(rng.integers(1, 15))
        nb = int(rng.integers(1, 6))
        G = random_graph(rng, n, nb, rng.choice([0, 0.1, 0.5, 1.0]), rng.choice([0, 0.05, 0.3]))
        b = rng.choice([-1, 1], nb) * 10.0 ** rng.uniform(-2, 5, nb)
        for p in ps:
            h, r1, _ = solve(G, b, p, 0.0, maxit=3000)
            g, r2, _ = solve(G, b, p, 1.0, f0=h[:n], maxit=3000)
            cnt += 1
            if r2 > 1e-4 or r1 > 1e-7 * np.abs(b).max():
                fails += 1
                continue
            q = (g - h)[:n].max() / (n ** 2 * G.D ** theta(p))
            if q > best[p][0]:
                best[p] = (q, ("random", n, nb, round(G.D, 2)))
    print("random graphs:", cnt, "solves, not converged:", fails, flush=True)
    for p in ps:
        print("  p=%.2f  largest ratio %.4f at %s" % (p, *best[p]))
    # 1 < p < 2
    t0 = time.time()
    qs = [1.3, 1.6, 1.9]
    best = {p: (0, None) for p in qs}
    cnt = fails = 0
    while time.time() - t0 < budget * 0.4:
        n = int(rng.integers(1, 13))
        nb = int(rng.integers(1, 6))
        kind = rng.integers(3)
        if kind == 0:
            G = random_graph(rng, n, nb, rng.choice([0, 0.1, 0.5, 1.0]), rng.choice([0, 0.05, 0.3]))
        elif kind == 1:
            n = max(n, 3)
            G = lollipop(n, max(2, n // 2))
        else:
            n = max(n, 4)
            G = chain_with_clique(n, max(2, n // 2))
        b = rng.random(G.N - n)
        for p in qs:
            # eta such that eta^(p-1) n^p D is a random number below 1
            eta = (10 ** rng.uniform(-3, 0) / (n ** p * G.D)) ** (1 / (p - 1))
            if eta < 1e-8:
                continue
            h, r1, _ = solve(G, b, p, 0.0, maxit=300, tol=1e-13)
            g, r2, _ = solve(G, b, p, eta, f0=h[:n], maxit=300, tol=1e-4)
            cnt += 1
            if r2 > 1e-2 * eta or r1 > 1e-11:
                fails += 1
                continue
            M = (g - h)[:n].max()
            if M > 1:
                continue
            q = M / (eta ** (p - 1) * n ** p * G.D + eta)
            if q > best[p][0]:
                best[p] = (q, (int(kind), n, G.N - n, round(G.D, 2), eta))
    print("1<p<2:", cnt, "solves, not converged:", fails)
    for p in qs:
        print("  p=%.2f  largest ratio %.4f at %s" % (p, *best[p]))
    print("time %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
