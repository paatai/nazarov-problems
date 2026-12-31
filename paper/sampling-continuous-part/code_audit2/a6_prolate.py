# Curated by Paata Ivanisvili
# Independent tests of the new Proposition 3.1: formula (3.6), both bounds in (3.7), the differential equations,
# the monotonicity of Q and of psi/g, the asymptotics of the bounds, and the classical relations behind (3.6).
import numpy as np
from mpmath import mp, mpf, quad, sqrt, sin, cos, pi, exp, sinh, cosh, tanh, besseli, log, euler, diff, linspace

mp.dps = 40


class Prolate:
    """first prolate function from its differential equation (Legendre expansion), lambda_0 from int e^{icxt} psi"""

    def __init__(self, c):
        self.c = c = mpf(c)
        K = max(40, int(3 * c) + 30)
        A = mp.matrix(K, K)
        for i in range(K):
            n = 2 * i
            A[i, i] = n * (n + 1) + c * c * mpf(2 * n * (n + 1) - 1) / ((2 * n + 3) * (2 * n - 1))
            if i + 1 < K:
                A[i, i + 1] = A[i + 1, i] = c * c * mpf((n + 2) * (n + 1)) / ((2 * n + 3) * sqrt(mpf((2 * n + 1) * (2 * n + 5))))
        w, V = np.linalg.eigh(np.array([[float(A[i, j]) for j in range(K)] for i in range(K)]))
        x = mp.matrix([mpf(t) for t in V[:, 0]])
        B = A.copy()
        for i in range(K):
            B[i, i] -= mpf(w[0]) - mpf(10) ** -9
        for _ in range(6):
            x = mp.lu_solve(B, x)
            x = x / sqrt(sum(t * t for t in x))
        self.chi = (x.T * A * x)[0]
        self.a = [x[i] * sqrt(mpf(4 * i + 1) / 2) for i in range(K)]
        if self(mpf(0)) < 0:
            self.a = [-t for t in self.a]
        self.lam = c / (2 * pi) * (2 * self.a[0] / self(mpf(0))) ** 2

    def __call__(self, x):
        p0, p1, s = mpf(1), x, self.a[0]
        for n in range(1, 2 * len(self.a) - 1):
            p0, p1 = p1, ((2 * n + 1) * x * p1 - n * p0) / (n + 1)
            if n % 2 == 1:
                s += self.a[(n + 1) // 2] * p1
        return s


T = linspace(0, pi / 2, 7)
print("1. (3.6), and both bounds in (3.7)")
print("   c     lambda_0 - (3.6)   lower bound/(1-lambda_0)   upper bound/(1-lambda_0)   (log 4c + gamma)/pi")
for c in ['0.01', '0.1', '0.5', '1', '2', '5', '10', '20', '40']:
    p = Prolate(c); c = p.c
    num = quad(lambda t: p(cos(t)) * sinh(c * sin(t)), T)
    den = quad(lambda t: p(cos(t)) * cosh(c * sin(t)), T)
    low = (1 + 2 / pi * quad(lambda t: exp(-2 * c * sin(t)), T)) / (1 + besseli(0, 2 * c))
    up = quad(lambda t: (1 - exp(-2 * c * sin(t))) / sin(t) if t > 0 else 2 * c, T) / quad(lambda t: sinh(2 * c * sin(t)) / sin(t) if t > 0 else 2 * c, T)
    d = 1 - p.lam
    assert low < d <= up
    print("  ", mp.nstr(c, 3).ljust(5), mp.nstr(p.lam - num / den, 3).ljust(18), mp.nstr(low / d, 8).ljust(26), mp.nstr(up / d, 8).ljust(26), mp.nstr((log(4 * c) + euler) / pi, 6))
    if c in (mpf(1), mpf(5)):
        # classical relations: kernels sin(cr)/r, cos(cr)/r, r^2 = x^2 + xi^2 - 1, at xi = 0
        r = pi * p(mpf(0)) ** 2 / p(mpf(1))
        print("      int psi sinh(cu)/u - pi lambda_0 psi(0)^2/psi(1) = %s,  int psi cosh(cu)/u - pi psi(0)^2/psi(1) = %s" % (mp.nstr(2 * num - p.lam * r, 3), mp.nstr(2 * den - r, 3)))

print("2. differential equations for psi and g, formula for dQ/du, monotonicity of psi/g, sign of the Wronskian")
mp.dps = 30
for c in ['0.3', '3', '12']:
    p = Prolate(c); c = p.c
    g = lambda x: cosh(c * sqrt(1 - x * x))
    Q = lambda u: c * (2 * u - 1 / u) * tanh(c * u)
    e1 = e2 = e3 = mpf(0)
    for k in range(1, 10):
        x = mpf(k) / 10
        u = sqrt(1 - x * x)
        e1 = max(e1, abs(diff(lambda s: (1 - s * s) * diff(p, s), x) - (c * c * x * x - p.chi) * p(x)))
        e2 = max(e2, abs(diff(lambda s: (1 - s * s) * diff(g, s), x) - (c * c * x * x - Q(u)) * g(x)))
        y = c * u
        e3 = max(e3, abs(diff(Q, u) * u * u * cosh(y) ** 2 / c - (y * (2 * u * u - 1) + (2 * u * u + 1) * sinh(y) * cosh(y))))
        assert y * (2 * u * u - 1) + (2 * u * u + 1) * sinh(y) * cosh(y) > 4 * c * u ** 3
    r = [p(mpf(k) / 50) / g(mpf(k) / 50) for k in range(51)]
    inc = all(r[k + 1] > r[k] for k in range(50))
    qs = [Q(sqrt(1 - (mpf(k) / 50) ** 2)) for k in range(50)]
    ch = [k for k in range(49) if (qs[k] - p.chi) * (qs[k + 1] - p.chi) < 0]
    print("   c=%s: residuals %s %s %s; psi/g increasing: %s; Q-chi: decreasing %s, sign changes %d, from + to -: %s" % (
        mp.nstr(c, 3), mp.nstr(e1, 2), mp.nstr(e2, 2), mp.nstr(e3, 2), inc, all(qs[k + 1] < qs[k] for k in range(49)), len(ch), qs[0] > p.chi))

print("3. n(1-gamma) <= tanh(pi n(1-gamma)/2) <= tanh(n log cot(pi gamma/4)) on a grid with n <= 60, n(1-gamma) <= 0.88")
bad = 0
for n in range(1, 61):
    for k in range(1, 200):
        x = 0.88 * k / 199
        d = x / n
        if d >= 1:
            continue
        a, b = np.tanh(np.pi * x / 2), np.tanh(n * np.log(1 / np.tan(np.pi * (1 - d) / 4)))
        if not (x <= a and a <= b * (1 + 1e-13)):
            bad += 1
print("   violations:", bad)
