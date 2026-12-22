# Curated by Paata Ivanisvili
# Audit 1, test 4: end-to-end test of Sections 7-10 for general (N,p).
# True separatrices of the unperturbed map, J corrections on both sides, the function R of Section 10.3,
# and then the chord lengths of the body: max |l_K(v + 2 pi/N) - l_K(v)| against max |R(v + 2 pi/N) - R(v)|.
# usage: python3 t4_bodies.py N p delta J
import sys, random, time
from mpmath import mp, mpf, exp, log, pi, sin, cos, atan, nstr, chebyt, floor
from disc import Disc
from correction import Side

mp.dps = 46
N, p, delta, J = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4])
random.seed(5)
D = Disc(N, p, delta, K=60)
kap, lam, per = D.kap, D.lam, D.per
z0 = mpf('0.1') * 4 / N
X0 = -log(z0) / kap
t00 = time.time()


class Cheb:
    """Chebyshev interpolation on [a,b] of a function given by its values at the nodes, and its primitive that vanishes at a"""

    def __init__(self, fv, a, b):
        self.a, self.b, M = a, b, len(fv)
        tab = [cos(pi * k / (2 * M)) for k in range(4 * M)]
        self.vals = fv
        c = [2 * sum(fv[k] * tab[(j * (2 * k + 1)) % (4 * M)] for k in range(M)) / M for j in range(M)]
        c[0] /= 2
        C = [mpf(0)] * (M + 1)
        for j in range(M):
            if j == 0:
                C[1] += c[0]
            elif j == 1:
                C[2] += c[1] / 4
            else:
                C[j + 1] += c[j] / (2 * (j + 1))
                C[j - 1] -= c[j] / (2 * (j - 1))
        self.c, self.C = c, [v * (b - a) / 2 for v in C]
        self.off = mpf(0)
        self.off = self.prim(a)

    @staticmethod
    def nodes(a, b, M):
        return [(a + b) / 2 + (b - a) / 2 * cos(pi * (2 * k + 1) / (2 * M)) for k in range(M)]

    def _ev(self, c, x):
        t = (2 * x - self.a - self.b) / (self.b - self.a)
        b1 = b2 = mpf(0)
        for v in reversed(c[1:]):
            b1, b2 = 2 * t * b1 - b2 + v, b1
        return t * b1 - b2 + c[0]

    def __call__(self, x):
        return self._ev(self.c, x)

    def deriv(self, x):
        if not hasattr(self, 'd'):
            M, d = len(self.c), [mpf(0)] * (len(self.c) + 2)
            for j in range(M - 1, 0, -1):
                d[j - 1] = d[j + 1] + 2 * j * self.c[j]
            d[0] /= 2
            self.d = [v * 2 / (self.b - self.a) for v in d[:M]]
        return self._ev(self.d, x)

    def prim(self, x):
        return self._ev(self.C, x) - self.off


class Loop:
    """the invariant curve of type s from (per,0) to (0,0)"""

    def __init__(self, s):
        self.s = s
        self.S = Side(D, s)
        self.vs = mpf('0.1') * 4 / N
        self.zs = D.cYinv(s, self.vs)
        # offset between orbit parameter T and position near (0,0)
        T = mpf(0)
        while self.point(T)[0] > z0:
            T += 1
        self.T0 = T - D.pos(s, self.point(T)[0])

    def point(self, T):
        n = int(floor(T))
        z = self.zs * exp(kap * (T - n))
        s = self.s
        a, b = D.cY(s, z), D.cY(s, lam * z)
        y, q = per - a, D.G(s, b - a)               # Lemma 9.2(a)
        for _ in range(n):
            y, q = self.S.step(y, q)
        return y, q

    def solve(self, F, T):
        a, b = T, T + mpf('1e-8')
        fa, fb = F(a), F(b)
        for _ in range(40):
            if fb == fa:
                break
            c = b - fb * (b - a) / (fb - fa)
            a, fa, b = b, fb, c
            if abs(b - a) < mpf(10) ** (-mp.dps + 9):
                break
            fb = F(b)
        return b

    def close(self, J, M=320):
        # the points of the arriving curve at the Chebyshev nodes of the first window; they are advanced by 10 steps per window.
        # (Their positions differ from the nodes of the next window by less than 1e-9, which is irrelevant for the choice of b.)
        s = self.s
        st = []
        for x in Cheb.nodes(X0, X0 + 3, M):
            T = self.solve(lambda T: D.pos(s, self.point(T)[0]) - x, x + self.T0)
            st.append(self.point(T))
        for j in range(J + 1):
            X = X0 + 10 * j
            nod = Cheb.nodes(X, X + 3, M)
            co = [self.S.coords(y, q) for (y, q) in st]
            xi = Cheb([c[0] - t for c, t in zip(co, nod)], X, X + 3)
            dE = [r * D.dY(s, x) for (x, r) in co]                                   # E' at the position x
            ch = Cheb([v * (1 + xi.deriv(t)) for v, t in zip(dE, nod)], X, X + 3)    # dE/dt, x = t + xi(t)

            def pot(x):
                t = x
                for _ in range(200):
                    t1 = x - xi(t)
                    if abs(t1 - t) < mpf(10) ** -36:
                        break
                    t = t1
                return ch.prim(t)
            e = max(abs(v) for v in dE)
            mean = pot(X + mpf('1.7')) - pot(X + mpf('0.7'))
            tail = max(abs(v) for v in ch.c[-6:]) / max(abs(v) for v in ch.c)
            print('  s=%+d  window %d at zeta*N/4=%s : sup|E\'| = %s   |int over a period|/sup = %s   (interpolation tail %s, sup|xi| %s)  [%.0fs]' % (
                s, j, nstr(exp(-kap * X) * N / 4, 3), nstr(e, 4), nstr(abs(mean) / e, 2), nstr(tail, 1), nstr(max(abs(v) for v in xi.vals), 1), time.time() - t00), flush=True)
            if j < J:
                a, b = X + mpf('0.75'), X + mpf('2.25')
                Es = Cheb([pot(x) for x in Cheb.nodes(a, b, 240)], a, b)
                self.S.add_correction(X, Es, nq=400)
                for _ in range(10):
                    st = [self.S.step(y, q) for (y, q) in st]

    def w(self, y, other):
        """w_s(y); near per the leaving curve of the other side, formula (10.3)"""
        v = per - y
        if v < self.vs * mpf('0.9'):
            t = D.pos(self.s, v)                     # time of type s = -(-s) at the other end
            return other.S.wt(other.S.Mt(t))
        # find T with first coordinate y
        T = self.solve(lambda T: self.point(T)[0] - y, D.pos(self.s, y) + self.T0 if y < z0 else self.guess(y))
        return self.point(T)[1]

    def guess(self, y):
        lo, hi = mpf(0), mpf(1)
        while self.point(hi)[0] > y:
            lo, hi = hi, hi + 1
        for _ in range(12):
            m = (lo + hi) / 2
            if self.point(m)[0] > y:
                lo = m
            else:
                hi = m
        return (lo + hi) / 2


print('N=%d p=%d delta=%s: beta=pi*%d/%d, radius sec(beta)=%s, kappa=%s' % (N, p, delta, p, N, nstr(1 / cos(D.beta), 6), nstr(kap, 5)))
LP, LM = Loop(1), Loop(-1)
LP.close(J)
LM.close(J)


def R(u):
    u = u - 2 * per * floor(u / (2 * per))
    if u <= per:
        return D.tb - LM.w(u, LP) / D.c2             # U(u) = tan b - w_-(u)/(2cos^2 b)
    return D.tb + LP.w(2 * per - u, LM) / D.c2       # L(u-per) = tan b + w_+(2per-u)/(2cos^2 b)


def ell(v):
    """(2.3)"""
    g = lambda th: th + 2 * atan(R(th)) - v
    a, b = v - 2 * D.beta - mpf('0.01'), v - 2 * D.beta + mpf('0.01')
    ga, gb = g(a), g(b)
    for _ in range(40):
        if gb == ga:
            break
        c = b - gb * (b - a) / (gb - ga)
        a, ga, b = b, gb, c
        if abs(b - a) < mpf(10) ** (-32):
            break
        gb = g(b)
    return R(v) + R(b)


worst, asym = mpf(0), mpf(0)
pts = [per * mpf(random.random()) * 2 for _ in range(4)] + [per * mpf('0.02'), per * mpf('0.985'), per * mpf('1.015'), per * mpf('1.99')]
for v in pts:
    d = abs(ell(v + per) - ell(v))
    worst = max(worst, d)
    asym = max(asym, abs(R(v + per) - R(v)))
print('  max |l(v+2pi/N)-l(v)| over %d values v = %s ;  max |R(v+2pi/N)-R(v)| = %s   [%.0fs]' % (len(pts), nstr(worst, 3), nstr(asym, 3), time.time() - t00))
