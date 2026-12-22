# Curated by Paata Ivanisvili
# Theorem D (Section 13): quadrilaterals whose angles are multiples of 20 degrees.
# Exact arithmetic in the cubic field K = Q(z), z = 2cos80, z^3 = 3z - 1; c = 2cos20 = 2 - z^2, c1 = 2cos40 = c - z.
# For each cyclic order: s_1, s_2, A, l as functions of (s_3, s_4) on the space of closed quadrilaterals,
#   delta = disc(A),  rho = C0 l4^2 - C1 l3 l4 + C2 l3^2,  so that disc(9nA - N^2 l^2) = 81 n^2 delta + 36 n N^2 rho.
import itertools, math, random
from fractions import Fraction as Fr


class El:
    """element x0 + x1 z + x2 z^2 of K"""
    def __init__(self, *x):
        self.x = tuple(Fr(q) for q in x) + (Fr(0),) * (3 - len(x))

    def __add__(self, o): o = el(o); return El(*[p + q for p, q in zip(self.x, o.x)])
    def __neg__(self): return El(*[-p for p in self.x])
    def __sub__(self, o): return self + (-el(o))
    def __rsub__(self, o): return el(o) - self
    __radd__ = __add__

    def __mul__(self, o):
        o = el(o)
        r = [Fr(0)] * 5
        for i, p in enumerate(self.x):
            for j, q in enumerate(o.x):
                r[i + j] += p * q
        r[2] += 3 * r[4]; r[1] -= r[4]          # z^4 = 3z^2 - z
        r[1] += 3 * r[3]; r[0] -= r[3]          # z^3 = 3z - 1
        return El(*r[:3])
    __rmul__ = __mul__

    def __eq__(self, o): return self.x == el(o).x

    def matrix(self):
        return [(self * El(*[int(i == j) for i in range(3)])).x for j in range(3)]

    def norm(self):
        (a, b, c), (d, e, f), (g, h, i) = self.matrix()
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)

    def inv(self):
        # adjugate through conjugate-free linear algebra: solve self * y = 1
        m = [[self.matrix()[j][i] for j in range(3)] + [Fr(int(i == 0))] for i in range(3)]
        for i in range(3):
            q = next(r for r in range(i, 3) if m[r][i] != 0)
            m[i], m[q] = m[q], m[i]
            m[i] = [v / m[i][i] for v in m[i]]
            for r in range(3):
                if r != i:
                    m[r] = [v - m[r][i] * w for v, w in zip(m[r], m[i])]
        y = El(*[m[i][3] for i in range(3)])
        assert self * y == 1
        return y

    def __float__(self):
        z = 2 * math.cos(math.radians(80))
        return float(self.x[0]) + float(self.x[1]) * z + float(self.x[2]) * z * z

    def __repr__(self):
        return '(' + ', '.join(str(q) for q in self.x) + ')'


def el(o): return o if isinstance(o, El) else El(o)


z = El(0, 1)
c = 2 - z * z
c1 = c - z
beta = (1 + c1).inv()                                     # sin20/sin60
sig = [El(0), beta]
while len(sig) < 18:
    sig.append(c * sig[-1] - sig[-2])                     # sin(20k)/sin60
assert sig[3] == 1 and sig[9] == 0 and all(sig[k] == -sig[18 - k] for k in range(1, 18))
assert all(abs(float(sig[k]) - math.sin(math.radians(20 * k)) / math.sin(math.radians(60))) < 1e-12 for k in range(18))
# the relations between c, c1, z quoted in the text
assert c * c == 2 + c1 and c1 * c1 == 2 + z and z * z == 2 - c and c * c1 == c + 1 and c * z == 1 - z and c1 * z == c1 - 1
S = lambda k: sig[k % 18]


def data(a):
    """a: angles in units of 20 degrees; everything as (coefficient of s_3, coefficient of s_4)"""
    d = [0]
    for q in range(1, 4):
        d.append(d[-1] + 9 - a[q])
    assert (d[-1] + 9 - a[0]) == 18
    b = lambda i, j: S(d[j - 1] - d[i - 1])
    q = b(1, 2).inv()
    s1 = (b(2, 3) * q, b(2, 4) * q)
    s2 = (-(b(1, 3) * q), -(b(1, 4) * q))
    s = [s1, s2, (el(1), el(0)), (el(0), el(1))]
    for i in (1, 2):                                      # closing: cross products with u_1 and u_2
        for e in (0, 1):
            assert sum((s[j][e] * b(i, j + 1) for j in range(4)), El(0)) == 0
    C = [El(0), El(0), El(0)]
    for i, j in itertools.combinations(range(4), 2):
        w = b(i + 1, j + 1)
        C[0] = C[0] + w * s[i][0] * s[j][0]
        C[1] = C[1] + w * (s[i][0] * s[j][1] + s[i][1] * s[j][0])
        C[2] = C[2] + w * s[i][1] * s[j][1]
    sign = [(-1) ** e for e in d]
    l = tuple(sum((sign[j] * s[j][e] for j in range(4)), El(0)) for e in (0, 1))
    delta = C[1] * C[1] - 4 * C[0] * C[2]
    rho = C[0] * l[1] * l[1] - C[1] * l[0] * l[1] + C[2] * l[0] * l[0]
    sines = Fr(16, 3) * math.sin(math.radians(20 * a[0])) * math.sin(math.radians(20 * a[2])) \
        * math.sin(math.radians(20 * a[3])) / math.sin(math.radians(20 * a[1]))
    assert abs(float(delta) - sines) < 1e-12              # formula (9)
    return d, sign, s, C, l, delta, rho


def float_check(a, d, sign, s, C, l, trials=200):
    """closing, area (shoelace) and l at random (s_3, s_4), in floating point"""
    worst = 0
    for _ in range(trials):
        x, y = random.uniform(-1, 1), random.uniform(-1, 1)
        L = [float(p) * x + float(q) * y for p, q in s]
        P, pts = 0j, []
        for j in range(4):
            pts.append(P)
            P += L[j] * complex(math.cos(math.radians(20 * d[j])), math.sin(math.radians(20 * d[j])))
        area = sum((pts[i].conjugate() * pts[(i + 1) % 4]).imag for i in range(4)) / 2
        A = float(C[0]) * x * x + float(C[1]) * x * y + float(C[2]) * y * y
        ell = sum(e * v for e, v in zip(sign, L))
        worst = max(worst, abs(P), abs(4 * area / math.sqrt(3) - A), abs(ell - float(l[0]) * x - float(l[1]) * y))
    return worst


if __name__ == '__main__':
    random.seed(2)
    main = {(20, 80, 120, 140): (Fr(4, 3) * (c - 1) * (c - 1), -2 * (c - 1) * (c - 1)),
            (20, 80, 140, 120): (Fr(4, 3) * (c - 1) * (c - 1), -2 * (c - 1) * (c - 1)),
            (40, 60, 100, 160): (el(Fr(4, 3)), el(2))}
    other = [(20, 120, 80, 140), (40, 60, 160, 100), (40, 100, 60, 160), (60, 80, 120, 100), (60, 120, 100, 80), (60, 120, 80, 100)]
    for deg in list(main) + other:
        a = tuple(q // 20 for q in deg)
        d, sign, s, C, l, delta, rho = data(a)
        print(deg, 'directions', [20 * q for q in d], 'signs', sign)
        print('   floating-point check of closing, area, l: %.1e' % float_check(a, d, sign, s, C, l))
        print('   s_1 =', s[0], ' s_2 =', s[1], ' in the basis 1, z, z^2, coefficients of s_3, s_4')
        print('   l =', l, ' A =', C)
        print('   delta = %s ~ %.6f, rho = %s ~ %.6f, norm(delta) = %s, norm(rho) = %s'
              % (delta, float(delta), rho, float(rho), delta.norm(), rho.norm()))
        if deg in main:
            assert (delta, rho) == main[deg]
            print('   equal to the closed forms of Section 13: True')

    # closed forms of s_1, s_2, l, A printed in Section 13
    def same(deg, s1, s2, l, A):
        D = data(tuple(q // 20 for q in deg))
        ok = all(el(p) == q for p, q in zip(s1 + s2 + l + A, D[2][0] + D[2][1] + D[4] + tuple(D[3])))
        print(deg, 'formulas of the table in Section 13 agree:', ok)
        assert ok
    same((20, 80, 120, 140), (c - 1, 1), (-z, z), (c + z, 2 - z), (-z, 2 * z, beta))
    same((20, 80, 140, 120), (1 - z, 1), (z - 1, z), (1 - 2 * z, 2 - z), (-(beta * c * (1 - z)), 2 * beta * (1 - z), beta))
    same((40, 60, 100, 160), (beta * (c + 1), beta * (c + 1)), (beta, beta * c), (1 + c1, c - 1),
         (Fr(1, 3) * (1 + z), Fr(2, 3) * (1 + c1), Fr(1, 3) * (1 + c1)))

    # arithmetic of part (c), brute force for the primes 5 <= p < 2000
    primes = [p for p in range(5, 2000) if all(p % q for q in range(2, int(p ** .5) + 1))]
    sq = lambda m: m >= 0 and math.isqrt(m) ** 2 == m
    minus = [(p, N) for p in primes for N in range(1, p + 1, 2) if sq(p * (3 * p - 2 * N * N))]
    plus = [(p, N) for p in primes for N in range(1, p + 1, 2) if sq(p * (3 * p + 2 * N * N))]
    print('p(3p-2N^2) a square, 5 <= p < 2000:', minus)
    print('p(3p+2N^2) a square, 5 <= p < 2000:', plus[:12], '... all with N = p:', all(p == N for p, N in plus), ' smallest p:', plus[0][0])
    # signs of the coefficients of p l^2 - 9A for (40,60,100,160) at p = 11 (they increase with p)
    D = data((2, 3, 5, 8))
    l, C = D[4], D[3]
    print('p = 11: coefficients of p l^2 - 9A:', [round(float(q), 4) for q in
          (11 * l[0] * l[0] - 9 * C[0], 22 * l[0] * l[1] - 9 * C[1], 11 * l[1] * l[1] - 9 * C[2])])
