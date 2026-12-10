"""Leading-order (near the cube) mechanism behind Lemma F3 (illustration; the proof is the exact certificate).

Weights: a, w, kappa ~ eps; z, d ~ eps^2.  Lowest-weight parts of K_i (weight 1), L_ij (weight 2), D*_i (weight 2):
  K_i^0 :  kappa_i = a_j + a_k + 4 w^j_k + 4 w^k_j
  L_ij^0:  kappa_i w^i_j = d_k + 4 w^j_i w^k_j + 4 z_j
  D_i^0 :  8 a_i kappa_i + 32 a_i (w^j_i + w^k_i) + 64 (w^k_i w^i_j + w^j_i w^i_k + w^k_i w^j_i) = 16 d_i + 64 z_i
Then sum_i D_i^0 - 8 sum_{i != j} L_ij^0 (as LHS - RHS), after substituting K_i^0, is a polynomial with positive coefficients.
"""
import sympy as sp
from system import a, w, z, d, k, PAIRS, jk, other
from lp_basis import basis_eqs

eps = sp.Symbol('eps')
wt = {}
for i in (1, 2, 3):
    wt[a[i]] = a[i] * eps; wt[k[i]] = k[i] * eps; wt[z[i]] = z[i] * eps**2; wt[d[i]] = d[i] * eps**2
for p in PAIRS:
    wt[w[p]] = w[p] * eps
B = basis_eqs()


def lowest(expr):
    e = sp.expand(expr.subs(wt, simultaneous=True))
    P = sp.Poly(e, eps)
    m = min(mm[0] for mm in P.monoms())
    return m, sp.expand(P.coeff_monomial(eps**m))


for name in ('K1', 'L12', 'Dst1'):
    m, e = lowest(B[name])
    print(f'{name}: lowest weight {m}:  {e}')
K0 = {}
for i in (1, 2, 3):
    j, kk = jk(i)
    K0[k[i]] = a[j] + a[kk] + 4 * w[(j, kk)] + 4 * w[(kk, j)]
    assert sp.expand(lowest(B[f'K{i}'])[1] - 16 * (k[i] - K0[k[i]])) == 0
S = sum(lowest(B[f'Dst{i}'])[1] for i in (1, 2, 3)) - 8 * sum(lowest(B[f'L{i}{j}'])[1] for (i, j) in PAIRS)
S = sp.expand(S.subs(K0, simultaneous=True))
P = sp.Poly(S, *([a[i] for i in (1, 2, 3)] + [w[p] for p in PAIRS] + [z[i] for i in (1, 2, 3)] + [d[i] for i in (1, 2, 3)]))
print('sum D*^0 - 8 sum L^0 with kappa = K^0:', sp.factor(S))
print('number of terms:', len(P.coeffs()), ' min coefficient:', min(P.coeffs()), ' all >= 0:', min(P.coeffs()) >= 0)
