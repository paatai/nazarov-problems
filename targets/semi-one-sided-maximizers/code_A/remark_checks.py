# Curated by Paata Ivanisvili
"""Checks for constructor_A2.md (Proposition 9 in exact rational arithmetic; Remark 10 in floating point for random measures).
Proposition 9: with b_i = L_i^{(-1)}(x), T_n = L_n^{(1)}(x), for k >= 2
  sum_{i<k} b_i^2 - L_{k-1}(x)^2 = x [ sum_{n<=k-2} L_n(x)^2/(n+1) + T_{k-2}^2/(k-1) + sum_{n<=k-3} T_n^2/((n+1)(n+2)) ],
  and L_k^{(-1)}(x)^2 <= x^2 sum_{i<k} b_i^2 for x >= 0.
Remark 10: int |D|(|p_k|^2) dmu = - sum_{i<k} i |hat delta(i)|^2 and d/dt G(t mu) = 2 int (G - |p_k|^2) dmu at t = 1."""
from fractions import Fraction as Fr
from math import factorial
import numpy as np
from maxi import deltahat
def lag(n, al, x):
    s = Fr(0)
    for j in range(n + 1):
        c = Fr(1)
        for i in range(n - j): c = c * (n + al - i)
        s += Fr((-1) ** j) * x ** j / factorial(j) * c / factorial(n - j)
    return s
ok = True; best = 0
for k in range(1, 31):
    for num in range(0, 121):
        x = Fr(num, 4); b = [lag(i, -1, x) for i in range(k + 1)]; Ls = [lag(n, 0, x) for n in range(k)]; T = [lag(n, 1, x) for n in range(k)]
        ok &= sum(b[:k]) == Ls[k - 1]
        D = sum(t * t for t in b[:k]) - Ls[k - 1] ** 2
        rhs = Fr(0) if k == 1 else x * (sum(Ls[n] ** 2 / (n + 1) for n in range(k - 1)) + T[k - 2] ** 2 / (k - 1) + sum(T[n] ** 2 / ((n + 1) * (n + 2)) for n in range(k - 2)))
        ok &= D == rhs and (k == 1 or x == 0 or D > 0) and b[k] ** 2 <= x ** 2 * sum(t * t for t in b[:k])
        if k >= 2 and x > 0: best = max(best, float(b[k] ** 2 / (x ** 2 * sum(t * t for t in b[:k]))))
print('Proposition 9: exact identity and inequalities for k <= 30, x = 0, 1/4, ..., 30:', ok, '; largest ratio |delta(k)|^2/(4M^2 G) for k >= 2, x > 0: %.6f' % best)
rng = np.random.default_rng(2); e1 = e2 = 0
for _ in range(300):
    k = int(rng.integers(2, 13)); J = int(rng.integers(1, 7)); M = float(np.exp(rng.uniform(-1, 2))); t = rng.random(J); m = rng.dirichlet(np.ones(J)) * M
    d = deltahat(t, m, k); p = d[:k]; G = (abs(p) ** 2).sum(); r = np.convolve(p, np.conj(p[::-1])); lags = np.arange(-(k - 1), k)
    mom = np.array([(m * np.exp(2j * np.pi * l * t)).sum() for l in lags])   # int z^l dmu
    lhs = (abs(lags) * r * mom).sum().real; e1 = max(e1, abs(lhs + (np.arange(k) * abs(p) ** 2).sum()) / (1 + G))
    h = 1e-5; Gp = ((abs(deltahat(t, m * (1 + h), k)[:k]) ** 2).sum() - (abs(deltahat(t, m * (1 - h), k)[:k]) ** 2).sum()) / (2 * h)
    e2 = max(e2, abs(Gp - 2 * (M * G - (r * mom).sum().real)) / (1 + abs(Gp)))
print('Remark 10 for 300 random measures: largest relative deviation %.1e (identity), %.1e (derivative along the ray, finite differences)' % (e1, e2))
