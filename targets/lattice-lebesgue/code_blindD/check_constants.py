"""Numerical checks (evidence only) of the explicit constants in D2-D5.

beta_hat(xi) = (sin(pi xi/8)/(pi xi/8))^2,  g_L(s) = sum_{j>=0} beta_hat(j/L) e(js).
"""
import numpy as np
from mpmath import mp, mpf, cot, pi as mpi

mp.dps = 30


def bhat(x):
    x = np.asarray(x, dtype=float)
    y = np.pi * x / 8.0
    out = np.ones_like(y)
    nz = y != 0
    out[nz] = (np.sin(y[nz]) / y[nz]) ** 2
    return out


def g_L(L, s, J=None):
    """Truncated g_L(s); tail bounded by sum_{j>J} (8L/(pi j))^2."""
    if J is None:
        J = int(4000 * L)
    j = np.arange(J + 1)
    c = bhat(j / L)
    s = np.atleast_1d(s)
    ph = np.exp(2j * np.pi * np.outer(s, j))
    return ph @ c, (8 * L / np.pi) ** 2 / J


def check_D2():
    print("D2: lower bound 0.5*cot(9 pi/(8L))/L at L=8:", float(cot(9 * mpi / 64) / 2 / 8))
    for L in [8.0, 8.5, 11.3, 16.0, 64.0, 256.0]:
        s = np.linspace(1 / (2 * L), 1 / L, 801)[:-1]
        g, tail = g_L(L, s)
        re_dev = np.max(np.abs(g.real - 0.5))
        m = np.min(np.abs(g.imag)) / L
        # integral over S = {1/(2L) <= |s| < 1/L} of |g| (both signs equal by symmetry)
        integ = 2 * np.trapezoid(np.abs(g), s)
        print(f"  L={L:7.1f}: max|Re g-1/2|={re_dev:.2e} (tail<={tail:.1e}), "
              f"min|Im g|/L={m:.5f}, int_S|g|={integ:.4f}")


def S_sum(L, J=None):
    if J is None:
        J = int(20000 * L)
    j = np.arange(-J, J + 1)
    return np.sum(bhat(j / L) ** 2)


def majorant_sum(L, J=None):
    if J is None:
        J = int(20000 * L)
    j = np.abs(np.arange(-J, J + 1)).astype(float)
    h = np.minimum(1.0, (8 * L / (np.pi * np.maximum(j, 1e-300))) ** 4)
    return np.sum(h)


def tail_delta(L1, L2, r, box=None):
    """(L1 L2)^{-1} sum_{|k|>=r} w(k)^2, computed on a large box."""
    if box is None:
        box = int(max(60 * max(L1, L2), 3 * r))
    k = np.arange(-box, box + 1)
    w1 = bhat(k / L1) ** 2
    w2 = bhat(k / L2) ** 2
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    mask = K1.astype(float) ** 2 + K2.astype(float) ** 2 >= r * r
    W = np.outer(w1, w2)
    return np.sum(W[mask]) / (L1 * L2)


def check_sums():
    print("Sum_j bhat(j/L)^2 / L and majorant sum / L:")
    for L in [8, 16, 64, 256]:
        print(f"  L={L}: exact {S_sum(L)/L:.4f} (int bhat^2 = 16/3 = {16/3:.4f}); "
              f"majorant {majorant_sum(L)/L:.4f}; bound 1/L+64/(3pi) = {1/L+64/(3*np.pi):.4f}")


def check_tails():
    print("Tail T(L1,L2,r) = (L1L2)^-1 sum_{|k|>=r} w^2 versus bound 549(1+4.25/r)(L1^3+L2^3)/r^3:")
    for (L1, L2, r) in [(8, 8, 2700), (16, 8, 5400), (16, 16, 5400), (32, 32, 10700), (8, 32, 10700)]:
        t = tail_delta(L1, L2, r)
        b = 549 * (1 + 4.25 / r) * (L1 ** 3 + L2 ** 3) / r ** 3
        print(f"  L1={L1}, L2={L2}, r={r}: T={t:.3e}, bound={b:.3e}, L/r={max(L1,L2)/r:.2e}")


if __name__ == "__main__":
    check_D2()
    check_sums()
    check_tails()
