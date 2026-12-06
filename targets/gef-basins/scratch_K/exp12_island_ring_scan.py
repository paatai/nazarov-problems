"""Experiment 12: try to realise a loop saddle as 'skeleton loop + degree-3 maximum'.

g(z) = z (z - b) exp(c z + d z^3), b < 0, c, d > 0 (real symmetric).
Island: basin of 0 enclosed by a skeleton loop.  Wanted: a real dip x1 > 0 (q > 1, vertical
descending directions) right of the maximum whose upper descending separatrix runs around the island
and ends at b (or at 0): then both separatrices end at the same real zero = loop saddle.
Here the dip is produced by the cubic term (q = -1/x^2 - 1/(x-b)^2 + 6 d x), not by a zero pair.
"""
import numpy as np
from scipy.optimize import brentq
from flow import Landscape

rng = np.random.default_rng(12)
res = dict(cfg=0, dips=0, end0=0, endb=0, far=0, other=0)
examples = []
for it in range(400):
    b = -rng.uniform(0.6, 3.0)
    c = rng.uniform(0.0, 2.0)
    d = rng.uniform(0.02, 0.35)
    L = lambda z, b=b, c=c, d=d: 1 / z + 1 / (z - b) + c + 3 * d * z ** 2
    dL = lambda z, b=b, d=d: -1 / z ** 2 - 1 / (z - b) ** 2 + 6 * d * z
    logabs = lambda z, b=b, c=c, d=d: np.log(abs(z)) + np.log(abs(z - b)) + (c * z + d * z ** 3).real
    ls = Landscape(L, dL, zeros=[0j, b + 0j], logabs=logabs)
    h = lambda x: L(x + 0j).real - x
    xs = np.linspace(0.02, 8, 2000)
    hv = np.array([h(x) for x in xs])
    roots = [brentq(h, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if hv[i] * hv[i + 1] < 0]
    res['cfg'] += 1
    for x in roots:
        q = dL(x + 0j).real
        if q <= 1:
            continue
        res['dips'] += 1
        path, st, info = ls.trace(x + 1e-7j, direction=-1, rmax=25, tmax=120, zero_tol=1e-3, max_step=0.02)
        if st == 'zero':
            if abs(info) < 1e-6 or abs(info - 0) < 1e-2:
                res['end0'] += 1
                examples.append((b, c, d, x, 0.0))
            else:
                res['endb'] += 1
                examples.append((b, c, d, x, b))
            print(f'b={b:.3f} c={c:.3f} d={d:.3f}: dip x={x:.4f} q={q:.3f}: upper separatrix -> zero {info}  LOOP',
                  flush=True)
        elif st == 'far':
            res['far'] += 1
        else:
            res['other'] += 1
print(res)
np.save('exp12_examples.npy', np.array(examples))
