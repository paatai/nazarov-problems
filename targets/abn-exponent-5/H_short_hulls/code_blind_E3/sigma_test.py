# Curated by Paata Ivanisvili
# (1) inequality (Sigma) fails for tiny gaps; (2) grid test of the literal third claim of statement 4: lev_mid[m2|g'|1+e-m|g'|m1] <= 1 for g' = G*(m,e)+(e+Phi(m))^2/2 (numerical evidence only, not used).
import numpy as np
from exact import level
d = np.load('certificate.npz'); Phi = lambda x: np.interp(x, d['m'], d['Ph'])
for m in (.136, .05, .3):
    for g in (1e-3, 1e-6, 1e-9, 1e-12, 1e-18, 1e-40, 1e-80): a = level([1-m, m], [g], 0)[0]; b = level([m/2, 1-m, m/2], [g, g], 1)[0]; print('m=%g g=%g two-sided-one-sided = %+.2e' % (m, g, b-a))
worst = -9; cnt = 0; rat = 0
for m in np.geomspace(1e-5, .107, 40):
    for f in (.02, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9, .97):
        e = f*m
        if e+Phi(m) >= .11: continue
        lo, hi = 1e-250, 3.
        for _ in range(60): c = np.sqrt(lo)*np.sqrt(hi); lo, hi = (c, hi) if level([1+e-m, m], [c], 0)[0] > 1 else (lo, c)
        g = hi+(e+Phi(m))**2/2; q = np.array([.01, .03, .06, .1, .2, .3, .4, .5])*m; v = (level([q, 1+e-m, m-q], [g, g], 1).max()-1)/m; cnt += 1
        if v > worst: worst = v; arg = (m, e, hi, g)
print('grid points', cnt, 'largest (two-sided level at g\' - 1)/m = %.4f' % worst, 'at m, e, G*, g\' =', arg)
