# Curated by Paata Ivanisvili
"""
Exact checks (python-flint rationals) of the auxiliary statements of PROOF_n3_n4.md, Part 2 (n = 4); the program stops with an error if one of them fails.
 (1) marginal comparison (G6): H/L <= sqrt(I2(k)/J2(k)) < 1.412 for all k in [0,1]      (a polynomial of degree 9 in k is positive)
 (2) local theorem of Section 2.5: Gam + H^2 J K_1^2/(4 l) < A_0 for L = .991, H = 1.019, and K_1 < 14.506
 (3) L >= .9954 in the normalization c = 1 gives .991 < rho', h' < 1.019 (G7)
Usage: python3 lemmas4.py
"""
from flint import fmpq, fmpq_poly
from math import comb
n, m = 4, 3
k = fmpq_poly([0, 1])
I0 = sum((comb(m, i) * (-k) ** i / (i + 1) for i in range(m + 1)), fmpq_poly([0])); I2 = sum((comb(m, i) * (-k) ** i / (i + 3) for i in range(m + 1)), fmpq_poly([0]))
b = (n * I0 - 1) / m
J2 = b ** 3 / 3 + (1 - b) * (b * b / n + 2 * b * (1 - b) / (n * (n + 1)) + 2 * (1 - b) * (1 - b) / (n * (n + 1) * (n + 2)))
def bern_pos(p, lo, hi, depth=0):
    """p>0 on [lo,hi] by Bernstein coefficients with bisection"""
    N = p.degree(); sh = p(fmpq_poly([lo, hi - lo])); c = [sh[i] for i in range(N + 1)]
    if all(sum((c[l] * fmpq(comb(i, l), comb(N, l)) for l in range(i + 1)), fmpq(0)) > 0 for i in range(N + 1)): return True
    if depth > 16: return False
    mi = (lo + hi) / 2; return bern_pos(p, lo, mi, depth + 1) and bern_pos(p, mi, hi, depth + 1)
f = lambda q: float(q.p) / float(q.q)
c1 = bern_pos(fmpq(1412, 1000) ** 2 * J2 - I2, fmpq(0), fmpq(1)); print('(1) H/L < 1.412 for all k in [0,1] (degree %d): %s' % (J2.degree(), c1))
L, H = fmpq(991, 1000), fmpq(1019, 1000); D = lambda v: 1 / (v + v ** 2 + v ** 3)
A0 = D(H); PL = -((1 / L - 1) - (1 - L * L) / 2)                 # P(L) = int_1^L (1-u^3)/u^2 du
J = -PL / (1 - L ** 3); ell = (D(L) - A0) / J; K1 = 9 * H ** 8 * (1 + 3 * H / L) * D(L)
Vmax = (1 - L ** 3) * (H ** 3 - 1); Gam = fmpq(1, 7) + (fmpq(1, 3) - fmpq(1, 7)) * fmpq(9, 4) * Vmax
lhs = Gam + H * H * J * K1 * K1 / (4 * ell); c2 = J > 0 and ell > 0 and lhs < A0 and K1 < fmpq(14506, 1000)
print('(2) K_1 = %.4f, Gam = %.6f, Gam + H^2 J K_1^2/(4 l) = %.6f < A_0 = %.6f : %s' % (f(K1), f(Gam), f(lhs), f(A0), c2))
L0 = fmpq(9954, 10000); c3 = 1 / L0 ** 4 < H and L < L0; print('(3) .9954^-4 = %.6f < 1.019 : %s' % (f(1 / L0 ** 4), c3))
assert c1 and c2 and c3, 'a statement used in the proof failed'
