# Curated by Paata Ivanisvili
# Exact arithmetic in Q(w), w = e^{i 15 deg}, minimal polynomial w^8 - w^4 + 1.
# It contains K = Q(sqrt2, sqrt3) (the real numbers cos 15m, sin 15m), i = w^6 and zeta_8 = w^3.
from fractions import Fraction as Fr
import cmath, math


class E:
    __slots__ = ('x',)

    def __init__(self, x=()):
        self.x = tuple(Fr(v) for v in x) + (Fr(0),) * (8 - len(x))

    @staticmethod
    def of(o):
        return o if isinstance(o, E) else E((o,))

    def __add__(self, o):
        o = E.of(o)
        return E([a + b for a, b in zip(self.x, o.x)])
    __radd__ = __add__

    def __neg__(self):
        return E([-a for a in self.x])

    def __sub__(self, o):
        return self + (-E.of(o))

    def __rsub__(self, o):
        return E.of(o) - self

    def __mul__(self, o):
        o = E.of(o)
        r = [Fr(0)] * 15
        for i, a in enumerate(self.x):
            if a:
                for j, b in enumerate(o.x):
                    if b:
                        r[i + j] += a * b
        for m in range(14, 7, -1):          # w^8 = w^4 - 1
            c = r[m]
            if c:
                r[m] = Fr(0)
                r[m - 4] += c
                r[m - 8] -= c
        return E(r[:8])
    __rmul__ = __mul__

    def __eq__(self, o):
        return self.x == E.of(o).x

    def __hash__(self):
        return hash(self.x)

    def conj(self, k):
        """automorphism w -> w^k, k coprime to 24"""
        s = E()
        for i, a in enumerate(self.x):
            if a:
                s = s + a * W(i * k)
        return s

    def norm(self):
        r = E((1,))
        for k in (1, 5, 7, 11, 13, 17, 19, 23):
            r = r * self.conj(k)
        assert all(v == 0 for v in r.x[1:])
        return r.x[0]

    def inv(self):
        r = E((1,))
        for k in (5, 7, 11, 13, 17, 19, 23):
            r = r * self.conj(k)
        n = (self * r).x
        assert n[0] != 0 and all(v == 0 for v in n[1:])
        return r * (Fr(1) / n[0])

    def __complex__(self):
        w = cmath.exp(1j * math.pi / 12)
        return sum(float(a) * w ** i for i, a in enumerate(self.x))

    def __repr__(self):
        return 'E' + str([str(a) for a in self.x])


_P = {}


def W(m):
    m %= 24
    if m not in _P:
        r = E((1,))
        for _ in range(m):
            r = r * E((0, 1))
        _P[m] = r
    return _P[m]


I = W(6)
HALF = Fr(1, 2)
cos = lambda m: (W(m) + W(-m)) * HALF              # cos(15 m degrees)
sin = lambda m: (W(m) - W(-m)) * HALF * (-I)       # sin(15 m degrees)
S2, S3 = 2 * cos(3), 2 * cos(2)
assert S2 * S2 == 2 and S3 * S3 == 3 and I * I == -1
assert all(abs(complex(sin(m)) - math.sin(math.radians(15 * m))) < 1e-12 and
           abs(complex(cos(m)) - math.cos(math.radians(15 * m))) < 1e-12 for m in range(24))
