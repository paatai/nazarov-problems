"""Small sparse multivariate polynomial helpers (dict: exponent tuple -> coefficient)."""
from fractions import Fraction
import itertools
import sympy as sp


def from_sympy(expr, gens):
    P = sp.Poly(sp.expand(expr), *gens)
    return {tuple(m): Fraction(int(cf.p), int(cf.q)) for m, cf in zip(P.monoms(), P.coeffs())}


def to_sympy(p, gens):
    out = 0
    for m, cf in p.items():
        t = sp.Rational(cf.numerator, cf.denominator)
        for g, e in zip(gens, m):
            if e:
                t *= g ** e
        out += t
    return out


def add(p, q, s=1):
    r = dict(p)
    for m, cf in q.items():
        r[m] = r.get(m, 0) + s * cf
        if r[m] == 0:
            del r[m]
    return r


def mul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: cf for m, cf in r.items() if cf != 0}


def scal(p, s):
    return {m: s * cf for m, cf in p.items() if s * cf != 0}


def monomials_upto(nvars, deg, allowed=None):
    """all exponent tuples of total degree <= deg; allowed: list of variable indices that may appear."""
    idx = list(range(nvars)) if allowed is None else list(allowed)
    out = []
    for d in range(deg + 1):
        for comb in itertools.combinations_with_replacement(idx, d):
            e = [0] * nvars
            for v in comb:
                e[v] += 1
            out.append(tuple(e))
    return out


def degree(p):
    return max(sum(m) for m in p) if p else -1
