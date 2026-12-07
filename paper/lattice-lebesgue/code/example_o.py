"""Numerics for Section 11 of main.tex (evidence only; nothing here is used in a proof).

Computes, for the set W_O of Section 8 of main.tex (unit square with four exponentially thin polygonal cusps), for the
closed unit square and for the square with four triangular cusps of half-width 0.3 s:
  * L_N(W) = int_{T^2} |sum_{k in Z^2 cap NW} e(k.x)| dx, by an FFT Riemann sum on an M x M grid (M = factor * (3N+1));
  * H(W) = min over the two ends of sum_j ||A_{m_j}|| / j, the fibre sum of Hanson's inequality in the direction e_1
    without the constant C_0 (columns ordered from the left end, resp. from the right end);
and checks that Q_N = {0,...,N-1}^2 is a strict local minimum of the Wiener norm under the addition of one point of the
box [-hN, (1+h)N)^2 (N = 8, 12, h = 1/2).

Lattice sets are built from a pointwise membership test for k/N.  Columns of all three sets are intervals (checked); their
Wiener norms are integrals of the Dirichlet kernel, computed by Gauss-Legendre quadrature between consecutive zeros.
Single-threaded (numpy FFT), about three minutes.  Usage: python3 example_o.py > example_o.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import math
import numpy as np

GL_X, GL_W = np.polynomial.legendre.leggauss(20)


def g_flat(s):
    """Piecewise-linear interpolation of exp(-1/s) at the nodes s = 1/j, j >= 1 (s in (0, 1])."""
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    pos = (s > 0) & (s <= 1)
    j = np.floor(1.0 / s[pos])
    j = np.where(j >= 1, j, 1)
    a, b = 1.0 / (j + 1), 1.0 / j
    fa, fb = np.exp(-(j + 1)), np.exp(-j)
    out[pos] = fa + (s[pos] - a) * (fb - fa) / (b - a)
    return out


def g_lin(s):
    return 0.3 * np.asarray(s, dtype=float)


def in_cusp(a, b, N, g):
    """Is (a/N, b/N) in T = {(2 - s, y): 0 < s <= 1, |y - 1/2| <= g(s)}?  a, b integer arrays.
    For g = g_lin the test is done in exact integer arithmetic (lattice points lie on the boundary lines):
    |b/N - 1/2| <= 0.3 (2 - a/N)  <=>  5 |2b - N| <= 3 (2N - a).  For g = g_flat equality never occurs at rational
    points (e is transcendental), and floating point is used."""
    ok = (a < 2 * N) & (a >= N)
    res = np.zeros_like(ok)
    if g is g_lin:
        res[ok] = 5 * np.abs(2 * b[ok] - N) <= 3 * (2 * N - a[ok])
    else:
        s = 2.0 - a[ok] / N
        res[ok] = np.abs(b[ok] / N - 0.5) <= g(s)
    return res


def lattice_mask(N, g):
    """Boolean array B[k1 + N, k2 + N], -N <= k1, k2 <= 2N, of k in Z^2 cap N W, W = [0,1]^2 union four cusps of profile g
    (g = None: the closed square only).  The cusps are the images of T under the rotations by multiples of pi/2 about
    (1/2, 1/2); (x, y) lies in the rotated copies iff (y, 1 - x), (1 - x, 1 - y) or (1 - y, x) lies in T."""
    k = np.arange(-N, 2 * N + 1)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    inside = (K1 >= 0) & (K1 <= N) & (K2 >= 0) & (K2 <= N)
    if g is not None:
        for (u, v) in [(K1, K2), (K2, N - K1), (N - K1, N - K2), (N - K2, K1)]:
            inside |= in_cusp(u, v, N, g)
    return inside


def norm2d(mask, factor):
    M = int(factor * max(mask.shape))
    a = np.zeros((M, M), dtype=np.complex128)
    a[:mask.shape[0], :mask.shape[1]] = mask
    return float(np.mean(np.abs(np.fft.fft2(a))))


_dcache = {}


def dirichlet_norm(m):
    """int_0^1 |sin(pi m t) / sin(pi t)| dt, by Gauss-Legendre on the intervals between consecutive zeros."""
    if m in _dcache:
        return _dcache[m]
    if m == 1:
        val = 1.0
    else:
        edges = np.arange(0, m // 2 + 1) / m
        if edges[-1] < 0.5:
            edges = np.append(edges, 0.5)
        lo, hi = edges[:-1], edges[1:]
        t = (lo[:, None] + hi[:, None]) / 2 + (hi[:, None] - lo[:, None]) / 2 * GL_X[None, :]
        f = np.abs(np.sin(np.pi * m * t) / np.sin(np.pi * t))
        val = 2.0 * float(np.sum(f * GL_W[None, :] * (hi[:, None] - lo[:, None]) / 2))
    _dcache[m] = val
    return val


def fibre_sum(mask):
    """min over the two ends of sum_j ||column_j|| / j, columns = fixed first coordinate, empty ones skipped."""
    norms = []
    for row in mask:
        idx = np.nonzero(row)[0]
        if len(idx) == 0:
            continue
        assert idx[-1] - idx[0] + 1 == len(idx), "column is not an interval"
        norms.append(dirichlet_norm(len(idx)))
    norms = np.array(norms)
    w = 1.0 / np.arange(1, len(norms) + 1)
    return min(float(np.sum(norms * w)), float(np.sum(norms[::-1] * w)))


def single_flip_check(N, h, factor=64):
    lo, hi = -int(h * N), int((1 + h) * N)
    side = hi - lo
    base = np.zeros((side, side), dtype=bool)
    base[-lo:-lo + N, -lo:-lo + N] = True
    M = factor * side
    def nrm(mask):
        a = np.zeros((M, M), dtype=np.complex128)
        a[:side, :side] = mask
        return float(np.mean(np.abs(np.fft.fft2(a))))
    n0 = nrm(base)
    best = None
    for i in range(side):
        for j in range(side):
            if base[i, j]:
                continue
            m = base.copy()
            m[i, j] = True
            d = nrm(m) - n0
            if best is None or d < best[0]:
                best = (d, (i + lo, j + lo))
    return n0, best


if __name__ == "__main__":
    print("# Dirichlet kernel check: ||{0..N-1}||_Z (quadrature) and ||Q_N|| = ||{0..N-1}||^2")
    for N in [8, 16, 32, 64]:
        d = dirichlet_norm(N)
        print(f"N={N}: {d:.6f}  {d * d:.6f}")
    print("# grid check for L_N(W_O): factor 4 vs factor 8")
    for N in [64, 128]:
        m = lattice_mask(N, g_flat)
        a4, a8 = norm2d(m, 4), norm2d(m, 8)
        print(f"N={N}: factor4 {a4:.4f}  factor8 {a8:.4f}  rel.diff {abs(a4 - a8) / a8:.2e}")
    print("# N | L(square) | L(W_O) | L(lin) | H(square) | H(W_O) | H(lin) | ln^2 N | L(W_O)/ln^2 N | H(W_O)/ln N")
    rows = []
    for N in [16, 32, 64, 128, 256, 384]:
        f = 8
        sq, fl, li = lattice_mask(N, None), lattice_mask(N, g_flat), lattice_mask(N, g_lin)
        Ls, Lf, Ll = norm2d(sq, f), norm2d(fl, f), norm2d(li, f)
        Hs, Hf, Hl = fibre_sum(sq), fibre_sum(fl), fibre_sum(li)
        L2 = math.log(N) ** 2
        print(f"{N} | {Ls:.4f} | {Lf:.4f} | {Ll:.4f} | {Hs:.4f} | {Hf:.4f} | {Hl:.4f} | {L2:.4f} | "
              f"{Lf / L2:.4f} | {Hf / math.log(N):.4f}  (grid factor {f})", flush=True)
        rows.append((N, Ls, Lf, Ll, Hs, Hf, Hl, L2, Lf / L2))
    print("# square: grid value (factor 8) minus the exact value ||{0..N}||^2 (Dirichlet-kernel quadrature)")
    for r in rows:
        N, Ls = r[0], r[1]
        ex = dirichlet_norm(N + 1) ** 2
        print(f"N={N}: grid {Ls:.4f}  exact {ex:.4f}  difference {Ls - ex:+.4f}")
    print("# Table 1 rows (each entry rounded once, to two decimals, from the values above)")
    for r in rows:
        print(" & ".join([str(r[0])] + [f"{v:.2f}" for v in r[1:]]) + r"\\")
    print("# ||Q_8|| on the coarse grid M = 256 (factor 16 times the box side 16), for comparison with the exact 3.357631")
    base8 = np.zeros((16, 16), dtype=bool); base8[4:12, 4:12] = True
    a8 = np.zeros((256, 256), dtype=np.complex128); a8[:16, :16] = base8
    print(f"M=256: ||Q_8|| = {float(np.mean(np.abs(np.fft.fft2(a8)))):.4f}")
    print("# single-point additions to Q_N inside [-hN,(1+h)N)^2, grid M = factor*(side) with side = 2N: ||Q_N||, smallest increment, at point")
    for N, h in [(8, 0.5), (12, 0.5)]:
        for fac in (64, 128):
            n0, best = single_flip_check(N, h, factor=fac)
            print(f"N={N}, h={h}, factor {fac}: ||Q_N|| = {n0:.5f}; min increment {best[0]:.5f} at {best[1]}", flush=True)
