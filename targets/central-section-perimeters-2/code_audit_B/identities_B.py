# Independent checks of the exact identities of constructor_A.md (nothing is taken from code_A).
#  (1) Lemma 1.1(i) and Lemma 4.1: derivative of the perimeter (central differences of the arc length of the section curve) against -4(1+P^2)cos(4 beta) T_G a(P).
#  (2) Lemma 8.1: the two moment relations on a spherical end, for random functions a on [v_sharp, infinity); the third moment (i = 2) is printed for comparison.
#  (3) The cancellations used in Lemma 5.1 and the ODE (6.7) (symbolically).
import numpy as np, sympy as sp
from numpy.polynomial.legendre import leggauss

np.set_printoptions(precision=4, linewidth=160)

# ---------------------------------------------------------------- (1)
L, A = 3.0, 0.3                                   # Gamma = sqrt(rho^2 + A^2 z^2) + sqrt(z^2/L^2 + A^2 rho^2), a sum of two norms


def Gam(x):
    r2 = x[0] ** 2 + x[1] ** 2
    return np.sqrt(r2 + A * A * x[2] ** 2) + np.sqrt(x[2] ** 2 / L ** 2 + A * A * r2)


def g4(x):                                        # rho^4 cos(4 chi) (1 + 0.7 z^2/|x|^2) / |x|^3
    n2 = np.sum(x ** 2, 0)
    return (x[0] ** 4 - 6 * x[0] ** 2 * x[1] ** 2 + x[1] ** 4) * (1 + 0.7 * x[2] ** 2 / n2) / n2 ** 1.5


def per(f, u, n=4000):                            # length of the curve theta/f(theta), spectral differentiation
    e = np.linalg.svd(u[None])[2][1:]
    t = 2 * np.pi * np.arange(n) / n
    th = np.outer(e[0], np.cos(t)) + np.outer(e[1], np.sin(t))
    c = th / f(th)
    k = np.fft.fftfreq(n, 1 / n)
    d = np.real(np.fft.ifft(1j * k * np.fft.fft(c, axis=1), axis=1))
    return 2 * np.pi * np.mean(np.sqrt(np.sum(d ** 2, 0)))


v = sp.symbols('v', real=True)
Gs = sp.sqrt(1 + sp.Float(A) ** 2 * v ** 2) + sp.sqrt(v ** 2 / sp.Float(L) ** 2 + sp.Float(A) ** 2)
G0, G1, G2 = [sp.lambdify(v, sp.diff(Gs, v, i)) for i in range(3)]
a = lambda w: (1 + 0.7 * w * w / (1 + w * w)) / (1 + w * w) ** 1.5
xq, wq = leggauss(400)


def T(P, j=4):
    chi = (xq + 1) * np.pi / 4
    w = wq * np.pi / 4
    V = P * np.cos(chi)
    r = P * P - V * V
    N = G0(V) - V * G1(V)
    return np.sum(w * (N + r * G2(V)) / (G0(V) ** 2 + r * (N ** 2 + G1(V) ** 2)) ** 1.5 * a(V) * np.cos(j * chi))


print('(1) P, beta, difference quotient, formula, difference')
for P, be in ((0.3, 0.2), (1.0, 0.7), (2.5, -0.4), (7.0, 1.1), (40.0, 0.1)):
    u = np.array([P * np.cos(be), P * np.sin(be), -1.0]) / np.sqrt(1 + P * P)
    h = 1e-3
    D = lambda h: (per(lambda x: Gam(x) + h * g4(x), u) - per(lambda x: Gam(x) - h * g4(x), u)) / (2 * h)
    dq = (4 * D(h / 2) - D(h)) / 3
    fo = -4 * (1 + P * P) * np.cos(4 * be) * T(P)
    print('   %5.1f %5.1f  %+.10f  %+.10f  %.1e' % (P, be, dq, fo, dq - fo))

# ---------------------------------------------------------------- (2)
print('(2) moments of Lemma 8.1, i = 0, 1, 2, and the integral of the absolute value (i = 0)')
rng = np.random.default_rng(5)
V, C, R = sp.symbols('V C R', positive=True)
Gsph = (1 + V ** 2) / (C * V + sp.sqrt(R ** 2 * (1 + V ** 2) - C ** 2))
S0, S1, S2 = [sp.lambdify((V, C, R), sp.diff(Gsph, V, i)) for i in range(3)]
for c, Rc, fac in ((3.0, 0.9, 1.05), (6.0, 0.8, 1.02), (12.0, 0.95, 1.3)):
    B = np.sqrt((c / Rc) ** 2 - 1)
    vs = fac * c / Rc
    co = rng.standard_normal(6)
    af = lambda w: w * np.polynomial.polynomial.polyval(vs / w, co) + rng_cos * np.cos(4 * vs / w)      # continuous on [vs, infinity), linear growth, oscillating
    rng_cos = 2.0

    def Tsharp(P):                                # v = P cos(chi); for large P the part vs < v < P/2 is integrated in log v
        cm = min(np.arccos(vs / P), np.pi / 3)
        chi, w = (xq + 1) * cm / 2, wq * cm / 2
        q = P * np.cos(chi)
        if vs < P / 2:
            y, wy = np.log(vs) + (xq + 1) / 2 * np.log(P / 2 / vs), wq / 2 * np.log(P / 2 / vs)
            q = np.concatenate([q, np.exp(y)])
            w = np.concatenate([w, wy * np.exp(y) / np.sqrt(P * P - np.exp(2 * y))])
        r = P * P - q * q
        g0, g1, g2 = S0(q, c, Rc), S1(q, c, Rc), S2(q, c, Rc)
        N = g0 - q * g1
        x = q / P
        return (1 + P * P) * np.sum(w * (N + r * g2) / (g0 ** 2 + r * (N ** 2 + g1 ** 2)) ** 1.5 * af(q) * (8 * x ** 4 - 8 * x ** 2 + 1))

    # x in (0, B/vs): near B/vs the integrand behaves like a square root, near 0 like x log x (a need not decay): substitute x = (B/vs)(1 - s^2)^4
    s, w = (xq + 1) / 2, wq / 2
    x = B / vs * (1 - s * s) ** 4
    jac = B / vs * 8 * s * (1 - s * s) ** 3
    val = np.array([Tsharp(B / xx) for xx in x])
    W = lambda i: x ** (2 * i) * np.sqrt(1 - x * x) * B * B / (x * x + B * B)
    print('   c=%4.1f R=%.2f v_sharp=%.2f:' % (c, Rc, vs), ['%+.2e' % np.sum(w * jac * W(i) * val) for i in (0, 1, 2)], '%.2e' % np.sum(w * jac * W(0) * np.abs(val)))

# ---------------------------------------------------------------- (3)
s_, t_, x_, l = sp.symbols('sigma t x lambda', positive=True)


def J(M, b):                                      # J_M[b](sigma), M a polynomial in (r, t)
    r = sp.symbols('r', positive=True)
    Mt = sp.integrate(sp.expand(sp.diff(M(r, t_), r).subs(r, (s_ - t_) * x_) * x_) / sp.sqrt(x_ * (1 - x_)), (x_, 0, 1)) / sp.pi
    return sp.simplify(M(0, s_) * b.subs(t_, s_) + sp.integrate(sp.expand(b * Mt), (t_, 0, s_)))


m0 = lambda r, t: t ** 2 - 6 * t * r + r ** 2
print('(3) E[t^-1/2], E[t^1/2], J[(..)r; t^-1/2], J[(..)t; t^-1/2]:', J(m0, t_ ** sp.Rational(-1, 2)), J(m0, sp.sqrt(t_)),
      J(lambda r, t: m0(r, t) * r, t_ ** sp.Rational(-1, 2)), J(lambda r, t: m0(r, t) * t, t_ ** sp.Rational(-1, 2)))
print('    not zero (next order): J[(..)r; t^1/2], J[(..)t; t^1/2], J[(..)r^2; t^-1/2]:', J(lambda r, t: m0(r, t) * r, sp.sqrt(t_)),
      J(lambda r, t: m0(r, t) * t, sp.sqrt(t_)), J(lambda r, t: m0(r, t) * r ** 2, t_ ** sp.Rational(-1, 2)))
