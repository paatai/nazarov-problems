# Curated by Paata Ivanisvili
# Audit test 10: a consistency check of the method against the known sharp discrete constant.
# The function b(s) = log|sin s| has the properties of phi_0 that the proof uses: a simple logarithmic pole at 0,
# b(s) <= |Im s|, and b(x-i eta) = (1/2)log(sin^2 x + sinh^2 eta) >= log sinh eta = b(-i eta).
# With b in place of phi_0 the argument of constructor_A.md gives the rate
#     S(R) = min_{eta>0} [R eta - log sinh eta] = R arcoth R + (1/2)log(R^2-1).
# The sharp constant of Makai and de Bruijn for n consecutive points m+1,...,m+n is P_{m,n} = sum_{j<n} 2^j binom(m+j,j);
# with r = (m+n)/n and R = 2r-1 its rate is log 2 + r log r - (r-1) log(r-1).  The two should coincide.
# The rate of constructor_A.md (block phi_0, intervals) is arcosh R, which is smaller; r e^{-rate}: 1/(2e) against 1/4 as r -> infinity.
import math
from fractions import Fraction
import mpmath as mp

print("Curated by Paata Ivanisvili")
print("Audit test 10: block log|sin s| against the sharp discrete constant P_{m,n}")
mp.mp.dps = 30


def logP(m, n):
    s, b = 0, 1                      # b = binom(m+j, j)
    for j in range(n):
        s += (1 << j) * b
        b = b * (m + j + 1) // (j + 1)
    return mp.log(mp.mpf(s))


for r in (Fraction(11, 10), Fraction(3, 2), Fraction(2), Fraction(5), Fraction(50)):
    R = mp.mpf(2 * r.numerator) / r.denominator - 1
    rr = mp.mpf(r.numerator) / r.denominator
    eta = mp.acoth(R)
    S = R * eta - mp.log(mp.sinh(eta))
    closed = mp.log(2) + rr * mp.log(rr) - (rr - 1) * mp.log(rr - 1)
    rows = []
    for n in (100, 1000, 4000):
        m = int((r - 1) * n)
        rows.append(mp.nstr(logP(m, n) / n, 8))
    print("r=%-6s S(R)=%s  log2+r log r-(r-1)log(r-1)=%s  (1/n)log P_{m,n}, n=100,1000,4000: %s   arcosh R=%s"
          % (r, mp.nstr(S, 12), mp.nstr(closed, 12), ", ".join(rows), mp.nstr(mp.acosh(R), 8)))
print("max |S - closed form| over r in (1,200): %s" % mp.nstr(max(abs(
    (2 * q - 1) * mp.acoth(2 * q - 1) + mp.log((2 * q - 1) ** 2 - 1) / 2 - (mp.log(2) + q * mp.log(q) - (q - 1) * mp.log(q - 1)))
    for q in [1 + mp.mpf(k) ** 2 / 200 for k in range(1, 200)]), 3))
print("limits r->infinity of e^{rate}/r: block sin: %s (2e = %s);  block phi_0: %s"
      % (mp.nstr(mp.exp((2 * mp.mpf(10) ** 9 - 1) * mp.acoth(2 * mp.mpf(10) ** 9 - 1) + mp.log((2 * mp.mpf(10) ** 9 - 1) ** 2 - 1) / 2) / mp.mpf(10) ** 9, 8),
         mp.nstr(2 * mp.e, 8), mp.nstr(mp.exp(mp.acosh(2 * mp.mpf(10) ** 9 - 1)) / mp.mpf(10) ** 9, 8)))
