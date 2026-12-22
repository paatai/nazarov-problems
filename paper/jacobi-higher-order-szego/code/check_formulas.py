# Curated by Paata Ivanisvili
"""Numerical tests of formulas in the paper (evidence only; no proof depends on this file).  Needs mpmath.

(1) Lemma 2.2: energy per site from the coefficients against the spectral expression (random 3-periodic matrix).
(2) Lemma 2.4: J(v) and J(-v) have the same energy.
(3) (2.16) and Lemma 5.1: the map alpha -> J(alpha), and energies O(lambda^6) at a zero of multiplicity 4.
(4) Lemma 4.2: Q_A(y^V) against the right side of (4.1); there is equality to leading order.
(5) Lemma 4.5: the cross term of T_res, for slowly varying amplitudes at the frequencies 1 and exp(+-i theta).
(6) Lemma 6.4: H_A = Q/2 for A = x^4.
(7) Lemma 8.1: third order formula for q_h.
"""
import random
from math import comb
from mpmath import mp, mpf, mpc

mp.dps = 40
random.seed(5)
pi = mp.pi


def poly_mul(a, b):
    r = [mpf(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def from_roots(roots):
    r = [mpf(1)]
    for t in roots:
        r = poly_mul(r, [-mpf(t), mpf(1)])
    return r


def ev(A, x):
    return sum(c * x ** i for i, c in enumerate(A))


def d2(A, x):
    return sum(i * (i - 1) * c * x ** (i - 2) for i, c in enumerate(A) if i >= 2)


def Phi_c(A):
    """Phi and c_A; (1/pi) int t^(2m) sqrt(4-t^2) dt = 2 Catalan(m)"""
    mom = lambda k: mpf(2 * comb(k, k // 2) // (k // 2 + 1)) if k % 2 == 0 else mpf(0)
    d = [mpf(0)] * (len(A) + 1)
    for i, a in enumerate(A):
        d[i + 1] += a
        for j in range(i):
            d[j] -= a * mom(i - 1 - j)
    return [mpf(0)] + [c / (i + 1) for i, c in enumerate(d)], sum(a * mom(i) for i, a in enumerate(A))


def energy_sum(x, A, sites):
    """sum of the local terms h_n over n in sites; x is a function on Z"""
    P, c = Phi_c(A)
    L = len(P) - 1
    p = lambda n: 1 + x(2 * n) / 2
    q = lambda n: x(2 * n + 1)
    tot = mpf(0)
    for n in sites:
        W = L + 1
        v = [mpf(0)] * (2 * W + 1)
        v[W] = mpf(1)
        u = list(v)
        for k in range(1, L + 1):
            nv, nu = [mpf(0)] * (2 * W + 1), [mpf(0)] * (2 * W + 1)
            for i in range(2 * W + 1):
                s = n + i - W
                nv[i] = q(s) * v[i] + (p(s) * v[i - 1] if i else 0) + (p(s + 1) * v[i + 1] if i < 2 * W else 0)
                nu[i] = (u[i - 1] if i else 0) + (u[i + 1] if i < 2 * W else 0)
            v, u = nv, nu
            tot += P[k] * (v[W] - u[W])
        tot -= c / 2 * mp.log(p(n) * p(n + 1))
    return tot


def E(x, A, N):
    return energy_sum(lambda j: x[j % (2 * N)], A, range(N)) / N


def J_of(v):
    P = len(v)
    a = lambda n: v[n % P]
    x = []
    for m in range(P // 2):
        x.append(2 * (mp.sqrt((1 - a(2 * m - 3)) * (1 - a(2 * m - 2) ** 2) * (1 + a(2 * m - 1))) - 1))
        x.append((1 - a(2 * m - 1)) * a(2 * m) - (1 + a(2 * m - 1)) * a(2 * m - 2))
    return x


# (1)
A = [mpf(c) for c in (3, 1, -1, 0, 1)]                 # a polynomial that is positive on [-2.3, 2.3]
N = 3
x = [mpf(random.uniform(-.25, .25)) for _ in range(2 * N)]
p = lambda n: 1 + x[(2 * n) % (2 * N)] / 2
q = lambda n: x[(2 * n + 1) % (2 * N)]


def disc(y):
    M = [[mpf(1), mpf(0)], [mpf(0), mpf(1)]]
    for n in range(N):
        a, b = (y - q(n)) / p(n + 1), -p(n) / p(n + 1)
        M = [[a * M[0][0] + b * M[1][0], a * M[0][1] + b * M[1][1]], M[0]]
    return M[0][0] + M[1][1]


grid = [mpf(-3) + mpf(6) * i / 2000 for i in range(2001)]
edges = []
for s in (2, -2):
    f = lambda y: disc(y) - s
    for a, b in zip(grid, grid[1:]):
        if f(a) * f(b) < 0:
            edges.append(mp.findroot(f, (a, b), solver='illinois'))
edges.sort()
F = lambda y: mp.quad(lambda t: abs(ev(A, t)) * mp.sqrt(t * t - 4), [2, y]) if y > 2 else (
    mp.quad(lambda t: abs(ev(A, t)) * mp.sqrt(t * t - 4), [y, -2]) if y < -2 else mpf(0))
gam = lambda y: mp.acosh(max(abs(disc(y)) / 2, mpf(1))) / N
mp.dps = 20
pts = sorted([mpf(-2), mpf(2)] + [e for e in edges if -2 < e < 2])
I1 = sum(mp.quad(lambda y: gam(y) * ev(A, y) * mp.sqrt(4 - y * y), [a, b]) for a, b in zip(pts, pts[1:])
         if abs(disc((a + b) / 2)) > 2) / pi
I2 = mpf(0)
dd = lambda y: mp.diff(disc, y)
for a, b in zip(edges[::2], edges[1::2]):              # bands
    for c, d in ((max(a, mpf(2)), b), (a, min(b, mpf(-2)))):
        if c < d:
            I2 += mp.quad(lambda y: F(y) * abs(dd(y)) / (pi * N * mp.sqrt(abs(4 - disc(y) ** 2))), [c, (c + d) / 2, d])
print("(1) energy per site %s, spectral expression %s" % (mp.nstr(E(x, A, N), 10), mp.nstr(I1 + I2, 10)))
mp.dps = 40

# (2)
v = [mpf(random.uniform(-.4, .4)) for _ in range(8)]
print("(2) E(J(v)) - E(J(-v)) = %s" % mp.nstr(E(J_of(v), A, 4) - E(J_of([-c for c in v]), A, 4), 3))

# (3)
for N, l, tau in ((7, 2, mpf('0.3')), (4, 2, pi / 4), (9, 4, mpf('0.7'))):
    th = pi * l / N
    x0 = 2 * mp.cos(th)
    out = []
    for lam in (mpf(1) / 100, mpf(1) / 1000):
        x = J_of([lam * mp.sin(th * (j + 2) + tau) / (2 * mp.sin(th)) for j in range(2 * N)])
        K = lambda j: ((1 / mp.tan(th / 2)) ** 2 + (-1) ** j * mp.tan(th / 2) ** 2) * (1 - mp.cos(2 * th * j + 2 * tau)) / 16
        err = max(abs(x[j] - lam * mp.cos(th * j + tau) + lam ** 2 * K(j)) for j in range(2 * N)) / lam ** 3
        out.append((mp.nstr(err, 4), mp.nstr(E(x, from_roots([x0] * 4), N) / lam ** 6, 5)))
    print("(3) N=%d l=%d: (error in (2.16))/lam^3, energy/lam^6 for (x-x0)^4: %s" % (N, l, out))

# (4)
kap = lambda z: (z + 1) / (z - 1)
for ls, e2, em2, N in (([4], 1, 1, 12), ([3], 1, 0, 12), ([2, 3, 5], 1, 1, 12), ([1, 3], 0, 0, 4)):
    th = [pi * l / N for l in ls]
    A4 = from_roots([2 * mp.cos(a) for a in th] * 2 + [2, 2] * e2 + [-2, -2] * em2)
    V = {}
    for l in ls:
        V[l] = mpc(random.uniform(-1, 1), random.uniform(-1, 1))
        V[-l] = mp.conj(V[l])
    U, W = mpf(random.uniform(-1, 1)) * e2, mpf(random.uniform(-1, 1)) * em2
    z = lambda l: mp.expjpi(mpf(l) / N)
    w = lambda j: (U + (-1) ** j * W + sum(V[l] * z(l * j) for l in V)).real
    K = lambda j: sum((kap(z(l)) * kap(z(m)) + (-1) ** j * kap(-z(l)) * kap(-z(m))) / 8 * V[l] * V[m] * z((l + m) * j)
                      for l in V for m in V).real
    lam = mpf(1) / 10 ** 5
    val = E([lam * w(j) - lam ** 2 * K(j) for j in range(2 * N)], A4, N) / (2 * lam ** 4)
    rhs = mpf(5) / 16 * (d2(A4, mpf(2)) * U ** 4 + d2(A4, mpf(-2)) * W ** 4)
    for l, a in zip(ls, th):
        Az = d2(A4, 2 * mp.cos(a)) / 2
        g = U / mp.tan(a / 2) - W * mp.tan(a / 2)
        rhs += Az * abs(V[l]) ** 4 + Az * mp.sin(a) ** 2 * g ** 2 * abs(V[l]) ** 2
    print("(4) zeros at l=%s, edges %d %d: Q_A = %s, right side of (4.1) = %s" % (ls, e2, em2, mp.nstr(val, 8), mp.nstr(rhs, 8)))

# (5)
mp.dps = 25
th = mpf('1.1')
A5 = from_roots([2 * mp.cos(th)] * 2 + [2, 2])
Az, A1 = d2(A5, 2 * mp.cos(th)) / 2, d2(A5, mpf(2)) / 2
D = 4 * Az * mp.sin(th) ** 2
c1, c2 = 1 / mp.tan(th / 2), mp.tan(th / 2)
for lam in (mpf(1) / 50, mpf(1) / 100, mpf(1) / 200):
    n = int(24 / lam)
    uu = lambda s: mpf('0.7') * mp.exp(-(s / 4) ** 2)
    zz = lambda s: mpf('0.6') * mp.exp(-(s / 3) ** 2 + 1j * mpf('0.9') * mp.sin(s / 2))
    xs = {}
    for j in range(-n // 2, n // 2):
        s = lam * j
        Z = zz(s)
        osc = 2 * (Z ** 2 * mp.expj(2 * th * j)).real
        K = -c1 ** 2 / 8 * osc + (-1) ** j * (c2 ** 2 / 4 * abs(Z) ** 2 - c2 ** 2 / 8 * osc)   # frequency 1 is a zero of b
        xs[j] = lam * (uu(s) + 2 * (Z * mp.expj(th * j)).real) - lam ** 2 * K
    H = energy_sum(lambda j: xs.get(j, mpf(0)), A5, range(-n // 4 - 8, n // 4 + 8))
    dens = lambda s, sg: D * (abs(mp.diff(zz, s)) ** 2 - sg * c1 * uu(s) * (mp.conj(zz(s)) * mp.diff(zz, s)).imag
                              + (c1 * uu(s) * abs(zz(s))) ** 2 / 4) + Az * abs(zz(s)) ** 4 + mpf(5) / 8 * A1 * uu(s) ** 4
    I = mp.quad(lambda s: dens(s, 1), mp.linspace(-12, 12, 13))
    I0 = mp.quad(lambda s: dens(s, 0), mp.linspace(-12, 12, 13))
    print("(5) lam=%s: H/lam^3 = %s, predicted %s (without the cross term %s)" % (mp.nstr(lam, 3), mp.nstr(H / lam ** 3, 6), mp.nstr(I, 6), mp.nstr(I0, 6)))
mp.dps = 40

# (6)
xs = {j: mpf(random.uniform(-.3, .3)) for j in range(0, 24)}
g = lambda j: xs.get(j, mpf(0))
P = lambda n: 1 + g(2 * n) / 2
Qn = lambda n: g(2 * n + 1)
R = range(-4, 18)
l_ = lambda n: P(n + 1) * P(n + 2) - 1
k_ = lambda n: 2 - P(n) ** 2 - P(n + 1) ** 2 - Qn(n) ** 2
m_ = lambda n: (-1) ** n * P(n + 1) * (Qn(n) + Qn(n + 1))
gg = lambda t: 2 * (t - t ** 2 / 2 + t ** 3 / 3 - mp.log(1 + t))
Q = sum((k_(n) - l_(n) - l_(n - 2)) ** 2 + (l_(n) - l_(n - 2)) ** 2 + (m_(n + 1) - m_(n)) ** 2 - k_(n) ** 3 / 3
        - k_(n) * (l_(n) ** 2 + l_(n - 2) ** 2 + m_(n) ** 2 + m_(n - 1) ** 2) - 4 * l_(n) ** 3 / 3
        - 2 * l_(n) * m_(n) * m_(n + 1) + 2 * gg(l_(n)) for n in R)
H = energy_sum(g, [mpf(0)] * 4 + [mpf(1)], range(-8, 22))
print("(6) H_A = %s, Q/2 = %s" % (mp.nstr(H, 12), mp.nstr(Q / 2, 12)))

# (7)
N = 7
P7 = 2 * N
crit = [0, 1, -1, 3, -3, N]
w = lambda h: mp.expjpi(-mpf(h) / N)
base = {}
for h in (1, 3):
    base[h] = mpc(random.uniform(-1, 1), random.uniform(-1, 1))
    base[-h] = mp.conj(base[h])
base[0], base[N] = mpf(random.uniform(-1, 1)), mpf(random.uniform(-1, 1))
for lam in (mpf(1) / 50, mpf(1) / 100):
    v = [sum(lam * base[h] * w(h) ** n for h in base).real for n in range(P7)]

    def ab(th):
        z = mp.expj(th)
        M = [[mpc(1), mpc(0)], [mpc(0), mpc(1)]]
        for n in range(P7):
            r = 1 / mp.sqrt(1 - v[n] ** 2)
            M = [[r * (z * M[0][i] - v[n] * M[1][i]) for i in (0, 1)], [r * (-v[n] * z * M[0][i] + M[1][i]) for i in (0, 1)]]
        return z ** (-N) * M[0][0], z ** (-N) * M[0][1]
    res = []
    for h in (2, 4, 5):
        ths = mp.findroot(lambda t: ab(t)[0].imag, pi * h / N)
        qh = abs(ab(ths)[1])
        c = lambda a, b, d: w(a) * w(b) / ((1 - w(a) * w(b)) * (1 - w(b) * w(d)))
        Nh = sum(c(a, b, d) * lam ** 3 * base[a] * base[b] * base[d] for a in crit for b in crit for d in crit if (a + b + d - h) % P7 == 0)
        res.append("%s/%s" % (mp.nstr(qh / lam ** 3, 6), mp.nstr(P7 * abs(Nh) / lam ** 3, 6)))
    print("(7) lam=%s: q_h/lam^3 against P|N_h|/lam^3 for h=2,4,5: %s" % (mp.nstr(lam, 3), res))
