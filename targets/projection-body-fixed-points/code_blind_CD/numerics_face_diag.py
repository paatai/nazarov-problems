"""Diagnose (N3): face of Pi K at e_i by one-sided differences, on a dense set of directions, for several steps s."""
import numpy as np
from numerics_P3 import Body, hPi, hG, jk, E, polygon_area_from_support, rng

rng2 = np.random.default_rng(2026)
for _ in range(2):          # reproduce the two random bodies of numerics_P3.py
    r = rng2.uniform(0.3, 1.5, 3); p = rng2.uniform(0.2, 1.2, 3); q = rng2.uniform(0.2, 1.2, 3)
body = Body(r, p, q)
D = body.data()
A, nu, zeta = D['A'], D['nu'], D['zeta']
for i in (0, 2):
    j, k = jk(i)
    pred = lambda x: hG(body, i, x) + A[j] * abs(x[j]) + A[k] * abs(x[k])
    for s in (1e-3, 1e-4, 1e-5):
        def hF(x, s=s):
            Ds = [(hPi(body, E[i] + t * x) - hPi(body, E[i])) / t for t in (s, s / 2, s / 4)]
            r1 = [2 * Ds[1] - Ds[0], 2 * Ds[2] - Ds[1]]
            return (4 * r1[1] - r1[0]) / 3
        th = 2 * np.pi * np.arange(96) / 96 + 1e-3
        errs = [abs((hF(np.cos(t) * E[j] + np.sin(t) * E[k]) + hF(-(np.cos(t) * E[j] + np.sin(t) * E[k]))) / 2
                    - pred(np.cos(t) * E[j] + np.sin(t) * E[k])) / pred(np.cos(t) * E[j] + np.sin(t) * E[k]) for t in th]
        print(f'i={i+1} s={s:g}: max rel support error over 96 directions {max(errs):.2e} at theta={th[int(np.argmax(errs))]:.3f}')
    area_pred_poly = polygon_area_from_support(pred, E[j], E[k], N=120)
    area_formula = 16 * zeta[i] + 16 * (A[j] * nu(i, j) + A[k] * nu(i, k)) + 4 * A[j] * A[k]
    print(f'   polygon area of the predicted face {area_pred_poly:.8g} vs formula {area_formula:.8g}')
