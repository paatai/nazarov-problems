"""Sanity check of the tile-sum bound (Lemma 5.2(ii)) and of its sharpness (Remark 5.3(b)).

For q_beta(x) = (1+|x|^2)^(-beta/2), q_near = q_beta * 1_{B(0,L)} and Phi_L = 1_{B(0,L)} we compute
    ratio(L) = sum_j sup_{closed unit tile j} |q_near * Phi_L|^2 / ( ||Phi_L||^2 * Psi(L)^2 ),
with Psi(L) = (1+L)^(m-beta) for beta < m and log(2+L) for beta = m.  Lemma 5.2(ii) says ratio(L) <= C;
Remark 5.3(b) says ratio(L) >= c > 0.  So ratio(L) should stay bounded above and below as L grows.

Sup over a tile is approximated by the max over grid points of spacing h (tile endpoints included).
Run: nice -n 10 python3 tilesum.py   (numpy only; at most 2 threads)
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")

import numpy as np


def psi(L, m, beta):
    return (1.0 + L) ** (m - beta) if beta < m else np.log(2.0 + L)


def ratio_1d(L, beta, h=0.02):
    # grid with spacing h, containing all half-integers in [-2L-1, 2L+1]
    n_half = int(round(0.5 / h))
    h = 0.5 / n_half
    M = int(np.ceil((2 * L + 1) / h))
    x = h * np.arange(-M, M + 1)
    # antiderivative Qc of q on [-L, L] by the trapezoid rule on a fine grid
    zf = np.linspace(-L, L, int(2 * L / 0.005) + 1)
    qf = (1 + zf ** 2) ** (-beta / 2)
    Qf = np.concatenate([[0.0], np.cumsum(0.5 * (qf[1:] + qf[:-1]) * np.diff(zf))])
    hi = np.clip(x + L, -L, L)
    lo = np.clip(x - L, -L, L)
    conv = np.interp(hi, zf, Qf) - np.interp(lo, zf, Qf)
    conv[hi <= lo] = 0.0
    # tiles [j-1/2, j+1/2]: grid indices of half-integers are multiples of n_half from the left end
    s = 0.0
    k0 = (M - n_half) % (2 * n_half)  # first grid index of a point j - 1/2
    for a in range(k0, len(x) - 2 * n_half, 2 * n_half):
        s += np.max(np.abs(conv[a:a + 2 * n_half + 1])) ** 2
    I = Qf[-1]
    return s / (2 * L * psi(L, 1, beta) ** 2), s / (2 * L * I ** 2)


def ratio_2d(L, beta, h=0.25):
    n = int(np.ceil(2.25 * L / h))
    n = n + (n % 2)
    N = 2 * n
    ax = h * (np.arange(N) - n)
    X, Y = np.meshgrid(ax, ax, indexing="ij")
    Rr = np.sqrt(X ** 2 + Y ** 2)
    ind = (Rr < L).astype(float)
    qn = (1 + Rr ** 2) ** (-beta / 2) * ind
    # linear (non-periodic) convolution via zero padding to size 2N
    P = 2 * N
    F1 = np.fft.rfft2(qn, s=(P, P))
    F2 = np.fft.rfft2(ind, s=(P, P))
    conv = np.fft.irfft2(F1 * F2, s=(P, P))[n:n + N, n:n + N] * h * h
    # unit tiles [i-1/2, i+1/2] x [j-1/2, j+1/2]: spacing h = 1/4, half-integer points at offsets 2 mod 4
    step = int(round(1 / h))
    k0 = None
    for k in range(step):
        if abs(ax[k] - (np.floor(ax[k]) + 0.5)) < 1e-9:
            k0 = k
            break
    starts = np.arange(k0, N - step, step)
    absconv = np.abs(conv)
    s = 0.0
    for a in starts:
        colmax = absconv[a:a + step + 1].max(axis=0)
        win = np.lib.stride_tricks.sliding_window_view(colmax, step + 1)[starts]
        s += float(np.sum(win.max(axis=1) ** 2))
    if beta == 2.0:
        I = np.pi * np.log(1 + L ** 2)
    else:
        I = 2 * np.pi * ((1 + L ** 2) ** (1 - beta / 2) - 1) / (2 - beta)
    return s / (np.pi * L ** 2 * psi(L, 2, beta) ** 2), s / (np.pi * L ** 2 * I ** 2)


if __name__ == "__main__":
    print("each entry: L: ratio(L) / ratio'(L), where ratio' normalizes by I(L) = int_{B(0,L)} q_beta instead of Psi(L)")
    print("m=1, unit tiles, grid spacing 1/50")
    for beta in (0.6, 0.75, 0.9, 1.0):
        vals = [(L, ratio_1d(L, beta)) for L in (10, 30, 100, 300, 1000, 3000)]
        print(f"  beta={beta:4.2f}: " + "  ".join(f"{L}: {v[0]:.3f}/{v[1]:.4f}" for L, v in vals))
    print("m=2, unit tiles, grid spacing 1/4")
    for beta in (1.25, 1.5, 1.75, 2.0):
        vals = [(L, ratio_2d(L, beta)) for L in (8, 16, 32, 64, 100)]
        print(f"  beta={beta:4.2f}: " + "  ".join(f"{L}: {v[0]:.3f}/{v[1]:.4f}" for L, v in vals))
