"""How does degree-order Gram-Schmidt of the remainders r_0..r_{n-1} (two clusters, W_3) distribute the bad spectral
subspace R_b = span{rho_j : s_j < tau}?  GS computed in flint ball arithmetic (coefficients in the U_k basis, k >= n),
R_b from a double SVD (reliable when s_min >> 1e-16).  Prints for each GS function g_m: |P_b g_m|^2 and sup_I |g_m|.
Evidence only.  Usage: python3 gs_badmass.py n r prec"""
import sys, os
import numpy as np
import flint
from flint import acb, arb, acb_mat
from bad_subspace_svd import build_Xb, U_table

n = int(sys.argv[1]); r = float(sys.argv[2]); prec = int(sys.argv[3]); D = r * n
flint.ctx.prec = prec
Lam = arb(3) * arb(D) / 2
Xb_d, Xt_d, K = build_Xb(n, D)
Jmax = K + 2 * n + 4
J = [Lam.bessel_j(nu) for nu in range(Jmax)]
ip = [acb(1), acb(0, 1), acb(-1), acb(0, -1)]
def c(m):
    a = abs(m)
    v = J[a] if (m >= 0 or a % 2 == 0) else -J[a]
    return ip[m % 4] * v
Xb = acb_mat([[c(k - l) - c(k + l + 2) for l in range(n)] for k in range(n, K)])
G = Xb.conjugate().transpose() * Xb          # G[l',l] = <r_l, r_l'>
# Cholesky G = Lc Lc^*  (G[a][b] = <r_b, r_a>)
Lc = [[acb(0)] * n for _ in range(n)]
for j in range(n):
    s = G[j, j]
    for p in range(j):
        s -= Lc[j][p] * Lc[j][p].conjugate()
    d = s.real.sqrt(); Lc[j][j] = acb(d)
    for i in range(j + 1, n):
        s = G[i, j]
        for p in range(j):
            s -= Lc[i][p] * Lc[j][p].conjugate()
        Lc[i][j] = s / d
Linv = acb_mat(Lc).inv()
A = acb_mat([[Linv[m, j].conjugate() for j in range(n)] for m in range(n)])   # g_m = sum_j A[m,j] r_j
Cg = Xb * A.transpose()                                                        # column m = U-coeffs of g_m
Cgd = np.array([[complex(Cg[i, m].real.mid()) + 1j * complex(Cg[i, m].imag.mid()).real for m in range(n)]
                for i in range(K - n)])
rad = max(float(abs(Cg[i, m]).rad()) for i in range(0, K - n, 7) for m in range(n))
Usv, s, Vh = np.linalg.svd(Xb_d, full_matrices=False)
tau = 0.5
Ub = Usv[:, s < tau]
badmass = (np.abs(Ub.conj().T @ Cgd) ** 2).sum(axis=0)
t = np.linspace(-1 / 3, 1 / 3, 241)
T = U_table(K, t)[n:K]
vals = np.abs(Cgd.T @ T)
supI = vals.max(axis=1)
norms = np.sqrt((np.abs(Cgd) ** 2).sum(axis=0))
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gs_badmass.txt")
with open(path, "a") as f:
    def say(x):
        print(x, flush=True); f.write(x + "\n")
    say(f"# n={n} D/n={r} prec={prec} ball radius {rad:.1e}; nbad={Ub.shape[1]}; max|norm-1|={np.abs(norms-1).max():.1e}")
    say("# m: |P_b g_m|^2 (bad mass), sup_I|g_m|")
    say(" ".join(f"{m}:{badmass[m]:.2f}/{supI[m]:.2f}" for m in range(n)))
    say(f"# total bad mass {badmass.sum():.3f} (= nbad); max sup_I {supI.max():.3f}; "
        f"#m with bad mass > 0.5: {(badmass > 0.5).sum()}")
