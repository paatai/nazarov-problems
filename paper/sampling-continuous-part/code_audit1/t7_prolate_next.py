# Curated by Paata Ivanisvili
# Next version, Proposition 3.1: the exact formula (3.6) for the largest eigenvalue, the
# differential equations for psi and g = cosh(c u), the monotonicity of Q and of psi/g, the
# two bounds (3.7) and their asymptotics.  psi is computed from its expansion in Legendre
# polynomials (eigenvector of a tridiagonal matrix), lambda_0 from the finite Fourier
# transform of psi at the point 0, that is, independently of (3.6).
from mpmath import (mp, mpf, sqrt, pi, sinh, cosh, tanh, exp, sin, quad, legendre, matrix, zeros, eye,
                    lu_solve, norm, fsum, besseli, nstr, linspace, log, euler, diff)
import numpy as np

mp.dps = 50


def prolate(c, M=None):
    """coefficients v_i (even normalized Legendre polynomials of degree 2i), eigenvalue chi_0"""
    c = mpf(c)
    M = M or 40 + int(1.5 * float(c))
    A = zeros(M, M)
    for i in range(M):
        k = 2 * i
        A[i, i] = k * (k + 1) + c * c * mpf(2 * k * (k + 1) - 1) / ((2 * k + 3) * (2 * k - 1))
        if i + 1 < M:
            a = c * c * mpf((k + 2) * (k + 1)) / ((2 * k + 3) * sqrt(mpf(2 * k + 1) * (2 * k + 5)))
            A[i, i + 1] = a
            A[i + 1, i] = a
    ev = np.linalg.eigvalsh(np.array(A.tolist(), dtype=float))
    B = A - (mpf(ev[0]) - mpf('1e-4')) * eye(M)
    v = matrix([mpf(1) / (1 + i * i) for i in range(M)])
    for _ in range(30):
        v = lu_solve(B, v)
        v /= norm(v)
    chi = (v.T * A * v)[0]
    if v[0] < 0:
        v = -v
    return v, chi, M


class Psi:
    def __init__(self, c):
        self.c = mpf(c)
        self.v, self.chi, self.M = prolate(c)
        self.co = [self.v[i] * sqrt(mpf(4 * i + 1) / 2) for i in range(self.M)]

    def __call__(self, x):
        # recursion for Legendre polynomials
        p0, p1 = mpf(1), x
        s = self.co[0]
        n = 1
        for i in range(1, self.M):
            for _ in range(2):
                if n % 2 == 1:
                    pass
                p0, p1 = p1, ((2 * n + 1) * x * p1 - n * p0) / (n + 1)
                n += 1
            s += self.co[i] * p0
        return s


def leg_even(x, M):
    # values P_0, P_2, ..., P_{2M-2}
    out = [mpf(1)]
    a, b = mpf(1), x
    n = 1
    for i in range(1, M):
        a, b = b, ((2 * n + 1) * x * b - n * a) / (n + 1); n += 1
        out.append(b)
        a, b = b, ((2 * n + 1) * x * b - n * a) / (n + 1); n += 1
    return out


def run(c):
    P = Psi(c)
    c = P.c
    psi = lambda x: fsum(a * b for a, b in zip(P.co, leg_even(x, P.M)))
    # lambda_0 = c mu^2/(2 pi),  mu psi(0) = int psi = sqrt(2) v_0
    psi0, psi1 = psi(mpf(0)), psi(mpf(1))
    mu = sqrt(2) * P.v[0] / psi0
    lam = c * mu ** 2 / (2 * pi)
    from mpmath import cos
    T = linspace(0, pi / 2, 5)
    num = 2 * quad(lambda t: psi(cos(t)) * sinh(c * sin(t)), T)
    den = 2 * quad(lambda t: psi(cos(t)) * cosh(c * sin(t)), T)
    low = (1 + 2 / pi * quad(lambda t: exp(-2 * c * sin(t)), T)) / (1 + besseli(0, 2 * c))
    f = lambda s: (1 - exp(-2 * c * s)) / s if s > mpf(10) ** (-30) else 2 * c
    h = lambda s: sinh(2 * c * s) / s if s > mpf(10) ** (-30) else 2 * c
    up = quad(lambda t: f(sin(t)), T) / quad(lambda t: h(sin(t)), T)
    d = 1 - lam
    print("c =", nstr(c, 5), " 1-lambda_0 =", nstr(d, 15), "  (3.6): relative error of 1-lambda_0 =", nstr(abs((1 - num / den) - d) / d, 4))
    print("    closed forms: numerator/(pi lam psi(0)^2/psi(1)) - 1 =", nstr(num * psi1 / (pi * lam * psi0 ** 2) - 1, 4),
          "  denominator/(pi psi(0)^2/psi(1)) - 1 =", nstr(den * psi1 / (pi * psi0 ** 2) - 1, 4))
    true = 4 * sqrt(pi * c) * exp(-2 * c)
    print("    (3.7): lower/true value =", nstr(low / d, 8), "  upper/true value =", nstr(up / d, 8), "  (log(4c)+gamma)/pi =", nstr((log(4 * c) + euler) / pi, 6),
          "  lower/(2 sqrt(pi c) e^{-2c}) =", nstr(low / (true / 2), 6))
    assert low < d < up
    # differential equations, by numerical differentiation, at a few points
    g = lambda x: cosh(c * sqrt(1 - x * x))
    Q = lambda u: c * (2 * u - 1 / u) * tanh(c * u)
    err1 = err2 = mpf(0)
    for x in (mpf('0.2'), mpf('0.55'), mpf('0.9')):
        e1 = diff(lambda s: (1 - s * s) * diff(psi, s), x) - (c * c * x * x - P.chi) * psi(x)
        e2 = diff(lambda s: (1 - s * s) * diff(g, s), x) - (c * c * x * x - Q(sqrt(1 - x * x))) * g(x)
        err1 = max(err1, abs(e1)); err2 = max(err2, abs(e2) / g(x))
    # monotonicity of Q, the printed formula for dQ/du, monotonicity of psi/g, one sign change of Q-chi
    N = 400
    us = [mpf(i) / N for i in range(1, N + 1)]
    Qs = [Q(u) for u in us]
    okQ = all(b > a for a, b in zip(Qs, Qs[1:]))
    u = mpf('0.37')
    e3 = diff(Q, u) * u * u * cosh(c * u) ** 2 / c - (c * u * (2 * u * u - 1) + (2 * u * u + 1) * sinh(c * u) * cosh(c * u))
    xs = [mpf(i) / 200 for i in range(0, 201)]
    r = [psi(x) / g(x) for x in xs]
    okr = all(b > a for a, b in zip(r, r[1:]))
    sg = [1 if Q(sqrt(1 - x * x)) > P.chi else -1 for x in xs[:-1]]
    changes = sum(1 for a, b in zip(sg, sg[1:]) if a != b)
    print("    errors of the two differential equations:", nstr(err1, 3), nstr(err2, 3), "  error of the formula for dQ/du:", nstr(e3, 3))
    print("    Q increasing in u:", okQ, "  psi/g increasing in x:", okr, "  sign changes of Q-chi on (0,1):", changes, " first sign", sg[0], flush=True)


if __name__ == "__main__":
    for c in ('0.1', '0.5', '1', '2', '4', '8', '15', '30'):
        run(c)
    print("asymptotic factor of the upper bound: c, upper/(4 sqrt(pi c) e^{-2c}), (log(4c)+gamma)/pi")
    for c in (10, 100, 1000, 10000):
        c = mpf(c)
        T = [0, 1 / c, 10 / c if 10 / c < 1 else mpf(1), pi / 4, pi / 2 - 5 / sqrt(c) if 5 / sqrt(c) < 0.7 else pi / 3, pi / 2]
        T = sorted(set(T))
        n1 = quad(lambda t: (1 - exp(-2 * c * sin(t))) / sin(t) if t > 0 else 2 * c, T)
        n2 = quad(lambda t: exp(-2 * c * (1 - sin(t))) * (1 - exp(-4 * c * sin(t))) / 2 / sin(t) if t > 0 else mpf(0), T)
        print("   ", nstr(c, 6), nstr(n1 / n2 / (4 * sqrt(pi * c)), 8), nstr((log(4 * c) + euler) / pi, 8))
    print("Section 6 (c): s - tanh(pi s/2) at s = 0.88, 0.882, 0.883:", [nstr(mpf(s) - tanh(pi * mpf(s) / 2), 5) for s in ('0.88', '0.882', '0.883')])
    from mpmath import cot, tan
    bad = 0
    for n in range(1, 40):
        for i in range(1, 400):
            dl = mpf(i) / 400
            s = n * dl
            if s <= mpf('0.88'):
                ka = tan(pi * (1 - dl) / 4) ** (2 * n)
                if not s <= (1 - ka) / (1 + ka):
                    bad += 1
    print("   violations of n(1-gamma) <= (1-kappa)/(1+kappa) for n < 40 and n(1-gamma) <= 0.88:", bad)
