"""Evidence only: the Gram matrix used in h5_check.py (G[k,j] = <f_j, f_k>_w, built from the Bessel identity) agrees with
direct quadrature, and u_j = sum_k (G^{-1/2})_{kj} f_k is orthonormal in L^2(w) (checked by quadrature)."""
import numpy as np
from scipy.special import eval_chebyu
from numpy.polynomial.legendre import leggauss
from h5_check import I_bessel

xb, wb = leggauss(6000)
beta = (xb + 1) * np.pi / 2
tq = np.cos(beta)
xq = (3 * tq + 1) / 2
wq = wb * np.pi / 2 * np.sin(beta) * 1.5 * (4 / (3 * np.pi)) * np.sin(beta)
for n, K, g in [(2, 3, 8.0), (3, 4, 12.0), (1, 6, 2.5)]:
    etas = g * np.arange(K) + 0.37
    idx = [(i, k) for i in range(K) for k in range(n)]
    fq = np.array([np.exp(1j * etas[i] * xq) * eval_chebyu(k, tq) for (i, k) in idx])
    Gq = (fq.conj() * wq) @ fq.T            # Gq[k,j] = sum f_j conj(f_k) w = <f_j, f_k>
    G = np.eye(len(idx), dtype=complex)
    for a_, (i, k) in enumerate(idx):
        for b_, (ip, l) in enumerate(idx):
            if ip != i:
                D = etas[ip] - etas[i]
                G[a_, b_] = np.exp(1j * D / 2) * 2 / np.pi * I_bessel(k, l, 1.5 * D)
    ev, V = np.linalg.eigh(G)
    A = V @ np.diag(ev ** -0.5) @ V.conj().T
    uq = A.T @ fq
    O = (uq * wq) @ uq.conj().T
    print(f"n={n} K={K} g={g}: max|G_bessel - G_quad| = {np.max(np.abs(G - Gq)):.2e}, "
          f"max|<u_j,u_l> - delta| = {np.max(np.abs(O - np.eye(len(idx)))):.2e}")
