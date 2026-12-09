"""Exact admissibility / non-resonance checks for the certified pairs and the box (hostile audit of constructor A).

tau(r) = r/(1-2r) (exact rational), d(r) = log 2 / log(1/r) (mpmath, 50 digits).  Both are increasing in r on (0, 1/2),
so on a box [a0,a1] x [b0,b1]: max tau_a tau_b at (a1,b1), min d_a + d_b at (a0,b0).
Non-resonance: log b / log a in Q iff a^p = b^q for integers (p, q) != (0, 0); checked via prime factorizations.
"""
from fractions import Fraction as Fr
import mpmath as mp
import sympy as sp

mp.mp.dps = 50


def tau(r):
    return r / (1 - 2 * r)


def d(r):
    return mp.log(2) / mp.log(1 / mp.mpf(r.numerator) * r.denominator)


def factor(r):
    return sp.factorint(r.numerator), sp.factorint(r.denominator)


def resonant(a, b):
    """True iff a^p = b^q for some integers (p,q) != (0,0): compare exponent vectors of a and b (must be proportional)."""
    fa = sp.factorint(a.numerator); fa.update({k: -v for k, v in sp.factorint(a.denominator).items()})
    fb = sp.factorint(b.numerator); fb.update({k: -v for k, v in sp.factorint(b.denominator).items()})
    primes = sorted(set(fa) | set(fb))
    va = [fa.get(p, 0) for p in primes]; vb = [fb.get(p, 0) for p in primes]
    M = sp.Matrix([va, vb])
    return M.rank() < 2, primes, va, vb


for (a, b) in [(Fr(1413, 5000), Fr(751, 2000)), (Fr(283, 1000), Fr(3, 8))]:
    tt = tau(a) * tau(b)
    print("pair a=%s b=%s" % (a, b))
    print("   tau_a tau_b = %s = %.6f  (<1: %s)" % (tt, float(tt), tt < 1))
    print("   d_a + d_b   = %s  (>1: %s)" % (mp.nstr(d(a) + d(b), 12), d(a) + d(b) > 1))
    print("   log b/log a = %s" % mp.nstr(mp.log(mp.mpf(b.numerator) / b.denominator) / mp.log(mp.mpf(a.numerator) / a.denominator), 12))
    res, primes, va, vb = resonant(a, b)
    print("   factorizations: a ->", factor(a), " b ->", factor(b))
    print("   exponent vectors over primes", primes, ":", va, vb, " resonant (rank<2):", res)

# box of Theorem 3.3
ac, bc, h = Fr(1413, 5000), Fr(751, 2000), Fr(1, 10 ** 7)
a0, a1, b0, b1 = ac - h, ac + h, bc - h, bc + h
tmax = tau(a1) * tau(b1)
dmin = d(a0) + d(b0)
print("box [%s,%s]x[%s,%s]" % (a0, a1, b0, b1))
print("   max tau_a tau_b = %.9f (< 0.9802: %s, < 1: %s)" % (float(tmax), tmax < Fr(9802, 10000), tmax < 1))
print("   min d_a + d_b   = %s (> 1.256: %s)" % (mp.nstr(dmin, 12), dmin > mp.mpf("1.256")))
print("   box inside (0,1/2)^2:", 0 < a0 and a1 < Fr(1, 2) and 0 < b0 and b1 < Fr(1, 2))

# Pourbarat's resonant pair
g = mp.mpf("1.0321")
ap, bp = g ** -40, g ** -31
print("Pourbarat pair gamma=1.0321: a*=%s b*=%s tau tau'=%s d+d'=%s log ratio=%s" % (
    mp.nstr(ap, 10), mp.nstr(bp, 10), mp.nstr(ap / (1 - 2 * ap) * bp / (1 - 2 * bp), 10),
    mp.nstr(mp.log(2) / mp.log(1 / ap) + mp.log(2) / mp.log(1 / bp), 10), mp.nstr(mp.log(bp) / mp.log(ap), 10)))
for (a, b) in [(Fr(1413, 5000), Fr(751, 2000)), (Fr(283, 1000), Fr(3, 8))]:
    da = mp.mpf(a.numerator) / a.denominator - ap; db = mp.mpf(b.numerator) / b.denominator - bp
    print("   distance from (%s, %s): (%s, %s), sup-norm %s" % (a, b, mp.nstr(da, 4), mp.nstr(db, 4), mp.nstr(max(abs(da), abs(db)), 4)))
print("   box sup-distance to Pourbarat point: %s (box half-width 1e-7)" %
      mp.nstr(max(abs(mp.mpf(ac.numerator) / ac.denominator - ap), abs(mp.mpf(bc.numerator) / bc.denominator - bp)) - mp.mpf(1e-7), 4))
# move multipliers
a, b = Fr(1413, 5000), Fr(751, 2000)
print("kappa = b^m/a^n:", [(n, m, round(float(b ** m / a ** n), 5)) for (n, m) in [(1, 1), (2, 2), (2, 3), (3, 4), (4, 5)]])
