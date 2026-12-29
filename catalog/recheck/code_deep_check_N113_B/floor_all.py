# Curated by Paata Ivanisvili
"""Inequalities (6.2) ("floor"): exact rational arithmetic + Bernstein coefficients, n = 23..474.
gamma > k with k = .974 (n<=98), .973 (n>=99).  This alone gives Prop. 4.1(ii) for n = 58..474."""
from base import *
from flint import fmpq, fmpq_poly, fmpz
from math import comb, factorial
import sys

def upper_rational(x, digits=14):
    t = int((x*10**digits).ceil().unique_fmpz() if (x*10**digits).ceil().unique_fmpz() is not None else (x*10**digits+1).ceil().unique_fmpz())
    f = Fr(t, 10**digits); assert gt(f, x) or bool(A(f) >= x); return f

def pj(n, j):                       # moments of the plateau density, polynomial in z
    one_z = fmpq_poly([1, -1]); z = fmpq_poly([0, 1])
    p = one_z**(j+1)*fmpq(1, j+1)
    for i in range(j+1):
        c = Fr(factorial(j)*n**i, factorial(j-i))
        for r in range(1, i+1): c /= (n+r)
        p += one_z**(j-i)*z**(i+1)*fmpq(c.numerator, c.denominator)
    return p

def bern_nonneg(p, lo, hi, strict=False, depth=0):
    """p >= 0 (or > 0) on [lo,hi] via Bernstein coefficients with bisection."""
    comp = p(fmpq_poly([lo, hi-lo])); d = comp.degree()
    a = [comp[i] for i in range(d+1)]
    ok = True
    for j in range(d+1):
        s = fmpq(0)
        for i in range(j+1): s += a[i]*fmpq(comb(d-i, j-i))
        # true Bernstein coefficient = s / C(d,j)
        if (s < 0) or (strict and s <= 0): ok = False; break
    if ok: return 1
    if depth > 30: raise ArithmeticError((lo, hi))
    m = (lo+hi)/2
    return bern_nonneg(p, lo, m, strict, depth+1) + bern_nonneg(p, m, hi, strict, depth+1)

def setup(n):
    Mh = upper_rational(M(n)); L2 = Fr((n+1)**2, n*n*(n+2))*Mh**2
    return pj(n,1), pj(n,2), pj(n,4), fmpq(L2.numerator, L2.denominator), fmpq(n+4, 3*(n+2))

def check(n, k):
    p1, p2, p4, L2, h = setup(n); k = fmpq(Fr(k).numerator, Fr(k).denominator)
    c = k*k*L2; lo, hi = fmpq(0), fmpq(1); S = 0
    S += bern_nonneg(p2 - fmpq(1, 10), lo, hi)
    S += bern_nonneg(p1, lo, hi, True)
    S += bern_nonneg(-(2*p1.derivative()*p2 - p1*p2.derivative()), lo, hi)       # X' <= 0
    S += bern_nonneg(p4.derivative()*p2 - 2*p4*p2.derivative(), lo, hi)          # H' >= 0
    S += bern_nonneg(2*p2**2 - h*p4, lo, hi)                                      # H <= 2
    S += bern_nonneg(fmpq(6, 5)*p2 - c*p1**2, lo, hi)                             # Y <= 1.2
    E = c*c*p1**4*(2*p2**2 - h*p4) - (1 - fmpq(59, 10) + fmpq(1, 10**7))*p2**4 - fmpq(59, 10)*c*p1**2*p2**3
    S += bern_nonneg(E, lo, hi)
    return S

if __name__ == "__main__":
    tot = 0
    for n in range(23, 475):
        tot += check(n, '.974' if n <= 98 else '.973')
    print("(6.2) proved for n = 23..474; Bernstein pieces in total:", tot)
    # how much room is left: largest k that still passes, a few dimensions
    for n in (23, 57, 58, 98, 99, 200, 474):
        ks = [Fr(i, 10000) for i in range(9700, 9900)]
        best = None
        for k in ks:
            try: check(n, k); best = k
            except ArithmeticError: break
        print("n=%d: (6.2) holds up to k=%s" % (n, float(best)))
