# Curated by Paata Ivanisvili
"""Numerical construction (NOT rigorous) of the candidate for the Bellman function on (1, sqrt 3).

Arcs I_s are indexed by dyadic rationals s >= 0:  I_0 = {1} (corner), I_{i+1} comes from the pairs (a,b) with
a in I_i, b >= sqrt 3, and for s not an integer I_s comes from the two dyadic neighbours s^-, s^+ of s.
Every arc carries L(x) = log(-B'(x) e^{x^2/2}) and the value v(x) as polynomials.
Arithmetic: python-flint arb used as a multiprecision float (midpoints only).
"""
from fractions import Fraction as Fr
from flint import arb, arb_poly, ctx
ctx.prec = 170

def m_(x):
    return x.mid() if isinstance(x, arb) else arb(x)

ONE = arb(1)
S3 = arb(3).sqrt().mid()
SQPI2 = (arb.pi() / 2).sqrt().mid()
SQ2 = arb(2).sqrt().mid()

def phi(x):
    return (-(x * x) / 2).exp().mid()

def Phi(x):
    return (SQPI2 * (x / SQ2).erfc()).mid()

def M(a, b):
    d = b - a
    return ((a + b) / (4 + d * d).sqrt()).mid()

def R(a, b):
    h = (b - a) / 2
    d = 1 + h * h
    m2 = (a + h) * (a + h) / d
    return ((1 - a * h).log() - 3 * d.log() / 2 + (b * b - m2) / 2).mid()

def P(a, b):
    h = (b - a) / 2
    d = 1 + h * h
    m2 = (a + h) * (a + h) / d
    return ((1 + b * h).log() - 3 * d.log() / 2 + (a * a - m2) / 2).mid()

def g(x, s):
    """g = R - P = 2 x s/(1-s^2) - 2 artanh(x s)."""
    y = x * s
    return (2 * y / (1 - s * s) - ((1 + y) / (1 - y)).log()).mid()

def X(x, s):
    return ((x + s) / (1 - s * s).sqrt()).mid()

def contact_sequence(N=26, sweeps=12):
    """Eriksson's contact sequence a_i, b_i (a_0 = 1) and log c."""
    z = [arb("0.7994809936")] * (N + 1)
    z[0] = arb("1.1227705739")
    z[1] = arb("0.9116810633"); z[2] = arb("0.828953"); z[3] = arb("0.805908")
    for it in range(sweeps):
        a = [ONE]
        for i in range(N):
            t = S3 - a[i]
            a.append(M(a[i], a[i] + 2 * t * z[i]))
        # solve R(a_i,b_i) = g(a_{i+1},b_{i+1}) backwards
        for i in range(N - 1, -1, -1):
            t1 = S3 - a[i + 1]
            b1 = a[i + 1] + 2 * t1 * z[i + 1]
            target = (R(a[i + 1], b1) - P(a[i + 1], b1)).mid()
            t = S3 - a[i]
            zi = z[i]
            for k in range(60):
                b = a[i] + 2 * t * zi
                f = R(a[i], b) - target
                e = arb("1e-20")
                fp = (R(a[i], b + 2 * t * e) - R(a[i], b)) / e
                dz = (f / fp).mid()
                zi = (zi - dz).mid()
                if abs(float(dz)) < 1e-40:
                    break
            z[i] = zi
    a = [ONE]; b = []
    for i in range(N):
        t = S3 - a[i]
        b.append((a[i] + 2 * t * z[i]).mid())
        a.append(M(a[i], b[i]))
    # c = 1/(2 F(1)), F(a_i) = 2F(a_{i+1}) - Phi(b_i), F(a_N) ~ Phi(a_N)
    F = Phi(a[N])
    for i in range(N - 1, -1, -1):
        F = (2 * F - Phi(b[i])).mid()
    c = (1 / (2 * F)).mid()
    return a, b, z, c

_cheb = {}
def cheb_basis(deg):
    """nodes, cosine matrix and Chebyshev polynomials of degree <= deg (integer coefficients)."""
    if deg not in _cheb:
        n = deg + 1
        ys = [(arb.pi() * (2 * k + 1) / (2 * n)).cos().mid() for k in range(n)]
        cm = [[(arb.pi() * j * (2 * k + 1) / (2 * n)).cos().mid() for k in range(n)] for j in range(n)]
        T = [[1], [0, 1]]
        for j in range(2, n):
            p = [0] + [2 * u for u in T[j - 1]]
            for i, u in enumerate(T[j - 2]):
                p[i] -= u
            T.append(p)
        _cheb[deg] = (ys, cm, T)
    return _cheb[deg]

def cheb_fit(vals, deg):
    ys, cm, T = cheb_basis(deg)
    n = deg + 1
    co = [arb(0)] * n
    for j in range(n):
        cj = sum((cm[j][k] * vals[k] for k in range(n)), arb(0)) * 2 / n
        if j == 0: cj = cj / 2
        cj = cj.mid()
        for i, u in enumerate(T[j]):
            if u: co[i] = (co[i] + cj * u).mid()
    return arb_poly(co)

class Arc:
    def __init__(self, s):
        self.s = s
    def fit(self, xl, xr, func, deg):
        """func(x) -> (L, v)."""
        self.xl, self.xr = m_(xl), m_(xr)
        self.xc = ((self.xl + self.xr) / 2).mid(); self.hw = ((self.xr - self.xl) / 2).mid()
        ys, Ls, Vs = [], [], []
        for k in range(deg + 1):
            y = cheb_basis(deg)[0][k]
            L, v = func((self.xc + self.hw * y).mid())
            ys.append(y); Ls.append(L); Vs.append(v)
        self.Lp = cheb_fit(Ls, deg)
        self.Vp = cheb_fit(Vs, deg)
        self.dLp = arb_poly([c.mid() for c in self.Lp.derivative()])
        self.deg = deg
    def y(self, x):
        return ((x - self.xc) / self.hw).mid()
    def L(self, x):
        return self.Lp(self.y(x)).mid()
    def v(self, x):
        return self.Vp(self.y(x)).mid()
    def kap(self, x):
        return (self.dLp(self.y(x)) / self.hw).mid()
    def inv(self, ell, x0=None):
        x = self.xc if x0 is None else x0
        for k in range(60):
            dx = ((self.L(x) - ell) / self.kap(x)).mid()
            x = (x - dx).mid()
            if hasattr(self, 'xl'):
                if x < self.xl: x = self.xl
                if x > self.xr: x = self.xr
            if abs(float(dx)) < 1e-42:
                break
        return x

class Corner(Arc):
    """the corner x = 1 (value 1/2), slope free."""
    def __init__(self):
        self.s = Fr(0); self.q = self.r = self.xc = ONE
    def v(self, x):
        return arb("0.5")
    def L(self, x):
        raise ValueError

def s_from_a(x, a):
    """s with X(x,-s) = a (smaller root)."""
    return ((x - a * (1 + a * a - x * x).sqrt()) / (1 + a * a)).mid()

def s_from_b(x, b):
    return ((b * (1 + b * b - x * x).sqrt() - x) / (1 + b * b)).mid()

def solve_pair(A, B, x, s0, logc=None, c=None):
    """critical pair a = X(x,-s) on arc A, b = X(x,s) on arc B (B None: Gaussian side). Returns s,a,b,L,v."""
    if isinstance(A, Corner):
        b = (((1 + x * x) - 2 * x * (2 - x * x).sqrt()) / (x * x - 1)).mid()
        a = ONE
        Lb, vb = (logc, (c * Phi(b)).mid()) if B is None else (B.L(b), B.v(b))
        s = ((b - a) / (4 + (b - a) * (b - a)).sqrt()).mid()
        return s, a, b, (Lb - R(a, b)).mid(), ((A.v(a) + vb) / 2).mid()
    s = s0
    for k in range(80):
        w = 1 - s * s
        a = X(x, -s); b = X(x, s)
        w32 = w * w.sqrt()
        if B is None:
            Lb, kb = logc, arb(0)
        else:
            Lb, kb = B.L(b), B.kap(b)
        N = Lb - A.L(a) - g(x, s)
        dN = kb * (1 + x * s) / w32 + A.kap(a) * (1 - x * s) / w32 - (2 * x * (1 + s * s) / (w * w) - 2 * x / (1 - x * x * s * s))
        ds = (N / dN).mid()
        s = (s - ds).mid()
        if abs(float(ds)) < 1e-43:
            break
    a = X(x, -s); b = X(x, s)
    Lb, vb = (logc, (c * Phi(b)).mid()) if B is None else (B.L(b), B.v(b))
    return s, a, b, (Lb - R(a, b)).mid(), ((A.v(a) + vb) / 2).mid()

def bridge_slope(r, vr, q, vq, side, K=46):
    """log-slope at r+ (side=+1) or q- (side=-1) of the corner bridge between (r,vr) and (q,vq)."""
    if side > 0:
        p = q
        for k in range(K):
            p = M(r, p)
        d = (Phi(r) - Phi(p)) * (arb(2) ** K)
    else:
        p = r
        for k in range(K):
            p = M(p, q)
        d = (Phi(p) - Phi(q)) * (arb(2) ** K)
    return ((vr - vq) / d).log().mid()

def gap_ends(A, B, r0, q0, tol=1e-36):
    """approximate end points r of A and q of B for the gap between A and B (corner-bridge approximation)."""
    r, q = r0, q0
    for it in range(40):
        vr, vq = A.v(r), B.v(q)
        q1 = B.inv(bridge_slope(r, vr, q, vq, -1), q)
        if isinstance(A, Corner):
            r1 = r
        else:
            r1 = A.inv(bridge_slope(r, vr, q1, B.v(q1), +1), r)
        e = abs(float(q1 - q)) + abs(float(r1 - r))
        r, q = r1, q1
        if e < tol:
            break
    lr = bridge_slope(r, A.v(r), q, B.v(q), +1)
    lq = bridge_slope(r, A.v(r), q, B.v(q), -1)
    return r, q, lr, lq

def Rb(a, b):
    """dR/db (Eriksson's formula (12))."""
    h = (b - a) / 2; d = 1 + h * h; V = 1 - a * h
    return (-h * h * (a**3 - 3 * a + 5 * (a * a - 1) * h + 4 * a * h * h + (2 * a * a - 4) * h**3 + 4 * a * h**4) / (2 * d * d * V)).mid()

class Arc1(Arc):
    """I_1: x = M(1,b), closed form."""
    def __init__(self, logc, c):
        self.s = Fr(1); self.logc = logc; self.c = c
    def b(self, x):
        return (((1 + x * x) - 2 * x * (2 - x * x).sqrt()) / (x * x - 1)).mid()
    def L(self, x):
        return (self.logc - R(ONE, self.b(x))).mid()
    def v(self, x):
        return (arb("0.25") + self.c * Phi(self.b(x)) / 2).mid()
    def kap(self, x):
        b = self.b(x); h = (b - 1) / 2; d = 1 + h * h
        beta = (1 - h) / (2 * d * d.sqrt())
        return (-Rb(ONE, b) / beta).mid()

class Tree:
    """all arcs with labels in [0, imax] and level <= n."""
    def __init__(self, imax=4, verbose=True):
        self.a, self.b, self.z, self.c = contact_sequence()
        self.logc = self.c.log().mid()
        self.arcs = {Fr(0): Corner(), Fr(1): Arc1(self.logc, self.c)}
        self.arcs[Fr(1)].xc = self.a[1]
        self.imax = imax
        for i in range(1, imax):
            A = self.arcs[Fr(i)]
            ai, bi, ai1 = self.a[i], self.b[i], self.a[i + 1]
            t = S3 - ai
            s0 = ((bi - ai) / (4 + (bi - ai) * (bi - ai)).sqrt()).mid()
            # range of x: from slightly left of the arc to slightly right
            xl = (S3 - t * arb("0.36")).mid(); xr = (S3 - t * arb("0.17")).mid()
            arc = Arc(Fr(i + 1))
            def f(x, A=A, ai=ai):
                s, a, b, L, v = solve_pair(A, None, x, s_from_a(x, ai), self.logc, self.c)
                return L, v
            arc.fit(xl, xr, f, 40)
            arc.s0 = s0
            arc.r0 = ai1; arc.q0 = (S3 - t * arb("0.31")).mid()
            self.arcs[Fr(i + 1)] = arc
        self.ends = {}   # (s,s') -> (r,q,lr,lq)

    def gap(self, s, t, r0=None, q0=None):
        A, B = self.arcs[s], self.arcs[t]
        if r0 is None: r0 = getattr(A, 'r', getattr(A, 'r0', A.xc))
        if q0 is None: q0 = getattr(B, 'q', getattr(B, 'q0', B.xc))
        r, q, lr, lq = gap_ends(A, B, r0, q0)
        A.r, A.lr = r, lr; B.q, B.lq = q, lq
        self.ends[(s, t)] = (r, q, lr, lq)
        return r, q, lr, lq

    def mid(self, s, t, deg=20, ext=0.3):
        """build the arc at the dyadic midpoint of the neighbours s < t."""
        A, B = self.arcs[s], self.arcs[t]
        r, q, lr, lq = self.ends[(s, t)]
        sm = (s + t) / 2
        x0 = M(r, q); s0 = ((q - r) / (4 + (q - r) * (q - r)).sqrt()).mid()
        f = lambda x: solve_pair(A, B, x, s0 if s == 0 else s_from_a(x, r))
        # solve L(x) = lr, lq by secant
        def solve(ell):
            x1 = x0; L1 = f(x1)[3]
            x2 = (x1 + arb("1e-9")).mid(); L2 = f(x2)[3]
            for k in range(40):
                k0 = ((L2 - L1) / (x2 - x1)).mid()
                x3 = (x2 + (ell - L2) / k0).mid()
                if abs(float(x3 - x2)) < 1e-30:
                    return x3
                x1, L1 = x2, L2
                x2 = x3; L2 = f(x2)[3]
            return x2
        xl, xr = solve(lr), solve(lq)
        w = xr - xl
        arc = Arc(sm)
        arc.fit(xl - arb(ext) * w, xr + arb(ext) * w, lambda x: f(x)[3:5], deg)
        arc.q, arc.r = xl, xr
        arc.par = (s, t)
        self.arcs[sm] = arc
        return arc

    def refine(self, s, t, n, deg=20):
        """fill the gap (s,t) to depth n."""
        self.gap(s, t)
        if n == 0:
            return
        arc = self.mid(s, t, deg)
        m = arc.s
        self.refine(s, m, n - 1, deg)
        self.refine(m, t, n - 1, deg)
