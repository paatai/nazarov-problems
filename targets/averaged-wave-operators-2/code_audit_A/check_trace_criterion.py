"""Curated by Paata Ivanisvili.  Hostile audit A of averaged-wave-operators-2 (N013): the criterion of Theorem A, tested without any construction.

For fixed f, g and N the worst bounded X can be computed exactly:
    sup_{||X||<=1} |(D_N(X) f, g)| = trace norm of the matrix  (2/N) sum_{n<=N} sin(n(x-y)) f(y) conj(g(x)) (mu_x mu_y)^(1/2).
The proof of (c) => (a) is uniform in ||X|| <= 1, so for f = g = 1 this number (called tau_N) must tend to 0 for measures with (c);
for measures that violate (c) it must stay away from 0 along a sequence of N.
Measures: law of 2 pi sum_j xi_j 2^(-j) with P(xi_j = 1) = p (p small = "almost (c)"), a Cantor measure, Lebesgue measure on a grid,
and a purely atomic measure.  Run: nice -n 10 python3 -u check_trace_criterion.py
"""
import numpy as np


def tau(x, m, N):
    t = x[:, None] - x[None, :]
    s = np.sin(t / 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        G = 2 * np.sin(N * t / 2) * np.sin((N + 1) * t / 2) / (N * s)
    G[np.abs(s) < 1e-15] = 0.0
    M = G * np.sqrt(np.outer(m, m))
    return np.linalg.svd(M, compute_uv=False).sum()


def bits(J, probs, base=2.0):
    x = np.zeros(1); m = np.ones(1)
    for j in range(1, J + 1):
        p = probs[j - 1]
        x = np.concatenate([x, x + 2 * np.pi * (base - 1) / base ** j]) if base != 2.0 else np.concatenate([x, x + 2 * np.pi / 2 ** j])
        m = np.concatenate([m * (1 - p), m * p])
    keep = m > 1e-14
    return x[keep], m[keep] / m[keep].sum()


J = 11
print("Bernoulli digits, P(xi_j=1)=p for all j<=%d; tau_N at N=2^3..2^7 (all of them must tend to 0 with p)" % J)
for p in (0.5, 0.2, 0.1, 0.03, 0.01, 0.003, 0.001):
    x, m = bits(J, [p] * J)
    print(f"  p={p:6.3f}  points={len(x):5d}  tau_N:", " ".join(f"{tau(x, m, 2 ** k):.4f}" for k in range(3, 8)))

print("eta_j = min(1/2, 1/j^2) for j<=5, then 0.02 (window of small digits):")
probs = [0.5] * 4 + [0.002] * (J - 4)
x, m = bits(J, probs)
print("  digits 1-4 fair, digits 5-11 almost constant: tau_N for N=2^1..2^9:", " ".join(f"{tau(x, m, 2 ** k):.3f}" for k in range(1, 10)))

print("Cantor measure (ratio 1/3), 3^10 scale, N=3^2..3^7 (must stay bounded below):")
y = np.zeros(1)
for j in range(1, 11): y = np.concatenate([y, y + 2 * np.pi * 2 / 3 ** j])
m = np.full(len(y), 1 / len(y))
print("  tau_N:", " ".join(f"{tau(y, m, 3 ** k):.4f}" for k in range(2, 8)))

n = 1500; y = 2 * np.pi * np.arange(n) / n; m = np.full(n, 1 / n)
print("Lebesgue measure on a grid of 1500 points, N=8,32,128 (trace norm must be large):", " ".join(f"{tau(y, m, k):.3f}" for k in (8, 32, 128)))
rng = np.random.default_rng(1); y = np.sort(rng.random(12)) * 2 * np.pi; m = np.full(12, 1 / 12)
print("12 atoms, N=10,10^2,..,10^5 (must tend to 0):", " ".join(f"{tau(y, m, 10 ** k):.4f}" for k in range(1, 6)))
