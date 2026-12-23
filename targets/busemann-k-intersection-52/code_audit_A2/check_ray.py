# Curated by Paata Ivanisvili
"""N118 part 2, hostile audit A2: independent tests of the one-dimensional ingredients (evidence only).
1  inequality (E): min of (|z+h|^Q-|z|^Q-Q|z|^(Q-2)Re(conj z h))/|h|^Q over complex z,h, 3<=Q<=4
2  identity (1) of 3.0 for random complex a = G+h (sums of Gaussians), and the closed form of J[G] for -2<k<n/2, k = 0 included
3  Lemma 1: (J[a]-J[G] lam^n) / int r^(n-1)|a-G_a|^4 >= c_1 with c_1 = c_kappa c_2/2 int_2^3 w, for random a with |a|<=1
4  tangent inequality (3) of 3.5 for -2<k<=0 (p in [0,2)) and equality only for a = G"""
import numpy as np
from scipy.special import gamma, roots_jacobi
from scipy.integrate import quad
rng = np.random.default_rng(1182026)

# r-grid: r = e^v, trapezoidal rule in v (spectrally accurate for these integrands)
v = np.linspace(-30, 3.2, 5201); dv = v[1] - v[0]; r = np.exp(v)
xs, xw = np.polynomial.legendre.leggauss(60); xg, xgw = np.polynomial.legendre.leggauss(8)


def parts(n, k):
    kap = (n - k) / 2; ck = np.pi ** kap / gamma(kap); w = lambda x: (x ** (kap - 1) - x ** (k / 2 - 1)) / (x + 1); return kap, ck, w


def B(a, b, n, kap):                                          # int_0^1 s^(kap-1) int r^(n-1) a(r) conj b(sqrt s r) dr ds ; s = u^(2/kap'), a and b callables
    e = max(kap - n / 4, .05); u = (xs + 1) / 2; uw = xw / 2; s = u ** (1 / e); ds = uw * (1 / e) * u ** (1 / e - 1); tot = 0
    for si, wi in zip(s, ds): tot = tot + wi * si ** (kap - 1) * np.sum(r ** n * a(r) * np.conj(b(np.sqrt(si) * r))) * dv
    return tot


def xint(f, k, e=0):                                          # int_1^infty f(x) dx, x = 1/y, f(x) = O(x^(-b-2)), b = k/2-e: Gauss-Jacobi rule for the weight y^b
    b = k / 2 - e; t, wt = roots_jacobi(24, 0, b); y = (t + 1) / 2; d = 2. ** -22
    tot = d ** (b + 1) * sum(wi * 2 ** (-b - 1) * yi ** (-b - 2) * f(1 / (d * yi)) * d ** (-b - 2) for wi, yi in zip(wt, y))
    for j in range(22): a, c = 2. ** (-j - 1), 2. ** -j; z = (a + c) / 2 + (c - a) / 2 * xg; tot += sum(wi * (c - a) / 2 / zi ** 2 * f(1 / zi) for wi, zi in zip(xgw, z))
    return tot


def J(a, n, k): kap, ck, w = parts(n, k); ar = np.abs(a(r)); return ck * np.real(B(a, a, n, kap)) + ck * xint(lambda x: w(x) * np.sum(r ** n * ar ** (x + 1)) * dv, k)
G = lambda r: np.exp(-np.pi * r ** 2) + 0j


def JG(n, k): return np.pi ** ((n - k) / 2) * gamma(n / 2) / (2 * np.pi ** (n / 2)) * gamma(k / 2 + 1) / gamma(n / 2 + 1)
def rand(m=3, amp=1.):
    c = amp * (rng.normal(size=m) + 1j * rng.normal(size=m)) * rng.choice([0, 1], size=m, p=[.3, .7]); s = 10 ** rng.uniform(-.7, .7, m); q = rng.choice([0, 2], size=m)
    return lambda r: sum(ci * (np.sqrt(si) * r) ** qi * np.exp(-np.pi * si * r ** 2) for ci, si, qi in zip(c, s, q))


print('1. inequality (E)')
z = np.concatenate([10 ** rng.uniform(-3, 3, 400000)]); h = np.exp(2j * np.pi * rng.uniform(size=z.size))
for Q in (3, 3.5, 4): print('   Q=%.1f: min quotient %.4f' % (Q, ((np.abs(z + h) ** Q - z ** Q - Q * z ** (Q - 1) * h.real)[z < 50]).min()))
c2 = min(((np.abs(z + h) ** Q - z ** Q - Q * z ** (Q - 1) * h.real)[z < 50]).min() for Q in np.linspace(3, 4, 21)); print('   c_2 >= about %.4f (> 0)' % c2)
print('2. identity (1) and J[G]')
for n, k in ((2, .5), (3, 1.), (3, .3), (5, 2.), (6, 2.4), (8, 3.)):
    kap, ck, w = parts(n, k); err = 0
    for _ in range(12):
        pr = rng.dirichlet(np.ones(3)) * np.exp(2j * np.pi * rng.uniform(size=3)); sg = 10 ** rng.uniform(-.7, .7, 3); a = lambda r: sum(p * np.exp(-np.pi * q * r ** 2) for p, q in zip(pr, sg)); hh = lambda r: a(r) - G(r); hr, gr = hh(r), G(r).real      # |a| <= 1, otherwise J[a] is infinite
        rhs = JG(n, k) + np.real(np.sum(r ** k * hr) * dv + hr[0] * r[0] ** k / k) + ck * np.real(B(hh, hh, n, kap)) + ck * xint(lambda x: w(x) * np.sum(r ** n * (np.abs(gr + hr) ** (x + 1) - gr ** (x + 1) - (x + 1) * gr ** x * hr.real)) * dv, k, 1); err = max(err, abs(J(a, n, k) - rhs) / abs(rhs))
    print('   n=%d k=%.1f: J[G] numerically/closed form = %.10f, identity: max relative error %.1e' % (n, k, J(G, n, k) / JG(n, k), err))
print('3. Lemma 1')
for n, k in ((2, .5), (3, 1.), (5, 2.), (6, 2.4), (8, 3.)):
    kap, ck, w = parts(n, k); c1 = ck * c2 / 2 * quad(w, 2, 3)[0]; AG = gamma(k / 2) / (2 * np.pi ** (k / 2)); m = 1e9; neg = 1e9
    for _ in range(40):
        f0 = rand(4, 1.); M = np.abs(f0(r)).max(); M = M if M > 0 else 1.; a = lambda r: f0(r) / M * rng_scale; rng_scale = rng.uniform(.2, 1); A = np.sum(r ** k * a(r)) * dv; lam = (abs(A) / AG) ** (1 / k); Ga = (A / abs(A) if A else 1) * np.exp(-np.pi * r ** 2 / max(lam, 1e-9) ** 2); d4 = np.sum(r ** n * np.abs(a(r) - Ga) ** 4) * dv; D = J(a, n, k) - JG(n, k) * lam ** n; neg = min(neg, D)
        if d4 > 1e-8: m = min(m, D / d4)
    print('   n=%d k=%.1f: c_1 = %.2e, smallest observed quotient %.2e, smallest deficit %.1e' % (n, k, c1, m, neg))
print('4. inequality (3) for k <= 0')
for n, k in ((2, 0.), (3, 0.), (3, -.5), (4, -1.), (5, -1.9), (3, -1.5)):
    m = 1e9
    for _ in range(12):
        c = rng.dirichlet(np.ones(3)); s = 10 ** rng.uniform(-.5, .5, 3); om = rng.uniform(0, 1.5, 3) * rng.integers(2); a = lambda r: sum(ci * np.exp(-np.pi * si * r ** 2) * np.cos(2 * np.pi * oi * r) for ci, si, oi in zip(c, s, om)); hh = lambda r: a(r) - G(r).real; c2r = np.pi - np.pi * np.sum(c * s) - 2 * np.pi ** 2 * np.sum(c * om ** 2); o = r > 1e-3; r1 = r[o][0]; I = (np.sum(r[o] ** k * hh(r[o])) - .5 * r1 ** k * hh(r1)) * dv + c2r * r1 ** (k + 2) / (k + 2); q = np.sum(r ** n * np.abs(hh(r)) ** 2) * dv; m = min(m, (J(a, n, k) - JG(n, k) - I) / q)
    print('   n=%d k=%.1f (p=%.1f): J[G] num/closed %.8f, min of (J[a]-J[G]-int r^(k-1)(a-G))/|a-G|^2 = %.4f' % (n, k, -k, J(G, n, k) / JG(n, k), m))
