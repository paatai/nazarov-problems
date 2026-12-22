# Curated by Paata Ivanisvili
"""Sanity checks for blind reconstruction A (almost centred maximal operators). Euclidean balls in R^3, radial non-increasing f.
Not part of the proofs.

f is piecewise a power on a logarithmic grid; the mean of f over B(a,R), |a| = al, is
   (3/R^3) [ F2((R-al)_+) + (1/(4 al)) int_{|R-al|}^{R+al} f(s) s (R^2-(s-al)^2) ds ],
exact through F_j(s) = int_0^s f(t) t^j dt, j = 1,2,3 (closed forms).  As f is radially non-increasing, the best centre is the admissible
one closest to 0: al = (|x| - lam R)_+.

Test 1  upper bound (Lemma 2): f = u^alpha, u = (1+|x|^2)^(-1/2):  max (M_lam f/f-1)/lam^2 and (||M f||^p/||f||^p-1)/lam^2, p = 4.
Test 2  lower bound: minimise (||M_lam f||_p^p/||f||_p^p - 1)/lam^2 over radial profiles (free slopes), p = 4 > 3.
Test 3  the endpoint p = 3: the same divided by lam^2 and by lam.
Test 4  p = 2 < 3: the ratio does not tend to 0.
"""
import numpy as np, sys
from scipy.optimize import minimize


class Radial:
    """f = f0 on [0,s0], then slopes b[i] on [s_i,s_{i+1}], s_i = exp(t0+i h); the last slope continues to infinity"""

    def __init__(self, t0, h, b):
        self.t0, self.h, self.b = t0, h, np.asarray(b, float)
        m = len(self.b)
        self.t = t0 + h * np.arange(m)
        self.s = np.exp(self.t)
        self.lf = np.concatenate([[0.0], -np.cumsum(self.b[:-1] * h)])
        self.F = {}
        for j in (1, 2, 3):
            e = j + 1 - self.b[:-1]
            I = np.exp(self.lf[:-1] + (j + 1) * self.t[:-1]) * np.where(np.abs(e) < 1e-9, h, np.expm1(e * h) / np.where(np.abs(e) < 1e-9, 1, e))
            self.F[j] = self.s[0] ** (j + 1) / (j + 1) + np.concatenate([[0.0], np.cumsum(I)])

    def f(self, s):
        x = np.log(np.maximum(s, 1e-300))
        i = np.clip(((x - self.t0) / self.h).astype(int), 0, len(self.b) - 1)
        return np.where(x <= self.t0, 1.0, np.exp(self.lf[i] - self.b[i] * (x - self.t[i])))

    def Fj(self, j, s):
        x = np.log(np.maximum(s, 1e-300))
        i = np.clip(((x - self.t0) / self.h).astype(int), 0, len(self.b) - 1)
        e = j + 1 - self.b[i]
        d = np.maximum(x - self.t[i], 0)
        I = np.exp(self.lf[i] + (j + 1) * self.t[i]) * np.where(np.abs(e) < 1e-9, d, np.expm1(e * d) / np.where(np.abs(e) < 1e-9, 1, e))
        return np.where(x <= self.t0, s ** (j + 1) / (j + 1), self.F[j][i] + I)

    def mean(self, al, R):
        lo, hi = np.abs(R - al), R + al
        a = np.maximum(al, 1e-300)
        d = {j: self.Fj(j, hi) - self.Fj(j, lo) for j in (1, 2, 3)}
        q = ((R * R - al * al) * d[1] + 2 * al * d[2] - d[3]) / (4 * a)
        full = self.Fj(2, np.maximum(R - al, 0))
        out = 3 / R ** 3 * (np.where(R > al, full, 0) + q)
        return np.where(al < 1e-6 * R, 3 / R ** 3 * self.Fj(2, R), out)

    def maximal(self, rho, lam, nr=160):
        """max over R of the mean over B(a,R), |a| = (rho-lam R)_+ ; grid in R/rho and two refinements"""
        lg = np.linspace(np.log(min(lam, .2) * 3e-2), np.log(40.0), nr)
        G = np.broadcast_to(lg, (len(rho), nr)).copy()
        r = rho[:, None]
        best = None
        for it in range(3):
            R = r * np.exp(G)
            v = self.mean(np.maximum(r - lam * R, 0), R)
            k = np.argmax(v, axis=1)
            best = v[np.arange(len(rho)), k] if best is None else np.maximum(best, v[np.arange(len(rho)), k])
            c = G[np.arange(len(rho)), k]
            w = (lg[1] - lg[0]) * (1.2 if it == 0 else 0.04)
            G = c[:, None] + np.linspace(-w, w, 41)[None, :]
        return np.maximum(best, self.f(rho))


def ratio(fn, lam, p, tmax, dt=0.05):
    """(||M f||_p^p - ||f||_p^p)/||f||_p^p; tails with the last slope added analytically"""
    t = np.arange(fn.t0 - 3, tmax, dt)
    rho = np.exp(t)
    f, g = fn.f(rho), fn.maximal(rho, lam)
    w = np.exp(3 * t)
    q = p * fn.b[-1] - 3
    A = np.sum((g ** p - f ** p) * w) * dt + (g[-1] ** p - f[-1] ** p) * w[-1] / q
    B = np.sum(f ** p * w) * dt + f[-1] ** p * w[-1] / q
    return A / B, np.max(g / f - 1)


def smooth_power(beta, t0=-6, h=0.02, tend=12):
    t = t0 + h * np.arange(int((tend - t0) / h))
    s = np.exp(t + h / 2)
    return Radial(t0, h, beta * s * s / (1 + s * s))


def test1():
    print('Test 1: n=3, p=4, f=(1+|x|^2)^(-beta/2)')
    for beta in (0.8, 0.875, 0.95):
        fn = smooth_power(beta)
        for lam in (0.2, 0.1, 0.05, 0.02, 0.01):
            a, b = ratio(fn, lam, 4, 11.5)
            print('  beta %.3f lam %.3f: (||Mf||^p/||f||^p-1)/lam^2 = %8.3f   max(Mf/f-1)/lam^2 = %8.3f' % (beta, lam, a / lam ** 2, b / lam ** 2))
        sys.stdout.flush()


def family(z, p, m, H, tail_min):
    """free slopes on m blocks of log-length H, then a free tail slope"""
    k = int(round(H / 0.05))
    b = np.concatenate([np.repeat(4 / (1 + np.exp(-z[:m])), k), [tail_min + np.exp(np.clip(z[m], -12, 3))] * 20])
    return Radial(0.0, 0.05, b)


def test_min(p, lams, H, m, power, rng, starts=4):
    n = 3
    tail_min = 3.0 / p + 1e-4
    warm = None
    for lam in lams:
        best = (1e9, None)
        inits = [warm] if warm is not None else []
        for _ in range(starts):
            inits.append(np.concatenate([rng.normal(-1.3, .5, m), [rng.normal(-1, 1)]]))
        for z0 in inits:
            fun = lambda z: ratio(family(z, p, m, H, tail_min), lam, p, m * H + 6, dt=0.1)[0]
            o = minimize(fun, z0, method='Nelder-Mead', options=dict(maxiter=500, maxfev=500, xatol=1e-3, fatol=1e-7))
            if o.fun < best[0]:
                best = (o.fun, o.x)
        warm = best[1]
        z = best[1]
        sl = 4 / (1 + np.exp(-z[:m]))
        fine = ratio(family(z, p, m, H, tail_min), lam, p, m * H + 6, dt=0.025)[0]
        print('  p=%g lam %.4f: smallest (||Mf||^p/||f||^p-1) found %.5f = %s   slopes %s tail %.3f'
              % (p, lam, fine, '  '.join('%.3f lam^%d' % (fine / lam ** q, q) for q in power), np.round(sl, 2), tail_min + np.exp(np.clip(z[m], -12, 3))), flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    test1()
    print('Test 2: smallest ratio over radial profiles, p=4 > n/(n-2)=3')
    test_min(4.0, (0.2, 0.1, 0.05, 0.025), 1.5, 5, (2,), rng)
    print('Test 3: endpoint p=3')
    test_min(3.0, (0.2, 0.1, 0.05, 0.025), 3.0, 6, (1, 2), rng)
    print('Test 4: p=2 < 3')
    test_min(2.0, (0.2, 0.05, 0.0125), 1.0, 5, (1,), rng, starts=3)
