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


def im_g_exact(L, s):
    """Im g_L(s) = (1/2) int rho_L(u) cot(pi(s-u)) du, rho_L(u) = L*8*(1-8L|u|)_+ ."""
    from mpmath import quad
    L = mpf(L)
    s = mpf(s)
    h = 1 / (8 * L)
    f = lambda u: L * 8 * (1 - 8 * L * abs(u)) * cot(mpi * (s - u))
    return float(quad(f, [-h, 0, h]) / 2)


def check_D2():
    print("D2: lower bound 0.5*cot(9 pi/(8L))/L at L=8:", float(cot(9 * mpi / 64) / 2 / 8))
    for L in [8.0, 16.0]:
        s = np.linspace(1 / (2 * L), 1 / L, 201)[:-1]
        g, tail = g_L(L, s)
        re_dev = np.max(np.abs(g.real - 0.5))
        ex = np.array([im_g_exact(L, x) for x in s[::20]])
        print(f"  series L={L}: max|Re g-1/2|={re_dev:.2e} (tail<={tail:.1e}); "
              f"max|Im g(series)-Im g(integral)|={np.max(np.abs(g.imag[::20]-ex)):.2e}")
    for L in [8.0, 8.5, 11.3, 16.0, 64.0, 256.0, 1e4]:
        s = np.linspace(1 / (2 * L), 1 / L, 401)[:-1]
        im = np.array([im_g_exact(L, x) for x in s])
        m = np.min(np.abs(im)) / L
        absg = np.sqrt(0.25 + im ** 2)
        integ = 2 * np.trapezoid(absg, s)
        print(f"  L={L:9.1f}: min|Im g|/L={m:.6f}, int_S|g| ~ {integ:.4f}, "
              f"quadrant integral ~ {integ**2:.4f} (claimed >= 0.0174; crude 0.1321^2={0.1321**2:.5f})")


def S_sum(L, J=None):
    if J is None:
        J = int(20000 * L)
    j = np.arange(-J, J + 1)
    return np.sum(bhat(j / L) ** 2)


def majorant_sum(L, J=None):
    if J is None:
        J = int(20000 * L)
    j = np.abs(np.arange(-J, J + 1)).astype(float)
    h = np.ones_like(j)
    nz = j > 0
    h[nz] = np.minimum(1.0, (8 * L / (np.pi * j[nz])) ** 4)
    return np.sum(h)


def tail_delta(L1, L2, r, box=None):
    """(L1 L2)^{-1} sum_{|k|>=r} w(k)^2 = sum_{k1} w1(k1) * (total2 - sum_{k2^2 < r^2-k1^2} w2(k2))."""
    if box is None:
        box = int(max(2000 * max(L1, L2), 3 * r))
    k = np.arange(-box, box + 1)
    w1 = bhat(k / L1) ** 2
    w2 = bhat(k / L2) ** 2
    total2 = w2.sum()
    # c2[n] = sum_{|k2| <= n} w2(k2)
    half = w2[box:]
    c2 = np.cumsum(half) * 2 - half[0]
    out = 0.0
    for i, k1 in enumerate(k):
        rem = r * r - float(k1) ** 2
        if rem <= 0:
            inner = total2
        else:
            n = int(np.ceil(np.sqrt(rem))) - 1  # largest |k2| with k2^2 < rem
            inner = total2 - c2[min(n, box)]
        out += w1[i] * inner
    return out / (L1 * L2)


def check_sums():
    print("Sum_j bhat(j/L)^2 / L and majorant sum / L:")
    for L in [8, 16, 64, 256]:
        print(f"  L={L}: exact {S_sum(L)/L:.4f} (int bhat^2 = 16/3 = {16/3:.4f}); "
              f"majorant {majorant_sum(L)/L:.4f}; bound 1/L+64/(3pi) = {1/L+64/(3*np.pi):.4f}")


def check_tails():
    print("Tail T(L1,L2,r) = (L1L2)^-1 sum_{|k|>=r} w^2 versus bound 549(1+4.25/r)(L1^3+L2^3)/r^3:")
    for (L1, L2, r) in [(8, 8, 2667), (16, 8, 5334), (16, 16, 5334), (32, 32, 10667), (8, 32, 10667)]:
        t = tail_delta(L1, L2, r)
        b = 549 * (1 + 4.25 / r) * (L1 ** 3 + L2 ** 3) / r ** 3
        print(f"  L1={L1}, L2={L2}, r={r}: T={t:.3e}, bound={b:.3e}, L/r={max(L1,L2)/r:.2e}")


if __name__ == "__main__":
    check_D2()
    check_sums()
    check_tails()
