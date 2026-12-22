# Curated by Paata Ivanisvili
"""Hostile audit A2: tests with bodies of R^n (n = 5, also 3, 4, 6, 7 for the lemmas) with the symmetry O(n-1), in isotropic position, E rho^{n-1} = 1 (floating point, evidence only).
Tested separately: E x^{-n} <= 1 and Proposition 2 for ellipsoids; (F5); Lemma 6; Lemma 8; Lemma 7 with the C', gamma of the cell; V/v - 1 >= E Gamma (Theorem B_5); then the quotient E Gamma/(V/v - 1) is maximised (E Gamma is negative for most bodies)."""
import sys, json, numpy as np
sys.path.insert(0, '../code_audit_A')
from attack import Body, randprofile, hullq, gl, kap, eps_dual, cp
from math import pi, sqrt, gamma, factorial, comb
from scipy.optimize import minimize
rng = np.random.default_rng(55)
def Gam(a, x, n): return np.where(a * x <= 1, a ** (n + 1) - (n + 1) / n * a ** n + 1 / n, a ** (n + 1) * (1 - x) + (1 - x ** -float(n)) / n)
def tables(n, K=4000):
    t = np.linspace(0, 1, K + 1); I = lambda j: sum(comb(n - 1, i) * (-1) ** i * t ** i / (i + j + 1) for i in range(n)); a, b = I(0), I(2); ph = kap(n - 1) / (kap(n) * sqrt(n + 2)); phi = np.maximum.accumulate(np.sqrt(b / a) / (2 * a) / ph); return phi, np.maximum.accumulate(np.sqrt(a / b)), ph
def Cbeta(n, p, B=2001):
    b = np.linspace(0, 1, B); c = 1 - b; Ip = lambda p: b ** (p + 1) / (p + 1) + c * sum(comb(p, j) * b ** (p - j) * c ** j * factorial(j) * factorial(n - 1) / factorial(j + n) for j in range(p + 1))
    q2 = Ip(2) / Ip(0); return np.sqrt(q2) / (2 * Ip(0)), Ip(p) / Ip(0) / q2 ** (p / 2) / (eps_dual(n, p) * n / (n + p) * (n + 2) ** (p / 2))
def data(K, m=120):
    n = K.n; T, W, r, h = K.grid(); E = lambda f: np.sum(W * f); x, w = gl(m); psi = (x + 1) * pi / 4; wp = w * pi / 4 * np.sin(psi) ** (n - 2) * 2 * gamma(n / 2) / (sqrt(pi) * gamma((n - 1) / 2))
    t, wt = gl(400); phi = (t + 1) * pi / 4; wphi = wt * np.cos(phi) ** (n - 3); wphi /= wphi.sum(); a = np.array([np.sum(wphi * K.rho(np.arccos(np.sin(s) * np.sin(phi))) ** (n - 1)) for s in psi])
    P = K.edges(); hs = np.max(np.outer(np.cos(psi), P[:, 0]) + np.outer(np.sin(psi), P[:, 1]), axis=1); rs = K.rho(psi); N, V = E(r ** n), E(r ** n / h); return E, r, h, wp, a, hs, rs, N, V
worst = {}
def ok(k, v): worst[k] = min(worst.get(k, 9e9), v)
def main():
    CERT = [c for c in json.load(open('../code_A2/p8_n5_certificates.json')) if 'C' in c or 'region' in c]
    for n in (5, 3, 4, 6, 7):
        phi, chi, ph = tables(n); CB = {p: Cbeta(n, p) for p in (1, 3, 4, 6, 8, 12)}; worst.clear(); qmin = 9e9; rmax = -9e9; lr = [9, 0]; nc = 0
        for it in range(200 if n == 5 else 60):
            K = Body(randprofile(rng.integers(1, 7)), n).isotropic(); E, r, h, wp, a, hs, rs, N, V = data(K); Eu = lambda f: np.sum(wp * f); lam = E(r ** (n + 2)) / N; s = sqrt(lam) / N; q = sqrt(lam / (n + 2)); lr = [min(lr[0], lam), max(lr[1], lam)]
            ok('1-|E a - 1|', 1 - abs(Eu(a) - 1)); f0q = a * s * ph; ok('(F5) lower', f0q.min() - 1 / sqrt(12)); ok('(F5) upper', n / sqrt(2 * (n + 1) * (n + 2)) - f0q.max())
            i = np.searchsorted(phi, a * s * (1 - 1e-6), side='right') - 1; H = np.where(i >= 0, chi[np.maximum(i, 0)], sqrt(3)); ok('Lemma 6: h/q - chi*', (hs / q - H).min()); ok('rho <= h', (hs - rs).min())
            for p in CB:
                y, C = CB[p]; sg = 1 if p > 2 else -1; B = min((sg * C - l * y / ph).max() + l * s for l in np.r_[np.linspace(0, 10, 81), np.linspace(10, 150, 57)]); ok('Lemma 8 p=%d' % p, sg * (sg * B * lam ** (p / 2) - E(r ** (n + p)) / N) / lam ** (p / 2))
            v = N ** ((n - 1) / n); x = hs / N ** (1 / n); eG = Eu(Gam(a, x, n)); ok('Theorem B: V/v-1-E Gamma', V / v - 1 - eG); rmax = max(rmax, eG / (V / v - 1)); 
            if eG > 1e-9: qmin = min(qmin, (V / v - 1) / eG)
            if n == 5:
                for c in CERT:
                    la, lb, Na, Nb = c['cell']; Nb = Nb or sqrt(lb)
                    if la <= lam <= lb and Na <= N <= Nb: g = c.get('region', c); xi = np.maximum(rs / Nb ** .2 - 1, 0); gm = g['g'][0] * xi ** 2 / (1 + g['g'][1] * xi); ok('Lemma 7 in the cell', g['C'] * Eu((a - 1) ** 2) - Eu(gm) - eG); nc += 1; break
        print('n = %d, lambda in [%.4f, %.4f]%s; max E Gamma/(V/v-1) = %.4f' % (n, lr[0], lr[1], ', %d bodies found in their cell' % nc if n == 5 else '', rmax)); print('   smallest slack: ' + ', '.join('%s: %.1e' % kv for kv in worst.items()), flush=True)
    # Proposition 2 for ellipsoids (they are solutions) in any position
    m = 9e9
    for n in (3, 4, 5, 8):
        x, w = gl(400); t = x; dens = (1 - t * t) ** ((n - 3) / 2); W = w * dens; W /= W.sum()
        for s in (.3, .6, 1.2, 1.7, 3):
            h = np.sqrt(s * s * t * t + 1 - t * t); rho = (t * t / s ** 2 + 1 - t * t) ** -.5; k = np.sum(W * rho ** (n - 1)) ** (-1 / (n - 1)); h, rho = k * h, k * rho; a = (1 / h) / np.sum(W / h); N = np.sum(W * rho ** n); dS = np.sum(W * rho ** (n + 1) * np.sqrt(t * t / s ** 4 + (1 - t * t)) / k) if 0 else None
            A = np.sum(W * a ** (n + 1)); V = N * A / np.sum(W * h * a ** (n + 1)); e = np.sum(W * Gam(a, h / N ** (1 / n), n)); m = min(m, e - (V / N ** ((n - 1) / n) - 1), A - e - 1); mm = abs(np.sum(W * h ** -float(n)) * N - 1); assert mm < 1e-6
    print('ellipsoids: min of E Gamma - (V/v-1) and of A - e - 1: %.2e' % m)
    n = 5; best = 9e9
    for k in range(10):
        m = rng.integers(2, 6)
        def f(z):
            try:
                K = Body(hullq(np.exp(z.reshape(-1, 2))), n).isotropic(); E, r, h, wp, a, hs, rs, N, V = data(K, 60); e = np.sum(wp * Gam(a, hs / N ** .2, n)); return -e / (V / N ** .8 - 1) if V / N ** .8 - 1 > 1e-6 and abs(np.sum(wp * a) - 1) < 1e-4 else 60.
            except Exception: return 60.
        o = minimize(f, rng.normal(size=2 * m) * .5, method='Nelder-Mead', options=dict(maxfev=350)); best = min(best, o.fun); print('n = 5, maximisation of E Gamma/(V/v-1), start %d (%d points): %.4f' % (k, m, -o.fun), flush=True)
    print('largest quotient found: %.4f (must be < 1)' % -best)
if __name__ == '__main__': main()
