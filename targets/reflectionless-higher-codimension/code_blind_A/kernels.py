"""Curated by Paata Ivanisvili.  Checks of the kernel identities used for Theorem 5 in blind_reconstruction_A.md (evidence only).

b(y,z) = |y|^{-n-1}(|y-z|^{1-n}-|z|^{1-n}) + (n-1)K(y).K(y-z),  B = b(y,z)+b(z,y),  D = b(y,z)-b(z,y),  K(x)=x/|x|^{n+1}.
1. B agrees with B_x(y,z) of (BB3) for x = 0; closed form of D.
2. decay: |b(y,z)|, |b(z,y)| <= C(p^{-n-1}q^{1-n}+p^{-2n}) for q <= p/2 (p=|y|, q=|z|).
3. cones mu = rho^{n-1} d rho x sigma: J = int int_{|y|<1<|z|} D dmu dmu = int int G(theta.theta') dsigma dsigma',
   G(t) = int_0^oo s delta(s,t) ds; the proof of Lemma 6.2(5) gives G = (n-1) k, k = kernel of the potential of the cone.
4. exact identity (6.3) for the plane P at distance h from x = 0: Q_0(H^n|_P) = 2(n-1) b_n^2, b_n = int (1+|y|^2)^{-(n+1)/2} dy.
Run: nice -n 10 python3 -u kernels.py
"""
import numpy as np
from math import pi, gamma

rng = np.random.default_rng(1)


def nrm(x): return np.sqrt((x * x).sum(-1))


def b(y, z, n):
    p, q, r = nrm(y), nrm(z), nrm(y - z)
    return p ** (-n - 1.) * (r ** (1. - n) - q ** (1. - n)) + (n - 1) * (y * (y - z)).sum(-1) * p ** (-n - 1.) * r ** (-n - 1.)


e1 = e3 = c = 0
for n in (2, 3, 4, 5):
    for d in range(n + 1, n + 5):
        y = rng.normal(size=(4000, d)); z = rng.normal(size=(4000, d)) * np.exp(rng.normal(size=(4000, 1)))
        p, q, r = nrm(y), nrm(z), nrm(y - z); P, Q = p ** (-n - 1.), q ** (-n - 1.)
        BB = P * (r ** (1. - n) - q ** (1. - n)) + Q * (r ** (1. - n) - p ** (1. - n)) + (n - 1) * r ** (-n - 1.) * (P * (y * (y - z)).sum(-1) + Q * (z * (z - y)).sum(-1))
        Dc = (n + 1) / 2 * r ** (1. - n) * (P - Q) + p ** (1. - n) * Q - P * q ** (1. - n) + (n - 1) / 2 * r ** (-n - 1.) * (p * p - q * q) * (P + Q)
        s = P * q ** (1. - n) + Q * p ** (1. - n) + (P + Q) * r ** (1. - n) + r ** (-n * 1.) * (P * p + Q * q)
        e1 = max(e1, (np.abs(BB - b(y, z, n) - b(z, y, n)) / s).max()); e3 = max(e3, (np.abs(Dc - b(y, z, n) + b(z, y, n)) / s).max())
        y = rng.normal(size=(20000, d)); z = rng.normal(size=(20000, d)); z *= (nrm(y) / nrm(z) * .5 * np.maximum(rng.random(20000) ** 2, 1e-3))[:, None]
        p, q = nrm(y), nrm(z); c = max(c, (np.maximum(np.abs(b(y, z, n)), np.abs(b(z, y, n))) / (p ** (-n - 1.) * q ** (1. - n) + p ** (-2. * n))).max())
print(f"1. relative errors: B vs (BB3) {e1:.1e}, closed form of D {e3:.1e}")
print(f"2. sup of (|b(y,z)|,|b(z,y)|)/(p^(-n-1) q^(1-n) + p^(-2n)) for |z| <= |y|/2: {c:.2f}")

gx, gw = np.polynomial.legendre.leggauss(80)


def gl(f, pts):
    return sum((v - u) / 2 * (gw * f((u + v) / 2 + (v - u) / 2 * gx)).sum() for u, v in zip(pts[:-1], pts[1:]))


def G(t, n):
    def f(s):
        r2 = 2 * (np.cosh(s) - t); h = (n + 1) * s / 2
        return s * ((n + 1) * r2 ** ((1 - n) / 2) * np.sinh(h) - 2 * np.sinh(s) - 2 * (n - 1) * r2 ** (-(n + 1) / 2) * np.sinh(s) * np.cosh(h))
    return gl(f, [0, .1, .3, 1, 2, 4, 7, 11, 15])


def k(t, n):
    f = lambda x: -(((1 + x * x - 2 * x * t) ** ((1. - n) / 2) - x ** (1. - n)) / (n - 1)) * x ** (n - 1.)
    return gl(f, [0, .25, .5, .75, .9, 1]) + gl(lambda x: f(x) + t / x, [1, 1.1, 1.3, 1.7, 2.5, 5, 15, 60]) + gl(lambda v: (f(1 / v) + t * v) / v ** 2, [1e-5, 1e-3, 1 / 60])


for n in (2, 3, 4, 5, 6):
    ts = np.array([-1, -.8, -.4, 0.0, .3, .6, .9]); g = np.array([G(t, n) for t in ts]); kk = np.array([(n - 1) * k(t, n) for t in ts])
    print(f"3. n={n}: max |G-(n-1)k| = {np.abs(g - kk).max():.1e}   (G = {np.round(g, 4)})")

# 4. y = (a,0,..), z = y + r*omega in the plane, x = 0 at height h=1; radial/angular quadrature, a, r = exp-type variables
for n in (2, 3):
    lx = np.linspace(-9, 9, 721); w = lx[1] - lx[0]; a = np.exp(lx)[:, None, None]; r = np.exp(lx)[None, :, None]
    m = 200; ph = (np.arange(m) + .5) * pi / m; co = np.cos(ph)[None, None, :]
    p2 = 1 + a * a; q2 = 1 + a * a + r * r + 2 * a * r * co; p, q = np.sqrt(p2), np.sqrt(q2)
    # K(y).K(y-z) with 3d positions: y.(y-z) = (p^2+r^2-q^2)/2, z.(z-y) = (q^2+r^2-p^2)/2
    P, Q = p ** (-n - 1.), q ** (-n - 1.)
    # stable form: multiply by r^n (from r^{n-1} dr = r^n dlog r)
    rB = r * (P + Q) - r ** float(n) * (P * q ** (1. - n) + Q * p ** (1. - n)) + (n - 1) / 2 * (r * (P + Q) + (p2 - q2) / r * (P - Q))
    ang = (2 * pi / m) * rB.sum(-1) if n == 2 else (2 * pi * pi / m) * (rB * np.sin(ph)[None, None, :]).sum(-1)
    area = 2 * pi if n == 2 else 4 * pi
    val = area * (np.exp(n * lx) * (ang.sum(1) * w)).sum() * w
    bn = pi ** (n / 2) * gamma(.5) / gamma((n + 1) / 2)
    print(f"4. n={n}: Q_0(H^n|_P) = {val:.4f},  2(n-1)b^2 = {2 * (n - 1) * bn ** 2:.4f}")
