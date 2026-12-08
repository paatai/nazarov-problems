"""Audit 2, script 4: Lemma 2.2 (random periodization) expectations by quadrature over v in (1,2) (evidence only).

f(x) = e^{-pi x^2} * e^{2 pi i x0 x}, normalized, E = [-a/2, a/2]; f_E^ computed by quadrature.
Checks (c) E||g||^2 <= 2.375, (d) E sum_{m != 0, m w in S} |g^(m)|^2 <= 2 int_S |f_E^|^2, (e) E #{m != 0: m w in S} <= 4a|S|.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

def fE_hat_factory(a, x0):
    xs = np.linspace(-a / 2, a / 2, 4001)
    wx = np.full(xs.size, xs[1] - xs[0]); wx[0] = wx[-1] = wx[0] / 2
    fx = np.exp(-np.pi * xs ** 2) * np.exp(2j * np.pi * x0 * xs) * 2 ** 0.25  # ||f||_{L^2(R)} = 1
    def fh(xi):
        xi = np.atleast_1d(xi)
        return (np.exp(-2j * np.pi * np.outer(xi, xs)) * (fx * wx)).sum(axis=1)
    return fh, float(np.sum(np.abs(fx) ** 2 * wx))

for a, x0 in ((1.0, 0.0), (2.0, 1.5), (4.0, -3.0)):
    fh, normE = fE_hat_factory(a, x0)
    eps = 1 / (4 * a)
    vs = np.linspace(1, 2, 801)[:-1] + 1 / 1600
    S_lo, S_hi = -6.0, -0.5  # S = [S_lo, S_hi]
    xi_grid = np.linspace(S_lo, S_hi, 4001)
    intS = np.trapezoid(np.abs(fh(xi_grid)) ** 2, xi_grid)
    Eg, Ed, Ee = 0.0, 0.0, 0.0
    mmax = int(40 / eps) + 1
    ms = np.arange(-mmax, mmax + 1)
    for v in vs:
        w = eps * v
        coef = np.sqrt(w) * fh(ms * w)
        Eg += np.sum(np.abs(coef) ** 2)
        inS = (ms != 0) & (ms * w >= S_lo) & (ms * w <= S_hi)
        Ed += np.sum(np.abs(coef[inS]) ** 2)
        Ee += np.sum(inS)
    Eg, Ed, Ee = Eg / vs.size, Ed / vs.size, Ee / vs.size
    print(f"a={a} x0={x0}: ||f_E||^2={normE:.4f}  E||g||^2={Eg:.4f} <= 2.375: {Eg <= 2.375};  "
          f"E sum_S={Ed:.3e} <= 2 int_S|f_E^|^2={2*intS:.3e}: {Ed <= 2*intS};  E#={Ee:.3f} <= 4a|S|={4*a*(S_hi-S_lo):.3f}: {Ee <= 4*a*(S_hi-S_lo)}")
