"""Curated by Paata Ivanisvili.  Checks for Theorem 11 in blind_reconstruction_A2.md (evidence only; no proof depends on them).

1. w(X) = sqrt(1+|X^perp|^2) on R^d, X^perp = component orthogonal to the n-plane P: for every (n+1)-dimensional E
   tr_E D^2 w >= (1+|X^perp|^2)^{-3/2}, with equality for E = P + R X^perp.
2. b_n = int_{R^n} (1+|y|^2)^{-(n+1)/2} dy = |S^n|/2, and int_0^oo (1+s^2)^{-3/2} ds = 1.
3. For a smooth closed surface (not reflectionless) the proof of Theorem 11 gives b mu(Sigma) <= int_Sigma |R mu| dH^n,
   R mu = principal value.  Test: tori S^1_{r1} x S^1_{r2} in R^4 (n = 2, codimension 2); equality is expected only as r2/r1 -> 0.
Run: nice -n 10 python3 -u check_thm11.py
"""
import numpy as np
from math import pi, gamma

rng = np.random.default_rng(7)
worst, eq = 9e9, 0
for n in (2, 3, 4):
    for m in (1, 2, 3, 4):
        d = n + m
        for _ in range(3000):
            xi = rng.normal(size=m) * np.exp(rng.normal()); q = 1 + xi @ xi
            H = np.zeros((d, d)); H[n:, n:] = q ** -.5 * (np.eye(m) - np.outer(xi, xi) / q)
            E, _ = np.linalg.qr(rng.normal(size=(d, n + 1)) * np.where(np.arange(d) < n, np.exp(2 * rng.random()), 1)[:, None])
            worst = min(worst, np.trace(E.T @ H @ E) * q ** 1.5)
            F = np.zeros((d, n + 1)); F[:n, :n] = np.eye(n); F[n:, n] = xi / np.linalg.norm(xi)
            eq = max(eq, abs(np.trace(F.T @ H @ F) * q ** 1.5 - 1))
print(f"1. min over random E of tr_E D^2w * (1+|xi|^2)^(3/2) = {worst:.4f} (claim: >= 1);  error in the equality case {eq:.1e}")

x, w = np.polynomial.legendre.leggauss(200)
th = (x + 1) * pi / 4; wt = w * pi / 4
for n in (2, 3, 4, 5):
    b = 2 * pi ** (n / 2) / gamma(n / 2) * (wt * np.sin(th) ** (n - 1)).sum()          # r = tan(th): r^{n-1} (1+r^2)^{-(n+1)/2} dr = sin^{n-1} d th
    print(f"2. n={n}: b = {b:.10f},  |S^n|/2 = {pi ** ((n + 1) / 2) / gamma((n + 1) / 2):.10f}")
print(f"   int_0^oo (1+s^2)^(-3/2) ds = {(wt * np.cos(th)).sum():.10f}")


def rm(r1, r2, N=60):
    """|R mu| on S^1_{r1} x S^1_{r2}, mu = H^2; polar-type substitution removes the 1/|x-y| singularity (Duffy, two triangles)."""
    g, h = np.polynomial.legendre.leggauss(N)
    def cells(lo):                                                                         # geometric subdivision of (0,1]
        e = [0.] + [lo * 2 ** k for k in range(60) if lo * 2 ** k < 1] + [1.]
        return (np.concatenate([(a + c) / 2 + (c - a) / 2 * g for a, c in zip(e[:-1], e[1:])]), np.concatenate([(c - a) / 2 * h for a, c in zip(e[:-1], e[1:])]))
    s, ws = cells(1e-3); v, wv = cells(1e-3)
    S, V = np.meshgrid(s, v, indexing='ij'); W = np.outer(ws, wv)
    out = np.zeros(2)
    for tri in (0, 1):
        a, c = (pi * S, pi * S * V) if tri == 0 else (pi * S * V, pi * S)                  # (a,c) in (0,pi)^2, Jacobian pi^2 S
        ca, cc = 2 * np.sin(a / 2) ** 2, 2 * np.sin(c / 2) ** 2                            # 1-cos
        D = np.sqrt(2 * r1 ** 2 * ca + 2 * r2 ** 2 * cc)
        J = 4 * r1 * r2 * pi ** 2 * S * W
        out += np.array([(r1 * ca / D ** 3 * J).sum(), (r2 * cc / D ** 3 * J).sum()])
    return np.hypot(*out)


for r2 in (1, .5, .2, .1, .03, .01):
    print(f"3. torus S^1_1 x S^1_{r2}: |R mu| / b = {rm(1, r2) / (2 * pi):.6f}   (N doubled: {rm(1, r2, 120) / (2 * pi):.6f})")
