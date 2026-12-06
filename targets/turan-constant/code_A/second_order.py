"""Check the predicted second-order expansion near the polynomial limit (evidence for TC3):
V(eps*mu; x0) = T_{n-1}(x0) - eps^2 * sigma^2/(2n(n+1)) * x0 (x0^2-1) U_{n-2}(x0) + o(eps^2),  sigma^2 = sum (mu_k - mean)^2.
"""
import numpy as np
from extremal import V, cheb


def U(m, x):
    # Chebyshev polynomial of the second kind, x > 1
    th = np.arccosh(x)
    return np.sinh((m + 1) * th) / np.sinh(th)


rng = np.random.default_rng(5)
for n in [2, 3, 4, 5]:
    for x0 in [1.5, 3.0]:
        mu = np.sort(rng.uniform(0, 1, n))
        s2 = np.sum((mu - mu.mean()) ** 2)
        pred = s2 / (2 * n * (n + 1)) * x0 * (x0 ** 2 - 1) * U(n - 2, x0)
        T = cheb(n - 1, x0)
        out = []
        for eps in [0.2, 0.1, 0.05]:
            vg, vl, _ = V(eps * mu, x0, M=1500, Mfine=30000)
            out.append(((T - vl) / eps ** 2, (T - vg) / eps ** 2))
        print(f"n={n} x0={x0} predicted coeff={pred:.6g} measured (T-V)/eps^2 [low,grid] for eps=.2,.1,.05:",
              ", ".join(f"[{a:.5g},{b:.5g}]" for a, b in out))
