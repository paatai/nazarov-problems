"""Lebesgue constants L = int_Q |D| for lattice-point sets given by rows, and the continuous
analogue for ellipses.  Evidence only.

Rows: for each integer n in [n0, n1] an integer interval [l_n, r_n] (possibly empty: r_n < l_n).
D(x1, x2) = sum_n e(n x2) * sum_{m=l_n}^{r_n} e(m x1).
L is computed as a Riemann sum on an M1 x M2 grid (exact for |D|^2 if M_i > degree spread).
"""
import numpy as np
from scipy.special import j1


def rows_ellipse(X, Y, x0=0.0, y0=0.0):
    """Lattice points of {((m-x0)/X)^2 + ((n-y0)/Y)^2 <= 1}."""
    n = np.arange(int(np.ceil(y0 - Y)), int(np.floor(y0 + Y)) + 1)
    u = 1.0 - ((n - y0) / Y) ** 2
    u = np.clip(u, 0.0, None)
    h = X * np.sqrt(u)
    l = np.ceil(x0 - h - 1e-12).astype(np.int64)
    r = np.floor(x0 + h + 1e-12).astype(np.int64)
    return n, l, r


def lebesgue_rows(n, l, r, M1, M2, x1_half=False, chunk=512, return_profile=False):
    """L1 norm over [0,1)^2 of D via grid M1 x M2.
    If x1_half: assumes |D(x1,x2)| symmetric under x1 -> -x1 (with x2 -> -x2 allowed), uses x1 in [0,1/2].
    return_profile: also return array P[j] = mean over x2 of |D(j/M1, .)| (for j in used range)."""
    n = np.asarray(n); l = np.asarray(l); r = np.asarray(r)
    mask = r >= l
    n, l, r = n[mask], l[mask], r[mask]
    nmin = n.min()
    idx = n - nmin
    assert idx.max() < M2, "M2 too small"
    if x1_half:
        js = np.arange(0, M1 // 2 + 1)
        w = np.full(js.shape, 2.0); w[0] = 1.0
        if M1 % 2 == 0:
            w[-1] = 1.0
    else:
        js = np.arange(M1)
        w = np.ones(M1)
    total = 0.0
    prof = np.zeros(js.shape)
    for s in range(0, len(js), chunk):
        jj = js[s:s + chunk]
        x1 = jj / M1
        # row kernels, shape (len(jj), len(n))
        z = np.exp(2j * np.pi * x1)[:, None]
        num = np.exp(2j * np.pi * np.outer(x1, r + 1)) - np.exp(2j * np.pi * np.outer(x1, l))
        den = z - 1.0
        with np.errstate(divide='ignore', invalid='ignore'):
            K = num / den
        zero = (jj == 0)
        if zero.any():
            K[zero, :] = (r - l + 1)[None, :]
        A = np.zeros((len(jj), M2), dtype=np.complex128)
        A[:, idx] = K
        F = np.fft.fft(A, axis=1)  # sum_n K_n e(-n k/M2); |.| same as with e(+)
        a = np.abs(F).mean(axis=1)
        prof[s:s + chunk] = a
        total += (a * w[s:s + chunk]).sum()
    L = total / M1
    if return_profile:
        return L, js / M1, prof
    return L


def G_table(Rmax, h=1e-3):
    """G(R) = int_0^R |J1(2 pi r)| dr on a grid (trapezoid)."""
    rr = np.arange(0.0, Rmax + 2 * h, h)
    f = np.abs(j1(2 * np.pi * rr))
    G = np.concatenate([[0.0], np.cumsum((f[1:] + f[:-1]) * h / 2)])
    return rr, G


def cont_ellipse(X, Y, nth=200000):
    """int_Q |Dtilde| for the ellipse with semi-axes X, Y (lattice units):
    = int over rectangle [-X/2,X/2]x[-Y/2,Y/2] of |J1(2pi|z|)|/|z| dz = int_0^{2pi} G(R(th)) dth."""
    th = (np.arange(nth) + 0.5) * (2 * np.pi / nth)
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    with np.errstate(divide='ignore'):
        R = np.minimum(np.where(c > 0, (X / 2) / c, np.inf), np.where(s > 0, (Y / 2) / s, np.inf))
    rr, G = G_table(R.max())
    vals = np.interp(R, rr, G)
    return vals.mean() * 2 * np.pi


if __name__ == "__main__":
    import sys, time
    # quick check: disc
    for (X, Y) in [(50, 50), (100, 100)]:
        n, l, r = rows_ellipse(X, Y)
        for osf in (4, 8):
            t = time.time()
            L = lebesgue_rows(n, l, r, M1=int(osf * (2 * X + 2)), M2=int(osf * (2 * Y + 2)), x1_half=True)
            print(X, Y, osf, L, time.time() - t)
        print("cont", cont_ellipse(X, Y))
