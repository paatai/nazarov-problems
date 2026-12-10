"""Hostile audit F: sparse integer polynomials with packed-integer monomials (written from scratch; imports nothing
from the project).

A monomial is a Python int in which the exponent of variable number i occupies bits [B*i, B*(i+1)), B = 8.  The product
of two monomials is the sum of the two ints (no carries as long as every exponent stays below 2**B; `Ring.check` guards
this).  A polynomial is a dict {monomial int: nonzero int coefficient}.
"""

B = 8
MASK = (1 << B) - 1


class Ring:
    def __init__(self, keys):
        self.keys = list(keys)
        self.pos = {k: i for i, k in enumerate(self.keys)}
        assert len(self.pos) == len(self.keys)

    # ---- construction
    def var(self, key):
        return {1 << (B * self.pos[key]): 1}

    def mono_from_exps(self, pairs):
        """pairs: iterable of (key, exponent)."""
        m = 0
        for k, e in pairs:
            assert 0 <= e <= MASK
            m += e << (B * self.pos[k])
        return m

    def exps(self, m):
        """monomial int -> list of (key, exponent)."""
        out = []
        i = 0
        while m:
            e = m & MASK
            if e:
                out.append((self.keys[i], e))
            m >>= B
            i += 1
        return out

    def degree(self, m):
        d = 0
        while m:
            d += m & MASK
            m >>= B
        return d

    def check(self, p):
        for m in p:
            for _, e in self.exps(m):
                assert e < (1 << (B - 1)), 'exponent overflow risk'
        return True


def const(c):
    return {0: c} if c else {}


def add(*ps):
    r = {}
    for p in ps:
        for m, c in p.items():
            s = r.get(m, 0) + c
            if s:
                r[m] = s
            else:
                r.pop(m, None)
    return r


def addto(r, p, scale=1):
    """r += scale * p in place."""
    for m, c in p.items():
        s = r.get(m, 0) + scale * c
        if s:
            r[m] = s
        else:
            r.pop(m, None)
    return r


def scal(c, p):
    return {m: c * v for m, v in p.items()} if c else {}


def neg(p):
    return {m: -v for m, v in p.items()}


def sub(p, q):
    return add(p, neg(q))


def mul2(p, q):
    if len(p) > len(q):
        p, q = q, p
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = m1 + m2
            s = r.get(m, 0) + c1 * c2
            if s:
                r[m] = s
            else:
                r.pop(m, None)
    return r


def mul(*ps):
    r = {0: 1}
    for p in ps:
        r = mul2(r, p)
    return r


def psum(ps):
    r = {}
    for p in ps:
        addto(r, p)
    return r


def evaluate(ring, p, point):
    """exact value of p at point (dict key -> number)."""
    tot = 0
    for m, c in p.items():
        t = c
        for k, e in ring.exps(m):
            t *= point[k] ** e
        tot += t
    return tot
