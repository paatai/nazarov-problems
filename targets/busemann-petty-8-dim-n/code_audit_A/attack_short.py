# Curated by Paata Ivanisvili
"""Hostile audit A of the short proof: floating point tests (evidence only).  Bodies of R^n with the symmetry O(n-1).
(1) Proposition 1 and its steps (i)-(v) for ellipsoids in any position (they are solutions); (2) in isotropic position: (F1)-(F5), Lemmas 2, 3, 4, 5, the bound C (a-1)^2 and the inequality E F_cell(rho) <= V_2 - N^th - N^th E Gamma of (5.3)
in the cell of the certificate that contains (lambda, N), Theorem B_n for n = 3, 4, 5 and the same inequality for n = 6, 7, 8; (3) Lemma 1; (4) maximisation of E Gamma/(V_2/N^th - 1); (5) second order at the ball."""
import sys, json, numpy as np
sys.path.insert(0, '../../busemann-petty-8-small-n/code_audit_A')
from attack import Body, randprofile, hullq, gl, kap, eps_dual, cp
from math import pi, sqrt, gamma, factorial, comb
from scipy.optimize import minimize
from scipy.special import eval_gegenbauer as Ge
rng = np.random.default_rng(99)
def ys(a, n):
    b = a ** (n + 1); y = 1 / a
    for _ in range(80): y = np.maximum(y - (b * (y ** (n - 1) + y ** (n + 1)) - 2) / (b * ((n - 1) * y ** (n - 2) + (n + 1) * y ** n)), 1e-3)
    return y
def Gam(a, x, n): y = np.maximum(ys(a, n), x); return a ** (n + 1) * (1 / y - y) + 2 / n * (1 - y ** -float(n))
def tables(n, K=4000):
    t = np.linspace(0, 1, K + 1); I = lambda j: sum(comb(n - 1, i) * (-1) ** i * t ** i / (i + j + 1) for i in range(n)); a, b = I(0), I(2); ph = kap(n - 1) / (kap(n) * sqrt(n + 2)); return np.maximum.accumulate(np.sqrt(b / a) / (2 * a) / ph), np.maximum.accumulate(np.sqrt(a / b)), ph
def Cbeta(n, p, B=2001):
    b = np.linspace(0, 1, B); c = 1 - b; J = lambda p: b ** (p + 1) / (p + 1) + c * sum(comb(p, j) * b ** (p - j) * c ** j * factorial(j) * factorial(n - 1) / factorial(j + n) for j in range(p + 1))
    q2 = J(2) / J(0); return np.sqrt(q2) / (2 * J(0)), J(p) / J(0) / q2 ** (p / 2) / (eps_dual(n, p) * n / (n + p) * (n + 2) ** (p / 2))
def data(K, m=100):
    n = K.n; T, W, r, h = K.grid(); E = lambda f: np.sum(W * f); x, w = gl(m); psi = (x + 1) * pi / 4; wp = w * pi / 4 * np.sin(psi) ** (n - 2) * 2 * gamma(n / 2) / (sqrt(pi) * gamma((n - 1) / 2))
    t, wt = gl(400); phi = (t + 1) * pi / 4; wphi = wt * np.cos(phi) ** (n - 3); wphi /= wphi.sum(); a = np.array([np.sum(wphi * K.rho(np.arccos(np.sin(s) * np.sin(phi))) ** (n - 1)) for s in psi])
    P = K.edges(); hs = np.max(np.outer(np.cos(psi), P[:, 0]) + np.outer(np.sin(psi), P[:, 1]), axis=1); return E, r, h, T, wp, a, hs, K.rho(psi)
W0 = {}
def ok(k, v): W0[k] = min(W0.get(k, 9e9), v)
def main():
    m = 9e9; er = 0
    for n in (3, 4, 5, 6, 9):                                                                # (1) ellipsoids with one axis s, others 1, 
        t, w = gl(400); W = w * (1 - t * t) ** ((n - 3) / 2); W /= W.sum()
        for s in (.2, .5, .8, 1.3, 2, 4):
            h = np.sqrt(s * s * t * t + 1 - t * t); rho = (t * t / s ** 2 + 1 - t * t) ** -.5; k = np.sum(W * rho ** (n - 1)) ** (-1 / (n - 1)); h, rho, S = k * h, k * rho, np.sum; a = 1 / h / S(W / h); N = S(W * rho ** n); th = (n - 2) / n; x = h / N ** (1 / n)
            dr = -k * (t * t / s ** 2 + 1 - t * t) ** -1.5 * t * (1 / s ** 2 - 1) * np.sqrt(1 - t * t); V2 = S(W * (rho ** (n - 2) + rho ** (n - 4) * dr ** 2)); f = h ** -(n + 1.); V2b = N * S(W * f / h) / S(W * f * h)                        # dS_K = const h^{-n-1}
            er = max(er, abs(V2 / V2b - 1), abs(S(W * a ** (n + 1.) / a.max() ** (n + 1)) / S(W * f / f.max()) - 1)); G = S(W * Gam(a, x, n)); m = min(m, G - (V2 / N ** th - 1), S(W * a ** (n + 1) * x) - 1, V2 * N - (N * S(W * f) / S(W * f * h)) ** 2 + 1e-12)
    print('(1) ellipsoids, n = 3, 4, 5, 6, 9: V_2 from the gradient against V_2 from dS_K: relative error %.1e; smallest slack in Proposition 1, (iv), (v): %.1e' % (er, m))
    for n in (3, 4, 5, 6, 7, 8):                                                             # (2)
        D = json.load(open('../code_A/p8_short_n%d.json' % n))['cells'] if n < 6 else []; phi, chi, ph = tables(n); CB = {p: Cbeta(n, p) for p in (1, 3, 4, 6, 8, 12)}; W0.clear(); lr = [9, 0]; nc = 0; rmax = -9e9; th = (n - 2) / n; e4 = 4 / (n - 2) ** 2; n2, n4 = 1 / (n - 1) ** 2, 9 / ((n - 1) * (n + 1)) ** 2
        for it in range(120 if n < 6 else 60):
            K = Body(randprofile(rng.integers(1, 7)), n)
            if it % 3 == 0: g = np.linspace(0, pi / 2, 60); K = Body(np.c_[np.cos(g), np.sin(g)] * (1 + rng.random() * .12 * (np.array([[1.]]) * np.cos(2 * rng.integers(2, 4) * g)[:, None] - 0)), n); K = Body(hullq(np.abs(K.P)), n)
            K = K.isotropic(); E, r, h, T, wp, a, hs, rs = data(K); Eu = lambda f: np.sum(wp * f); N = E(r ** n); lam = E(r ** (n + 2)) / N; s = sqrt(lam) / N; q = sqrt(lam / (n + 2)); lr = [min(lr[0], lam), max(lr[1], lam)]; V2 = E(r ** n / h ** 2); x = hs / N ** (1 / n); eG = Eu(Gam(a, x, n)); f0 = a * s * ph
            ok('(F2)', min(r.min() - sqrt(3 * lam / (n + 2)), sqrt((n + 1) * lam / 2) - r.max())); ok('(F3)', min(N - 1, sqrt(lam) - N)); ok('(F5)', min(f0.min() - 1 / sqrt(12), n / sqrt(2 * (n + 1) * (n + 2)) - f0.max()))
            i = np.searchsorted(phi, a * s * (1 - 1e-6), side='right') - 1; ok('Lemma 2', (hs / q - np.where(i >= 0, chi[np.maximum(i, 0)], sqrt(3))).min())
            for p in (1, 3, 4, 6, 8, 12): ok('(F4)', (1 if p > 2 else -1) * (cp(n, p) - E(r ** (n + p)) / N / lam ** (p / 2))); y, Cb = CB[p]; sg = 1 if p > 2 else -1; B = min((sg * Cb - l * y / ph).max() + l * s for l in np.r_[np.linspace(0, 10, 81), np.linspace(10, 150, 57)]); ok('Lemma 3', B - sg * E(r ** (n + p)) / N / lam ** (p / 2))
            F, Q, Y = r ** ((n - 2) / 2), r ** (n + 2) - 1, r ** (n - 1) - 1; dE = (V2 - E(r ** (n - 2))) / e4; ok('E F <= 1', 1 - E(F))
            for c in (0, .02, .1): k = E(F) - c * E(Q); ok('Lemma 4', dE - 4 * (n + 2) * (E(F * F) - E(F) ** 2) + (2 * n + 8) * E((F - c * Q - k) ** 2)); k = -c * E(Q); ok('Lemma 5, E(a-1)^2', E(n4 * Y ** 2 + (n2 - n4) * (Y - c * Q - k) ** 2) - Eu((a - 1) ** 2))
            left = V2 / N ** th - 1; ok('Theorem B: V2/N^th-1-E Gamma', left - eG); rmax = max(rmax, eG / left)
            for c in D:
                la, lb, Na, Nb = c['cell']; Nb = Nb or sqrt(lb)
                if la <= lam <= lb and Na <= N <= Nb:
                    nc += 1; assert 'empty' not in c, c['cell']; ok('C(a-1)^2 - Gamma', (c['C'] * (a - 1) ** 2 - Gam(a, x, n)).min()); B1 = c['B1'][0]; ok('B1', E(F) - B1); z = c.get('z') or [c['near'][1], 1, c['near'][2], 0]; N0 = c.get('N0', 1.)
                    FF = r ** (n - 2) + e4 * (4 * (n + 2) * (F * F - (1 + B1) * F + B1) - (2 * n + 8) * (F - z[0] * Q - z[1]) ** 2) - N0 ** th - th * N0 ** (th - 1) * (r ** n - N0) - Nb ** th * c['C'] * (n4 * Y ** 2 + (n2 - n4) * (Y - z[2] * Q - z[3]) ** 2)
                    ok('V2 - N^th - N^th E Gamma - E F_cell', V2 - N ** th * (1 + eG) - E(FF)); ok('E F_cell - m0 (or - eps E(rho-1)^2)', E(FF) - (c['final'][0] if 'final' in c else c['near'][0] * E((r - 1) ** 2))); break
        print('(2) n = %d, lambda in [%.4f, %.4f]%s; max E Gamma/(V2/N^th-1) = %.4f; smallest slack: ' % (n, lr[0], lr[1], ', %d bodies in the cells' % nc if n < 6 else '', rmax) + ', '.join('%s: %.1e' % kv for kv in W0.items()), flush=True)
    a = np.linspace(.3, 1.9, 1601); print('(3) Lemma 1, smallest slack:', ['%.1e' % min(np.min(np.where(a >= 1, (a ** (n + 1) - 1) ** 2 / n, .5 * (lambda y: y ** (n - 2) * (1 + y * y) ** 3 / (2 * (n - 1 + (n + 1) * y * y)))(ys(a, n)) * (1 - a ** (n + 1)) ** 2) - Gam(a, 0 * a, n)), 9) for n in (3, 4, 5, 6, 10)])
    for n in (3, 4, 5):                                                                      # (4)
        best = 9e9
        for k in range(6):
            mm = rng.integers(2, 6)
            def f(z):
                try: K = Body(hullq(np.exp(z.reshape(-1, 2))), n).isotropic(); E, r, h, T, wp, a, hs, rs = data(K, 50); N = E(r ** n); l = E(r ** n / h ** 2) / N ** ((n - 2) / n) - 1; return -np.sum(wp * Gam(a, hs / N ** (1 / n), n)) / l if l > 1e-6 and abs(np.sum(wp * a) - 1) < 1e-4 else 60.
                except Exception: return 60.
            best = min(best, minimize(f, rng.normal(size=2 * mm) * .5, method='Nelder-Mead', options=dict(maxfev=250)).fun)
        print('(4) n = %d: largest quotient E Gamma/(V2/N^th-1) found by maximisation from 6 starts: %.4f (must be < 1)' % (n, -best), flush=True)
    out = []                                                                                 # (5) rho = 1 + e P_4 (zonal), e -> 0: V2/N^th - 1 and C E(a-1)^2 against the formulas of Section 8, item 3
    for n in (3, 4, 5):
        th = np.linspace(0, pi, 20001)[1:-1]; w = np.sin(th) ** (n - 2); w /= w.sum(); P = Ge(4, (n - 2) / 2, np.cos(th)) / Ge(4, (n - 2) / 2, 1.); e = 1e-3; r = 1 + e * P; r /= np.sum(w * r ** (n - 1)) ** (1 / (n - 1)); N = np.sum(w * r ** n); dr = np.gradient(r, th); l = np.sum(w * (r ** (n - 2) + r ** (n - 4) * dr ** 2)) / N ** ((n - 2) / n) - 1; nn = e * e * np.sum(w * P * P)
        out.append('n=%d: left %.4f (formula %d), quotient with (n+1)^2/n: %.3f (n(3n+10)/9 = %.3f)' % (n, l / nn, 4 * (n + 2) - n + 2, l / nn / ((n + 1) ** 2 / n * 9 / (n + 1) ** 2), n * (3 * n + 10) / 9))
    print('(5) ' + '; '.join(out))
if __name__ == '__main__': print('# Curated by Paata Ivanisvili'); main()
