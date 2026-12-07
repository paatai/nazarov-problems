"""L_N(W) for W = [0,1]^2 with four flat polygonal cusps (Example O of constructor_A.md section 7), compared with the square
and with four linear cusps (triangles). Also the one-direction fibre sums H = sum_j ||A_{m_j}|| / j (both ends, direction e_1),
i.e. Hanson's lower bound without the constant C_MPS.

g_flat: piecewise-linear interpolation of exp(-1/s) at s = 1/j; g_lin(s) = 0.3 s. Cusp T_1 = {(2-s, y): 0<s<=1, |y-1/2| <= g(s)}.
Usage: python3 cusps.py N1 N2 ...
"""
import sys
import numpy as np


def g_flat(s):
    s = np.asarray(s, dtype=float)
    out = np.zeros_like(s)
    pos = s > 0
    j = np.floor(1.0 / s[pos])            # s in [1/(j+1), 1/j]
    a, b = 1.0 / (j + 1), 1.0 / j
    fa, fb = np.exp(-(j + 1)), np.exp(-j)
    out[pos] = fa + (s[pos] - a) * (fb - fa) / (b - a)
    return out


def g_lin(s):
    return 0.3 * np.asarray(s, dtype=float)


def lattice_set(N, g):
    """0/1 array on {-N..2N}^2 (index = k + N) for NW, W = [0,1]^2 union four cusps of profile g."""
    side = 3 * N + 1
    A = np.zeros((side, side), dtype=bool)
    A[N:2 * N + 1, N:2 * N + 1] = True              # closed square [0,N]^2
    k1 = np.arange(N + 1, 2 * N)                     # T_1: x = k1/N in (1,2)
    s = 2.0 - k1 / N
    w = g(s)
    for i, kk in enumerate(k1):
        lo = int(np.ceil(N * (0.5 - w[i]) - 1e-12)); hi = int(np.floor(N * (0.5 + w[i]) + 1e-12))
        if lo <= hi:
            A[kk + N, lo + N:hi + N + 1] = True
    # rotations by pi/2 about (N/2, N/2): (k1,k2) -> (N-k2, k1)
    B = A.copy()
    pts = np.argwhere(A) - N
    for _ in range(3):
        pts = np.stack([N - pts[:, 1], pts[:, 0]], axis=1)
        B[pts[:, 0] + N, pts[:, 1] + N] = True
    return B


def norm2d(A, factor):
    M = int(factor * max(A.shape))
    a = np.zeros((M, M), dtype=np.complex128)
    a[:A.shape[0], :A.shape[1]] = A
    return float(np.mean(np.abs(np.fft.ifft2(a)))) * M * M


def norm1d(idx, M):
    a = np.zeros(M, dtype=np.complex128)
    a[idx] = 1
    return float(np.mean(np.abs(np.fft.ifft(a)))) * M


def fibre_sum(A, reverse=False):
    cols = [np.nonzero(A[m])[0] for m in range(A.shape[0])]
    cols = [c for c in cols if len(c) > 0]
    if reverse:
        cols = cols[::-1]
    M = 8 * A.shape[1]
    return sum(norm1d(c, M) / (j + 1) for j, c in enumerate(cols))


if __name__ == "__main__":
    print("N | L_N(square) | L_N(flat cusps) | L_N(linear cusps) | ratio flat/square | H_e1(square) | H_e1(flat) | H_e1(linear) | ln^2 N")
    for N in map(int, sys.argv[1:]):
        f = 8 if N <= 64 else 4
        sq = lattice_set(N, lambda s: -np.ones_like(np.asarray(s, float)))
        fl = lattice_set(N, g_flat)
        li = lattice_set(N, g_lin)
        Ls, Lf, Ll = norm2d(sq, f), norm2d(fl, f), norm2d(li, f)
        Hs, Hf, Hl = fibre_sum(sq), min(fibre_sum(fl), fibre_sum(fl, True)), min(fibre_sum(li), fibre_sum(li, True))
        print(f"{N} | {Ls:.3f} | {Lf:.3f} | {Ll:.3f} | {Lf/Ls:.3f} | {Hs:.3f} | {Hf:.3f} | {Hl:.3f} | {np.log(N)**2:.3f}", flush=True)
