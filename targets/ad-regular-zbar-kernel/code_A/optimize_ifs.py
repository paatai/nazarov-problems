"""Minimise the energy ratio J_K/J_C over self-similar IFS S_j(z) = rho_j e^{i a_j} z + b_j (sum rho_j = 1),
subject to a separation margin (SSC proxy).  Evidence only: is the four-corner value ~0.0032 a global floor?"""
import numpy as np
import sys
import time
from scipy.optimize import minimize
from ss_energy import points, Q_value, KZ, KC

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
m = int(sys.argv[1]) if len(sys.argv) > 1 else 4
L = {3: 6, 4: 5, 5: 4}[m]


def build(x):
    r = np.exp(x[:m]); r = r / r.sum()
    a = x[m:2 * m]
    b = x[2 * m:3 * m] + 1j * x[3 * m:4 * m]
    return [(r[j] * np.exp(1j * a[j]), b[j], False) for j in range(m)]


def separation(ifs):
    p, w = points(ifs, 3, 0.0)
    n = len(p) // m
    cells = [p[j * n:(j + 1) * n] for j in range(m)]
    diam = np.max(abs(p[:, None] - p[None, :]))
    dmin = min(np.min(abs(cells[i][:, None] - cells[j][None, :])) for i in range(m) for j in range(i + 1, m))
    return dmin / diam


def ratio(ifs):
    Q = []
    for l in (L - 1, L):
        p, w = points(ifs, l, 0.0)
        Q.append([Q_value(p, w, k)[0] for k in (KZ, KC)])
    Q = np.array(Q)
    p, w = points(ifs, L - 2, 0.0)
    Q0 = np.array([Q_value(p, w, k)[0] for k in (KZ, KC)])
    J1 = 3 * (Q[0] - Q0); J2 = 3 * (Q[1] - Q[0])
    Jx = J2 + (J2 - J1) / (m - 1)
    return Jx[0] / Jx[1]


def obj(x):
    ifs = build(x)
    s = separation(ifs)
    pen = 0.0 if s > 0.08 else 50 * (0.08 - s)
    r = np.exp(x[:m]); r = r / r.sum()
    if r.min() < 0.05:
        pen += 50 * (0.05 - r.min())
    try:
        return ratio(ifs) + pen
    except Exception:
        return 10.0


t0 = time.time()
best = []
starts = []
if m == 4:
    v = np.array([1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j]) * 0.75
    starts.append(np.concatenate([np.zeros(4), np.zeros(4), v.real, v.imag]))
for _ in range(40):
    starts.append(np.concatenate([rng.normal(0, 0.3, m), rng.uniform(-np.pi, np.pi, m), rng.normal(0, 1, m), rng.normal(0, 1, m)]))
lines = []
for k, x0 in enumerate(starts):
    if time.time() - t0 > 480:
        break
    res = minimize(obj, x0, method='Nelder-Mead', options={'maxfev': 400, 'xatol': 1e-4, 'fatol': 1e-6})
    ifs = build(res.x)
    s = "start %2d  ratio %.5f  sep %.3f  rho %s  rot/deg %s" % (k, res.fun, separation(ifs),
        np.array2string(np.abs([a for a, b, r in ifs]), precision=3),
        np.array2string(np.rad2deg(np.angle([a for a, b, r in ifs])) % 360, precision=1))
    lines.append((res.fun, s)); print(s, flush=True)
lines.sort()
open('optimize_ifs_m%d.txt' % m, 'w').write("m=%d, L=%d, objective = Richardson-extrapolated J_K/J_C, separation margin 0.08\n" % (m, L)
                                            + '\n'.join(s for f, s in lines) + '\n')
