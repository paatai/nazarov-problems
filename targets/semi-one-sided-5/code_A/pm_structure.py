# Curated by Paata Ivanisvili
# Point mass at 1: a_m = e_m(1) and rho_m = Re( (z e_m'(z))(1) / e_m(1) ) - kappa_{m-1}, kappa_{m-1} = sum_{j<m} |a_j|^2, along the mass M.
# Flow: d|a_m|^2/dM = 2|a_m|^2 (|a_m|^2 - 1 - 2 rho_m). (If |a_m| = 1 then rho_m >= 0 is needed for |a_m| <= 1.)
import numpy as np, sys
from termwise import flow
def data(M, K):
    N = K[-1]; mh = M * np.ones(N + 1, complex); from adversary import delta_np
    d = delta_np(mh, N); C = np.zeros((N + 1, len(K) + 1), complex); C[0, 0] = 1
    for j, k in enumerate(K): C[:k + 1, j + 1] = np.conj(d[k::-1])
    q, r = np.linalg.qr(C); s = np.diag(r); q = q * (s / np.abs(s))
    a = q.sum(0); th = (np.arange(N + 1)[:, None] * q).sum(0); kap = np.concatenate([[0], np.cumsum(np.abs(a) ** 2)[:-1]])
    return a, np.real(th / a) - kap, np.abs(a) ** 2 - 1 - 2 * (np.real(th / a) - kap)
for K in ([3], [2, 5], [1, 4, 9], [2, 3, 7], [6]):
    print("K =", K)
    for M in (0.0, 0.05, 0.2, 0.5, 1.0, 2.0, 3.0, 5.0, 8.0):
        a, rho, slope = data(M, K)
        print("  M=%.2f  |a| = %s  rho = %s  slope/(2|a|^2) = %s" % (M, np.round(np.abs(a), 4).tolist(), np.round(rho, 3).tolist(), np.round(slope, 3).tolist()))
