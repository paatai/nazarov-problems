# Curated by Paata Ivanisvili
"""N118 part 2, hostile audit A2: independent numerical tests of the statements (evidence only).
T3  |K||Gamma_p K| <= |B||Gamma_p B|, zonal star bodies in R^n, not symmetric, n = 3, 4, 7, -1 < p < 2 (multipliers of |u.theta|^p and log|u.theta|)
C4a n = 2: unions of unit squares; formula (i) of 3.6 against direct integration of |1_E^|^2; ratio to the disc
C4b n = 2: positive mixtures of Gaussians; D = A_{n,p} |S|^(-p/n) H with H Lieb's constant; the extremizer as a mixture
C5  d = 1, 2: complex mixtures of Gaussians; the stated constant; extremizers with a shifted centre
T2  n = 2: V_k(K)/V_k(B_K) and d(K), also for degenerating bodies;  T2n the same for zonal bodies in dimensions 3, 5, 8
usage: python3 check_main.py T3 C4a C4b C5 T2 T2n"""
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln, gamma, hyp1f1, digamma, eval_gegenbauer, roots_gegenbauer
rng = np.random.default_rng(522026)
om = lambda n: 2 * np.pi ** (n / 2) / gamma(n / 2)
A = lambda n, k: np.pi ** (n / 2 - k) * gamma(k / 2) / gamma((n - k) / 2) * om(n) ** (2 * k / n - 1)

def T3():
    print('T3. max of |K||Gamma_p K|/(|B||Gamma_p B|)')
    for n in (3, 4, 7):
        a = (n - 2) / 2; t, w = roots_gegenbauer(400, a); w = w / w.sum() * om(n); Jm = 90; P = np.array([eval_gegenbauer(2 * j, a, t) / eval_gegenbauer(2 * j, a, 1.) for j in range(Jm)]); nn = P ** 2 @ w
        def quot(rho, p):
            i = np.arange(Jm - 1); lam0 = 2 * np.pi ** ((n - 1) / 2) * gamma((p + 1) / 2) / gamma((n + p) / 2); vol = w @ rho ** n / n
            if p: m = lam0 * np.concatenate([[1], np.cumprod((p - 2 * i) / (n + p + 2 * i))]); I = (m * ((P * rho ** (n + p)) @ w) / nn) @ P / (n + p); r = (I / vol) ** (-1 / p); r0 = (lam0 / (n + p) / (om(n) / n)) ** (-1 / p)
            else:
                m = lam0 * np.concatenate([[(digamma(.5) - digamma(n / 2)) / 2], 1 / n * np.concatenate([[1], np.cumprod(-2 * i[1:] / (n + 2 * i[1:]))])]); I = (m * ((P * rho ** n) @ w) / nn) @ P / n + w @ (rho ** n * np.log(rho)) / n - vol / n; r = np.exp(-I / vol); r0 = np.exp(-(m[0] / n - om(n) / n ** 2) / (om(n) / n))
            return vol * (w @ r ** n) / (om(n) / n * om(n) * r0 ** n)
        for p in (-.97, -.6, -.25, 0, .4, 1., 1.6, 1.97):
            q = [quot(np.exp(rng.uniform(.05, .6) * sum(rng.normal() * np.cos(m * np.arccos(t)) / m for m in range(1, 7))), p) for _ in range(150)]
            el = quot((1 - t ** 2 + 2.5 * t ** 2) ** -.5, p); c = .3; sh = quot(c * t + np.sqrt(1 - c ** 2 * (1 - t ** 2)), p); print('   n=%d p=%5.2f: max %.6f, centred ellipsoid %.9f, shifted ball %.6f' % (n, p, max(q), el, sh))

N = 512; th = np.arange(N) * np.pi / N; tr = lambda x: np.maximum(1 - np.abs(x), 0); u = (np.arange(6000) + .5) / 6000
def F_sq(cs, p):                                              # int_0^inf t^(n-p-1) g(t theta) dt, t = L u^3
    D = np.array([a - b for a in cs for b in cs]); L = np.abs(D).max() * 1.5 + 1.5; tt = L * u ** 3; dt = 3 * L * u ** 2 / 6000; g = sum(tr(np.outer(np.cos(th), tt) - d[0]) * tr(np.outer(np.sin(th), tt) - d[1]) for d in D); return (g * tt ** (1 - p)) @ dt
def disc(area, p):
    R = np.sqrt(area / np.pi); t = 2 * R * u ** 2; dt = 4 * R * u / 6000; return np.sum((2 * R * R * np.arccos(t / 2 / R) - t / 2 * np.sqrt(4 * R * R - t * t)) * t ** (1 - p) * dt)
mu = lambda k, J: (-1.) ** np.arange(J) * np.pi ** (1 - k) * np.exp(gammaln(np.arange(J) + k / 2) - gammaln(np.arange(J) + (2 - k) / 2)); T = lambda f, k: np.fft.irfft(np.fft.rfft(f) * mu(k, len(f) // 2 + 1), len(f)); L = lambda f, q: (np.mean(np.abs(f) ** q) * 2 * np.pi) ** (1 / q)
shapes = {'square': [(0, 0)], 'domino': [(0, 0), (1, 0)], 'L': [(0, 0), (1, 0), (0, 1)], 'two far squares': [(0, 0), (3.7, 1.3)], '5 squares': [(0, 0), (1.5, 0), (0, 2.2), (-1.7, .4), (2.9, 3.1)]}
def C4a():
    print('C4a. n = 2, unions of unit squares')
    for p in (.3, .7, 1.):
        out = []
        for nm, cs in shapes.items():
            cs = [np.array(c, float) for c in cs]; H = T(F_sq(cs, p), p); out.append('%s %.4f' % (nm, (L(H, 2 / p) / (mu(p, 1)[0] * disc(len(cs), p) * (2 * np.pi) ** (p / 2))) ** (2 / p)))
            if nm == 'L':                                          # direct integration, r = v^(1/p)
                e = np.array([np.cos(th[90]), np.sin(th[90])]); vm = 400. ** p; vv = (np.arange(4000000) + .5) * vm / 4000000; rr = vv ** (1 / p); f2 = np.sinc(rr * e[0]) ** 2 * np.sinc(rr * e[1]) ** 2 * np.abs(sum(np.exp(-2j * np.pi * rr * (c @ e)) for c in cs)) ** 2; out.append('[formula (i) at one angle: %.6f = %.6f]' % (H[90], f2.sum() * vm / 4000000 / p))
        print('   p=%.1f ratio to the disc:' % p, ', '.join(out))

def bray(g, k, b, Ac): return .5 * (np.pi * Ac) ** (-k / 2) * gamma(k / 2) * hyp1f1(k / 2, .5, -np.pi * b ** 2 / Ac)     # int_0^inf r^(k-1) e^(-pi A r^2) cos(2 pi b r) dr
xx = np.sinh(np.linspace(-9.5, 9.5, 401)); wx = np.cosh(np.linspace(-9.5, 9.5, 401)) * 19 / 400; X, Y = np.meshgrid(xx, xx, indexing='ij'); W = np.outer(wx, wx); tg = np.arange(96) * np.pi / 96
def b_quot(c, s, x, p):
    q = 4 / (4 - p); chi = sum(ci * np.exp(-np.pi * si * ((X - xi[0]) ** 2 + (Y - xi[1]) ** 2)) for ci, si, xi in zip(c, s, x)); ns = np.sum(W * chi ** q) ** (1 / q); H = 0
    for ci, si, xi in zip(c, s, x):
        for cj, sj, xj in zip(c, s, x): H = H + ci * cj / si / sj * bray(None, p, (xi - xj)[0] * np.cos(tg) + (xi - xj)[1] * np.sin(tg), 1 / si + 1 / sj)
    Hl = np.pi ** (p / 2) * gamma(1 - p / 2) / gamma(2 - p / 2) * (gamma(1) / gamma(2)) ** (-1 + p / 2); return L(H, 2 / p) / (A(2, p) * (2 * np.pi) ** (-p / 2) * Hl * ns ** 2)
def C4b():
    print('C4b. n = 2, mixtures of Gaussians')
    for p in (.3, .7, 1.):
        m = max(b_quot(rng.exponential(size=3), 10 ** rng.uniform(-.7, .7, 3), rng.normal(size=(3, 2)), p) for _ in range(15)); v = np.linspace(-9, 3.4, 36); uu = np.exp(v); a = (4 - p) / 2; ex = b_quot(uu ** a * np.exp(-uu) / gamma(a) * (v[1] - v[0]), uu / np.pi, np.zeros((36, 2)), p); print('   p=%.1f: max of 15 mixtures %.6f, chi_0 as a mixture %.6f' % (p, m, ex))

def c5(c, a, b, k, d):
    P, Q = (d + 1) / (d + 1 - k), (d + 1) / k; E = 16 if d == 1 else 9; m = 2401 if d == 1 else 1201; vv = np.linspace(-E, E, m); ss = np.sinh(vv); ws = np.cosh(vv) * 2 * E / (m - 1); x1, w1 = (ss, ws) if d == 1 else (xx, wx); dirs = [np.array([1.]), np.array([-1.])] if d == 1 else [np.array([np.cos(f), np.sin(f)]) for f in np.arange(40) * 2 * np.pi / 40]; tot = 0
    for o in dirs: Rg = sum(ci * ai ** (-d / 2) * (2 * np.pi) ** (k - 1) * (np.pi / ai) ** (-k / 2) * gamma(k / 2) * hyp1f1(k / 2, .5, -np.pi * ai * (ss - bi @ o) ** 2) for ci, ai, bi in zip(c, a, b)); tot += np.sum(ws * np.abs(Rg) ** Q) * (1 if d == 1 else 2 * np.pi / 40)
    g = sum(ci * np.exp(-np.pi * ai * ((x1 - bi[0]) ** 2 if d == 1 else (X - bi[0]) ** 2 + (Y - bi[1]) ** 2)) for ci, ai, bi in zip(c, a, b)); ng = np.sum((w1 if d == 1 else W) * np.abs(g) ** P) ** (1 / P); return tot ** (1 / Q) / ((2 * np.pi) ** (k - 1) * 2 ** (1 / P) * A(d + 1, k) * ng)
def C5():
    print('C5. quotient of the two sides with the stated constant')
    for d, ks in ((1, (.2, .5, .8)), (2, (.4, 1., 1.3))):
        for k in ks:
            m = max(c5(rng.normal(size=3) + 1j * rng.normal(size=3) * rng.integers(2), 10 ** rng.uniform(-.7, .7, 3), rng.normal(size=(3, d)), k, d) for _ in range(15)); v = np.linspace(-13 if d == 2 else -24, 3.4, 44 if d == 2 else 90); uu = np.exp(v); a = (d + 1 - k) / 2; ex = c5(uu ** a * np.exp(-uu) / gamma(a) * (v[1] - v[0]), uu / np.pi, np.tile(np.array([.7, -.4])[:d], (len(uu), 1)), k, d); print('   d=%d k=%.1f: max of 15 complex mixtures %.6f, shifted extremizer %.6f' % (d, k, m, ex))

M = 2048; ph = np.arange(M) * np.pi / M
ell = lambda v: np.exp(v[0]) / np.sqrt(np.cosh(v[1]) + np.sinh(v[1]) * np.cos(2 * (ph - v[2])))
def dK(r):
    F = lambda v: np.mean(np.abs(r ** 2 - ell(v) ** 2)) / np.mean(r ** 2); best = 1.
    for a0 in (0, .8, 2.): 
        for f0 in (0, .8, 1.6, 2.4): best = min(best, minimize(F, (np.log(np.mean(r ** 2)) / 2, a0, f0), method='Nelder-Mead', options=dict(maxiter=300)).fun)
    return best
def ratio(r, k): f = r ** (2 - k); return np.mean(np.abs(T(f, k) / mu(k, 1)[0]) ** (2 / k)) / np.mean(r ** 2) ** ((2 - k) / k)
def T2():
    print('T2. n = 2: -log(V_k(K)/V_k(B_K))/d(K)^2, d(K) minimized over centred ellipses of any area')
    for k in (.3, .5, .8):
        lo = 9; mx = 0
        for _ in range(25):
            r = ell((0, rng.uniform(0, 2), rng.uniform(0, 3.1))) * np.exp(rng.uniform(0, .8) * sum(rng.normal() / m * np.cos(2 * m * (ph - rng.uniform(0, 3.1))) for m in range(1, 6)))
            if rng.integers(2): r = np.maximum(r, ell((rng.uniform(-1, .5), rng.uniform(1, 5), rng.uniform(0, 3.1))))
            q, d = ratio(r, k), dK(r); mx = max(mx, q); lo = min(lo, -np.log(q) / d ** 2)
        deg = [ratio(np.maximum(ell((0, s, 0)), ell((0, s, np.pi / 2))), k) for s in (1, 3, 5, 6)]; nd = [(round(ratio(np.maximum(1., ell((-s / 2, 2 * s, .3))), k), 5), round(dK(np.maximum(1., ell((-s / 2, 2 * s, .3)))), 4)) for s in (1., 2., 3.)]
        print('   k=%.1f: max ratio %.6f, min -log ratio/d^2 %.3f; crosses of two long ellipses %s (limit 2^((2k-n)/k) = %.4f); disc with a needle (ratio, d) %s' % (k, mx, lo, np.round(deg, 4), 2 ** ((2 * k - 2) / k), nd))



def T2n():
    print('T2n. zonal bodies: -log(V_k(K)/V_k(B_K))/d^2, d minimized over zonal centred ellipsoids (an upper bound for d(K), so the quotient is a lower bound)')
    for n, k in ((3, 1.), (5, 2.), (5, 1.3), (8, 3.), (8, 3.7)):
        a = (n - 2) / 2; t, w = roots_gegenbauer(1400, a); w = w / w.sum(); Jm = 420; P = np.array([eval_gegenbauer(2 * j, a, t) / eval_gegenbauer(2 * j, a, 1.) for j in range(Jm)]); nn = P ** 2 @ w; i = np.arange(Jm - 1); lam = np.concatenate([[1], np.cumprod(-(2 * i + k) / (2 * i + n - k))])
        q = lambda r: (w @ np.abs((lam * ((P * r ** (n - k)) @ w) / nn) @ P) ** (n / k)) / (w @ r ** n) ** ((n - k) / k); el = lambda v: np.exp(v[0] - v[1] / 2 / n) * (1 - t ** 2 + np.exp(-v[1]) * t ** 2) ** -.5; mx = 0; lo = 9
        for _ in range(60):
            r = el((0, rng.uniform(-2, 2))) * np.exp(10 ** rng.uniform(-1.3, -.1) * (rng.normal(size=5) @ P[1:6])); u = rng.integers(3)
            if u == 1: r = np.maximum(r, el((rng.uniform(-.7, .3), rng.choice([-1, 1]) * rng.uniform(1, 5))))
            if u == 2: r = r * (1 + rng.uniform(-.9, 3) * np.exp(-((np.abs(t) - rng.uniform(0, 1)) / rng.uniform(.02, .2)) ** 2))
            r /= (w @ r ** n) ** (1 / n); F = lambda v: w @ np.abs(r ** n - el(v) ** n); d = min(1., *(minimize(F, (0, s), method='Nelder-Mead', options=dict(maxiter=400)).fun for s in (-4, -1.5, 0, 1.5, 4))); x = q(r); mx = max(mx, x); lo = min(lo, -np.log(x) / d ** 2 if d > 1e-3 else 9)
        c = [np.maximum(el((0, s)), el((0, -s))) for s in (3., 6., 9.)]; ctl = max(abs(q(el((0, s)) / (w @ el((0, s)) ** n) ** (1 / n)) - 1) for s in (9., -9.)); print('   n=%d k=%.1f: max quotient %.6f, min -log(quotient)/d^2 %.4f; ellipsoid %.9f; union of a long and a flat ellipsoid %s, limit 2^((2k-n)/k) = %.4f (error for each ellipsoid alone <= %.0e)' % (n, k, mx, lo, q(el((0, 1.3)) / (w @ el((0, 1.3)) ** n) ** (1 / n)), [round(float(q(r / (w @ r ** n) ** (1 / n))), 4) for r in c], 2 ** ((2 * k - n) / k), ctl))


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:]: globals()[name]()
