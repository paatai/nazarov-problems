"""circle, two critical points of multiplicity 2 and periodic (flat) waves of period 7: exact energy per site from the gaps"""
import numpy as np
from scipy.optimize import minimize, brentq, minimize_scalar
P = 7
th1, th2 = 2 * np.pi / 7, 2 * np.pi * 3 / 7
W = lambda t: (2 - 2 * np.cos(t - th1)) ** 2 * (2 - 2 * np.cos(t - th2)) ** 2
c1 = (2 - 2 * np.cos(th1 - th2)) ** 2; c2 = c1
def poly_trace(al):
    # trace of prod 1/rho [[z,-conj a],[-a z,1]] as polynomial in z
    A, B, C, D = [np.array([1.0 + 0j]), np.array([0j]), np.array([0j]), np.array([1.0 + 0j])]
    def add(x, y):
        m = max(len(x), len(y)); r = np.zeros(m, complex); r[:len(x)] += x; r[:len(y)] += y; return r
    sh = lambda x: np.concatenate([[0], x])
    R = 1.0
    for a in al:
        A, B, C, D = add(sh(A), -np.conj(a) * C), add(sh(B), -np.conj(a) * D), add(-a * sh(A), C), add(-a * sh(B), D)
        R /= np.sqrt(1 - abs(a) ** 2)
    return R * add(A, D)
def energy(al):
    c = poly_trace(al); k = np.arange(len(c))
    f = lambda t: np.real(np.sum(c * np.exp(1j * np.multiply.outer(np.atleast_1d(t), k - P / 2)), axis=1))
    e = 0.0
    x, w = np.polynomial.chebyshev.chebgauss(60)
    for j in range(P):
        ce = 2 * np.pi * j / P
        s = 1.0 if f(ce)[0] > 0 else -1.0
        r = minimize_scalar(lambda t: -s * f(t)[0], bounds=(ce - 0.12, ce + 0.12), method='bounded', options={'xatol': 1e-13})
        # refine the critical point by Newton on derivative
        t0 = r.x
        for _ in range(5):
            d1 = np.real(np.sum(c * 1j * (k - P / 2) * np.exp(1j * t0 * (k - P / 2)))); d2 = np.real(np.sum(-c * (k - P / 2) ** 2 * np.exp(1j * t0 * (k - P / 2))))
            t0 -= d1 / d2
        h = s * f(t0)[0] - 2
        if h <= 1e-15: continue
        g = lambda t: s * f(t)[0] - 2
        a = brentq(g, t0 - 0.2, t0, xtol=1e-15); b = brentq(g, t0, t0 + 0.2, xtol=1e-15)
        t = (a + b) / 2 + (b - a) / 2 * x
        lam = np.arccosh(1 + np.maximum(s * f(t) - 2, 0) / 2) / P
        e += np.sum(w * np.sqrt(1 - x ** 2) * W(t) * 2 * lam) * (b - a) / 2 / (2 * np.pi)
    return e
n = np.arange(P)
for (z1, z2) in [(1.0, 0.0), (1.0, 1.0), (0.7, 1.2 * np.exp(0.6j)), (1.3, 0.5j)]:
    for eps in (0.04, 0.02):
        base = eps * (z1 * np.exp(-1j * th1 * n) + z2 * np.exp(-1j * th2 * n))
        def F(v):
            q = base + eps ** 3 * ((v[0] + 1j * v[1]) * np.exp(-1j * (2 * th1 - th2) * n) + (v[2] + 1j * v[3]) * np.exp(-1j * (2 * th2 - th1) * n))
            return energy(q) / eps ** 6
        r = minimize(F, np.zeros(4), method='Nelder-Mead', options={'maxiter': 1500, 'xatol': 1e-6, 'fatol': 1e-9})
        print('z1,z2 =', z1, np.round(z2, 3), 'eps', eps, ' without v: %.5f' % F(np.zeros(4)), ' min over v: %.5f' % r.fun, ' 2 sum c|zeta|^6 = %.5f' % (2 * (c1 * abs(z1) ** 6 + c2 * abs(z2) ** 6)), 'v =', np.round(r.x, 3))
