"""Independent cross-check of r5_certify.py (no symmetry reduction, no tail formula):
evaluate E|grad f|^p, E|f|^p, |E f|^p over ALL levels k=0..n with mpmath (60 digits) and exact
binomials, for the same rational F, at sample values of p.  Not itself a proof (point values only)."""
import sys
from math import comb
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 60


def build_F(n, N, D):
    m = (n - 1) // 2
    K = len(N)
    F = [None] * (n + 1)
    for k in range(m + 1, n + 1):
        j = k - m
        F[k] = Fraction(N[j - 1], D) if j <= K else Fraction(1)
    for k in range(0, m + 1):
        F[k] = -F[n - k]
    return F


def evaluate(n, F, p):
    two_n = mp.mpf(2) ** n
    num = mp.mpf(0)
    den = mp.mpf(0)
    mean = Fraction(0)
    for k in range(n + 1):
        c = comb(n, k)
        G = Fraction(0)
        if k >= 1:
            G += k * ((F[k] - F[k - 1]) / 2) ** 2
        if k <= n - 1:
            G += (n - k) * ((F[k] - F[k + 1]) / 2) ** 2
        w = mp.mpf(c) / two_n
        if G != 0:
            num += w * mp.power(mp.mpf(G.numerator) / G.denominator, mp.mpf(p) / 2)
        a = abs(F[k])
        if a != 0:
            den += w * mp.power(mp.mpf(a.numerator) / a.denominator, mp.mpf(p))
        mean += c * F[k]
    mean = mean / (2 ** n)
    return num, den, mean


if __name__ == "__main__":
    n = int(sys.argv[1])
    D = int(sys.argv[3])
    vals = [float(l.split()[0]) for l in open(sys.argv[2]) if l.strip()]
    N = [max(1, min(D, int(round(v * D)))) for v in vals]
    F = build_F(n, N, D)
    for ps in sys.argv[4:]:
        p = mp.mpf(Fraction(ps).numerator) / Fraction(ps).denominator
        num, den, mean = evaluate(n, F, p)
        print(f"p={ps}: E|grad f|^p={mp.nstr(num, 20)}  E|f|^p={mp.nstr(den, 20)}  E f={mean}  "
              f"R_p={mp.nstr(num / (den - abs(mp.mpf(mean.numerator) / mean.denominator) ** p), 15)}")
