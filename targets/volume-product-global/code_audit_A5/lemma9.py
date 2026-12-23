# Curated by Paata Ivanisvili
"""Audit of Lemma 9 of constructor_A4.md (used for Theorem 10(b)).  Floating point; no proof depends on it.

part 1: identity (5.3) and the bound (5.4) for random eigenvalues s_l with s_i^2 = A largest, s_j^2 = D smallest:
        E f(g) by the one-dimensional integral (5.3) against Monte Carlo; E f_-(g) (two-dimensional integral over
        v and an angle) against its bound (2/pi) sqrt(AD) c int W; and the final inequality
        E f / E f_-  >=  (pi/2) (1-D/A) (n-1)/(n+2)
part 2: the lemma itself for functions r0 on S^2 and S^(n-1) invariant under rotations about an axis (the proof does
        not use that K0 is convex): r0 = 1+beta on {|cos| < q} or {|cos| > q}, 1 elsewhere. The maximum of F over
        T = diag(s,..,s,s^(1-n)) is computed and its eigenvalue ratio is compared with e^(x0), x0 from (5.1)
"""
import math

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(9)
c = 2 / math.sqrt(math.pi)                              # 1/Gamma(3/2)


def Wf(v, s2, A, D, rest):
    return math.sqrt(v) / ((1 + 2 * v * A) * (1 + 2 * v * D)) * np.prod((1 + 2 * v * rest)**-0.5)


def integ(fun):
    """int_0^inf, substitution v = (u/(1-u))^2"""
    g = lambda u: fun((u / (1 - u))**2) * 2 * u / (1 - u)**3
    return quad(g, 0, 1, limit=400, epsabs=1e-13, epsrel=1e-10)[0]


def fminus(A, D, rest):
    def inner(v):
        a1, a2 = 2 * v + 1 / A, 2 * v + 1 / D
        ang = quad(lambda th: (math.sin(th)**2 - math.cos(th)**2) * 2 / (a1 * math.cos(th)**2 + a2 * math.sin(th)**2)**2,
                   math.pi / 4, math.pi / 2, epsabs=1e-13)[0] * 4
        return math.sqrt(v) * np.prod((1 + 2 * v * rest)**-0.5) * ang / (2 * math.pi * math.sqrt(A * D))
    return c * integ(inner)


def part1():
    worst = 9.0
    for n in (3, 4, 5, 8, 15):
        for t in range(12):
            lr = rng.uniform(0.01, 1.5)
            D = 1.0
            A = math.exp(2 * lr)
            kind = t % 3
            rest = np.exp(2 * lr * (rng.random(n - 2) if kind == 0 else (np.zeros(n - 2) if kind == 1 else np.ones(n - 2))))
            Ef = c * (A - D) * integ(lambda v: Wf(v, None, A, D, rest) / math.sqrt((1 + 2 * v * A) * (1 + 2 * v * D)))
            Efm = fminus(A, D, rest)
            bound = 2 / math.pi * math.sqrt(A * D) * c * integ(lambda v: Wf(v, None, A, D, rest))
            assert Efm <= bound * (1 + 1e-7)
            low = math.pi / 2 * (1 - D / A) * (n - 1) / (n + 2)
            assert Ef / Efm >= low * (1 - 1e-7)
            worst = min(worst, Ef / Efm / low)
            if t == 0:
                g = rng.standard_normal((2000000, n))
                y2 = g[:, 0]**2 * A + g[:, 1]**2 * D + (g[:, 2:]**2) @ rest
                f = (A * g[:, 0]**2 - D * g[:, 1]**2) / y2**1.5
                print("part 1, n=%2d: E f = %.5f (Monte Carlo %.5f +- %.5f), E f_- = %.5f (%.5f)"
                      % (n, Ef, f.mean(), f.std() / math.sqrt(len(f)), Efm, np.maximum(-f, 0).mean()))
    print("part 1: 60 cases; smallest (E f/E f_-)/(lower bound) = %.3f" % worst)


def part2():
    t = (np.arange(200000) + 0.5) / 200000              # |cos|
    for n, eps in ((3, 0.009), (3, 0.05), (4, 1 / 160), (6, 1 / 288), (10, 1 / 640), (46, 10 / 46**3)):
        w = (1 - t**2)**((n - 3) / 2)
        w = w / w.sum()
        beta = (1 + eps)**(n - 1) - 1
        q = 2 * (n + 2) / (math.pi * (n - 1)) * beta
        x0 = -0.5 * math.log(1 - q)
        big = 0.0
        for cut in np.linspace(0.02, 0.98, 49):
            for inside in (0, 1):
                r0 = 1 + beta * ((t < cut) == bool(inside))
                F = lambda ls: -float((w * r0 / np.sqrt(math.exp(2 * ls) * (1 - t**2) + math.exp(2 * (1 - n) * ls) * t**2)).sum())
                m = minimize_scalar(F, bounds=(-0.5 / n, 0.5 / n), method="bounded", options={"xatol": 1e-10})
                big = max(big, n * abs(m.x))            # log(s_max/s_min) = n|ls|
        assert big <= x0
        print("part 2, n=%2d, eps=%.5f: largest log(s_max/s_min) = %.6f <= x0 = %.6f of Lemma 9 (ratio %.2f)" % (n, eps, big, x0, big / x0))


if __name__ == "__main__":
    part1()
    part2()
