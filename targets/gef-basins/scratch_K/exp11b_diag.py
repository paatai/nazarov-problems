import numpy as np
from gefpoly import Poly
rng = np.random.default_rng(1)
rows = []
for it in range(25):
    P = Poly(rng.standard_normal(160).astype(complex))
    for x in P.real_crit(-3.5, 3.5):
        q = P.q(x + 0j).real
        if q <= 1:
            continue
        path, st, c = P.trace_desc(x + 1e-7j, rmax=7.5)
        if st == 'zero':
            rows.append((x, q, c.real - x, c.imag, len(path)))
rows = np.array(rows)
np.set_printoptions(precision=4, suppress=True)
print('x, q, Re c - x, Im c, steps')
print(rows)
print('max |Re c - x| =', np.max(np.abs(rows[:, 2])), ' max Im c =', np.max(rows[:, 3]), ' median Im c =', np.median(rows[:, 3]))
