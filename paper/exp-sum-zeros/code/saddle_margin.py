"""Rigorous evaluation of the margin in Theorem 6.3 (no zero other than a in D(a, n/40) when n >= 117).

With c = 1/40 the proof needs (all quantities as in the proof of Theorem 6.3 in the paper):
    c < 1/12,   x0 = 12c/(1-3c) < 1,   12c <= v_lo / (4 n^2 gamma),
where v_lo = 1 - (6c + 9c^2)/(1-3c)^2, v_hi = (1-3c)^(-2), n^2 gamma = 1/(3 (1-x0) (1-3c)^3),
and the margin
    m(n) = sqrt(n/(2 pi v_hi)) - E1 - E2(n) - E3(n) - E4(n) > 0,
    E1    = 8 n^2 gamma / (pi v_lo^2)                                  (independent of n),
    E2(n) = exp(-(12c)^2 n v_lo / 2) / (12 pi c v_lo),
    E3(n) = (8 (1+3c)^2 / (24 pi c)) exp(-(12c)^2 n / (8 (1+3c)^2)),
    E4(n) = 2^(-(n-2)/2) (1+3c) n / sqrt(2).
The first term increases with n, E1 is constant, E2 and E3 decrease, and E4(n+1)/E4(n) = (n+1)/(sqrt(2) n) < 1
for n >= 3; hence m is increasing on n >= 3 and m(117) > 0 certifies every n >= 117.
(The values for c = 1/50 and c = 1/100 are printed for information; they are not used in the paper.)
Interval arithmetic: mpmath.iv (outward rounding).
"""
from mpmath import iv, mp, mpf

iv.dps = 30
mp.dps = 30


def lo(x):
    return mp.nstr(mpf(x.a), 12)


def hi(x):
    return mp.nstr(mpf(x.b), 12)


def constants(c):
    x0 = 12 * c / (1 - 3 * c)
    v_lo = 1 - (6 * c + 9 * c ** 2) / (1 - 3 * c) ** 2
    v_hi = 1 / (1 - 3 * c) ** 2
    n2gamma = 1 / (3 * (1 - x0) * (1 - 3 * c) ** 3)
    return x0, v_lo, v_hi, n2gamma


def margin(n, c):
    x0, v_lo, v_hi, n2gamma = constants(c)
    n = iv.mpf(n)
    main = iv.sqrt(n / (2 * iv.pi * v_hi))
    E1 = 8 * n2gamma / (iv.pi * v_lo ** 2)
    E2 = iv.exp(-(12 * c) ** 2 * n * v_lo / 2) / (12 * iv.pi * c * v_lo)
    E3 = (8 * (1 + 3 * c) ** 2 / (24 * iv.pi * c)) * iv.exp(-(12 * c) ** 2 * n / (8 * (1 + 3 * c) ** 2))
    E4 = iv.mpf(2) ** (-(n - 2) / 2) * (1 + 3 * c) * n / iv.sqrt(2)
    return main, E1, E2, E3, E4, main - E1 - E2 - E3 - E4


if __name__ == "__main__":
    print(__doc__)
    for cname, c, n0 in (("1/40", iv.mpf(1) / 40, 117), ("1/50", iv.mpf(1) / 50, 137), ("1/100", iv.mpf(1) / 100, 371)):
        x0, v_lo, v_hi, n2gamma = constants(c)
        cond1 = c.b < mpf(1) / 12
        cond2 = x0.b < 1
        rhs = v_lo / (4 * n2gamma)
        cond3 = (12 * c).b <= rhs.a
        print("c = %s:" % cname)
        print("   c < 1/12: %s;  x0 in [%s, %s] < 1: %s" % (cond1, lo(x0), hi(x0), cond2))
        print("   v_lo in [%s, %s], v_hi in [%s, %s], n^2 gamma in [%s, %s]" % (lo(v_lo), hi(v_lo), lo(v_hi), hi(v_hi), lo(n2gamma), hi(n2gamma)))
        print("   12c = %s <= v_lo/(4 n^2 gamma) in [%s, %s]: %s" % (hi(12 * c), lo(rhs), hi(rhs), cond3))
        assert cond1 and cond2 and cond3
        for n in sorted({n0 - 1, n0, 120, 140, 200, 1000}):
            main, E1, E2, E3, E4, m = margin(n, c)
            print("   n = %4d: main >= %s, E1 <= %s, E2 <= %s, E3 <= %s, E4 <= %s, margin in [%s, %s]"
                  % (n, lo(main), hi(E1), hi(E2), hi(E3), hi(E4), lo(m), hi(m)))
        m0 = margin(n0, c)[-1]
        print("   certified: margin(%d) > 0 : %s" % (n0, m0.a > 0))
        assert m0.a > 0
        print()
