# Curated by Paata Ivanisvili
# Checks for NOTE_weaker_bound.md:
# (1) d log cost^2 / dl = 2 (NC - beta) for mu = l chi_E dm (finite differences, 300-bit balls);
# (2) the abstract example for the removal lemma: C_0 = 1, C_1 = z + t, C_2 = z^2 + t z - 1: both ratios R_1, R_2 >= t^2 with |C_k|^2 <= 2t^2 + 2;
#     and the identity R_k = (B[K-1]^{-1})_{k-1,k-1} / (B[K]^{-1})_{kk} for a random measure and head;
# (3) sum_{j<=n} log(1+M/j) <= (n + M) log 2;
# (4) constant-mass path mu_r = P_r * mu: log cost_mu(K)^2 = 2 int_0^1 f(mu_r) dr / r, f = sum q |v^(q)|^2 / |v|^2 (mean frequency of the minimizer);
# (5) K = {1..n}, mu with mass M/n at each n-th root of unity: R_n = 1 + 4M^2, R_k = 1 for k < n (so removing the largest element is no good);
# (6) one atom: cost^2 = max |c_0|^2 over F = c_0 + sum_{k in K} c_k L_k (Laguerre polynomials) with int_a^inf |F(s)|^2 e^{-(s-a)} ds <= 1, a = 2M;
# (7) R_k = 1 + cost(K)^2 |e_k(0)|^2, e_k in V_K the unit vector orthogonal to C_j, j in K minus k.
import math
import numpy as np
from nonconc import minimizer_arcs_hp
from adversary import delta_np, mu_hat

arcs = [(0.13, 0.04), (0.41, 0.05), (0.77, 0.01)]; K = [2, 3, 7, 11]; beta = sum(L for _, L in arcs); l, h = 9.0, 1e-3
n2, nc = minimizer_arcs_hp(arcs, l, K); a = minimizer_arcs_hp(arcs, l + h, K)[0]; b = minimizer_arcs_hp(arcs, l - h, K)[0]
fd = (math.log(a) - math.log(b)) / (2 * h); print("(1) finite difference %.8f, formula 2(NC - beta) = %.8f" % (fd, 2 * (nc - beta))); assert abs(fd - 2 * (nc - beta)) < 1e-5

def cost2(cols):                                 # 1 / dist(C_0, span of the others)^2
    A = np.array(cols[1:], complex).T; q, _ = np.linalg.qr(A); e = np.array(cols[0], complex); r = e - q @ (q.conj().T @ e); return 1 / float((abs(r) ** 2).sum())
for t in (3.0, 10.0, 100.0):
    C0, C1, C2 = [1, 0, 0], [t, 1, 0], [-1, t, 1]; c = cost2([C0, C1, C2]); R1, R2 = c / cost2([C0, C2]), c / cost2([C0, C1])
    print("(2) t = %g: cost^2 = %.6g, R_1 = %.6g (formula (1+t^2)^2 = %.6g), R_2 = %.6g (formula t^2 + 2 = %.6g)" % (t, c, R1, (1 + t * t) ** 2, R2, t * t + 2))
    assert abs(R1 / (1 + t * t) ** 2 - 1) < 1e-6 and abs(R2 / (t * t + 2) - 1) < 1e-6
rng = np.random.default_rng(5); w = rng.dirichlet(np.ones(4)); x = rng.uniform(0, 1, 4); M = 2.7; K = [1, 4, 6, 9]; d = delta_np(M * mu_hat(w, x, 9), 9)
B = lambda J: np.array([[sum(d[j - i] * np.conj(d[k - i]) for i in range(min(j, k) + 1)) for k in J] for j in J])
BK, BK1 = np.linalg.inv(B(K)), np.linalg.inv(B([k - 1 for k in K])); cst = lambda J: (np.linalg.det(B(J)) / np.linalg.det(B([k - 1 for k in J]))).real
for i, k in enumerate(K):
    R = cst(K) / cst([j for j in K if j != k]); f = (BK1[i, i] / BK[i, i]).real; print("    k = %d: R_k = %.10f, identity %.10f" % (k, R, f)); assert abs(R / f - 1) < 1e-8
for n in (1, 5, 50, 500):
    for M in (0.01, 1, 10, 1000): assert sum(math.log(1 + M / j) for j in range(1, n + 1)) <= (n + M) * math.log(2)
print("(3) ok")
from s_up_climb import resid
w = np.array([0.5, 0.3, 0.2]); x = np.array([0.1, 0.37, 0.81]); M = 3.0; K = [2, 5, 6, 11]; N = 11; mh = M * mu_hat(w, x, N)
def fr(r):                                       # mean frequency of the minimizer for mu_r and log cost_{mu_r}(K)^2
    d = delta_np(mh * r ** np.arange(N + 1), N); v = resid(d, K); a = np.abs(v) ** 2; return float((np.arange(N + 1) * a).sum() / a.sum()), -math.log(float(a.sum()))
t, wt = np.polynomial.legendre.leggauss(80); r = (t + 1) / 2; I = 2 * sum(0.5 * wi * fr(ri)[0] / ri for ri, wi in zip(r, wt)); L = fr(1.0)[1]
print("(4) log cost^2 = %.10f, 2 int f dr/r = %.10f" % (L, I)); assert abs(L - I) < 1e-8
n = 5; M = 4.0; d = delta_np(M * np.array([1.0 if q % n == 0 else 0.0 for q in range(n + 1)], complex), n); K = list(range(1, n + 1))
cc = lambda J: 1 / float((np.abs(resid(d, J)) ** 2).sum()); Rs = [cc(K) / cc([j for j in K if j != k]) for k in K]
print("(5) n = 5, M = 4: R_k = %s, 1 + 4M^2 = %g" % ([round(v, 8) for v in Rs], 1 + 4 * M * M)); assert max(abs(v - 1) for v in Rs[:-1]) < 1e-9 and abs(Rs[-1] - 65) < 1e-8
from numpy.polynomial.laguerre import laggauss, lagval
a, K = 3.4, [2, 3, 7, 10]; u, wu = laggauss(24); J = [0] + K                    # one atom of mass M = a/2 at 1: cost^2 = max |c_0|^2 over
V = np.array([lagval(a + u, [0] * j + [1]) for j in J]); G = (V * wu) @ V.T      # F = c_0 + sum_K c_k L_k with int_a^inf |F|^2 e^{-(s-a)} ds <= 1
c2L = np.linalg.inv(G)[0, 0]; d = delta_np(a / 2 * mu_hat(np.ones(1), np.zeros(1), K[-1]), K[-1]); c2 = cc(K)
w = np.array([0.4, 0.35, 0.25]); x = np.array([0.05, 0.3, 0.62]); K = [1, 3, 4, 8]; d = delta_np(2.2 * mu_hat(w, x, 8), 8); err = 0.0
for k in K:                                      # (7) R_k = 1 + cost^2 |e_k(0)|^2, e_k in V_K the unit vector orthogonal to C_j, j in K minus k
    A = np.zeros((9, 4), complex)
    for i, j in enumerate([j for j in K if j != k] + [k]): A[:j + 1, i] = np.conj(d[j::-1])
    e = np.linalg.qr(A)[0][:, -1]; R = cc(K) / cc([j for j in K if j != k]); err = max(err, abs(1 + cc(K) * abs(e[0]) ** 2 - R) / R)
print("(7) dual vector form of R_k, K = %s: largest relative error %.1e" % (K, err)); assert err < 1e-10
a, K = 3.4, [2, 3, 7, 10]; d = delta_np(a / 2 * mu_hat(np.ones(1), np.zeros(1), K[-1]), K[-1]); c2 = cc(K)
print("(6) one atom, a = 2M = %g, K = %s: cost^2 = %.10f, Laguerre form %.10f" % (a, K, c2, c2L)); assert abs(c2 / c2L - 1) < 1e-8
print("all checks passed")
