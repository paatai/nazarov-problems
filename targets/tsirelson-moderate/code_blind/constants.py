"""Absolute constants used in blind_reconstruction.md (evidence / bookkeeping only).

X ~ Exp(1) stands for |zeta|^2, zeta standard complex Gaussian.
  c(eps)   = E d_eps,  d_eps = (1/2) log(1 + eps^2/X)
  C2       = (1/4) int_0^inf log^2(1+1/y) (1+1/y)^{1/2} dy   (m2(eps) <= C2 eps^2)
  m2(eps)  = E[d_eps^2 (1+eps^2/X)^{1/2}]
  mu6(eps) = E|ubar_eps|^6, ubar_eps = (1/2)log(X+eps^2) + gamma/2 - c(eps)  (eps=0: ubar)
  e1(eps)  = max_{|beta|<=1} E exp(beta ubar_eps)
Single-threaded; runs in a few seconds.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from mpmath import mp, mpf, quad, log, exp, expint, euler, inf, sqrt, pi, zeta

mp.dps = 30
g = euler


def c_closed(eps):
    a = mpf(eps) ** 2
    return (log(a) + exp(a) * expint(1, a) + g) / 2


def c_quad(eps):
    a = mpf(eps) ** 2
    return quad(lambda x: exp(-x) * log(1 + a / x) / 2, [0, a, 1, inf])


def m2(eps):
    a = mpf(eps) ** 2
    f = lambda x: exp(-x) * (log(1 + a / x) / 2) ** 2 * sqrt(1 + a / x)
    return quad(f, [0, a, 1, inf])


C2 = quad(lambda y: log(1 + 1 / y) ** 2 * sqrt(1 + 1 / y) / 4, [0, 1, inf])


def mu6(eps):
    a = mpf(eps) ** 2
    c = c_closed(eps) if eps > 0 else mpf(0)
    f = lambda x: exp(-x) * (log(x + a) / 2 + g / 2 - c) ** 6
    return quad(f, [0, mpf(10) ** -8, mpf(10) ** -3, 1, 10, inf])


def e1(eps):
    a = mpf(eps) ** 2
    c = c_closed(eps) if eps > 0 else mpf(0)
    best = mpf(0)
    for beta in np.linspace(-1, 1, 41):
        b = mpf(beta)
        val = exp(b * (g / 2 - c)) * quad(lambda x: exp(-x) * (x + a) ** (b / 2), [0, mpf(10) ** -6, 1, inf])
        best = max(best, val)
    return best


if __name__ == "__main__":
    print("c(1/2) closed =", mp.nstr(c_closed(0.5), 12), " quad =", mp.nstr(c_quad(0.5), 12), " gamma/2 =", mp.nstr(g / 2, 12))
    print("C2 =", mp.nstr(C2, 12))
    for eps in [0.5, 0.2, 0.1, 0.01, 0.001]:
        print(f"eps={eps}: c(eps)={mp.nstr(c_closed(eps), 8)}, m2/eps^2={mp.nstr(m2(eps) / mpf(eps) ** 2, 8)}")
    mus = {eps: mu6(eps) for eps in [0.0, 0.001, 0.01, 0.1, 0.2, 0.3, 0.4, 0.5]}
    for eps, v in mus.items():
        print(f"mu6({eps}) = {mp.nstr(v, 8)}")
    for eps in [0.0, 0.01, 0.1, 0.25, 0.5]:
        print(f"e1({eps}) = {mp.nstr(e1(eps), 8)}")
    print("Var log|zeta| =", mp.nstr(quad(lambda x: exp(-x) * (log(x) / 2 + g / 2) ** 2, [0, 1, inf]), 12), " pi^2/24 =", mp.nstr(pi ** 2 / 24, 12))
    print("zeta(2)/4 =", mp.nstr(zeta(2) / 4, 8), "  sigma_X^2 = pi zeta(3)/4 =", mp.nstr(pi * zeta(3) / 4, 10))
