"""Section 9.1 of the paper (evidence only): the weirdness gap 1 - ||H_U|| of the BNP function U.

For B = [[alpha, beta], [conj(beta), 1 - alpha]], alpha = 1/2 + a cos(2 theta), beta = b e^{i theta}, U = conj(z) Q^{-1} A
(bnp_weird.BNPWeird).  Theorem 2.5: ||U(zeta)|| = 1, d_U = 1 and ||H_U|| < 1 for every p in [2, infinity).
Reported: the residuals of the two factorizations; the LOWER bound h_asc for ||H_U : H^q -> H^2_-|| from multi-start
ascent over vector polynomials of degree < K (best value and spread over the starts, for two values of K); for p = 4 also
the dual lower bound and the primal upper bound for d_U (exact value 1).
Run:  python3 weird_U.py > weird_U.txt      (single core, about one minute)
"""
import os
import time

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np

from bnp_weird import BNPWeird, grid_coefs, hankel_norm_ascent, dist_dual, dist_primal


def rand_vec(rng, K, scale):
    return (rng.standard_normal((K, 2)) + 1j * rng.standard_normal((K, 2))) * np.exp(-np.arange(K) / scale)[:, None]


t0 = time.time()
rng = np.random.default_rng(1)
M = 1024
z = np.exp(2j * np.pi * np.arange(M) / M)
print("alpha = 1/2 + a cos(2 theta), beta = b e^{i theta};  grid M = %d" % M)
print("%5s %5s | %9s %9s | %5s | %10s %10s %9s | %10s %9s" % ("a", "b", "|U*U-I|", "|AU*-zQ|", "p", "h_asc(96)",
                                                              "h_asc(192)", "spread", "1-h_asc", "min eig B"))
for a, b in ((0.3, 0.38), (0.3, 0.3), (0.2, 0.2)):
    W = BNPWeird(a, b, N=400)
    U = W.U_at(z)
    Uh = U.conj().transpose(0, 2, 1)
    e1 = np.abs(Uh @ U - np.eye(2)).max()
    e2 = np.abs(W.A_at(z) @ Uh - z[:, None, None] * W.Q_at(z)).max()
    mineig = np.linalg.eigvalsh(W.B_at(z)).min()
    for p in (2.5, 3.0, 4.0, 6.0, 8.0):
        q = 2 * p / (p - 2)
        res = {}
        for K in (96, 192):
            starts = [rand_vec(rng, K, s) for s in (2, 4, 4, 8, 8, 16, 16, 32)]
            best, _, vals = hankel_norm_ascent(U, q, K, starts)
            res[K] = (best, vals)
        spread = res[192][0] - np.sort(res[192][1])[-4]
        print("%5.2f %5.2f | %9.1e %9.1e | %5.1f | %10.6f %10.6f %9.1e | %10.6f %9.4f"
              % (a, b, e1, e2, p, res[96][0], res[192][0], spread, 1 - res[192][0], mineig), flush=True)

W = BNPWeird(0.3, 0.38, N=400)
U = W.U_at(z)
K = 96
p = 4.0
ThU = grid_coefs(z[:, None, None] * W.Q_at(z))[1:K + 1]
dd = dist_dual(U, p, K, [ThU])
dp = dist_primal(U, p, K)
print("")
print("p = 4, (a, b) = (0.3, 0.38):  d_dual = %.6f <= d_U = 1 <= d_primal = %.6f" % (dd, dp))
print("spread = best value minus the 4th best of the 8 starts at K = 192 (0 means at least 4 starts agree)")
print("total time %.0f s" % (time.time() - t0))
