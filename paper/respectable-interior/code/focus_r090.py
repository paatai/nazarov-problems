"""Section 9.2 of the paper (evidence only): stability check of the Hankel-norm ascent at r = 0.9, eps = 1, p = 4.

X = V_{-r} Phi0 + eps V_r U (as in family_2x2.py).  The lower bound h_asc for ||H_X|| is recomputed from 16 starting
points (the 4 structured starts of family_2x2.py and 12 random ones) at two polynomial degrees K, together with the
dual lower bound d_dual for dist(X, H^p).  If the ascent were trapped below ||H_X||, different starts or a larger K
would be expected to give different values.
Run:  python3 focus_r090.py > focus_r090.txt      (single core, about two minutes)
"""
import os
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

from bnp_weird import BNPWeird, phi, dphi_pow, coef_to_grid, grid_coefs, hankel_norm_ascent, dist_dual

p, eps, r = 4.0, 1.0, 0.9
q = 2 * p / (p - 2)
pp = p / (p - 1)
W = BNPWeird(0.3, 0.38, N=400)
rng = np.random.default_rng(3)


def horner(c, w):
    out = np.zeros(w.shape + c.shape[1:], dtype=complex)
    for ck in c[::-1]:
        out = out * w.reshape(w.shape + (1,) * (c.ndim - 1)) + ck
    return out


M0, K0 = 1024, 96
z0 = np.exp(2j * np.pi * np.arange(M0) / M0)
starts0 = [(rng.standard_normal((K0, 2)) + 1j * rng.standard_normal((K0, 2))) * np.exp(-np.arange(K0) / s)[:, None]
           for s in (2, 4, 8, 16)]
hU, fU, _ = hankel_norm_ascent(W.U_at(z0), q, K0, starts0)
print("p = 4, eps = 1, r = 0.9 (s = %.5f);  h_asc(U) = %.6f" % (2 * r / (1 + r * r), hU))
for K in (600, 900):
    t0 = time.time()
    M = 1 << int(np.ceil(np.log2(8 * K)))
    z = np.exp(2j * np.pi * np.arange(M) / M)
    w, wm = phi(r, z), phi(-r, z)
    Phi0w = np.einsum('m,ij->mij', np.conj(wm), np.array([[1, 0], [0, 0]], dtype=complex))
    X = Phi0w * dphi_pow(-r, z, 1 / p)[:, None, None] + eps * W.U_at(w) * dphi_pow(r, z, 1 / p)[:, None, None]
    e1 = np.zeros((K, 2), complex)
    e1[:, 0] = grid_coefs(dphi_pow(-r, z, 1 / q))[:K]
    VfU = grid_coefs(horner(fU, w) * dphi_pow(r, z, 1 / q)[:, None])[:K]
    VfU = VfU / np.mean(np.sum(np.abs(coef_to_grid(VfU, M)) ** 2, axis=1) ** (q / 2)) ** (1 / q)
    starts = [e1, VfU, e1 + VfU, e1 + 0.5 * VfU]
    starts += [(rng.standard_normal((K, 2)) + 1j * rng.standard_normal((K, 2))) * np.exp(-np.arange(K) / s)[:, None]
               for s in (K / 64, K / 32, K / 16, K / 8, K / 4, K / 2) * 2]
    best, _, vals = hankel_norm_ascent(X, q, K, starts, maxiter=4000)
    Th0 = np.zeros((K, 2, 2), complex)
    Th0[:, 0, 0] = grid_coefs(z * dphi_pow(-r, z, 1 / pp))[1:K + 1]
    WThU = grid_coefs(z[:, None, None] * W.Q_at(w) * dphi_pow(r, z, 1 / pp)[:, None, None])[1:K + 1]
    dd = dist_dual(X, p, K, [Th0 + WThU], maxiter=4000)
    print("K = %4d, M = %5d:  d_dual = %.6f;  h_asc over 16 starts: max %.6f, values sorted:" % (K, M, dd, best))
    print("    " + " ".join("%.6f" % v for v in np.sort(vals)[::-1]) + "   (%.0f s)" % (time.time() - t0), flush=True)
