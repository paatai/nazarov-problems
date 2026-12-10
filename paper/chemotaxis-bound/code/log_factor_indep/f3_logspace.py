"""Hostile audit F: Lemma F3 by swapped-order quadrature with ratio-form exponents (no overflow up to gamma = 1e8).

E_1 tau_{r1} = int_{r1}^1 dz int_{r1}^z (z/y) e^{H(z)-H(y)} dy  +  (4/(gamma-8)) int_{r1}^1 e^{H(1)-H(y)}/y dy.
(The first term is int_{r1}^1 m(z) S(z) dz, the second S(1) int_1^inf m, with S(x) = int_{r1}^x dy/m(y).)
"""
import numpy as np
from scipy.integrate import quad

r1 = 2 ** -0.5


def H(r, g):  # H(r) - H(0) on [r1, 1]
    return g / 4 * (np.log(r) + 1 - r * r) - g / 8 * (1 - np.log(2))


def Hp(r, g):
    return -g * (r * r - r1 * r1) / (2 * r)


def inner(z, g):
    # int_0^{z-r1} (z/(z-s)) exp(H(z)-H(z-s)) ds ; decay scale 1/|H'(z)| (or sqrt(1/g) near the rim)
    u = z - r1
    if u <= 0:
        return 0.0
    sc = min(u, 1.0 / max(abs(Hp(z, g)), 1e-300), 3.0 * g ** -0.5)
    f = lambda s: (z / (z - s)) * np.exp(H(z, g) - H(z - s, g))
    pts = sorted({min(u, k * sc) for k in (1, 3, 10, 30, 100)})
    tot, a = 0.0, 0.0
    for b in pts:
        if b > a:
            tot += quad(f, a, b, epsabs=0, epsrel=1e-11, limit=200)[0]
            a = b
    if u > a:
        tot += quad(f, a, u, epsabs=0, epsrel=1e-11, limit=200)[0]
    return tot


def ET(g):
    sc = g ** -0.5
    edges = [r1] + [r1 + k * sc for k in (0.1, 0.3, 1, 3, 10, 30, 100) if r1 + k * sc < 1] + [1.0]
    I1 = sum(quad(lambda z: inner(z, g), a, b, epsabs=0, epsrel=1e-9, limit=200)[0] for a, b in zip(edges[:-1], edges[1:]))
    I2 = 4.0 / (g - 8) * quad(lambda y: np.exp(H(1.0, g) - H(y, g)) / y, r1, 1.0, epsabs=0, epsrel=1e-11, limit=400,
                              points=[1 - k / g for k in (1, 10, 100) if 1 - k / g > r1])[0]
    return I1 + I2


print("# Lemma F3 (independent, swapped order): gamma*E_1 tau_{r1}; F3 proves <= 0.8285 log g + 1.67 and uses <= 2 log g")
print("#  gamma    gamma*E   ratio/log g   0.8285log g+1.67   2 log g")
for e in range(2, 9):
    g = 10.0 ** e
    v = g * ET(g)
    print(f"  1e{e:d}  {v:9.4f}   {v/np.log(g):8.4f}    {0.8285*np.log(g)+1.67:9.4f}    {2*np.log(g):8.4f}")
