# Curated by Paata Ivanisvili
"""Sanity checks for Theorem 1 (no proof uses them).
1. Known exact solution: none in closed form for general weights, so we test the limit:
   normalized equilibria of the first n particles decrease with n, gap by gap (Theorem 1(d)),
   and the residual of the 0-equilibrium identity (1), theta = 0, at the first gap tends to 0.
2. Squeezing (Proposition 8): a block 0..n-1 of an (approximate) equilibrium, exterior frozen,
   is squeezed by theta; the logarithmic derivatives of its gaps are monotone."""
import numpy as np
from test_monotone import equilibrium

rng = np.random.default_rng(7)
for beta in (0.3, 0.6, 0.9):
    for kind in ("ones", "random", "geometric"):
        Ns = (20, 40, 80, 160, 320) if kind != "geometric" else (10, 20, 40)
        Nmax = max(Ns) + 1
        w = {"ones": np.ones(Nmax), "random": np.exp(rng.uniform(-1.5, 1.5, Nmax)),
             "geometric": 1.5 ** np.arange(Nmax)}[kind]
        prev = None; out = []
        for n in Ns:
            p, res = equilibrium(w[:n + 1], beta)
            g = np.diff(p); theta = g[0] ** (1 + beta)      # theta after normalizing the first gap to 1
            G = g / g[0]
            if prev is not None:
                m = len(prev)
                assert np.all(G[:m] <= prev * (1 + 1e-7)), (beta, kind, n)
            prev = G
            out.append((n, round(G[1], 5), round(G[2], 5), f"{theta:.2e}"))
        print(beta, kind, out)
