# Curated by Paata Ivanisvili
"""Sanity checks (floating point, not used in the proofs).
1. Lemma 2 (Remez for trigonometric polynomials on arcs) on random and extremal examples.
2. The growth rules of Section 4 simulated for model sequences lambda: the total sum of q_k until the good arc covers the circle, against loglog(1/|E|).
3. The example of Theorem 2(a): total length sum a_j and the bounds for the Fourier coefficients.
"""
import numpy as np
from math import log, pi, exp, ceil, e

rng = np.random.default_rng(1)

# 1 ------------------------------------------------------------------
worst = 0
for trial in range(300):
    n = int(rng.integers(1, 9))
    J = float(rng.uniform(0.2, pi))
    k = np.arange(-n, n + 1)
    c = rng.normal(size=2 * n + 1) + 1j * rng.normal(size=2 * n + 1)
    th = np.linspace(-J / 2, J / 2, 2001)
    if trial % 2:                                   # zeros clustered in a small arc
        w = float(rng.uniform(0.01, 0.3)) * J
        P = np.ones_like(th, dtype=complex)
        for z in rng.uniform(-w / 2, w / 2, size=2 * n):
            P = P * np.sin((th - z) / 2)
        E = np.abs(th) <= w / 2
    else:
        P = np.exp(1j * np.outer(th, k)) @ c
        E = rng.random(th.size) < 0.3
    m = E.mean() * J
    ratio = (np.abs(P).max() / np.abs(P[E]).max()) ** (1 / (2 * n)) / (8 * J / m)
    worst = max(worst, ratio)
print("Lemma 2: max of (sup_J/sup_E)^(1/2n) / (8|J|/|E|) =", round(worst, 4), "(must be <= 1)")

# 2 ------------------------------------------------------------------
c1 = 1 / 5400


def run(q, kappa):
    """q: list of qbar_k, k = 0..K (values in (0,1]); returns True if some level covers the circle"""
    c2 = kappa ** 2 / (391.5 * log(12 / kappa))
    G = 0.0
    for x in reversed(q):
        if G > 0:
            G = (x / 66) ** 0.25 * G ** 0.75 if G <= c1 * x else G + 2 * c1 * x
        G = max(G, c2 * x)
        if G >= 2 * pi:
            return True
    return False


for kappa in (0.5, 1e-3, 1e-10, 1e-50, 1e-150):
    lo, hi = 1, 10 ** 6                               # constant q = 1/2: number of levels needed
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if run([0.5] * mid, kappa):
            hi = mid
        else:
            lo = mid
    print(f"kappa={kappa:g}: levels with q=1/2 needed {hi};  excess over kappa=1/2 grows like loglog: loglog(1/kappa)={log(log(1/kappa)+1):.2f}")

# 3 ------------------------------------------------------------------
for name, lam in (("n^0.5", lambda n: max(5.0, n ** 0.5)), ("n/log^2 n", lambda n: max(5.0, n / log(n + 2) ** 2)), ("5", lambda n: 5.0)):
    n0 = 50
    while True:
        ns = np.unique(np.concatenate([np.arange(n0, 200000), np.round(np.geomspace(200000, 1e12, 40000)).astype(np.int64)]))
        l = np.array([lam(int(n)) for n in ns])
        w = np.diff(np.append(1 / ns, 0.0)) * -1        # 1/n - 1/(next)
        S = float(np.sum(l * w))
        if S <= 0.1:
            break
        n0 = int(n0 * 1.5)
        if n0 > 10 ** 9:
            break
    M = np.ceil(2 * l + 3 * np.log(ns))
    print(f"lambda={name}: n_0={n0}, S={S:.4f}, sum a_j = {e*float(np.sum(M*w)):.4f}  (needed <= pi/2 = {pi/2:.4f})")
