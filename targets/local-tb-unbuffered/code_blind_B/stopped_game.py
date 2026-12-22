"""Stopped version of the game (evidence only).

W = simple random walk stopped at |W| = L. State (w, A, g): one step chooses g_plus + g_minus = 2g;
with prob. 1/2 -> (w+1, A + g_plus, g_plus), with prob. 1/2 -> (w-1, A - g_minus, g_minus).
Exit cost |A|^s + |g|^s. v(w; A, g) homogeneous of degree s in (A, g), convex; golden section in the split.
Prints max over |w| < L of v(w; 0, 1) (every node starts with A = 0, g = 1).
"""
import sys
import numpy as np

s = float(sys.argv[1]); L = int(sys.argv[2]); IT = int(sys.argv[3])
M = 1201
al = np.arange(M) * np.pi / M
A0 = np.cos(al)[None, :]; G0 = np.sin(al)[None, :]
W = np.arange(-L, L + 1)


def ev(psi_row_idx, X, Y, psi):
    r2 = X * X + Y * Y
    a = np.mod(np.arctan2(Y, X), np.pi) / np.pi * M
    i0 = np.floor(a).astype(np.int64)
    f = a - i0
    i0 %= M
    return r2 ** (s / 2) * ((1 - f) * psi[psi_row_idx, i0] + f * psi[psi_row_idx, (i0 + 1) % M])


psi = np.tile(np.abs(A0) ** s + np.abs(G0) ** s, (2 * L + 1, 1))
inner = np.arange(1, 2 * L)[:, None]                 # rows of w = -L+1..L-1
gr = (np.sqrt(5) - 1) / 2


def obj(t, psi):
    gp = G0 + t; gm = G0 - t
    return 0.5 * (ev(inner + 1, A0 + gp, gp, psi) + ev(inner - 1, A0 - gm, gm, psi))


for it in range(1, IT + 1):
    lo = np.full((2 * L - 1, M), -40.0); hi = np.full((2 * L - 1, M), 40.0)
    c = hi - gr * (hi - lo); d = lo + gr * (hi - lo)
    fc = obj(c, psi); fd = obj(d, psi)
    for _ in range(34):
        left = fc < fd
        hi = np.where(left, d, hi); lo = np.where(left, lo, c)
        c2 = hi - gr * (hi - lo); d2 = lo + gr * (hi - lo)
        fc, fd = np.where(left, obj(c2, psi), fd), np.where(left, fc, obj(d2, psi))
        c, d = c2, d2
    new = np.minimum(fc, fd)
    psi2 = psi.copy(); psi2[1:-1] = new
    diff = np.max(np.abs(psi2 - psi)); psi = psi2
    if it in (1, 5, 10) or it % 50 == 0 or it == IT:
        vals = psi[1:-1, M // 2]                      # angle pi/2: A = 0, g = 1
        print(f's={s} L={L} it={it} max v(w;0,1)={vals.max():.4f} v(0;0,1)={psi[L, M // 2]:.4f} diff={diff:.2e}', flush=True)
        if diff < 1e-6: break
