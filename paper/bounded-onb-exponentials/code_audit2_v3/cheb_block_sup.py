"""Audit 2 (v3): supremum on I of the Chebyshev block U_k o t_L, k < n, for the n of fixed_m_scan.py (L = 1.24),
on the grid that fixed_m_scan.py uses and on a fine grid; the resulting good-pair constant
max{b_L^(1/2), max(cheb_sup, sup2) (m_L M_L)^(1/4)} with sup2 = 1.686 (the largest V-block value in fixed_m_scan)."""
import numpy as np
L = 1.24
bL = (1 - 1 / L**2) ** -0.5
mM4 = 0.8885793227
out = open(__file__.replace(".py", ".txt"), "w")
def say(s):
    print(s); out.write(s + "\n")
say(f"b_L = {bL:.7f}; b_L (mM)^(1/4) = {bL * mM4:.6f}")
for n in [32, 128, 512, 1024, 2048]:
    for ngrid in [1201, 20001, 400001]:
        t = np.linspace(-1 / L, 1 / L, ngrid)
        phi = np.arccos(t); sp = np.sin(phi)
        best = 0.0
        for k in range(n):
            v = np.abs(np.sin((k + 1) * phi) / sp).max()
            best = max(best, v)
        C = max(bL ** 0.5, max(best, 1.686) * mM4)
        say(f"n={n:5d} ngrid={ngrid:7d}  sup_I |U_k o t|, k<n: {best:.6f}   good-pair constant with sup2=1.686: {C:.5f}")
out.close()
