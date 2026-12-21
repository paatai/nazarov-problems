"""Exact check that dim_H E_3 >= 3/5, used for R2(a) and R3 with a = 1/8, K = 3.

E_3 is the set of x in (0,1) whose continued fraction has all partial
quotients in {1,2,3}.  It is the attractor on D = [0,1] of the nine maps
S_w = phi_{c1} o phi_{c2}, phi_c(x) = 1/(c + x), whose images S_w(E_3) are
pairwise disjoint.  On D,

    |S_w'(x)| = (c1*c2 + 1 + c1*x)^(-2) >= t_w^(-2),   t_w = c1*c2 + 1 + c1,

so Falconer, Fractal Geometry (2nd ed.), Proposition 9.7 gives dim_H E_3 >= s
whenever sum_w t_w^(-2s) >= 1.  For s = 3/5 we need sum_w t_w^(-6/5) >= 1.
For each t we pick a rational u >= t^(1/5), certified by u^5 >= t, and use
t^(-6/5) = 1/(t * t^(1/5)) >= 1/(t*u).  Everything is exact rational
arithmetic; the floats printed at the end are for information only.

The script also checks, exactly, the two facts used for a = 1/8, K = 3:
  sup E_3 = (sqrt(21) - 3)/2 < 4/5 <= 3*(3/5) - 1   (i.e. 21 < 4.6^2), and
  inf E_3 = (sqrt(21) - 3)/6 > 1/4                  (i.e. 21 > 4.5^2).
"""

from fractions import Fraction
from itertools import product
from math import ceil


def certified_fifth_root_upper(t: int, denom: int = 10**6) -> Fraction:
    u = Fraction(ceil(t ** 0.2 * denom) + 1, denom)
    while u ** 5 < t:
        u += Fraction(1, denom)
    assert u ** 5 >= t
    return u


def main() -> None:
    words = list(product((1, 2, 3), repeat=2))
    total = Fraction(0)
    for c1, c2 in words:
        t = c1 * c2 + 1 + c1
        u = certified_fifth_root_upper(t)
        total += Fraction(1, 1) / (t * u)
    assert total >= 1, total
    print("certified lower bound for sum_w t_w^(-6/5):", float(total))
    print("hence dim_H E_3 >= 3/5 (Falconer, Prop. 9.7)")

    assert Fraction(46, 10) ** 2 > 21
    assert Fraction(45, 10) ** 2 < 21
    print("sup E_3 < 4/5 <= 3*dim_H(E_3) - 1 and inf E_3 > 1/4: checked exactly")

    def level2_sum(s: float) -> float:
        return sum((c1 * c2 + 1 + c1) ** (-2 * s) for c1, c2 in words)

    lo, hi = 0.5, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if level2_sum(mid) >= 1:
            lo = mid
        else:
            hi = mid
    print("(float, information only) level-2 root on [0,1]:", lo)


if __name__ == "__main__":
    main()
