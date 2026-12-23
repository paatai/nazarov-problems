"""Sanity check of Lemma 8.3 and of fact (iv) in Section 8.5 (floating point; evidence only).

With D = d-1 = n-2 and the law of |y'| from the paper one has exactly
  A_r h(x) = |y|^{2-d} * int_0^1 Psi(2|y| lam) pi_d(lam) d lam,
  Psi(rho) = (1/(2 sqrt3 r)) * int_{(t-sqrt3 r)/rho}^{(t+sqrt3 r)/rho} (1+u^2)^{-D/2} 1{rho^2(1+u^2) >= R_*^2} du.
Run: nice -n 10 python3 lemma83.py
"""
import math
import numpy as np
from functools import lru_cache
from scipy.special import betainc, erf, gammaln, roots_legendre

rng = np.random.default_rng(7)


def tail(d, lam):
    """P(xi_1 > lam) for xi uniform on the unit sphere of R^d"""
    return 0.5 * betainc((d - 1) / 2, 0.5, 1 - lam**2)


@lru_cache(None)
def gl(m):
    return roots_legendre(m)


# 1. law of |y'| against Monte Carlo in low dimension
print('law of |y\'| (Monte Carlo, 4e5 points)')
for d in (3, 4, 7):
    y = np.zeros(d); y[0] = 0.8
    v = rng.normal(size=(400000, d)); v /= np.linalg.norm(v, axis=1)[:, None]
    pts = y + 0.8 * v * rng.random(400000)[:, None]**(1 / d)
    rho = np.linalg.norm(pts, axis=1)
    X, W = gl(400); lam = (X + 1) / 2; W = W / 2
    pi_d = 4 * d * lam * tail(d, lam)
    for nm, Psi in (('exp(-rho)', lambda r: np.exp(-r)), ('1{rho<0.5}', lambda r: (r < 0.5) * 1.0)):
        mc = np.mean(rho**(2 - d) * Psi(rho)); se = np.std(rho**(2 - d) * Psi(rho)) / math.sqrt(len(rho))
        ex = 0.8**(2 - d) * np.sum(W * pi_d * Psi(1.6 * lam))
        print('  d=%d %-11s MC %.4f +- %.4f   formula %.4f   total mass %.6f' % (d, nm, mc, se, ex, np.sum(W * pi_d)))


def Arh(d, z):
    D = d - 1
    t = z / math.sqrt(D)
    y = math.sqrt(1 - t * t)
    r = y / math.sqrt(d + 2)
    Rs = 1 / (10 * math.sqrt(d))
    lo, hi = t - math.sqrt(3) * r, t + math.sqrt(3) * r
    # lam = l/sqrt(d); pi_d is concentrated on l = O(1)
    X, W = gl(3000)
    L = min(math.sqrt(d), 14.0)
    l = (X + 1) / 2 * L; Wl = W / 2 * L
    lam = l / math.sqrt(d)
    pid = 4 * d * lam * tail(d, lam) / math.sqrt(d)
    rho = 2 * y * lam
    U, V = gl(60)
    s = math.sqrt(D)
    # inner integral in the variable w = sqrt(D) u, |w| <= 12, on panels
    tot = np.zeros_like(rho)
    a = np.clip(s * lo / rho, -12, 12); b = np.clip(s * hi / rho, -12, 12)
    for i in range(12):
        c0 = a + (b - a) * i / 12; c1 = a + (b - a) * (i + 1) / 12
        w = (c0 + c1)[:, None] / 2 + (c1 - c0)[:, None] / 2 * U[None, :]
        val = np.exp(-D / 2 * np.log1p(w**2 / D)) * (rho[:, None]**2 * (1 + w**2 / D) >= Rs**2)
        tot += (val * V[None, :]).sum(axis=1) * (c1 - c0) / 2
    Psi = tot / s / (2 * math.sqrt(3) * r)
    return y**(2 - d) * np.sum(Wl * pid * Psi), y


print('min over z in [1.1,1.5] of A_r h(x), and the lower bound used in the proof')
first = None
for d in (30, 100, 300, 1000, 3000, 10000, 100000, 1000000):
    D = d - 1
    vals = []
    for z in np.linspace(1.1, 1.5, 9):
        if z * z >= D:
            continue
        v, y = Arh(d, z)
        br = 1 - d * (1 / (100 * d)) / (4 * y * y) - 3 * D / (50 * (d + 2))
        # proof: |y|^{2-d} * bracket * (1/(2 sqrt3 r)) * int_{|u|<=1/50} exp(-D u^2/2) du
        low = y**(-D) * br * math.sqrt(d + 2) / (2 * math.sqrt(3)) * math.sqrt(2 * math.pi / D) * erf(math.sqrt(D) / 50 / math.sqrt(2))
        vals.append((v, low, br, math.sqrt(D) * (math.sqrt(3) * y / math.sqrt(d + 2)) - z))
    vals = np.array(vals)
    print('  d=%7d  min A_r h = %.4f   min of the lower bound = %.4f   bracket >= %.4f   sqrt(D) b >= %.4f' % (d, vals[:, 0].min(), vals[:, 1].min(), vals[:, 2].min(), vals[:, 3].min()))
    assert np.all(vals[:, 0] >= vals[:, 1] * (1 - 1e-9)) or vals[:, 3].min() < 0.2

print('exterior Poisson kernel: int (|x|^2-1)/|x-zeta|^n d sigma = |x|^{2-n}')
for n in (3, 5, 9, 40):
    X, W = gl(4000)
    th = (X + 1) / 2 * math.pi; W = W / 2 * math.pi
    dens = np.exp(gammaln(n / 2) - gammaln((n - 1) / 2) - 0.5 * math.log(math.pi)) * np.sin(th)**(n - 2)
    for x in (1.2, 2.0, 5.0):
        v = np.sum(W * dens * (x * x - 1) * (x * x + 1 - 2 * x * np.cos(th))**(-n / 2))
        assert abs(v / x**(2 - n) - 1) < 1e-8, (n, x, v)
print('  ok for n = 3, 5, 9, 40 and |x| = 1.2, 2, 5')

print('fact (iv) and the conclusion')
for n in (1000, 2000, 3000, 4000, 5000, 10000, 20000, 100000):
    d, D = n - 1, n - 2
    # sigma(I) for the last coordinate of a uniform point of S^{n-1}
    sig = 2 * (tail(n, 1.1 / math.sqrt(D)) - tail(n, 1.5 / math.sqrt(D)))
    gain = 0.2 * (1 - 1 / (4 * n * n)) * (1 + 1 / (2 * n))**(-n) * sig
    Gam = 20 * n * math.sqrt(d)
    print('  n=%6d  sigma(I)=%.4f  gain=%.5f (>0.01: %s)   (n-1) log1.01/log Gamma = %.3f (>2: %s)' % (n, sig, gain, gain > 0.01, (n - 1) * math.log(1.01) / math.log(Gam), (n - 1) * math.log(1.01) / math.log(Gam) > 2))
