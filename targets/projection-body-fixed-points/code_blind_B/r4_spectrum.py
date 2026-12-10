"""R4 (alternative argument): the linearisation of (E) at psi = 1 is phi -> 2V[phi](1-t) - phi(t).
Check that the zonal harmonics phi_k(t) = P_k(sqrt t) (k even) satisfy 2V[phi_k](1-t) = l_k phi_k(t) with
l_0 = 2 and l_{2m} = (-1)^m 2 binom(2m,m)/4^m (m >= 1), so |l_k - 1| >= 1/4 for all even k (minimum at k = 4).
Also recompute l_k = -(k-1)(k+2) int_{-1}^1 |t| P_k(t) dt from the cosine-transform multipliers."""
import numpy as np
from math import comb
from scipy.special import eval_legendre
from scipy.integrate import quad
from revzon import V_of

t = np.linspace(0, 1, 9)
print(" k   l_k(formula)   l_k(multiplier)   max|2V[phi_k](1-t) - l_k phi_k(t)|   |l_k - 1|")
for k in range(0, 21, 2):
    m = k // 2
    lk = 2.0 if k == 0 else (-1) ** m * 2 * comb(2 * m, m) / 4 ** m
    mult = -(k - 1) * (k + 2) * 2 * quad(lambda x: x * eval_legendre(k, x), 0, 1, limit=200)[0]
    phi = lambda x, k=k: eval_legendre(k, np.sqrt(np.clip(x, 0, 1)))
    err = np.max(np.abs(2 * V_of(phi, 1 - t) - lk * phi(t)))
    print(f"{k:2d}   {lk: .10f}   {mult: .10f}      {err:.2e}                          {abs(lk-1):.6f}")
