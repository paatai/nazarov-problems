"""Sanity checks for Proposition H (the proof in the paper is analytic; nothing here is needed for it).

1. Ball-arithmetic upper bound for sup_J |p_h|, J = [-1, 1], where
      p_h(t) = (2/3 + G) - s (1 + h - t) + (1/3) exp(i Omega (t - 1 - h)),
      Omega = 5 h^(-2/3),  G = (3/4) h^(2/3),  s = 2/3 - h,
   by the cell method (|p_h'| <= s + Omega/3), and the exact value p_h(1 + h) = 1 + G.
2. The range for n >= 3: T_m(1 + h) < 1 + (3/4) h^(2/3) at h = 0.16 m^(-6) for m = 2..60 (ball arithmetic).

Run: python3 -B check_prop_H.py > check_prop_H.txt
"""
from fractions import Fraction
from math import ceil

from flint import acb, arb, ctx, fmpq

ctx.prec = 128


def Q(s):
    f = Fraction(s)
    return arb(fmpq(f.numerator, f.denominator))


def p_h(h, t):
    h23 = (h.log() * 2 / 3).exp()
    Om, G, s = 5 / h23, Q("0.75") * h23, Q("2/3") - h
    return (Q("2/3") + G) - s * (1 + h - t) + acb(0, Om * (t - 1 - h)).exp() / 3


print("1. sup over J = [-1, 1] of |p_h|")
for hs in ["0.0065", "0.003", "0.001"]:
    h = Q(hs)
    h23 = (h.log() * 2 / 3).exp()
    lip = (Q("2/3") - h + 5 / h23 / 3).upper()
    N = int(ceil(float(lip) / (0.02 * float(h23))))
    cush = lip / N
    sup = arb(0)
    for i in range(N):
        m = arb(fmpq(2 * i + 1 - N, N))
        sup = sup.max((abs(p_h(h, m)) + cush).upper())
    val = abs(p_h(h, 1 + h))
    T2 = 1 + 4 * h + 2 * h * h
    print(f"   h = {hs}: N = {N} cells, sup_J|p_h| <= {sup.upper().str(10, radius=False)} (< 1: {bool(sup < 1)}); "
          f"|p_h(1+h)| = 1 + G = {val.str(10, radius=False)};  T_2(1+h) = {T2.str(10, radius=False)};  "
          f"1 + G > T_2(1 + h): {bool(val > T2)}")

print("\n2. T_m(1 + h) < 1 + (3/4) h^(2/3) at h = 0.16 m^(-6)")
bad = []
for m in range(2, 61):
    h = Q("0.16") / m ** 6
    lhs = (m * (1 + h).acosh()).cosh()
    rhs = 1 + Q("0.75") * (h.log() * 2 / 3).exp()
    if not bool(lhs < rhs):
        bad.append(m)
    if m in (2, 3, 4, 10, 60):
        print(f"   m = {m}: T_m(1+h) - 1 = {(lhs - 1).str(6, radius=False)},  (3/4) h^(2/3) = {(rhs - 1).str(6, radius=False)}")
print("   certified for all m = 2..60:", not bad)
