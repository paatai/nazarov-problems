# Curated by Paata Ivanisvili
"""Small interval toolkit on top of python-flint (ball arithmetic).
All comparisons used below are certified: `a < b` for arb is True only if it holds for all points of the balls."""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
from fractions import Fraction
from flint import arb, fmpq, ctx, fmpz
ctx.prec = 128


def Q(x):
    """exact rational from a decimal string / int / Fraction"""
    f = Fraction(x)
    return arb(fmpq(f.numerator, f.denominator))


def ival(lo, hi):
    """ball containing [lo, hi] for arb endpoints"""
    lo, hi = arb(lo), arb(hi)
    return lo.union(hi)


def fival(lo, hi):
    """ball containing [lo, hi] for Fraction endpoints"""
    return Q(lo).union(Q(hi))


def cover(test, lo, hi, maxdepth=60, start=1, stats=None):
    """prove test(ball)==True on [lo,hi] (Fractions) by bisection. Returns number of leaves, raises on failure."""
    lo, hi = Fraction(lo), Fraction(hi)
    stack = []
    for i in range(start):
        stack.append((lo + (hi - lo) * i / start, lo + (hi - lo) * (i + 1) / start, 0))
    n = 0
    while stack:
        a, b, d = stack.pop()
        if test(fival(a, b)):
            n += 1
            continue
        if d >= maxdepth:
            raise ArithmeticError("undecided on [%s,%s]" % (float(a), float(b)))
        m = (a + b) / 2
        stack.append((a, m, d + 1))
        stack.append((m, b, d + 1))
    return n


def up(x):
    """float upper bound (for printing only)"""
    return float(x.upper())


def lo(x):
    return float(x.lower())
