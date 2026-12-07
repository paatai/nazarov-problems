"""Audit numerics (evidence only), p = 4, q = 4, p' = 4/3.

U = explicit BNP weird function (a=0.3, b=0.38, alpha = 1/2 + a cos 2theta, beta = b z), Phi0 = diag(zbar, 0),
X_r = V_{-r} Phi0 + eps V_r U,  V_r F = (F o phi_r) (phi_r')^{1/p}.  Since V_r V_r = V_s (s = 2r/(1+r^2)) up to a
unimodular constant and d, h are V-invariant, d(X_r) = d(Phi0 + eps V_s U) and h(X_r) = h(Phi0 + eps V_s U),
while X_r only needs polynomial degree ~ 1/(1-r) instead of ~ 1/(1-s).
Reports  d_dual <= dist(X_r, H^p) <= d_primal  and  h_asc <= ||H_{X_r}||, against the limits predicted by
Theorem A / Props 3.5-3.6:  d -> (1 + eps^p)^{1/p},  h -> (1 + eps^p h_U^p)^{1/p}.
Usage: python3 run_numerics.py [eps r1 r2 ...] > run_numerics.out
"""
import sys
import time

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


W = BNPWeird(0.3, 0.38, N=400, ka=2, jb=1)
rng = np.random.default_rng(0)

# ------------------------------------------------------------------ U alone
M, K = 1024, 96
z = grid(M)
U = W.U_at(z)
Uh = U.conj().transpose(0, 2, 1)
say("U: max|U^*U - I| = %.1e" % np.abs(Uh @ U - np.eye(2)).max())
say("U: max|A U^* - z Q| = %.1e  (Theta_U = zQ is a dual extremal, tr A = 1)"
    % np.abs(W.A_at(z) @ Uh - z[:, None, None] * W.Q_at(z)).max())
t0 = time.time()
hU, fU = hankel_norm_ascent(U, q, K, [rand_vec(rng, K, s) for s in (2, 4, 4, 8, 8, 16, 16, 32)])
ThU = grid_coefs(z[:, None, None] * W.Q_at(z))[1:K + 1]
dUd, _ = dist_dual(U, p, K, [ThU, rand_mat(rng, K, 4), rand_mat(rng, K, 16)])
dUp, _ = dist_primal(U, p, K)
say("U: h_asc = %.6f   d_dual = %.6f   d_primal = %.6f   (%.0fs)" % (hU, dUd, dUp, time.time() - t0))

Phi0 = lambda zz: np.einsum('m,ij->mij', np.conj(zz), np.array([[1, 0], [0, 0]], dtype=complex))
X0 = Phi0(z)
h0, _ = hankel_norm_ascent(X0, q, K, [rand_vec(rng, K, 4), rand_vec(rng, K, 16)])
d0d, _ = dist_dual(X0, p, K, [rand_mat(rng, K, 4)])
d0p, _ = dist_primal(X0, p, K)
say("Phi0: h_asc = %.6f   d_dual = %.6f   d_primal = %.6f" % (h0, d0d, d0p))

# ------------------------------------------------------------------ X_r = V_{-r} Phi0 + eps V_r U
if __name__ != "__main__":
    runs = []
else:
    say("")
    say("%5s %5s %8s %6s %6s | %9s %9s %9s | %9s %9s | %9s %9s | %6s"
        % ("eps", "r", "s", "K", "M", "d_dual", "d_primal", "h_asc", "d_lim", "h_lim", "d_dual-h", "lim gap", "sec"))
    runs = [(1.0, r) for r in (0.5, 0.7, 0.8, 0.9, 0.95)] + [(2.0, 0.9)]
    if len(sys.argv) > 1:
        runs = [(float(sys.argv[1]), float(t)) for t in sys.argv[2:]]
for eps, r in runs:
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
    hX, _ = hankel_norm_ascent(X, q, K, hstarts, maxiter=3000)
    Th0 = np.zeros((K, 2, 2), complex)
    Th0[:, 0, 0] = grid_coefs(z * dphi_pow(-r, z, 1 / pp))[1:K + 1]
    WThU = grid_coefs(z[:, None, None] * W.Q_at(w) * dphi_pow(r, z, 1 / pp)[:, None, None])[1:K + 1]
    dstarts = [Th0 + t * WThU for t in (0.5, 1.0)] + [rand_mat(rng, K, K / 8)]
    dXd, _ = dist_dual(X, p, K, dstarts, maxiter=3000)
    dXp, _ = dist_primal(X, p, K, maxiter=3000)
    dl = (1 + eps ** p) ** (1 / p)
    hl = (1 + eps ** p * hU ** p) ** (1 / p)
    say("%5.2f %5.2f %8.5f %6d %6d | %9.6f %9.6f %9.6f | %9.6f %9.6f | %9.6f %9.6f | %6.0f"
        % (eps, r, 2 * r / (1 + r * r), K, M, dXd, dXp, hX, dl, hl, dXd - hX, dl - hl, time.time() - t0))
