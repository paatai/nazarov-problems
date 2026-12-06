"""Phi(s) = sup over indicator profiles of the left-trapezoid average given M_R 1_E(u) <= s:
   Phi(s) = sup_{0<t<=1, 0<=phi<=s t} (1/t) [ int_1^{1+t} min(s v, phi + v - t) dv - phi^2/2 ]
(kernel law(u + tU + V), F(v) = |E cap [u,u+v]|; see constructor_A.md Part II, Lemma 6).
Then T 1_E <= min(1, Phi(M 1_E)) pointwise and
   c_2(p) <= B2(p) := 1 + int_0^1 min(1,Phi(s))^p s^{-2} ds.
"""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.integrate import quad


def inner(s, t, phi):
    vs = (t - phi) / (1 - s) if s < 1 else np.inf      # phi + v - t < s v  iff  v < vs
    lo, hi = 1.0, 1.0 + t
    c = min(max(vs, lo), hi)
    I = (phi - t) * (c - lo) + 0.5 * (c * c - lo * lo) + 0.5 * s * (hi * hi - c * c)
    return (I - 0.5 * phi * phi) / t


def J_best_phi(s, t):
    # concave in phi (piecewise quadratic); golden search on [0, s t]
    r = minimize_scalar(lambda ph: -inner(s, t, ph), bounds=(0.0, s * t), method='bounded',
                        options={'xatol': 1e-13})
    return max(-r.fun, inner(s, t, 0.0), inner(s, t, s * t))


def Phi(s):
    ts = np.linspace(1e-4, 1.0, 400)
    vals = [J_best_phi(s, t) for t in ts]
    i = int(np.argmax(vals))
    r = minimize_scalar(lambda t: -J_best_phi(s, t), bounds=(ts[max(i - 1, 0)], ts[min(i + 1, 399)]),
                        method='bounded', options={'xatol': 1e-12})
    best = max(max(vals), -r.fun)
    tb = r.x if -r.fun >= max(vals) else ts[i]
    return best, tb


def B2(p, grid):
    s, ph = grid
    f = np.minimum(1.0, ph) ** p / s ** 2
    return 1.0 + np.trapezoid(f, s)


if __name__ == '__main__':
    print(' s      Phi(s)    Phi/s    t*=a/b   closed-form(t=1)')
    for s in [0.01, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 0.99]:
        v, tb = Phi(s)
        ph = s / (2 - s)
        cf = ph ** 2 + 0.5 * s * (4 - (1 + ph) ** 2)
        print('%.2f  %.6f  %.5f  %.4f  %.6f' % (s, v, v / s, tb, cf))
    ss = np.concatenate([np.linspace(1e-6, 0.02, 400), np.linspace(0.02, 1.0, 3000)[1:]])
    ph = np.array([Phi(s)[0] for s in ss])
    np.save('phi_grid.npy', np.vstack([ss, ph]))
    print('\n p     B2(p)      1.5p/(p-1)   (p/(p-1))^2   p/(p-1)')
    for p in [1.05, 1.1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10]:
        # integrand ~ (Phi(s)/s)^p s^{p-2} near 0: add exact part on (0, 1e-6) with Phi = 1.5 s
        b = B2(p, (ss, ph)) + 1.5 ** p * (1e-6) ** (p - 1) / (p - 1)
        print('%5.2f  %9.5f  %9.5f  %10.5f  %8.5f' % (p, b, 1.5 * p / (p - 1), (p / (p - 1)) ** 2, p / (p - 1)))
