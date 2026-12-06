"""
Side remark (small products). Nazarov's argument gives C' <= m/(1-m) and hence C <= 1/(1-sqrt(m)),
m = |E||Sigma| < 1. The printed display "||f|| <= (1-m)^{-1/2} (int_{R\\E}|f|^2 + int_{R\\Sigma}|fhat|^2)"
is not homogeneous; even its squared reading ||f||^2 <= (1-m)^{-1/2} D(f) fails for short intervals,
because for intervals C = 1/(1 - sqrt(lambda_0(c))) with c = (pi/2) m.
"""
import mpmath as mp
from ab1_numerics import lambda0_even

mp.mp.dps = 40
print("%6s %8s %14s %14s %14s %14s %14s" % ("c", "m", "lambda_0", "m(1-2c^2/3)", "C=1/(1-sqrt l0)",
                                             "1/(1-sqrt m)", "1/sqrt(1-m)"))
for c in [mp.mpf("0.05"), mp.mpf("0.1"), mp.mpf("0.3"), mp.mpf("0.5"), mp.mpf("1.0"), mp.mpf("1.5")]:
    m = 2 * c / mp.pi
    l0 = lambda0_even(c, 30)
    C = 1 / (1 - mp.sqrt(l0))
    up = 1 / (1 - mp.sqrt(m))
    naz = 1 / mp.sqrt(1 - m)
    assert m * (1 - 2 * c * c / 3) <= l0 <= m
    assert C <= up
    print("%6s %8s %14s %14s %14s %14s %14s" % (mp.nstr(c, 3), mp.nstr(m, 5), mp.nstr(l0, 8),
                                                 mp.nstr(m * (1 - 2 * c * c / 3), 8), mp.nstr(C, 8),
                                                 mp.nstr(up, 8), mp.nstr(naz, 8)))
print("checked: m(1-2c^2/3) <= lambda_0(c) <= m and C <= 1/(1-sqrt m); C > 1/sqrt(1-m) in every row")
