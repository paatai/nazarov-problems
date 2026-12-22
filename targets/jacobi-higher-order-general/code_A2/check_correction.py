# Curated by Paata Ivanisvili
# Check (evidence only) of the quadratic correction B in Theorem D: for waves of amplitude eps and length 1/eps at the
# zeros of multiplicity 4, H_A(x) is of order eps^3 without the correction and of order eps^5 with it.
import numpy as np
from numpy.polynomial import polynomial as P
exec(open("check_circle.py").read().split("# ---- (2)")[1].split("def Gamma")[0])
bump = lambda t: np.where(np.abs(t) < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - np.minimum(t ** 2, 1 - 1e-12))), 0.0)
def test(x0s, zetas, A):
    th = [np.arccos(x / 2) for x in x0s]
    for eps in (0.08, 0.04, 0.02, 0.01):
        L = int(2 / eps) + 2; L += L % 2; j = np.arange(-L, L); chi = bump(eps * j)
        xi = {}
        for t, z in zip(th, zetas):
            xi[t] = eps * z * chi * np.exp(1j * t * j); xi[-t] = np.conj(xi[t])
        lin = sum(xi.values()).real
        cc = sum(xi[w] / np.tan(w / 2) for w in xi); tt = sum(xi[w] * np.tan(w / 2) for w in xi)
        B = ((cc ** 2 + (-1.0) ** j * tt ** 2) / 8).real
        h0, h1 = H_A(lin, A, pad=len(A) + 4), H_A(lin + B, A, pad=len(A) + 4)
        print(f"  eps={eps}: H/eps^3 without B {h0 / eps ** 3:.5f};   H/eps^5 with B {h1 / eps ** 5:.5f}")
print("A = (x-1.1)^4"); test([1.1], [0.9 + 0.3j], P.polypow([-1.1, 1], 4))
print("A = (x-1.1)^4 (x+0.5)^4"); test([1.1, -0.5], [0.8 + 0.3j, 0.6 - 0.5j], P.polymul(P.polypow([-1.1, 1], 4), P.polypow([0.5, 1], 4)))
print("A = x^4"); test([0.0], [0.7 + 0.6j], P.polypow([0, 1], 4))
