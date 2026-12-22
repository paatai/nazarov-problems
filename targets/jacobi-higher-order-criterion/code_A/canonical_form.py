# Curated by Paata Ivanisvili
# Canonical form of the slow energy E(u) for A = (2-x)^4 (exact rational coefficients):
# every term of the cubic/quartic/quintic parts is reduced, by integration by parts, to the bases
#   cubic:   int u u3^2, int u2^3
#   quartic: int u^2 u2^2, int u u1^2 u2, int u1^4
#   quintic: int u^3 u1^2
# The reduction is done symbolically: a differential monomial is a sorted tuple of derivative orders;
# integration by parts rules are applied until only basis monomials remain (linear algebra over Q).
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import factorial
import sympy as sp

C3 = {(6, 0): 18, (5, 1): 54, (4, 2): 114, (3, 3): 138, (2, 4): 114, (1, 5): 54, (0, 6): 18}
C4 = {(4, 0, 0): 126, (3, 1, 0): 252, (3, 0, 1): 252, (2, 2, 0): 378, (2, 1, 1): 456, (2, 0, 2): 378,
      (1, 3, 0): 252, (1, 2, 1): 456, (1, 1, 2): 456, (1, 0, 3): 252, (0, 4, 0): 126, (0, 3, 1): 252,
      (0, 2, 2): 378, (0, 1, 3): 252, (0, 0, 4): 126}

def monomials(deg, weight):
    return [m for m in combinations_with_replacement(range(weight + 1), deg) if sum(m) == weight]

def total_derivative_relations(deg, weight):
    # d/dt of every monomial of weight-1 gives a relation among monomials of the given weight
    rels = []
    for m in monomials(deg, weight - 1):
        rel = {}
        for i in range(deg):
            mm = list(m); mm[i] += 1
            key = tuple(sorted(mm))
            rel[key] = rel.get(key, 0) + 1
        rels.append(rel)
    return rels

def reduce(expr, deg, weight, basis):
    mons = monomials(deg, weight)
    idx = {m: i for i, m in enumerate(mons)}
    rels = total_derivative_relations(deg, weight)
    # solve: expr - sum lam_r rel_r = sum beta_b basis_b
    nb = len(basis)
    syms = sp.symbols(f"l0:{len(rels)}") + sp.symbols(f"b0:{nb}")
    lam, beta = syms[:len(rels)], syms[len(rels):]
    eqs = []
    for m in mons:
        e = sp.Rational(expr.get(m, 0))
        e -= sum(lam[r] * rels[r].get(m, 0) for r in range(len(rels)))
        e -= sum(beta[b] * (1 if basis[b] == m else 0) for b in range(nb))
        eqs.append(e)
    sol = sp.solve(eqs, syms, dict=True)
    assert sol, "no reduction"
    s = sol[0]
    return [sp.nsimplify(s.get(b, b)) for b in beta]

if __name__ == "__main__":
    # cubic: (1/2)(1/3!) sum coef * int u^(a) u^(b) u
    cub = {}
    for (a, b), c in C3.items():
        key = tuple(sorted((a, b, 0)))
        cub[key] = cub.get(key, 0) + sp.Rational(c, 2 * factorial(3))
    qua = {}
    for (a, b, cc), c in C4.items():
        key = tuple(sorted((a, b, cc, 0)))
        qua[key] = qua.get(key, 0) + sp.Rational(c, 2 * factorial(4))
    # quintic: (1/2)(1/5!) 630 (4 u2 u^4 + 6 u1^2 u^3)
    qui = {(0, 0, 0, 0, 2): sp.Rational(630 * 4, 2 * 120), (0, 0, 0, 1, 1): sp.Rational(630 * 6, 2 * 120)}
    bc = reduce(cub, 3, 6, [(0, 3, 3), (2, 2, 2)])
    bq = reduce(qua, 4, 4, [(0, 0, 2, 2), (0, 1, 1, 2), (1, 1, 1, 1)])
    b5 = reduce(qui, 5, 2, [(0, 0, 0, 1, 1)])
    print("E(u) = int [ 1/2 u4^2 + (%s) u u3^2 + (%s) u2^3 + (%s) u^2 u2^2 + (%s) u u1^2 u2 + (%s) u1^4"
          " + (%s) u^3 u1^2 + 21/16 u^6 ]" % (bc[0], bc[1], bq[0], bq[1], bq[2], b5[0]))
    print("F(u) = E(u) - 1/8 int u1^4, i.e. coefficient of u1^4 in F: %s" % (bq[2] - sp.Rational(1, 8)))
