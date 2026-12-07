"""Section 9.2 of the paper (evidence only): the 2x2 family  X = Phi0 + eps V_s U,  p = 4.

U = the weird function of bnp_weird.BNPWeird(0.3, 0.38), Phi0 = diag(conj z, 0), V_s F = (F o phi_s)(phi_s')^{1/p}.
Since phi_r o phi_r = phi_s with s = 2r/(1+r^2), we have X = V_r (V_{-r} Phi0 + eps V_r U) exactly, and h, d are
invariant under V_r (Proposition 3.3); the computation uses X_r = V_{-r} Phi0 + eps V_r U, which needs polynomial
degree of order 1/(1-r) instead of 1/(1-s).
Reported:  d_dual <= dist(X, H^p) <= d_primal  and  h_asc <= ||H_X||, against the limits of Theorem 4.8:
d -> (1 + eps^p)^{1/p},  h -> (1 + eps^p h_U^p)^{1/p}  (s -> 1).
Run:  python3 family_2x2.py > family_2x2.txt      (single core, about 13 minutes)
"""
import os
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

from bnp_weird import (BNPWeird, phi, dphi_pow, coef_to_grid, grid_coefs, hankel_norm_ascent, dist_dual,
                       dist_primal)

p = 4.0
q = 2 * p / (p - 2)
pp = p / (p - 1)


def grid(M):
    return np.exp(2j * np.pi * np.arange(M) / M)


def horner(c, w):
    out = np.zeros(w.shape + c.shape[1:], dtype=complex)
    for ck in c[::-1]:
        out = out * w.reshape(w.shape + (1,) * (c.ndim - 1)) + ck
    return out


def rand_vec(rng, K, scale):
    return (rng.standard_normal((K, 2)) + 1j * rng.standard_normal((K, 2))) * np.exp(-np.arange(K) / scale)[:, None]


def rand_mat(rng, K, scale):
    return (rng.standard_normal((K, 2, 2)) + 1j * rng.standard_normal((K, 2, 2))) * \
        np.exp(-np.arange(K) / scale)[:, None, None]


def say(*a):
    print(*a, flush=True)


def Phi0(zz):
    return np.einsum('m,ij->mij', np.conj(zz), np.array([[1, 0], [0, 0]], dtype=complex))


W = BNPWeird(0.3, 0.38, N=400)
rng = np.random.default_rng(0)

M, K = 1024, 96
z = grid(M)
U = W.U_at(z)
Uh = U.conj().transpose(0, 2, 1)
say("p = 4; U = BNP weird function with a = 0.3, b = 0.38; grid M = %d, polynomial degree < K = %d" % (M, K))
say("U: max|U^*U - I| = %.1e" % np.abs(Uh @ U - np.eye(2)).max())
say("U: max|A U^* - z Q| = %.1e   (Theta_U = zQ is a dual extremal function, tr A = 1)"
    % np.abs(W.A_at(z) @ Uh - z[:, None, None] * W.Q_at(z)).max())
t0 = time.time()
hU, fU, _ = hankel_norm_ascent(U, q, K, [rand_vec(rng, K, s) for s in (2, 4, 4, 8, 8, 16, 16, 32)])
ThU = grid_coefs(z[:, None, None] * W.Q_at(z))[1:K + 1]
dUd = dist_dual(U, p, K, [ThU, rand_mat(rng, K, 4), rand_mat(rng, K, 16)])
dUp = dist_primal(U, p, K)
say("U: h_asc = %.6f   d_dual = %.6f   d_primal = %.6f   (%.0fs)" % (hU, dUd, dUp, time.time() - t0))

X0 = Phi0(z)
h0, _, _ = hankel_norm_ascent(X0, q, K, [rand_vec(rng, K, 4), rand_vec(rng, K, 16)])
d0d = dist_dual(X0, p, K, [rand_mat(rng, K, 4)])
d0p = dist_primal(X0, p, K)
say("Phi0: h_asc = %.6f   d_dual = %.6f   d_primal = %.6f" % (h0, d0d, d0p))

say("")
say("%5s %5s %8s %6s %6s | %9s %9s %9s | %9s %9s | %9s %9s | %5s"
    % ("eps", "r", "s", "K", "M", "d_dual", "d_primal", "h_asc", "d_lim", "h_lim", "d_dual-h", "lim gap", "sec"))
for eps, r in [(1.0, r) for r in (0.5, 0.7, 0.8, 0.9, 0.95)] + [(2.0, 0.9)]:
    t0 = time.time()
    K = max(96, int(round(60 / (1 - r))))
    M = 1 << int(np.ceil(np.log2(8 * K)))
    z = grid(M)
    w, wm = phi(r, z), phi(-r, z)
    X = Phi0(wm) * dphi_pow(-r, z, 1 / p)[:, None, None] + eps * W.U_at(w) * dphi_pow(r, z, 1 / p)[:, None, None]
    e1 = np.zeros((K, 2), complex)
    e1[:, 0] = grid_coefs(dphi_pow(-r, z, 1 / q))[:K]
    VfU = grid_coefs(horner(fU, w) * dphi_pow(r, z, 1 / q)[:, None])[:K]
    nV = np.mean(np.sum(np.abs(coef_to_grid(VfU, M)) ** 2, axis=1) ** (q / 2)) ** (1 / q)
    VfU = VfU / nV
    hstarts = [e1, VfU] + [e1 + t * VfU for t in (0.5, 1.0, 2.0)] + [rand_vec(rng, K, K / 8)]
    hX, _, _ = hankel_norm_ascent(X, q, K, hstarts, maxiter=3000)
    Th0 = np.zeros((K, 2, 2), complex)
    Th0[:, 0, 0] = grid_coefs(z * dphi_pow(-r, z, 1 / pp))[1:K + 1]
    WThU = grid_coefs(z[:, None, None] * W.Q_at(w) * dphi_pow(r, z, 1 / pp)[:, None, None])[1:K + 1]
    dstarts = [Th0 + t * WThU for t in (0.5, 1.0)] + [rand_mat(rng, K, K / 8)]
    dXd = dist_dual(X, p, K, dstarts, maxiter=3000)
    dXp = dist_primal(X, p, K, maxiter=3000)
    dl = (1 + eps ** p) ** (1 / p)
    hl = (1 + eps ** p * hU ** p) ** (1 / p)
    say("%5.2f %5.2f %8.5f %6d %6d | %9.6f %9.6f %9.6f | %9.6f %9.6f | %9.6f %9.6f | %5.0f"
        % (eps, r, 2 * r / (1 + r * r), K, M, dXd, dXp, hX, dl, hl, dXd - hX, dl - hl, time.time() - t0))
