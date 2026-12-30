# Curated by Paata Ivanisvili
"""Section 26 (n=90..115): checks of formulas that enter the joint comparison.
(a) decomposition of <T_i[X^u],T_j[X^v]> into harmonic degrees (coefficients of Section 26.4), numerically for random tensors, n=3;
(b) heat recurrence for the lower coefficients; (c) averaging factor binom(s-1,k)/binom(s+1,k); Casimir eigenvalues for two-row shapes;
(d) table of upper estimates for the 6th, 8th, 10th marginal moments (floating point scan); (e) D(t)>=0 and small scalar claims."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, sympy as sp
from math import comb, factorial, exp
from sec25_traces import quad, stf, con, dd  # tensors and quadrature


def rho(m, n):
    return m * (m + n - 2) / (2 * n)


def coef(u, v, l, n):
    c = comb(u, l) * comb(v, l) * factorial(l)
    for h in range(l):
        c /= 1 + 2 * (u + v - 2 * l + h) / n
    return c


worst = 0
for n in (3,):
    P, w = quad(n, 26)
    T = {4: stf(n, 4) / 3, 6: stf(n, 6) / 6, 8: stf(n, 8) / 8, 10: stf(n, 10) / 10}
    c = {j: dd(j, n) / (n ** (j / 2) * factorial(j)) for j in T}
    F = {j: np.array([con(T[j], x, j) for x in P]) for j in T}      # T_j[theta^j]
    for (i, j, k) in ((4, 4, 0), (4, 4, 1), (4, 6, 1), (4, 6, 0), (6, 6, 1), (6, 6, 2), (4, 6, 2)):
        u, v = i - k, j - k
        g = np.array([np.sum(con(T[i], x, u) * con(T[j], x, v)) for x in P]) * n ** ((u + v) / 2)
        for xx in (1.0, .6):
            f = 1 + sum(c[m] * F[m] * xx ** rho(m, n) for m in T)          # f_s with harmonic part T_m; x=exp(-2ns)
            val = float((w * f * g).sum())
            tot = 0
            for l in range(0, min(u, v) + 1):
                m = u + v - 2 * l
                red = np.tensordot(T[i], T[j], axes=(list(range(k + l)), list(range(k + l))))
                if m in T:
                    tot += coef(u, v, l, n) * np.sum(T[m] * red) * xx ** rho(m, n)
                elif m == 0:
                    tot += coef(u, v, l, n) * float(red)
            worst = max(worst, abs(val - tot) / (abs(val) + 1))
print("(a) harmonic decomposition of <T_i[X^u],T_j[X^v]>, also after heat flow: worst error %.1e" % worst)
assert worst < 1e-10
# (b) recurrence u v O_{i,j,k+1,m}/(rho_{u+v}-rho_m)
for n in (3, 7, 90, 115):
    for u in range(1, 8):
        for v in range(1, 8):
            for l in range(1, min(u, v) + 1):
                m = u + v - 2 * l
                a = coef(u, v, l, n); b = u * v * coef(u - 1, v - 1, l - 1, n) / (rho(u + v, n) - rho(m, n))
                assert abs(a - b) < 1e-9 * a
print("(b) heat recurrence ok")
s, k = sp.symbols('s k')
for ss in range(2, 8):
    m = 2 * ss
    for kk in range(0, ss):
        a = sp.Rational(1, ss) + sp.Rational(ss - 1, ss) * (1 - sp.Rational(kk * (m + 1 - kk), (ss - 1) * (ss + 1)))
        assert a == sp.Rational(comb(ss - 1, kk), comb(ss + 1, kk))
n, m, k = sp.symbols('n m k')
assert sp.expand((m - k) * (m - k + n - 2) + k * (k + n - 4) - (m * (n + m - 2) - 2 * k * (m + 1 - k))) == 0
print("(c) averaging factor and Casimir eigenvalues ok")


# (d) matched one-dimensional law: density ~ exp(-(x-r)_+) on [0,inf); standardized moments
def mom(r):
    H = lambda i: r ** (i + 1) / (i + 1) + sum(factorial(i) / factorial(j) * r ** j for j in range(i + 1))
    h0, h2 = H(0), H(2)
    return [H(2 * q) / h0 * (h0 / h2) ** q for q in range(2, 6)]


rs = np.concatenate([np.linspace(0, 5, 400), np.geomspace(5, 400, 200)])
MM = np.array([mom(r) for r in rs])                       # m4,m6,m8,m10
b = lambda j, nn: (nn * (nn + 1)) ** (j / 2) / np.prod([float(nn + i) for i in range(j)])
tab = {6: (19.75, 16, 4, -40, 480, 7), 8: (229, 291, 181, -872, 6800, 85), 10: (4750, 9420, 7850, -30880, 420000, 0)}
slack = {}
for j, (a0, a1, a2, a3, a4, g) in tab.items():
    mj = MM[:, j // 2 - 2]; m4 = MM[:, 0]; worstd = 9e9
    for U in np.linspace(1 - 60 / 2 ** 18, 1.29, 40):
        for C in np.linspace(.02, 1.75, 80):
            D = C - 1 - .18 * (U - 1)
            lhs = b(j, 90) * mj * C ** (j / 2) / U ** (j / 2 - 1)
            q = b(4, 90) * m4 * C * C / U
            # lower estimate of a0+a1u+a2u^2+a3D+a4D^2-g(M-m_4)+... over M>=m_4>=q  (u=M-3)
            low = a0 + g * (q - 3) - (a1 - g) ** 2 / (4 * a2) + a2 * np.maximum(q - 3 + (a1 - g) / (2 * a2), 0) ** 2 + a3 * D + a4 * D * D
            worstd = min(worstd, (low - lhs).min())
    slack[j] = worstd
print("(d) smallest slack of the moment table (scan):", {j: round(float(v), 4) for j, v in slack.items()})
assert all(v > 0 for v in slack.values())
t = np.linspace(.3, 3, 200001)
D = 89 * ((t ** 3 - t) / 2 - np.log(t)) + (t + 2) * (t - 1) ** 2 / 2
print("(e) min D(t) on [.3,3]: %.2e" % D.min())
