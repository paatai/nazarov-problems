# Curated by Paata Ivanisvili
# Angle sets {20,80,120,140}, {40,60,100,160} (directions multiples of 20 deg) and {60,72,96,132} (multiples of 12 deg),
# in their three cyclic orders.  chi(e^{i step k}) = (-1)^k is a real character with chi(e^{i60}) = -1.
# K = Q(cos 10) resp. Q(cos 6) contains all cosines and sines of the directions.
# Closed side vectors: s = c + t d with s_3 = 1, s_4 = t.  For each order we print
#  signs chi(u_j), numbers of + and - sides;
#  primes >= 5 dividing the norm of Res(A, l) (value of A at the zero of l) or of sin(d_2), sqrt3 or of a denominator;
#  rational solutions (a_1..a_4, N) of  sum a_j s_j = (N/3) l(s)  on the whole closed space.
import itertools
from sympy import symbols, Poly, QQ, Rational, chebyshevt, resultant, cos, pi, Matrix, factorint, igcd, invert

c = symbols('c')


class Field:
    def __init__(self, unit):          # K = Q(cos(unit deg)), unit = 10 or 6
        self.unit = unit
        m = 180 // unit                 # T_m(cos(unit)) = cos 180 = -1
        P = Poly(chebyshevt(m, c) + 1, c, domain=QQ)
        x = cos(pi * unit / 180)
        self.mp = next(f for f, e in P.factor_list()[1] if abs(f.as_expr().subs(c, x.evalf(40))) < 1e-25)
        self.deg = self.mp.degree()

    def el(self, e):
        return Poly(e, c, domain=QQ).rem(self.mp)

    def cosd(self, d):
        d = d % 360
        if d > 180:
            d = 360 - d
        return self.el(chebyshevt(d // self.unit, c)) if d % self.unit == 0 else 1 / 0

    def sind(self, d):
        return self.cosd(90 - d) if (90 - d) % self.unit == 0 else 1 / 0

    def mul(self, p, q):
        return (p * q).rem(self.mp)

    def inv(self, p):
        return Poly(invert(p, self.mp), c, domain=QQ)

    def norm(self, p):
        p = p.rem(self.mp)
        if p.is_zero:
            return Rational(0)
        r = resultant(self.mp, p, c) if p.degree() > 0 else p.LC() ** self.deg
        return Rational(r) / self.mp.LC() ** p.degree() if p.degree() > 0 else Rational(r)

    def vec(self, p):
        p = p.rem(self.mp)
        return [p.coeff_monomial(c ** j) for j in range(self.deg)]


def primes_of(q):
    q = Rational(q)
    out = set()
    for z in (q.p, q.q):
        out |= {p for p in factorint(abs(z)) if p >= 5}
    return out


for S, step, unit in (((20, 80, 120, 140), 20, 10), ((40, 60, 100, 160), 20, 10), ((60, 72, 96, 132), 12, 6)):
    F = Field(unit)
    s3i = F.inv(F.mul(F.el(2), F.sind(60)))          # 1/sqrt3 = 1/(2 sin 60)
    for perm in ((S[1], S[2], S[3]), (S[1], S[3], S[2]), (S[2], S[1], S[3])):
        a = (S[0],) + perm
        d = [0]
        for j in range(1, 4):
            d.append(d[-1] + 180 - a[j])
        chi = [(-1) ** (e // step) for e in d]
        si2 = F.inv(F.sind(d[1]))
        # columns: constant and t part
        one, zero = F.el(1), F.el(0)
        s3, s4 = (one, zero), (zero, one)
        s2 = tuple(F.mul(-(F.mul(s3[i], F.sind(d[2])) + F.mul(s4[i], F.sind(d[3]))), si2) for i in (0, 1))
        s1 = tuple(-(F.mul(s2[i], F.cosd(d[1])) + F.mul(s3[i], F.cosd(d[2])) + F.mul(s4[i], F.cosd(d[3]))) for i in (0, 1))
        s = [s1, s2, s3, s4]
        l = [sum((F.mul(F.el(chi[j]), s[j][i]) for j in range(4)), F.el(0)) for i in (0, 1)]
        C = [F.el(0)] * 3
        for i in range(4):
            for j in range(i + 1, 4):
                w = F.mul(F.el(4), F.mul(F.sind(d[j] - d[i]), F.mul(s3i, F.el(Rational(1, 2)))))
                C[0] = C[0] + F.mul(w, F.mul(s[i][0], s[j][0]))
                C[1] = C[1] + F.mul(w, F.mul(s[i][0], s[j][1]) + F.mul(s[i][1], s[j][0]))
                C[2] = C[2] + F.mul(w, F.mul(s[i][1], s[j][1]))
        C = [p.rem(F.mp) for p in C]
        # A at the zero of l: A(l_1 c - l_0 d) = l_1^2 C0 - l_0 l_1 C1 + l_0^2 C2
        Res = (F.mul(F.mul(l[1], l[1]), C[0]) - F.mul(F.mul(l[0], l[1]), C[1]) + F.mul(F.mul(l[0], l[0]), C[2])).rem(F.mp)
        nR = F.norm(Res)
        P = primes_of(nR) | primes_of(F.norm(F.sind(d[1]))) | primes_of(F.norm(F.sind(60)))
        for q in list(l) + C + [x for y in s for x in y]:
            P |= {p for v in F.vec(q) if v != 0 for p in primes_of(Rational(1) / Rational(v)) if Rational(v).q % p == 0}
        # rational solutions of sum a_j s_j(const) = N/3 l0, sum a_j s_j(t) = N/3 l1
        rows = []
        for i in (0, 1):
            cols = [F.vec(s[j][i]) for j in range(4)] + [[-v / 3 for v in F.vec(l[i])]]
            for m in range(F.deg):
                rows.append([col[m] for col in cols])
        ker = Matrix(rows).nullspace()
        print(a, 'directions', d, 'signs', chi, '#plus', chi.count(1), '#minus', chi.count(-1))
        print('   norm of Res(A,l) =', nR, ' primes >= 5 to check separately:', sorted(P))
        print('   rational identities sum a_j s_j = (N/3) l on all closed polygons:',
              [[str(v) for v in k] for k in ker] if ker else 'none')
