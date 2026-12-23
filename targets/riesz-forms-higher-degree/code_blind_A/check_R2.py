# Curated by Paata Ivanisvili
# Evidence only. (1) The constant c_j = int_{|y|<1} |P y|^{-delta} dy, P = orthogonal projection of R^d to dimension q = d-j+1:
#     c_j = pi^{d/2} Gamma((q-delta)/2) / (Gamma(q/2) Gamma(s/2+1)).
# (2) Positive definiteness of det(I - t X^T X)^{-delta/2}, X = U_a^T U_b, on random m-planes in R^n: smallest eigenvalue of Gram matrices.
#     Expected: >= 0 for delta >= m-1 and for integers delta; negative for some non-integers delta < m-1.
# (4) The case k = 4, d = 3, 0 < delta < 1 (n = 4, m = 2, t = 1): the multiplier int_{-1}^1 P_2 g of Section 3.7 is negative.
# (3) The expansion used for m = 2: coefficient of t^j is sum_i c_{j,i} (x1 x2)^i h_{j-2i}, h_l = coefficient for the exponent 1/2, c_{j,i} >= 0 for a >= 1/2.
import numpy as np
from math import gamma, pi
from scipy.integrate import quad
from scipy.special import poch, gammaln, eval_gegenbauer, eval_legendre
print('Curated by Paata Ivanisvili')
rng = np.random.default_rng(0)
print('(1) constants: quadrature against formula')
for d, s, j in [(3, 1.5, 1), (3, 1.5, 2), (5, 3.3, 3), (6, 3.7, 4), (7, 4.2, 5)]:
    q = d - j + 1; de = d - s; e = d - q
    om = pi ** (e / 2) / gamma(e / 2 + 1); sg = 2 * pi ** (q / 2) / gamma(q / 2)
    v = quad(lambda r: sg * om * r ** (q - 1 - de) * (1 - r * r) ** (e / 2), 0, 1, limit=400)[0]
    print('   d=%d s=%.1f j=%d  %.8f  %.8f' % (d, s, j, v, pi ** (d / 2) * gamma((q - de) / 2) / (gamma(q / 2) * gamma(s / 2 + 1))))
print('(2) smallest eigenvalue / largest eigenvalue of the Gram matrix, 260 random m-planes in R^n (partly near a common plane), t=0.98')
def planes(m, n, N):
    G = rng.normal(size=(N, n, m)); G[N // 2:] = np.eye(n)[:, :m] + 0.5 * G[N // 2:]
    return np.array([np.linalg.qr(g)[0] for g in G])
for m, n, ds in [(1, 4, (0.3, 1.7)), (2, 5, (0.3, 0.7, 1.0, 1.3, 2.6)), (3, 6, (0.5, 1.0, 1.5, 2.0, 2.4, 3.5))]:
    U = planes(m, n, 260)
    X = np.einsum('aki,bkj->abij', U, U)
    D = np.linalg.det(np.eye(m) - 0.98 * np.einsum('abki,abkj->abij', X, X))
    for de in ds:
        ev = np.linalg.eigvalsh(D ** (-de / 2)); print('   m=%d n=%d delta=%.1f  %.2e   (delta >= m-1 or integer: %s)' % (m, n, de, ev[0] / ev[-1], de >= m - 1 or de == int(de)))
print('(3) connection coefficients for m = 2')
def c(j, i, a): return (2 * (j - 2 * i) + 1) * poch(a, j - i) * poch(a - .5, i) / (poch(1.5, j - i) * gamma(i + 1))
w = 0
for a in (0.5, 0.8, 1.7):
    for j in range(9):
        for z in (0.3, 1.0, 1.9):
            w = max(w, abs(eval_gegenbauer(j, a, z) - sum(c(j, i, a) * eval_legendre(j - 2 * i, z) for i in range(j // 2 + 1))) / (1 + abs(eval_gegenbauer(j, a, z))))
print('   largest relative error of C_j^(a) = sum c_{j,i} P_{j-2i}: %.1e;  min coefficient for a=0.8: %.2e' % (w, min(c(j, i, .8) for j in range(9) for i in range(j // 2 + 1))))
print('(4) k = 4, d = 3: (1-delta) * int_{-1}^1 P_2(y) g(y) dy, g(y) = int_{-1}^1 |x-y|^{-delta} dx; quadrature against Gegenbauer closed form')
for de in (0.1, 0.3, 0.5, 0.7, 0.9):
    v = quad(lambda y: (3 * y * y - 1) / 2 * ((1 + y) ** (1 - de) + (1 - y) ** (1 - de)), -1, 1, limit=400)[0]
    b = 1 - de                       # 2 int_0^2 P_2(u-1) u^b du = 2^{b+1} * 2 (1/(b+1)) * b(b-1)/((b+2)(b+3))
    w = 2 ** (b + 2) / (b + 1) * b * (b - 1) / ((b + 2) * (b + 3))
    print('   delta=%.1f  %.8f  %.8f' % (de, v, w))
