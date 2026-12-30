# Curated by Paata Ivanisvili
"""Section 16: the restricted maximizer is interior.  Own recomputation of the seven rounds in ball arithmetic.
Also the entry constants of Section 22.3 (all N>=248): Var Q<=.0168/s, b_*<=1.010, alpha<=1.34, ||S-Id||^2<=3.502."""
from ivl import *


def interior(n, h, l=Fraction(45, 100), rounds=7):
    h, l = Q(h), Q(l)
    n = arb(n)
    D = -((1 - l) * h.log() + (h - 1) * l.log()) / (2 * (h - l))
    d = (h - 1) * (1 - l)
    assert h - 1 - h.log() > Q("0.32") * (h - 1) ** 2        # (x-1-log x)/(x-1)^2 is decreasing
    assert (1 + 2 / n) ** (-n / 2) < Q("0.38")
    for _ in range(rounds):
        L = (-Q("0.19") - D).exp()
        u = L * (-4 / n).exp()
        v = (4 + 8 * d) / n
        c = (2 + u) / (2 * u * (1 + u) ** 2)
        b = 1 + c * v + Q("0.38") * arb(-4).exp() / ((n - 1) * u)
        D = min_(D, b - 1)
        d = min_(d, Q("6.25") * D)
    alpha = b * (1 + (2 * v).sqrt() + (4 * h - Q("1.9")) / n) ** Q(Fraction(3, 2))
    low = L ** (3 * n / (n - 1))
    delta = n * D
    return alpha, low, delta


def min_(a, b):
    return a if a < b else b if b < a else a.min(b)


for n, h, al, lw, de in [(90, "1.81", "1.763", ".499", "3.486"), (130, "1.74", "1.548", ".526", "2.850")]:
    a, w, dl = interior(n, h)
    assert n * (4 * n + 10) >= Fraction("3.8") * (n + 1) * (n + 2)
    print(n, "alpha", up(a), "<", al, " L^.. ", lo(w), ">", lw, " delta", up(dl), "<", de)
    assert a < Q(al) and a < Q(h) and w > Q(lw) and w > Q("0.45") and dl < Q(de)
# N>=248
n = arb(248)
L0 = (-Q("0.19") - Q(3) / 248).exp()
al0 = Q("1.74")
rat = ((Q("0.78") ** -3 - 1) / (1 - Q("0.78") ** 2)) ** 2
xi = (4 * n + 10) / ((n + 1) * (n + 2))


def varQ(d0):
    return (8 * (n + d0) / n ** 2 - xi) / (1 + xi)


zeta = Q("0.38") * (Q("0.78") / L0) ** 248 * n * Q("0.78") ** -6 / (n - 6)
# start: ||S-Id||^2 = 2 sum... from delta<3 and (x-1-log x)>=.32 (x-1)^2 up to 1.81
d0 = 3 / Q("0.16")
for _ in range(6):
    V = varQ(d0)
    d0 = 8 * al0 ** 2 * (rat * V + zeta)
print("||S-Id||^2 <=", up(d0), "(text 3.502, using alpha=1.74)")
assert d0 < 5
V = varQ(arb(5))
print("Var Q at N=248 with d0=5:", up(V), "<.0168"); assert V < Q("0.0168")
# N*VarQ decreasing in N: N Var = (8+40/N - N xi)/(1+xi); check that it is <= value at 248 by  bounding for N>=248:
# N xi = N(4N+10)/((N+1)(N+2)) increasing, 1+xi>1 decreasing -> crude: N Var <= 8+40/248 - 248 xi(248) = 4.17 <= 248*.0168=4.1664 ? use (1+xi)>=1 only for large N
assert (8 + 40 / n - n * xi) / (1 + xi) < 248 * Q("0.0168")
for N in range(249, 6000):
    N_ = arb(N); x = (4 * N_ + 10) / ((N_ + 1) * (N_ + 2))
    assert (8 + 40 / N_ - N_ * x) / (1 + x) < 248 * Q("0.0168")
N_ = arb(6000); x = (4 * N_ + 10) / ((N_ + 1) * (N_ + 2))
assert 8 + 40 / N_ - N_ * x < 248 * Q("0.0168")     # for N>=6000 with 1+xi>=1
# b_*: R^-1 = 1+(1-Q)/2+chi(R)(1-Q)^2, chi decreasing; chi(R)<=.51 for R>=R0; below R0 integrate chi (1-Q)^2 n R^(n-1)/L^n
R0 = Q("0.78")
chi = lambda R: (R + 2) / (2 * R * (1 + R) ** 2)
assert chi(R0) < Q("0.5625")
b = 1 + Q("0.5625") * Q("0.0168") + (R0 / L0) ** 248 * n / (n - 1) / R0
print("b_* <=", up(b), "<1.010"); assert b < Q("1.010")
al = Q("1.74")
eta = 1 + xi
for _ in range(8):
    al = Q("1.010") * (1 + (8 * al - n * xi + ((8 - xi) * (8 * (n + 5) - xi * n ** 2)).sqrt()) / (2 * n * eta)) ** Q(Fraction(3, 2))
print("alpha <=", up(al), "<1.34"); assert al < Q("1.34")
