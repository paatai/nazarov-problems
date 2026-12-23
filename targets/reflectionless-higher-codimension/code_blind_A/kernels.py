"""Curated by Paata Ivanisvili.  Checks of the kernel identities used for Theorem 5 in blind_reconstruction_A.md (evidence only).

b(y,z) = |y|^{-n-1}(|y-z|^{1-n}-|z|^{1-n}) + (n-1)K(y).K(y-z),  B = b(y,z)+b(z,y),  D = b(y,z)-b(z,y),  K(x)=x/|x|^{n+1}.
1. B agrees with B_x(y,z) of (BB3) for x = 0; closed form of D.
2. decay: |b(y,z)|, |b(z,y)| <= C(p^{-n-1}q^{1-n}+p^{-2n}) for q <= p/2 (p=|y|, q=|z|).
3. cones mu = rho^{n-1} d rho x sigma: J = int int_{|y|<1<|z|} D dmu dmu = int int G(theta.theta') dsigma dsigma',
   G(t) = int_0^oo s delta(s,t) ds; the proof of Lemma 6.2(5) gives G = (n-1) k, k = kernel of the potential of the cone.
4. exact identity (6.3) for the plane P at distance h from x = 0: Q_0(H^n|_P) = 2(n-1) b_n^2, b_n = int (1+|y|^2)^{-(n+1)/2} dy.
5. int_R B(e^{-s/2}theta, e^{s/2}theta') ds = 2(n-1) theta.theta' ((10.1) in Remark 10.2 of the report).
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

# 4. y = (a,0,..), z = y + r*omega in the plane, x = 0 at height 1.  The integral over z in P is taken first (r up to e^17, a up to e^7):
#    int int |B| diverges logarithmically at infinity, the iterated integral is the one in (6.3) with f = 1.
#    Nodes are refined near z = foot of the perpendicular (scale 1/a); the contribution of a > e^7 (geometric tail) is added.
def leg(cuts, m=10):
    x, w = np.polynomial.legendre.leggauss(m)
    return (np.concatenate([(u + v) / 2 + (v - u) / 2 * x for u, v in zip(cuts[:-1], cuts[1:])]), np.concatenate([(v - u) / 2 * w for u, v in zip(cuts[:-1], cuts[1:])]))


for n in (2, 3):
    la, wa = leg(np.arange(-7, 7.01, 1.0)); parts = []
    for t, w in zip(la, wa):
        A = np.exp(t); s0 = .5 / np.sqrt(1 + A * A); e = [0] + [s0 * 2 ** j for j in range(40) if s0 * 2 ** j < 20]
        lr, wr = leg(sorted({t - x for x in e if t - x > -12} | {t + x for x in e if t + x < 17} | {-12., 17.}))
        ph, wp = leg(sorted({pi - x for x in e if x < pi} | {0.}))
        r = np.exp(lr)[:, None]; p2 = 1 + A * A; q2 = 1 + (A - r) ** 2 + 4 * A * r * np.sin((pi - ph) / 2)[None, :] ** 2; d2 = q2 - p2
        p, q = p2 ** .5, np.sqrt(q2); P, Q = p ** (-n - 1.), q ** (-n - 1.)
        rB = r * (P + Q) - r ** float(n) * (P * q ** (1. - n) + Q * p ** (1. - n)) + (n - 1) / 2 * (r * (P + Q) - d2 / r * (P - Q))
        parts.append(w * A ** n * (rB * wr[:, None] * (2 * wp if n == 2 else 2 * pi * wp * np.sin(ph))[None, :]).sum())
    parts = (2 * pi if n == 2 else 4 * pi) * np.array(parts).reshape(-1, 10).sum(1)
    bn = pi ** (n / 2) * gamma(.5) / gamma((n + 1) / 2)
    print(f"4. n={n}: iterated Q_0(H^n|_P) = {parts.sum():.3f} + tail {parts[-1] / (np.e - 1):.3f},  2(n-1)b^2 = {2 * (n - 1) * bn ** 2:.3f}")

for n in (2, 3, 4, 5, 6):
    def q(t):
        def f(s):                                              # closed form of B for p = e^{-s/2}, q = e^{s/2}, symmetric in s
            r2 = 2 * (np.cosh(s) - t); h = (n + 1) * s / 2
            return 2 * ((n + 1) * r2 ** ((1 - n) / 2) * np.cosh(h) - 2 * np.cosh(s) - 2 * (n - 1) * r2 ** (-(n + 1) / 2) * np.sinh(s) * np.sinh(h))
        return gl(f, [0, .1, .3, 1, 2, 4, 7, 11, 15])
    ts = np.array([-1, -.8, -.4, 0.0, .3, .6, .9])
    print(f"5. n={n}: max |q(t) - 2(n-1)t| = {max(abs(q(t) - 2 * (n - 1) * t) for t in ts):.1e}")
