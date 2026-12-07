"""Hostile audit, W001-Q6: recompute every numerical constant claimed in constructor_A.md v3 (30-digit arithmetic)."""
from mpmath import mp, mpf, sqrt, pi, log, asin, sin, acosh, atanh

mp.dps = 30
rows = []


def check(name, value, claim, rel):
    ok = {"<": value < claim, "<=": value <= claim, ">=": value >= claim}[rel]
    rows.append((name, value, rel, claim, ok))


# T1
check("T1: 3*sqrt(pi)+1", 3 * sqrt(pi) + 1, mpf("6.32"), "<")
check("T1: 3/(2 sqrt(pi))+1/pi", 3 / (2 * sqrt(pi)) + 1 / pi, mpf("1.17"), "<")
# C1 bracket: (8/3)(1+1/(0.52 pi)) + 6.32*0.26 + 1.17
c1 = mpf(8) / 3 * (1 + 1 / (mpf("0.52") * pi)) + mpf("6.32") * mpf("0.26") + mpf("1.17")
check("C1 bracket", c1, mpf("7.12"), "<")
# L(u^2) = log((1+u)/(1-u)) <= (8/3) u on (0,1/2]
worst = max(log((1 + u) / (1 - u)) / u for u in [mpf(k) / 1000 for k in range(1, 501)])
check("C1: max_{u<=1/2} L(u^2)/u", worst, mpf(8) / 3, "<=")
# PV coefficients
check("PV: 4 pi + 1", 4 * pi + 1, mpf("13.567"), "<")
check("PV: 3 + 2/pi", 3 + 2 / pi, mpf("3.6367"), "<")
# P6
eta1 = asin(mpf(1) / 16)
check("P6: arcsin(1/16)", eta1, mpf("0.06255"), "<")
check("P6: 0.9 - 4 eta'/pi", mpf("0.9") - 4 * eta1 / pi, mpf("0.8203"), ">=")
check("P6: 2 eta' (for 0.1251)", 2 * eta1, mpf("0.1251"), "<=")
# P6: V(n-1,s)+0.1251(4n-5) <= 14.07 n + 3.637 s  <=>  13.567(n-2)+0.5004 n-0.6255 <= 14.07 n
check("P6: (4pi+1)+0.5004 (coef of n)", 4 * pi + 1 + mpf("0.5004"), mpf("14.07"), "<=")
check("P6: 14.07/0.8203", mpf("14.07") / mpf("0.8203"), mpf("17.16"), "<=")
check("P6: 3.637/0.8203", mpf("3.637") / mpf("0.8203"), mpf("4.434"), "<=")
# P7
check("P7: 3+2/pi+1/6 (sigma_B coef)", 3 + 2 / pi + mpf(1) / 6, mpf("3.81"), "<=")
check("P7: (6/5)*13.57", mpf(6) / 5 * mpf("13.57"), mpf("16.3"), "<=")
check("P7: (6/5)*3.64", mpf(6) / 5 * mpf("3.64"), mpf("4.4"), "<=")
check("P7: (6/5)*3.81", mpf(6) / 5 * mpf("3.81"), mpf("4.6"), "<=")
check("P7: 4/(16 pi) <= 1/6", 4 / (16 * pi), mpf(1) / 6, "<=")
# RF (a): |beta|+|R'/R| <= 13.59 (n-1) + 3.81 sigma
a_n = 3 * sqrt(pi) / 2 + 3 * pi + mpf(1) / 2 + 1
a_s = 3 / (2 * sqrt(pi)) + 2 + 1 / pi + 2 / pi
check("RF: coefficient of (n_g-1)", a_n, mpf("13.59"), "<=")
check("RF: coefficient of sigma_g", a_s, mpf("3.81"), "<=")
# Theorem M thresholds: 8 pi * 3.81 <= 192/2 and 8 pi*(13.6+3.81) <= 876/2
check("M: 8 pi 3.81", 8 * pi * mpf("3.81"), mpf(96), "<=")
check("M: 8 pi 17.41", 8 * pi * mpf("17.41"), mpf(438), "<=")
# Ingham constant for |J| = 4 pi/gamma: (2/pi)(T - pi^2/(T gamma^2)) with T = 2 pi/gamma gives 3/gamma -> C_I = 4 pi/3
T = 2 * pi
check("Ingham: lower constant at T=2pi/gamma (gamma=1)", (2 / pi) * (T - pi ** 2 / T), mpf(3), ">=")
# P8 instance (a): L = eta0 / sin(eta0/2) at eta0 = 1
check("P8(a): 1/sin(1/2)", 1 / sin(mpf(1) / 2), mpf("2.1"), "<=")
# P9 period Parseval
check("P9: 2 sqrt(4/3)", 2 * sqrt(mpf(4) / 3), mpf("2.31"), "<=")
check("P9: 4/3", mpf(4) / 3, mpf("1.34"), "<=")
# P9 c_4 = 5 C_2 M_0^2 needs 4.31 M_0 + 1.34 M_0^2/4 <= 5 M_0^2, i.e. M_0 >= 4.31/(5-0.335)
m0crit = mpf("4.31") / (5 - mpf("1.34") / 4)
rows.append(("P9: c_4=5C_2M_0^2 is justified only for M_0 >=", m0crit, "", "", "info"))
# P10
check("P10: MV relative error 3pi/gamma / T, T=15pi/gamma", mpf(3) / 15, mpf("0.2"), "<=")
check("P10: 7.5 pi/(15 pi) (off-diag / T^3)", mpf("7.5") / 15, mpf("0.5"), "<=")
check("P10: 1/3+1/2", mpf(1) / 3 + mpf(1) / 2, mpf("0.84"), "<=")
check("P10: 2 sqrt(1.2*0.84) + 2*0.8", 2 * sqrt(mpf("1.2") * mpf("0.84")) + 2 * mpf("0.8"), mpf("3.61"), "<=")
# L0
check("L0: 1+log 316", 1 + log(316), mpf("6.76"), "<")
# P5: arcosh(1+2 eta) <= 2 sqrt(eta) for eta in (0,1/4]
w = max(acosh(1 + 2 * e) / (2 * sqrt(e)) for e in [mpf(k) / 4000 for k in range(1, 1001)])
check("P5: max arcosh(1+2eta)/(2 sqrt eta)", w, mpf(1), "<=")
# R bound L(eps) <= 2 sqrt(eps)/(1-eps)
w2 = max(2 * atanh(sqrt(e)) / (2 * sqrt(e) / (1 - e)) for e in [mpf(k) / 1000 for k in range(1, 1000)])
check("(R): max L(eps)(1-eps)/(2 sqrt eps)", w2, mpf(1), "<=")

for name, v, rel, c, ok in rows:
    print(f"{name:52s} {mp.nstr(v, 10):>16s} {rel:>2s} {str(c):>8s}  {ok if ok == 'info' else ('PASS' if ok else 'FAIL')}")
