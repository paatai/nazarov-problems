# Curated by Paata Ivanisvili
"""Own numerics for the audit of gradient-curve-tail, version 3 (independent of code/check_spiral.py)."""
import numpy as np
from math import log, sqrt, pi, exp, e
from mpmath import mp, mpf, quad, inf, nsum
mp.dps = 25

print("== Lemma 3.3")
c0 = 6 / mp.pi**2
S = nsum(lambda i: (1 + i)**4 * mp.e**(-2 * i), [0, inf]) / (2 * c0**2)
print("constant", S, "<= 8")

print("== Proposition 1.6: sum over k of exp(-2(u-r)^2/u) <= 2R, R>=2")
worst = 0
for R in list(np.linspace(2, 60, 2000)) + [100, 1e3, 1e4]:
    r, M = R - 1, log(R)
    k = np.arange(0, int(6 * R + 400))
    u = M + k
    s = np.exp(-2 * (u - r)**2 / u).sum()
    worst = max(worst, s / (2 * R))
print("max of sum/(2R):", worst)
print("16e^8+e^4 =", 16 * e**8 + e**4)

print("== Section 4 constants")
print("sum 1/4 (1+j)^-2 =", pi**2 / 24)
print("min_j 2^j (1+j)^-4 =", min(2**j / (1 + j)**4 for j in range(60)))
print("log15 =", log(15), "; min log on |z|<=rho/2 =", log((1 + 1 / 24) / (1 / 12 + 1 / 2)), "; 0.57/2.71 =", .57 / 2.71)
print("9e^2 =", 9 * e**2, "; Blaschke factor <=", 6 * e / (9 * e**2 - 1), "< 1/e =", 1 / e)
print("log(11/9) =", log(11 / 9), "; exponent of Lemma 4.10:", -.5 + 1 / 12 + 1 / 576)
print("Lemma 4.8: (e/10^4) = exp(%.3f)" % log(e / 1e4), "; trough length*omega >=", 2 * pi / 3 / 1.01, "; troughs per omega|I| >=", .68 / 2 / pi)

print("== Section 5 integrals")
w = lambda s: mp.e**(mpf('0.01') * abs(s) - mpf('0.495') * s**2)
print("int(s^2/4+|s|^3/6) =", quad(lambda s: (s**2 / 4 + abs(s)**3 / 6) * w(s), [-inf, 0, inf]), "<= 1.4")
print("int(.834|s|^3+s^2/4) =", quad(lambda s: (mpf('.834') * abs(s)**3 + s**2 / 4) * w(s), [-inf, 0, inf]), "<= 4.12")
G = lambda x: (1 + x)**2 * mp.e**(mpf('.36') * x - x**2 / 2)
print("G(1) =", G(1), "; max G =", max(G(mpf(x) / 1000) for x in range(1000, 1500)))
print("sum G =", nsum(lambda i: G(i), [1, inf]), "; sum (i+1)G =", nsum(lambda i: (i + 1) * G(i), [1, inf]))
print("c_t =", nsum(lambda k: -mp.log(1 - mp.e**(-(1 + mp.log(k))**2)), [2, inf]), "<= .26")

print("== Theorem 1.2: B(L)/(R^{3/2}(log R)^{1/4})")
def ratio(R):
    L = 2 * R + 2 * R**.5
    g = 2 * sqrt(log(L))
    B = (6 + 1 / pi) * sqrt(g) * L**1.5 + 1.28 * g * L * log(L) + 5.1 * L + 3 * sqrt(L) + 2 * log(L) + 2
    return B / (R**1.5 * log(R)**.25)
rs = [ratio(5e11 * 10**(x / 20)) for x in range(0, 3000)]
print("max =", max(rs), " at R=5e11:", rs[0], " limit:", 4 * (6 + 1 / pi))
