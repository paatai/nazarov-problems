"""Configurations for Theorem 5: U(iy) = log S(1/sqrt(1+y^2)), S' = A^2 + eta, A = reproducing kernel at 1 of the even (odd) polynomials.
Prints to stdout configurations for driver.cpp; to stderr S'(1)/S(1) - 2N (must be > 0 for a saddle at 0)."""
import sys
import numpy as np
from numpy.polynomial import legendre as L, polynomial as P


def config(N, eta, split=None, shift=0.0):
    """N odd: infinity is a simple point.  N even: infinity has weight 2 (split into the real points w=+-split)."""
    if N % 2:                                          # S odd polynomial, S' = A^2, A even or odd, deg A <= (N-1)/2, parity as good as possible
        m = (N - 1) // 2; par = m % 2
        A = L.leg2poly([(2 * j + 1) * (j % 2 == par) for j in range(m + 1)]); D = P.polymul(A, A)
    else:                                              # S' = v T(v^2), T >= 0 on [0,1], deg T <= m
        m = (N - 2) // 2; k = m // 2                   # orthonormal polynomials on [0,1] (weight 1 or w), kernel at 1
        x = P.polyfromroots([]) if False else None
        ker = np.zeros(1)
        wt = m % 2; mom = lambda i: 1.0 / (i + 1 + wt)
        G = np.array([[mom(i + j) for j in range(k + 1)] for i in range(k + 1)]); c = np.linalg.solve(G, np.ones(k + 1))
        T = P.polymul(c, c); T = P.polymul(T, [0, 1]) if wt else T; D = np.zeros(2 * len(T)); D[1::2] = T
    D = D / P.polyval(1, D); D[(0 if N % 2 else 1)] += eta; S = P.polyint(D)          # S(0)=0
    ratio = P.polyval(1, D) / P.polyval(1, S) - 2 * N
    # p(u) = sum s_i (1+u)^{(N-i)/2 - (0 if N odd else ...)}: v^i -> (1+u)^{(N-i)/2} after multiplication with (1+u)^{N/2}
    p = np.zeros(1)
    for i, s in enumerate(S):
        if s: p = P.polyadd(p, s * P.polypow([1, 1], (N - i) // 2))
    u = P.polyroots(p); z = np.sqrt(-u + 0j); z = np.concatenate([z, -z]) - shift
    pts = [(f"{a.real:.17g}", a.imag, 1) for a in z]
    if N % 2: pts.append(("inf", 0, 1))
    elif split is None: pts.append(("inf", 0, 2))
    else: pts += [(f"{1 / split:.17g}", 0, 1), (f"{-1 / split:.17g}", 0, 1)]
    print(len(pts)); [print(*q) for q in pts]
    sep = min(abs(a - b) for i, a in enumerate(z) for b in z[:i])
    print(f"N={N}: S'(1)/S(1)-2N = {ratio:.4f}, min |Re z| = {min(abs((z + shift).real)):.4f}, min distance of finite points {sep:.4f}, right/left {sum((z + shift).real > 0)}/{sum((z + shift).real < 0)}", file=sys.stderr)


def best(N, frac=0.5):
    """a fraction of the largest eta allowed by S'(1) > 2N S(1): this makes the axis a less sharp ridge"""
    if N % 2: m = (N - 1) // 2; r = (m + 1) * (m + 2) / 2; return frac * (r - 2 * N) / (r * (2 * N - 1))
    m = (N - 2) // 2; k = m // 2; r = 2 * (k + 1) * (k + 2 if m % 2 else k + 1); return frac * (1 - 2 * N / r) / (N - 1)


for N in (13, 15, 17, 19): config(N, best(N))
for N in (14, 16, 18):
    config(N, best(N, 0.6)); config(N, best(N, 0.6), split=1e-3, shift=-1e-12)     # finite points translated by +1e-12, infinity split into w = +-1e-3
