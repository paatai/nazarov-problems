"""Audit 3, version 3: independent check of the formulas of Section 9.  Evidence only; the proofs were read by hand.

Part 1  Identities of Sections 9.2 and 9.4 (computer algebra).
Part 2  Section 9.3 (Knothe map), exact rational arithmetic: D, (9.4), distance to the model map, hypothesis (a).
Part 3  Section 9.4 (Brenier map), exact rational arithmetic: monotonicity of the gradient across all lines, image in
        the closed disc and in the closed square, distance to the model map, x^0 in C_0 and T_0(x^0) = A_k(y).
Part 4  A set B_0 of Lemma 9.2 whose area really exceeds delta + 3c*theta, tested along perturbed segments.
Run: python3 check_section9.py   (one core, a few minutes)"""
import random
from fractions import Fraction as Q
from math import floor
import numpy as np
import sympy as sp

random.seed(5)
rng = np.random.default_rng(7)

# ------------------------------------------------------------------ Part 1
th, la, X, d, e, s, l0, l1, u, y2 = sp.symbols('theta lambda X delta eps s l0 l1 u y2', positive=True)
Vf = sp.Function('V')
Psi = sp.Matrix([th + la, (1 - la) * Vf(th)])
J = Psi.jacobian([th, la]).det()
assert sp.simplify(-J - (Vf(th) + (1 - la) * sp.diff(Vf(th), th))) == 0
V_up, V_dn = 1 + X / 2, sp.Rational(5, 4) - X / 2
R = sp.Rational
aX = R(1, 4) - sp.Abs(X - R(1, 2))
int_a = 2 * sp.integrate(X - R(1, 4), (X, R(1, 4), R(1, 2)))
I_lam = sp.integrate((2 * la - 1) * (1 - la), (la, 0, 1))
gain = -R(1, 2) * int_a * I_lam
assert int_a == R(1, 16) and I_lam == -R(1, 6) and gain == R(1, 192) and gain / 9 == 4 * R(1, 6912)
L = l0 + l1 * u                    # an affine piece of L; rho = (y_2-m)^2
Phi11 = s * L - R(1, 2) * sp.diff(1 - 1 / L, u, 2) * y2**2
Phi12 = -sp.diff(1 - 1 / L, u) * y2
Phi22 = 1 - (1 - 1 / L)
assert sp.simplify(Phi11 * Phi22 - Phi12**2 - s) == 0
assert sp.simplify(Phi11 - (s * L + l1**2 / L**3 * y2**2)) == 0 and sp.simplify(Phi12 + l1 / L**2 * y2) == 0
print("Part 1.  Jacobian of Psi, int g = 1/192, 1/(9*192) = 4c, det D^2 Phi = s: identities hold")


# ------------------------------------------------------------------ exact V and int_0^X (1-V)
def red(x):
    return x + Q(1, 4) - floor(x + Q(1, 4)) - Q(1, 4)


def V(x):
    x = red(x)
    return 1 + x / 2 if x <= Q(1, 4) else Q(5, 4) - x / 2


def dV(x):
    return Q(1, 2) if red(x) < Q(1, 4) else -Q(1, 2)


def IV(x):
    x = red(x)
    return -x * x / 4 if x <= Q(1, 4) else x * x / 4 - x / 4 + Q(1, 32)


def rnd(a=0, b=1, den=10**9):
    return Q(a) + (Q(b) - Q(a)) * Q(random.randint(0, den), den)


def dist2(p, q):
    return (p[0] - q[0])**2 + (p[1] - q[1])**2


# ------------------------------------------------------------------ Part 2
for N in (8, 25, 400):
    eta = Q(1, N)
    w = 1 / (N**3 + 4 * (1 - eta) / eta)
    b = 2 * (1 - eta) / eta * w
    assert 2 * b + N**3 * w == 1 and w < eta**3 and b < 2 * eta**2

    def h(v):
        return eta * v / b if v <= b else eta * V((v - b) / w) if v <= 1 - b else eta * (v - 1 + 2 * b) / b

    def dh(v):
        return eta / b if (v < b or v > 1 - b) else eta / w * dV((v - b) / w)

    def D(v):
        if v <= b:
            I = eta * (v - v * v / (2 * b))
        elif v <= 1 - b:
            I = eta * b / 2 + eta * w * IV((v - b) / w)
        else:
            I = eta * b / 2 - eta * (v - 1 + b)**2 / (2 * b)
        return I / (1 - eta)
    assert D(Q(1)) == 0 and D(b) == w and D(1 - b) == w
    worst, lo, hi, jac = Q(0), Q(9), Q(0), Q(9)
    for i in range(4000):
        v = rnd() if i % 4 else (rnd(0, b) if i % 8 else 1 - rnd(0, b))
        lo, hi = min(lo, D(v) / w), max(hi, D(v) / w)
        # D' = (eta-h)/(1-eta) by a central difference inside a piece (D is piecewise quadratic, so this is exact)
        t = w / 10**12
        if (floor(2 * (v - t - b) / w + Q(1, 2)) == floor(2 * (v + t - b) / w + Q(1, 2))) and not (v - t < b < v + t) \
                and not (v - t < 1 - b < v + t) and t < v < 1 - t:
            assert (D(v + t) - D(v - t)) / (2 * t) == (eta - h(v)) / (1 - eta)
        lam = rnd()
        num = (1 + lam * (eta - h(v)) / (1 - eta)) * h(v) + (1 - lam) * dh(v) * D(v)
        if v > 0:
            jac = min(jac, num / h(v))
        x1 = b + (1 - 2 * b) * rnd()
        Xs = (x1 - b) / w
        Z = V(Xs) + (rnd(0, 2) if i % 3 else rnd(0, Q(1, 1000)))
        A_T = (Xs + D(x1) / w, (Z - V(Xs)) / (1 - eta * V(Xs)))
        if Z <= 3:
            worst = max(worst, dist2(A_T, (Xs + 1, Z - V(Xs))))
    print("Part 2.  N=%d: 0 <= %.4f <= D/w <= %.6f <= 1+eta; |A(T)-T_0(A)|/eta <= %.3f (paper: 5); "
          "min of the numerator in (a) / h = %.3f > 0" % (N, float(lo), float(hi), float(worst)**.5 * N, float(jac)))
    assert lo >= 0 and hi <= 1 + eta and worst <= (5 * eta)**2 and jac > 0


# ------------------------------------------------------------------ Part 3
def brenier(N, P):
    eta = Q(1, N)
    w, s = eta**3, 1 / (1 + eta)
    b, ell = 2 * (1 + eta) / (3 * eta) * w, Q(1, 2 * P)
    Gam = max(eta / b, eta / (2 * w) / (1 + eta * Q(7, 8))**2)

    def LdL(v, side):
        """L and L' at v >= 0, from the left (side=-1) or from the right (side=+1)"""
        if v < b or (v == b and side < 0):
            return Q(1), Q(0)
        if v < 2 * b or (v == 2 * b and side < 0):
            return 1 + eta * (v - b) / b, eta / b
        x = (v - 2 * b) / w
        r = red(x)
        up = r < Q(1, 4) if not (r == Q(1, 4) or r == -Q(1, 4)) else (r == -Q(1, 4)) == (side > 0)
        return 1 + eta * V(x), eta / (2 * w) * (1 if up else -1)

    def D(v):
        if v <= b:
            return (1 - s) * v
        if v <= 2 * b:
            return (1 - s) * v - s * eta * (v - b)**2 / (2 * b)
        return w + s * eta * w * IV((v - 2 * b) / w)

    def cnt(v, side):
        """number of points of E in (0,v), v itself included if side > 0"""
        def less(p):
            return p < v or (p == v and side > 0)
        n = int(less(b)) + int(less(2 * b))
        x = 2 * (v - 2 * b) / w - Q(1, 2)          # points x = 0,1,2,...
        if x >= 0:
            n += floor(x) + 1
            if x == floor(x) and side < 0:
                n -= 1
        return n

    def S(y, side1=1, side2=1):
        v, sg = (y[0], 1) if y[0] >= 0 else (-y[0], -1)
        sd = side1 * sg
        L, dL = LdL(v, sd)
        k = floor(y[1] / (2 * ell))
        if y[1] == 2 * k * ell and side2 < 0:
            k -= 1
        k = min(max(k, -P), P - 1)
        m = (2 * k + 1) * ell
        return (sg * (v - D(v) + Gam * ell**2 * cnt(v, sd) - dL / (2 * L * L) * (y[1] - m)**2), m + (y[1] - m) / L), k
    return eta, w, s, b, ell, Gam, S, D


def circle():
    t = rnd(-1, 1)
    x, y = (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)
    if random.random() < .5:
        x, y = y, x
    return (x if random.random() < .5 else -x, y)


for N, P in ((8, 10**6), (40, 10**11)):
    eta, w, s, b, ell, Gam, S, D = brenier(N, P)
    assert w <= b <= eta**2 and D(b) == Q(2, 3) * w and D(2 * b) == w
    nE = 2 * (2 + floor(2 * (1 - 2 * b) / w - Q(1, 2)) + 1)
    assert (nE + 1) * Gam * ell**2 / w <= eta and 3 * ell <= Q(7, 16) * w**2
    # jumps of d_1 Phi at the lines y_1 = e and of d_2 Phi at the lines y_2 = 2k*ell
    jmin = Q(9)
    pts = [b, 2 * b] + [2 * b + (Q(random.randint(0, 2 * floor((1 - 2 * b) / w) - 2), 2) + Q(1, 4)) * w for _ in range(1500)]
    for e_ in pts:
        for sg in (1, -1):
            for y2_ in (rnd(-1, 1), 2 * ell * random.randint(-P + 1, P - 1), 2 * ell * random.randint(-P, P - 1) + ell):
                j = S((sg * e_, y2_), 1)[0][0] - S((sg * e_, y2_), -1)[0][0]
                jmin = min(jmin, j / (Gam * ell**2))
    j2 = min(S((v, 2 * ell * k), 1, 1)[0][1] - S((v, 2 * ell * k), 1, -1)[0][1]
             for v, k in ((rnd(-1, 1), random.randint(-P + 1, P - 1)) for _ in range(1500)))
    assert jmin >= 0 and j2 >= 0
    # image, monotonicity
    out_d, out_s, mono = Q(0), Q(0), Q(9)
    for i in range(6000):
        y = circle() if i % 3 else (rnd(0, 3 * b), rnd(-1, 1))
        if i % 3 == 2:                       # points of the circle very close to the highest and lowest point
            t = 1 - Q(random.randint(1, 10**6), 10**random.randint(6, 16))
            y = ((1 - t * t) / (1 + t * t), random.choice((-1, 1)) * 2 * t / (1 + t * t))
        if y[0]**2 + y[1]**2 <= 1:
            p = S(y)[0]
            out_d = max(out_d, p[0]**2 + p[1]**2)
        z = (rnd(-1, 1), Q(random.choice((-1, 1)))) if i % 2 else (Q(random.choice((-1, 1))), rnd(-1, 1))
        p = S(z)[0]
        out_s = max(out_s, abs(p[0]), abs(p[1]))
        y = (rnd(-1, 1), rnd(-1, 1))
        size = random.choice((Q(1), w, ell, eta * ell, w * eta))
        q = (y[0] + size * rnd(-1, 1), y[1] + size * rnd(-1, 1))
        if max(abs(q[0]), abs(q[1])) <= 1 and q != y:
            p, r = S(y)[0], S(q)[0]
            mono = min(mono, ((r[0] - p[0]) * (q[0] - y[0]) + (r[1] - p[1]) * (q[1] - y[1])) / dist2(y, q))
    # comparison with the model
    vs = eta * eta * ell / 16
    worst = Q(0)
    for i in range(6000):
        Y = rnd() * (1 - 2 * b) / w
        zeta = rnd(-Q(5, 4), Q(5, 4)) * (1 if i % 2 else Q(1, 10**6))
        k = random.randint(-P, P)
        y = (2 * b + w * Y, 2 * k * ell + eta * ell * zeta)
        if abs(y[1]) > 1:
            continue
        p, kk = S(y)
        x = ((1 - vs) * p[0], (1 - vs) * p[1])
        sg = 1 if kk == k else -1
        assert sg * zeta >= 0 and kk in (k, k - 1)
        x0 = (Y - 1, sg * (V(Y) + abs(zeta)))
        assert abs(x0[1]) >= V(x0[0]) and x0[0] + 1 == Y and x0[1] - sg * V(x0[0]) == zeta
        Ax = ((x[0] - 2 * b) / w, (x[1] - 2 * k * ell) / (eta * ell))
        worst = max(worst, dist2(Ax, x0))
        assert 0 <= x[0] <= y[0] and abs(Ax[1]) >= abs(zeta) - eta
    print("Part 3.  N=%d, P=%.0e: smallest jump of d_1Phi/(Gamma l^2) = %.3f >= 0; max |S|^2 on the disc = 1 - %.1e; "
          "sup norm on the square = %.12f; min <S(q)-S(y),q-y>/|q-y|^2 = %.3f > 0; |A_k(x)-x^0|/eta <= %.3f (paper: 7)"
          % (N, P, float(jmin), float(1 - out_d), float(out_s), float(mono), float(worst)**.5 * N))
    assert out_d <= 1 and out_s <= 1 and mono > 0 and worst <= (7 * eta)**2


# ------------------------------------------------------------------ Part 4
def Vn(x):
    r = np.mod(x + .25, 1.)
    return np.where(r < .5, .875 + r / 2, 1.375 - r / 2)


def lam_of(xi, z):
    """solution of (1-l)V(xi-l) = z by bisection (the left side decreases in l)"""
    lo, hi = np.zeros_like(xi), np.ones_like(xi)
    for _ in range(46):
        c = (lo + hi) / 2
        g = (1 - c) * Vn(xi - c) > z
        lo, hi = np.where(g, c, lo), np.where(g, hi, c)
    return (lo + hi) / 2


def a_of(x):
    return np.clip(.25 - np.abs(np.mod(x, 1.) - .5), 0, None)


c0 = 1 / 6912
# omega depends on delta (as in the proof of Lemma 9.2): the loss of area is about 3.5*omega*delta, the gain 4c*theta
for delta, om_, M_, segs in ((.5, 15, 17, 36), (.2, 15, 17, 36), (.8, 17, 19, 12)):
    om = 2.**-om_
    tht = min(delta, 1 - delta)
    f_l = lambda th_, l_: (1 - 2 * om) * np.clip(l_ / om - 1, 0, 1) * (delta + tht / 9 * a_of(th_) * (2 * l_ - 1))
    # area = int_0^1 int_0^1 f J dtheta dlambda up to O(1/M), Gauss-Legendre in lambda on [om,2om] and [2om,1]
    gx, gw = np.polynomial.legendre.leggauss(8)
    tt = (np.arange(4000) + .5) / 4000
    area = 0.
    for lo_, hi_ in ((om, 2 * om), (2 * om, 1.)):
        l_ = lo_ + (hi_ - lo_) * (gx + 1) / 2
        T, Lm = np.meshgrid(tt, l_, indexing='ij')
        dv = np.where(np.mod(T + .25, 1.) < .5, .5, -.5)
        area += ((f_l(T, Lm) * (Vn(T) + (1 - Lm) * dv)).mean(0) * gw).sum() * (hi_ - lo_) / 2
    M = 2**M_
    tol = 2.**-24                                   # plays the role of 7*eta
    worst = -9.
    for i in range(segs):
        Xs = rng.random()
        sig = [0., 0., 1e-7, 1e-5, 1e-3, .1][i % 6] * (rng.random() if i % 6 > 1 else 1)
        x0 = np.array([Xs, Vn(np.array(Xs)) + sig])
        y0 = np.array([Xs + 1, sig])
        x = x0 + tol * rng.uniform(-1, 1, 2) / 2**.5
        y = y0 + tol * rng.uniform(-1, 1, 2) / 2**.5
        d_ = y - x
        j = np.arange(np.ceil(M * x[0]), np.floor(M * y[0]) + 1)
        t0 = (j / M - x[0]) / d_[0]

        def f_at(t):
            xi, z = x[0] + t * d_[0], np.abs(x[1] + t * d_[1])
            ins = z < Vn(xi)
            l_ = np.where(ins, lam_of(xi, np.minimum(z, Vn(xi))), 0.)
            return np.where(ins, f_l(xi - l_, l_), 0.)
        v = f_at(t0)
        for _ in range(2):
            v = f_at(t0 + v / (M * d_[0]))
        end = np.minimum(t0 + v / (M * d_[0]), 1.)
        dur = np.maximum(end - t0, 0)
        ex = np.cumsum(dur) - delta * end
        if (v > 0).any():
            worst = max(worst, ex[v > 0].max())
    print("Part 4.  delta=%.1f, omega=2^-%d, M=2^%d: area - delta = %.3e >= 3c*theta = %.3e; "
          "max over %d perturbed segments of |{t'<=t: in B_0}| - delta t = %.1e (must be <= 0)" % (delta, om_, M_, area - delta, 3 * c0 * tht, segs, worst))
    assert area >= delta + 3 * c0 * tht and worst <= 0
print("all assertions hold")
