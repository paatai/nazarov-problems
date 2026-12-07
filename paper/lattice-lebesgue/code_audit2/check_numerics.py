"""Independent check of the numerics of Section 8 (paper auditor 2).

Written from the definitions in the paper only (not from code/example_o.py).
Differences in method: membership of W_O is tested with my own formula for
the rotated cusps, the grid is shifted by half a step and has a different size
(a power of two), and interval norms are computed with Fejer's closed formula
(odd lengths) and composite Gauss-Legendre with a different node count, both
cross-checked with mpmath.  Single-threaded (numpy FFT is single-threaded).
"""
import math
import sys

import numpy as np

E = math.e


def g(s):
    """Piecewise linear, g(1/j) = e^{-j}, linear on [1/(j+1), 1/j]."""
    j = math.floor(1.0 / s)
    if j < 1:
        j = 1
    a, b = 1.0 / (j + 1), 1.0 / j
    if s >= b:
        return math.exp(-j)
    ga, gb = math.exp(-(j + 1)), math.exp(-j)
    return ga + (s - a) * (gb - ga) / (b - a)


def in_T1(a, b):
    s = 2.0 - a
    return 0.0 < s <= 1.0 and abs(b - 0.5) <= g(s)


def in_WO(a, b):
    if 0.0 <= a <= 1.0 and 0.0 <= b <= 1.0:
        return True
    # T_{nu+1} = R^nu(T_1), R(x, y) = (1 - y, x); p in R^nu(T_1) iff R^{-nu} p in T_1
    # R^{-1}(a, b) = (b, 1 - a)
    p = (a, b)
    for _ in range(4):
        if in_T1(*p):
            return True
        p = (p[1], 1.0 - p[0])
    return False


def lattice_WO(N):
    pts = []
    for k1 in range(-N, 2 * N + 1):
        for k2 in range(-N, 2 * N + 1):
            if in_WO(k1 / N, k2 / N):
                pts.append((k1, k2))
    return pts


def lattice_square(N):
    return [(k1, k2) for k1 in range(N + 1) for k2 in range(N + 1)]


def lattice_linear(N):
    """[0,1]^2 union R^nu{(2-s, y): 0 < s <= 1, |y - 1/2| <= 0.3 s}, exact integers.
    (k1/N, k2/N) in T1lin iff N <= k1 < 2N and 5|2k2 - N| <= 3(2N - k1)."""
    def in_T1lin(k1, k2):
        return N <= k1 < 2 * N and 5 * abs(2 * k2 - N) <= 3 * (2 * N - k1)
    pts = []
    for k1 in range(-N, 2 * N + 1):
        for k2 in range(-N, 2 * N + 1):
            if 0 <= k1 <= N and 0 <= k2 <= N:
                pts.append((k1, k2))
                continue
            # R^{-1}(a, b) = (b, 1 - a) on k/N  ->  (k2, N - k1)
            p = (k1, k2)
            ok = False
            for _ in range(4):
                if in_T1lin(*p):
                    ok = True
                    break
                p = (p[1], N - p[0])
            if ok:
                pts.append((k1, k2))
    return pts


def norm_grid(pts, M, shift=0.5):
    """Mean of |F_A| over the grid ((j1+shift)/M, (j2+shift)/M)."""
    c = np.zeros((M, M), dtype=complex)
    for k1, k2 in pts:
        c[k1 % M, k2 % M] += np.exp(2j * np.pi * (k1 + k2) * shift / M)
    F = np.fft.ifft2(c) * (M * M)
    return float(np.mean(np.abs(F)))


def fejer_odd(l):
    """||{0,...,l-1}|| for odd l = 2n+1 (Fejer's formula)."""
    n = (l - 1) // 2
    return 1.0 / l + (2.0 / math.pi) * sum(math.tan(math.pi * k / l) / k for k in range(1, n + 1))


_GL = np.polynomial.legendre.leggauss(24)


def interval_norm(l):
    """||{0,...,l-1}|| = int_0^1 |sin(pi l t)/sin(pi t)| dt, composite GL between zeros i/l."""
    if l <= 0:
        return 0.0
    if l == 1:
        return 1.0
    x, w = _GL
    total = 0.0
    # by symmetry t -> 1 - t, integrate over [0, 1/2]: zeros at i/l
    edges = [i / l for i in range(0, l // 2 + 1)]
    if edges[-1] < 0.5:
        edges.append(0.5)
    for a, b in zip(edges[:-1], edges[1:]):
        t = 0.5 * (b - a) * x + 0.5 * (b + a)
        f = np.abs(np.sin(np.pi * l * t) / np.sin(np.pi * t))
        total += 0.5 * (b - a) * float(np.dot(w, f))
    return 2.0 * total


def fibre_sum(pts):
    cols = {}
    for k1, k2 in pts:
        cols.setdefault(k1, []).append(k2)
    ms = sorted(cols)
    norms = []
    cache = {}
    for m in ms:
        ys = sorted(cols[m])
        assert ys[-1] - ys[0] + 1 == len(ys), "column is not an interval"
        l = len(ys)
        if l not in cache:
            cache[l] = interval_norm(l)
        norms.append(cache[l])
    J = len(norms)
    s1 = sum(norms[j] / (j + 1) for j in range(J))
    s2 = sum(norms[J - 1 - j] / (j + 1) for j in range(J))
    return min(s1, s2)


def main():
    out = sys.stdout
    # 1. interval norms: Fejer (odd) vs composite GL vs mpmath
    import mpmath
    mpmath.mp.dps = 30
    print("# interval norms: GL24 vs Fejer (odd) vs mpmath", file=out)
    for l in [7, 8, 9, 16, 33, 64, 129]:
        gl = interval_norm(l)
        fe = fejer_odd(l) if l % 2 else float("nan")
        if l <= 64:
            f = lambda t: abs(mpmath.sin(mpmath.pi * l * t) / mpmath.sin(mpmath.pi * t))
            pts = [mpmath.mpf(i) / l for i in range(0, l // 2 + 1)] + [mpmath.mpf(1) / 2]
            mp = 2 * mpmath.quad(f, sorted(set(pts)))
        else:
            mp = float("nan")
        print(f"l={l}: GL {gl:.10f}  Fejer {fe:.10f}  mpmath {float(mp):.10f}", file=out)
    q8 = interval_norm(8) ** 2
    print(f"||Q_8|| = ||{{0..7}}||^2 = {q8:.6f}", file=out)
    # grid values of ||Q_8|| on unshifted grids j/M (as a check of '3.3550')
    for M in [200, 384, 400, 512]:
        t = np.arange(M) / M
        D = np.abs(np.array([sum(np.exp(2j * np.pi * k * tt) for k in range(8)) for tt in t]))
        print(f"unshifted grid M={M}: mean|D_8|^2 = {np.mean(D) ** 2:.4f}", file=out)

    # 2. Table 1 sample
    print("# N | L(square) | L(W_O) | L(lin) | H(square) | H(W_O) | H(lin) | L(W_O)/ln^2N | grid M (shift 1/2)", file=out)
    for N in [16, 32, 64, 128]:
        M = 2048 if N <= 64 else 4096
        Ps, Po, Pl = lattice_square(N), lattice_WO(N), lattice_linear(N)
        Ls, Lo, Ll = norm_grid(Ps, M), norm_grid(Po, M), norm_grid(Pl, M)
        Hs, Ho, Hl = fibre_sum(Ps), fibre_sum(Po), fibre_sum(Pl)
        print(f"{N} | {Ls:.4f} | {Lo:.4f} | {Ll:.4f} | {Hs:.3f} | {Ho:.3f} | {Hl:.3f} | {Lo / math.log(N) ** 2:.3f} | {M}  (|A_O|={len(Po)})", file=out)
        out.flush()
    # grid convergence for W_O at N = 64
    Po = lattice_WO(64)
    for M in [1024, 2048, 3072]:
        print(f"W_O N=64, M={M}: {norm_grid(Po, M):.5f}", file=out)


if __name__ == "__main__":
    main()
