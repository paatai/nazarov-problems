"""R5 extra: does the finite (P_4) system have positive solutions?  (evidence only)

Normalization p_1 = e_1, p_2 = e_2, s_0 = s_1 = s_2 = 1; free configuration parameters: p_3 = (cos th, sin th, 0), s_3.
Unknowns and parameters in log coordinates (positivity automatic), scale-invariant residuals (each equation with
denominators cleared divided by the sum of absolute values of its terms).  Reports the best residual found and, for
comparison, the same search for n = 3 (where Lemma F3 proves there is no positive solution).
"""
import sys
import numpy as np
import sympy as sp
from scipy.optimize import least_squares
from pn_system import pn_system, symbols_for

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
m1 = n - 1
V = symbols_for(n)
th, s3 = sp.Symbol('th'), sp.Symbol('s3')
if n == 3:
    pars = []
    s = [1, 1]
    delta = [[0, 1], [1, 0]]
else:
    cth, sth = sp.Symbol('cth'), sp.Symbol('sth')       # cos, sin of the angle of p_3 (sth > 0, cth may have any sign)
    pars = [cth, sth, s3]
    s = [1, 1, s3]
    delta = [[0, 1, sth], [1, 0, sp.Abs(cth)], [sth, sp.Abs(cth), 0]]
eq, aux = pn_system(n, 1, s, delta, V)
unk = [V['c'], V['a0'], V['z3'], V['zeta0']] + V['b'] + V['g'] + V['t'] + V['r'] + V['y'] + V['mu']
cleared = []
for kq, e in eq.items():
    num, den = sp.fraction(sp.together(e))
    cleared.append(sp.expand(num))
allv = unk + ([V['c']] and []) + ([] if n == 3 else [sp.Symbol('cth'), sp.Symbol('sth'), s3])
terms = []
for e in cleared:
    e = e.subs({sp.Abs(sp.Symbol('cth')): sp.Symbol('cth')}) if n > 3 else e
    P = sp.Poly(e, *allv)
    terms.append((np.array(P.monoms(), float), np.array([float(c_) for c_ in P.coeffs()])))


def resid(x):
    lx = x.copy()
    vals = np.exp(lx)
    if n > 3:      # angle parametrization: cth = cos(phi), sth = sin(phi), phi in (0, pi/2) to keep |cth| = cth
        phi = np.pi / 2 / (1 + np.exp(-x[-3]))
        vals[-3], vals[-2] = np.cos(phi), np.sin(phi)
    out = []
    for mons, cfs in terms:
        t = cfs * np.prod(vals[None, :] ** mons, axis=1)
        out.append(t.sum() / np.abs(t).sum())
    return np.array(out)


rng = np.random.default_rng(0)
best = (np.inf, None)
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 200):
    x0 = rng.normal(0, 1.0, size=len(allv))
    res = least_squares(resid, x0, method='trf', max_nfev=4000, xtol=1e-15, ftol=1e-15, gtol=1e-15,
                        bounds=(-14 * np.ones(len(allv)), 14 * np.ones(len(allv))))
    r = np.abs(resid(res.x)).max()
    if r < best[0]:
        best = (r, res.x)
r, x = best
vals = np.exp(x)
print(f'n={n}: best max scale-invariant residual {r:.3e}')
print('point (unknowns, then parameters):', {str(v): float(f'{q:.5g}') for v, q in zip(allv, vals)})
