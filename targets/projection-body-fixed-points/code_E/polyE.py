"""Sparse multivariate polynomials as dicts {exponent tuple: coefficient} (int or Fraction)."""
from fractions import Fraction
import itertools
import sympy as sp


def from_sympy(expr, gens):
    P = sp.Poly(sp.expand(expr), *gens)
    out = {}
    for m, cf in zip(P.monoms(), P.coeffs()):
        cf = sp.Rational(cf)
        out[tuple(m)] = int(cf.p) if cf.q == 1 else Fraction(int(cf.p), int(cf.q))
    return out


def to_sympy(p, gens):
    out = 0
    for m, cf in p.items():
        t = sp.Rational(cf.numerator, cf.denominator) if isinstance(cf, Fraction) else sp.Integer(cf)
        for g, e in zip(gens, m):
            if e:
                t *= g ** e
        out += t
    return out


def add_into(r, q, s=1):
    for m, cf in q.items():
        v = r.get(m, 0) + s * cf
        if v == 0:
            r.pop(m, None)
        else:
            r[m] = v
    return r


def mul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(x + y for x, y in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return {m: cf for m, cf in r.items() if cf != 0}


def mono_mul(m, p, cf=1):
    return {tuple(x + y for x, y in zip(m, mp)): cf * c for mp, c in p.items()}


def monomials_upto(nvars, deg, allowed=None):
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


def permute_mono(m, perm):
    """perm[i] = image index of variable i."""
    out = [0] * len(m)
    for i, e in enumerate(m):
        if e:
            out[perm[i]] += e
    return tuple(out)


def permute_poly(p, perm):
    return {permute_mono(m, perm): cf for m, cf in p.items()}
