"""Numerics for Section 11 of main.tex (evidence only; nothing here is used in a proof).

For L = 2^a, 3 <= a <= 12, computes the quadrant-model integral of Lemma 9.3,
    I(L) = int_{S_L} |g_L(s)| ds,   g_L(s) = sum_{j>=0} hat(beta)(j/L) e(js),   S_L = {1/(2L) <= ||s|| < 1/L},
where hat(beta)(xi) = (sin(pi xi/8)/(pi xi/8))^2.  On S_L we use the identities proved in Lemma 9.3:
    Re g_L = 1/2,   Im g_L(s) = (1/2) int rho_L(u) cot(pi(s-u)) du,   rho_L(u) = 8L(1 - 8L|u|)_+,
evaluated by Gauss-Legendre quadrature.  As a check, for L = 8 and L = 16 the same integral is computed from partial sums
of the series (tail bound printed).  Then T_{a,b}(S) = I(2^a) I(2^b) is the zero-frequency term of a lattice quadrant in
Theorem 9.4, which the proof bounds below by 0.1321^2 > tau_0 = 0.0174.
Single-threaded, a few seconds.  Usage: python3 lemma_q.py > lemma_q.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np

X, W = np.polynomial.legendre.leggauss(64)


def im_g(s, L):
    """(1/2) int rho_L(u) cot(pi(s-u)) du for s in S_L, s > 0; rho_L is a triangle on [-1/(8L), 1/(8L)]."""
    h = 1.0 / (8 * L)
    total = 0.0
    for lo, hi in ((-h, 0.0), (0.0, h)):
        u = 0.5 * (hi - lo) * X + 0.5 * (hi + lo)
        rho = 8 * L * (1 - 8 * L * np.abs(u))
        total += 0.5 * (hi - lo) * np.sum(W * rho / np.tan(math.pi * (s - u)))
    return 0.5 * total


def integral_exact(L, pieces=64):
    """I(L) = 2 int_{1/(2L)}^{1/L} sqrt(1/4 + Im g_L(s)^2) ds, by composite Gauss-Legendre."""
    a, b = 1.0 / (2 * L), 1.0 / L
    edges = np.linspace(a, b, pieces + 1)
    tot, min_ratio = 0.0, float("inf")
    for lo, hi in zip(edges[:-1], edges[1:]):
        s = 0.5 * (hi - lo) * X + 0.5 * (hi + lo)
        im = np.array([im_g(si, L) for si in s])
        min_ratio = min(min_ratio, float(np.min(im)) / L)
        tot += 0.5 * (hi - lo) * np.sum(W * np.sqrt(0.25 + im ** 2))
    return 2 * tot, min_ratio


def beta_hat(xi):
    x = np.pi * np.asarray(xi, dtype=float) / 8
    out = np.ones_like(x)
    nz = x != 0
    out[nz] = (np.sin(x[nz]) / x[nz]) ** 2
    return out


def integral_series(L, J, npts=4000):
    """Same integral from the partial sum over 0 <= j < J (midpoint rule on S_L); returns value and tail bound."""
    j = np.arange(J)
    c = beta_hat(j / L)
    s = 1.0 / (2 * L) + (np.arange(npts) + 0.5) * (1.0 / (2 * L)) / npts
    vals = np.empty(npts)
    for i in range(0, npts, 200):
        ss = s[i:i + 200]
        vals[i:i + 200] = np.abs(np.exp(2j * np.pi * np.outer(ss, j)) @ c)
    tail = 6.4846 * L * L / (J - 1)
    return 2 * np.mean(vals) * (1.0 / (2 * L)), tail


def main():
    print("Lemma 9.3: I(L) = int_{S_L} |g_L|, exact formula (Re g_L = 1/2, Im g_L by quadrature)")
    print(" a      L        I(L)     min_{S_L} Im g_L / L")
    I = {}
    for a in range(3, 13):
        L = 2 ** a
        val, mr = integral_exact(L)
        I[a] = val
        print(f"{a:2d} {L:6d}  {val:.6f}   {mr:.5f}")
    print("bound used in Lemma 9.3: I(L) >= 0.1321, min Im g_L / L >= 0.1321")
    print()
    print("check against partial sums of the series (J terms; |g - partial sum| <= tail bound on S_L):")
    for L in (8, 16):
        J = 400000
        v, t = integral_series(L, J)
        print(f"L = {L:3d}: series {v:.6f} (tail bound {t:.4f} on |g_L|, times |S_L| = {t / L:.2e}); exact {I[int(math.log2(L))]:.6f}")
    print()
    vals = [I[a] * I[b] for a in I for b in I]
    print(f"T_ab(S) = I(2^a) I(2^b) for 3 <= a, b <= 12: min {min(vals):.4f}, max {max(vals):.4f}; tau_0 = 0.0174")


if __name__ == "__main__":
    main()
