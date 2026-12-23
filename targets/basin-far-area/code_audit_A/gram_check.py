# Curated by Paata Ivanisvili
# Test (evidence only) of the covariance estimate in the proof of Lemma 3 of constructor_A.md.
# e_l^y(z): |e_l^y|_flat(y+zeta) = |zeta|^l e^{-|zeta|^2/2}/sqrt(l!). Overlaps for l,l' <= b^2, |y_i-y_j| = rho:
# <e_l^{0},e_{l'}^{rho}> is a matrix element of the Weyl operator; closed formula with Laguerre polynomials.
import numpy as np
from math import lgamma, exp, log, sqrt, pi
from scipy.special import eval_genlaguerre
def overlap(l, m, rho):
    # |<l| D(rho) |m>| for the Bargmann-Fock space with weight e^{-|z|^2}: x = rho^2
    if l < m: l, m = m, l
    x = rho * rho
    return exp(0.5 * (lgamma(m + 1) - lgamma(l + 1)) + (l - m) * log(rho) - x / 2) * abs(eval_genlaguerre(m, l - m, x))
# numerical confirmation of the formula by quadrature, one case
def quad(l, m, rho, L=9, n=900):
    s = np.linspace(-L, L + rho, n); X, Y = np.meshgrid(s, s); z = X + 1j * Y; h = s[1] - s[0]
    f = z ** l / np.exp(lgamma(l + 1) / 2); g = (z - rho) ** m * np.exp(z * rho - rho ** 2 / 2) / np.exp(lgamma(m + 1) / 2)
    return abs(np.sum(f * np.conj(g) * np.exp(-abs(z) ** 2)) * h * h / pi)
print('formula against quadrature: %.6e %.6e' % (overlap(3, 2, 2.0), quad(3, 2, 2.0)))
print('  b^2   K   max overlap   bound 8exp(-rho^2/16)   row sum (all neighbours)   bound 16(b^2+1) sum exp(-K^2 b^2 j^2/16)')
for b2 in (1, 2, 4, 9, 16, 25):
    b = sqrt(b2)
    for K in (8, 10, 12):
        L = int(b2) + 1
        mx = max(overlap(l, m, K * b) for l in range(L) for m in range(L))
        row = max(2 * sum(sum(overlap(l, m, K * b * j) for m in range(L)) for j in range(1, 4)) for l in range(L))
        bd = 16 * (b2 + 1) * sum(exp(-K * K * b2 * j * j / 16) for j in range(1, 6))
        print('%5d %4d   %.3e   %.3e               %.3e                  %.3e' % (b2, K, mx, 8 * exp(-K * K * b2 / 16), row, bd))
