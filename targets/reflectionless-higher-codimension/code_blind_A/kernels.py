"""Curated by Paata Ivanisvili.  Checks of the kernel identities used for Theorem 5 in blind_reconstruction_A.md (evidence only).
b(y,z) = |y|^{-n-1}(|y-z|^{1-n}-|z|^{1-n}) + (n-1)K(y).K(y-z),  B = b(y,z)+b(z,y),  D = b(y,z)-b(z,y),  K(x)=x/|x|^{n+1}.
1. closed forms of B and D in p=|y|, q=|z|, r=|y-z|;  B agrees with B_x(y,z) of (BB3) for x=0.
2. decay: |B|, |D| <= C(p^{-n-1}q^{1-n}+p^{-2n}) for q <= p/2.
3. cones mu = rho^{n-1} d rho x sigma: J = int int_{|y|<1<|z|} D dmu dmu = int int G(theta.theta') dsigma dsigma', G(t) = int_0^oo s delta(s,t) ds,
   must be (n-1) int w dsigma, w = homogeneous potential.  Kernel form: G(t) - (n-1) k(t) = const * t (the linear term does not matter if int theta dsigma = 0).
4. J = 0 for n-planes."""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(1)
K = lambda x, n: x / np.linalg.norm(x) ** (n + 1)


def b(y, z, n):
    p, q, r = np.linalg.norm(y), np.linalg.norm(z), np.linalg.norm(y - z)
    return p ** (-n - 1) * (r ** (1 - n) - q ** (1 - n)) + (n - 1) * K(y, n) @ K(y - z, n)


m1 = m2 = m3 = 0
for _ in range(2000):
    n = rng.integers(2, 6); d = n + rng.integers(1, 5); y, z = rng.normal(size=d), rng.normal(size=d) * np.exp(rng.normal())
    p, q, r = np.linalg.norm(y), np.linalg.norm(z), np.linalg.norm(y - z); P, Q = p ** (-n - 1), q ** (-n - 1)
    BB = P * (r ** (1 - n) - q ** (1 - n)) + Q * (r ** (1 - n) - p ** (1 - n)) + (n - 1) * (K(y, n) @ K(y - z, n) + K(z, n) @ K(z - y, n))
    B, D = b(y, z, n) + b(z, y, n), b(y, z, n) - b(z, y, n)
    Bc = (n + 1) / 2 * r ** (1 - n) * (P + Q) - P * q ** (1 - n) - Q * p ** (1 - n) - (n - 1) / 2 * r ** (-n - 1) * (p * p - q * q) * (Q - P)
    Dc = (n + 1) / 2 * r ** (1 - n) * (P - Q) + p ** (1 - n) * Q - P * q ** (1 - n) + (n - 1) / 2 * r ** (-n - 1) * (p * p - q * q) * (P + Q)
    s = abs(P * r ** (1 - n)) + abs(Q * r ** (1 - n)) + abs(r ** -n * (P * p + Q * q))
    m1 = max(m1, abs(BB - B) / s); m2 = max(m2, abs(B - Bc) / s); m3 = max(m3, abs(D - Dc) / s)
print(f"1. relative errors: B vs (BB3) {m1:.1e}, closed form of B {m2:.1e}, closed form of D {m3:.1e}")
c = 0
for _ in range(20000):
    n = rng.integers(2, 6); d = n + rng.integers(1, 5); y, z = rng.normal(size=d), rng.normal(size=d); z *= np.linalg.norm(y) / np.linalg.norm(z) * 0.5 * rng.random() ** 2
    p, q = np.linalg.norm(y), np.linalg.norm(z); bd = p ** (-n - 1) * q ** (1 - n) + p ** (-2 * n)
    if q > 1e-4 * p: c = max(c, abs(b(y, z, n)) / bd, abs(b(z, y, n)) / bd)
print(f"2. sup (|b(y,z)|,|b(z,y)|)/(p^(-n-1) q^(1-n) + p^(-2n)) for |z| <= |y|/2: {c:.2f}")


def delta(s, t, n):
    r2 = 2 * (np.cosh(s) - t); h = (n + 1) * s / 2
    if s > 18: return 0.0
    return (n + 1) * r2 ** ((1 - n) / 2) * np.sinh(h) - 2 * np.sinh(s) - 2 * (n - 1) * r2 ** (-(n + 1) / 2) * np.sinh(s) * np.cosh(h)


def G(t, n): return quad(lambda s: s * delta(s, t, n), 0, 1, limit=400)[0] + quad(lambda s: s * delta(s, t, n), 1, 18, limit=400)[0]


def k(t, n):
    f = lambda x: -(((1 + x * x - 2 * x * t) ** ((1 - n) / 2) - x ** (1 - n)) / (n - 1)) * x ** (n - 1)
    return quad(f, 0, 1, limit=400, points=[max(min(t, .999), .001)])[0] + quad(lambda x: f(x) + t / x, 1, 60, limit=400)[0] + quad(lambda v: (f(1 / v) + t * v) / v ** 2, 1e-7, 1 / 60, limit=400)[0]


for n in (2, 3, 4, 5):
    ts = np.array([-1, -.8, -.4, 0.0, .3, .6, .9]); g = np.array([G(t, n) - (n - 1) * k(t, n) for t in ts]); sl = (g[-1] - g[0]) / (ts[-1] - ts[0])
    print(f"3. n={n}: G(t)-(n-1)k(t) at t=0: {g[3]:+.2e}; deviation from {sl:.5f}*t: {np.abs(g - sl * ts).max():.1e};   sizes |G|: {abs(G(-1, n)):.3f}")
    w = quad(lambda f: G(np.cos(f), n) * np.sin(f) ** (n - 2), 1e-6, np.pi, limit=200)[0]; W = quad(lambda f: abs(G(np.cos(f), n)) * np.sin(f) ** (n - 2), 1e-6, np.pi, limit=200)[0]
    print(f"4. n={n}: J for an n-plane relative to int|G|: {w / W:.1e}")
