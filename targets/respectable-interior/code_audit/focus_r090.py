"""Focused check at r = 0.9 (s = 0.99448), eps = 1, p = 4: can a stronger Hankel ascent reach the dual lower bound for d?
X = V_{-r} Phi0 + V_r U as in run_numerics.py.  Starts: e1-profile, U-profile, and mixtures e1 + t e^{i theta} VfU,
plus random; larger degree and more iterations.  Usage: python3 focus_r090.py > focus_r090.out
"""
import time

import numpy as np

from bnp_weird import (BNPWeird, phi, dphi_pow, coef_to_grid, grid_coefs, hankel_norm_ascent, dist_dual)
from run_numerics import grid, horner, rand_vec, rand_mat, say, Phi0, fU, hU, W, p, q, pp

r, eps = 0.9, 1.0
rng = np.random.default_rng(7)
for K in (600, 900):
    t0 = time.time()
    M = 1 << int(np.ceil(np.log2(8 * K)))
    z = grid(M)
    w, wm = phi(r, z), phi(-r, z)
    X = Phi0(wm) * dphi_pow(-r, z, 1 / p)[:, None, None] + eps * W.U_at(w) * dphi_pow(r, z, 1 / p)[:, None, None]
    e1 = np.zeros((K, 2), complex)
    e1[:, 0] = grid_coefs(dphi_pow(-r, z, 1 / q))[:K]
    VfU = grid_coefs(horner(fU, w) * dphi_pow(r, z, 1 / q)[:, None])[:K]
    VfU = VfU / np.mean(np.sum(np.abs(coef_to_grid(VfU, M)) ** 2, axis=1) ** (q / 2)) ** (1 / q)
    starts = [e1, VfU]
    for t in (0.5, 1.0, 1.5):
        for th in (0, np.pi / 2, np.pi, 3 * np.pi / 2):
            starts.append(e1 + t * np.exp(1j * th) * VfU)
    starts += [rand_vec(rng, K, K / 8), rand_vec(rng, K, K / 20)]
    vals = []
    best = -np.inf
    for c0 in starts:
        h, _ = hankel_norm_ascent(X, q, K, [c0], maxiter=10000)
        vals.append(h)
        best = max(best, h)
    say("K=%d M=%d  h_asc per start: %s" % (K, M, " ".join("%.6f" % v for v in vals)))
    Th0 = np.zeros((K, 2, 2), complex)
    Th0[:, 0, 0] = grid_coefs(z * dphi_pow(-r, z, 1 / pp))[1:K + 1]
    WThU = grid_coefs(z[:, None, None] * W.Q_at(w) * dphi_pow(r, z, 1 / pp)[:, None, None])[1:K + 1]
    dd, _ = dist_dual(X, p, K, [Th0 + t * WThU for t in (0.5, 1.0)] + [rand_mat(rng, K, K / 8)], maxiter=10000)
    say("K=%d M=%d  best h_asc = %.6f   d_dual = %.6f   d_dual - h_asc = %.6f   (%.0fs)"
        % (K, M, best, dd, dd - best, time.time() - t0))
