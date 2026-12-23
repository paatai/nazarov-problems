# Curated by Paata Ivanisvili
"""Corollary 5(c), numerical plausibility only: on the hyperbola z(s)=(e^{i xi}s+e^{-i xi}/s)/2, xi=pi*a/b, take random
polynomials p of degree q that are real on it (combinations of Chebyshev polynomials T_n, n a multiple of n0) and count
the largest number of real solutions s of p(z(s))=t over many t.  A full preimage on the hyperbola needs q solutions."""
import numpy as np

rng = np.random.default_rng(3)
for a, b in ((1, 4), (1, 3), (1, 6), (1, 8), (3, 8), (1, 5), (2, 5), (1, 10)):
    xi = np.pi * a / b
    n0 = b if b % 2 else b // 2
    best = []
    for k in (1, 2, 3):
        q = k * n0
        top = 0
        for _ in range(300):
            c = rng.normal(size=k + 1)                             # F1(y) = c0 + sum c_j (y^j + sig^j y^-j)
            sig = np.real(np.exp(-2j * n0 * xi))
            co = np.zeros(2 * k + 1); co[k] = c[0]
            for j in range(1, k + 1):
                co[k + j] += c[j]; co[k - j] += c[j] * np.round(sig) ** j
            y = np.exp(rng.normal(size=6)) * rng.choice([-1, 1], 6)
            for t in [np.polyval(co[::-1], v) / v ** k for v in y]:
                d = co.copy(); d[k] -= t
                w = np.roots(d[::-1]); w = w[abs(w.imag) < 1e-7 * (1 + abs(w))].real
                n = len(w) if n0 % 2 else 2 * np.sum(w > 0)
                top = max(top, n)
        best.append(f'q={q}: {top}')
    print(f'xi={a}pi/{b}, n0={n0}: max number of real solutions  ' + ',  '.join(best))
