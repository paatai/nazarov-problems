# Curated by Paata Ivanisvili
"""(A) S1-S2 (sign coefficients) factorised in n=d-1.   (B) first order formulas on [z0,1]:
      (T_+-T_-)/(1-z) = -2 delta,   log(k_+/k_-) = 4 nu sqrt(z) [(1-z) abar' + delta],   p = abar     (errors O(eps^2))."""
import sympy as sp, numpy as np
from numpy.polynomial import polynomial as Po
from bodies import Body, poly_a
from t4_adapted import symbol
n = sp.symbols('n', positive=True)
r = [None] + [sp.prod([(n + 2 * j) / sp.Integer(2 * j + 1) for j in range(k)]) - 1 for k in range(1, 5)]      # 1/c_k - 1, c_k=(1/2)_k/(n/2)_k, n=d-1
S1 = 1 / r[1] - 4 / r[2] + 3 / r[3]; S2 = 2 / r[2] - 6 / r[3] + 4 / r[4]
print("(A) S1-S2 =", sp.factor(sp.together(S1 - S2))); print("    S1    =", sp.factor(sp.together(S1))); print("    S2    =", sp.factor(sp.together(S2)))
for d, z0, P, Q in ((3, .8, 1, -1.3), (5, .8, -1, -.2), (6, .8, -1, .3), (8, .8, -1, .3)):
    for eps in (.2, .1, .05):
        a, al, ab, dl = poly_a(d, z0, P, Q, eps); K = Body(d, a, t0=.5); z = np.array([.6, .75, .8, .9, .97]); nu = K.nu
        S = symbol(K, z); L = np.log(S[1][1] / S[-1][1]); L0 = 4 * nu * np.sqrt(z) * ((1 - z) * Po.polyval(z, Po.polyder(ab)) + Po.polyval(z, dl))
        gap = (S[1][0] - S[-1][0]) / (1 - z); J, p = K.maxJ(z, nq=120)
        print("(B) d=%d eps=%.2f: max err/eps^2: gap %.3f, log ratio %.3f, p %.3f   (sizes/eps %.3f %.3f)" % (d, eps, np.max(np.abs(gap + 2 * Po.polyval(z, dl))) / eps ** 2, np.max(np.abs(L - L0)) / eps ** 2, np.max(np.abs(p - Po.polyval(z, ab))) / eps ** 2, np.max(np.abs(gap)) / eps, np.max(np.abs(L0)) / eps), flush=True)
