# Curated by Paata Ivanisvili
"""Exact symbolic verification of the identity (3.5) of constructor_A.md (certificate for the case q = 4).

Every element of the union of four finite sets A,B,C,D with A+B+C+D = 0 (symmetric difference) lies in exactly two or in all four of
the sets.  Unknowns: the numbers of elements in the regions AB, CD, AC, BD, AD, BC (exactly these two sets) and in all four (e).
K(A,B;C,D) is written as a polynomial in the seven unknowns, by the formulas (3.6)-(3.7) of the text, and the difference
    (s/4+4) X - K(A,B;C,D) - K(A,C;B,D) - K(A,D;B,C)
is expanded.  It must be the zero polynomial in each of the three cases: no empty set, one empty set, two empty sets.
usage: python3 verify_polynomials.py            (only integers and rational numbers; polynomials are dictionaries)
"""
from fractions import Fraction as Fr
from itertools import product

from certificate_data import G, check_positive_definite

VARS = ["AB", "CD", "AC", "BD", "AD", "BC", "e"]


class P:                                                        # polynomials: exponent vector -> rational coefficient
    def __init__(self, c=None):
        self.c = {k: v for k, v in (c or {}).items() if v != 0}

    @staticmethod
    def of(x):
        return x if isinstance(x, P) else P({(0,) * 7: Fr(x)})

    def __add__(self, o):
        r = dict(self.c)
        for k, v in P.of(o).c.items():
            r[k] = r.get(k, 0) + v
        return P(r)
    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.c.items()})

    def __sub__(self, o):
        return self + (-P.of(o))

    def __rsub__(self, o):
        return P.of(o) - self

    def __mul__(self, o):
        r = {}
        for k, v in self.c.items():
            for l, u in P.of(o).c.items():
                m = tuple(x + y for x, y in zip(k, l))
                r[m] = r.get(m, 0) + v * u
        return P(r)
    __rmul__ = __mul__

    def degree(self):
        return max((sum(k) for k in self.c), default=-1)


def var(name):
    return P({tuple(int(v == name) for v in VARS): Fr(1)})


def form(M, x, y):
    return sum((M[i][j] * P.of(x[i]) * P.of(y[j]) for i in range(len(x)) for j in range(len(y))), P())


def region(n, x, y):
    return n.get(x + y, n.get(y + x))


def size(n, x):
    return sum((region(n, x, y) for y in "ABCD" if y != x), P()) + n["e"]


def K(n, x, y, z, w):
    """K(x,y;z,w) for four non-empty sets, formula (3.6)"""
    a, b, c, d = (size(n, u) for u in (x, y, z, w))
    p, q, e = region(n, x, y) + n["e"], region(n, z, w) + n["e"], n["e"]
    # regions of U: (number, side in {x,y}, side in {z,w}, o, o')
    R = [(region(n, x, z), 0, 0, b, d), (region(n, x, w), 0, 1, b, c), (region(n, y, z), 1, 0, a, d), (region(n, y, w), 1, 1, a, c)]
    u = sum((r[0] for r in R), P())
    tot = form(G["0"], (a * b - p, 0), (c * d - q, 0))
    tot += e * form(G["1e"], (a * b - 1, p - 1, u), (c * d - 1, q - 1, u))
    for m, _, _, o, o1 in R:
        tot += m * form(G["1o"], (a * b, p, o - p, 0), (c * d, q, o1 - q, 0))
        tot += m * e * form(G["2oe"], (1, o), (1, o1))
    for i, j in product(range(4), repeat=2):                     # ordered pairs of distinct elements of U
        num = R[i][0] * (R[j][0] - (1 if i == j else 0))
        v = (R[i][3], 0, 0) if R[i][1] == R[j][1] else (0, 1, 0)
        v1 = (R[i][4], 0, 0) if R[i][2] == R[j][2] else (0, 1, 0)
        tot += num * form(G["2oo"], v, v1)
        v = (1, 0) if R[i][1] == R[j][1] else (0, 1)
        v1 = (1, 0) if R[i][2] == R[j][2] else (0, 1)
        tot += Fr(1, 2) * num * e * form(G["3ooe"], v, v1)
    tot += e * (e - 1) * form(G["2ee"], (1, a + b), (1, c + d))
    for i, j, k in product(range(4), repeat=3):                  # ordered triples of distinct elements of U
        num = R[i][0] * (R[j][0] - (1 if i == j else 0)) * (R[k][0] - (1 if k == i else 0) - (1 if k == j else 0))
        v, v1 = ([[int(t.count(s) == 1) for s in t] if len(set(t)) == 2 else [0, 0, 0]
                  for t in ([R[l][side] for l in (i, j, k)] for side in (1, 2))])
        tot += Fr(1, 6) * num * form(G["3ooo"], v, v1)
    tot += Fr(1, 2) * u * e * (e - 1) * G["3oee"][0][0]
    tot += Fr(1, 6) * e * (e - 1) * (e - 2) * G["3eee"][0][0]
    return tot


def K_one_empty(n, y, z, w):
    """K(0,y;z,w), z and w non-empty, y = z+w (so all elements of y lie in exactly one of z, w), formula (3.7)"""
    b, c, d, q = size(n, y), size(n, z), size(n, w), region(n, z, w) + n["e"]
    R = [(region(n, y, z), d), (region(n, y, w), c)]
    tot = form(G["0"], (0, b), (c * d - q, 0))
    for m, o1 in R:
        tot += m * form(G["1o"], (b, 0, 0, 1), (c * d, q, o1 - q, 0))
    for i, j in product(range(2), repeat=2):
        num = R[i][0] * (R[j][0] - (1 if i == j else 0))
        tot += num * form(G["2oo"], (0, 0, 1), (R[i][1], 0, 0) if i == j else (0, 1, 0))
    return tot


print("Curated by Paata Ivanisvili")
print("Output of verify_polynomials.py (exact rational arithmetic)")
check_positive_definite()
n = {v: var(v) for v in VARS}
a, b, c, d = (size(n, u) for u in "ABCD")
inter = lambda x, y: region(n, x, y) + n["e"]
X = 3 * a * b * c * d - inter("A", "B") * inter("C", "D") - inter("A", "C") * inter("B", "D") - inter("A", "D") * inter("B", "C")
left = (Fr(1, 4) * (a + b + c + d) + 4) * X
right = K(n, "A", "B", "C", "D") + K(n, "A", "C", "B", "D") + K(n, "A", "D", "B", "C")
assert (left - right).c == {}
print("no empty set  : both sides are the same polynomial (degree %d, %d monomials)" % (left.degree(), len(left.c)))
z = P()
n1 = {"AB": z, "AC": z, "AD": z, "e": z, "CD": var("CD"), "BD": var("BD"), "BC": var("BC")}
b, c, d = (size(n1, u) for u in "BCD")
left = (Fr(1, 4) * (b + c + d) + 4) * (3 * b * c * d)
right = K_one_empty(n1, "B", "C", "D") + K_one_empty(n1, "C", "B", "D") + K_one_empty(n1, "D", "B", "C")
assert (left - right).c == {}
print("one empty set : both sides are the same polynomial (degree %d, %d monomials)" % (left.degree(), len(left.c)))
s = var("BC")
left = (Fr(1, 2) * s + 4) * (3 * s * s)
right = 2 * (form(G["0"], (0, s), (0, s)) + s * form(G["1o"], (s, 0, 0, 1), (s, 0, 0, 1)) + s * (s - 1) * form(G["2oo"], (0, 0, 1), (0, 0, 1)))
assert (left - right).c == {}
print("two empty sets: both sides are the same polynomial (degree %d, %d monomials)" % (left.degree(), len(left.c)))
print("ALL CHECKS PASSED")
