# Curated by Paata Ivanisvili
# Audit of NOTE_A4.md, (P): direct search for origin-symmetric polygons S of perimeter 2 pi with small a(S), under the constraints of the class S(rho0)
# (rho <= M_*, all edges at distance >= mu_* from 0, (6.1) for all vertices).  Every value found is an upper bound for inf a(S); it must not be below the table L.
import numpy as np, sys, os
from scipy.optimize import minimize
MU, MS = float(os.environ.get('MUSTAR', '.56')), np.sqrt(np.pi ** 2 / 4 - 1); here = os.path.dirname(os.path.abspath(__file__)); T = np.loadtxt(os.path.join(here, '../code_A4/lower_table.txt'))
def beta(v):
    b = np.sqrt(np.maximum(np.pi ** 2 / 4 - v * v, 1.)); K = np.pi / 2 * (1 - 1 / b)
    if K >= np.pi / 2 - 1: return 0.
    lo, hi = 0., np.pi / 2
    for _ in range(50):
        m = (lo + hi) / 2
        if m - np.sin(m) < K: lo = m
        else: hi = m
    return b * np.cos(hi)
def unpack(q, k, l):
    re = q[0]; R = q[1:1 + 2 * k].reshape(k, 2); Lf = q[1 + 2 * k:].reshape(l, 2); return re, R, Lf
def poly(q, k, l, r0):   # vertices of the upper half from -E over A0 to E, as (z, s)
    re, R, Lf = unpack(q, k, l); return np.concatenate([[[-re, 0.]], np.c_[-Lf[::-1, 0], Lf[::-1, 1]], [[0., r0]], R, [[re, 0.]]])
def half(V, re, r0):     # int (rho-rho0)/sin r over one half
    P = np.concatenate([V, [[re, 0.]]]); v = r0 * np.log(P[0, 0] / (2 * r0)); z1, s1, z2, s2 = P[:-1, 0], P[:-1, 1], P[1:, 0], P[1:, 1]; d = z2 - z1
    f = np.where(np.abs(d) < 1e-7, (s1 - s2) / z1, (s1 * z2 - s2 * z1) / np.where(np.abs(d) < 1e-7, 1, d) * np.log(z2 / z1)); return v + f.sum()
def rad(P, u):           # radial function of the closed polygon in the direction u=(z,s), s>=0
    a, b = P[:-1], P[1:]; ca = a[:, 0] * u[1] - a[:, 1] * u[0]; cb = b[:, 0] * u[1] - b[:, 1] * u[0]; i = np.where((ca <= 1e-14) & (cb >= -1e-14))[0]
    if len(i) == 0: return 0.
    i = i[0]; e = b[i] - a[i]; return (a[i, 0] * e[1] - a[i, 1] * e[0]) / (u[0] * e[1] - u[1] * e[0])
def cons(q, k, l, r0):
    P = poly(q, k, l, r0); re = q[0]; full = np.concatenate([P, [-P[1]]]); e = np.diff(full, axis=0); nn = np.maximum(np.hypot(*e.T), 1e-9); cr = -(e[:-1, 0] * e[1:, 1] - e[:-1, 1] * e[1:, 0]) / (nn[:-1] * nn[1:])   # convex (clockwise): sine of every turning angle
    ed = np.diff(P, axis=0); dist = np.abs(P[:-1, 0] * ed[:, 1] - P[:-1, 1] * ed[:, 0]) / np.maximum(np.hypot(*ed.T), 1e-12); nr = np.hypot(*P.T)
    six = []
    for v, n in zip(P[1:], nr[1:]):
        u = np.array([v[1], -v[0]]) / n; u = u if u[1] > 0 or (u[1] == 0 and u[0] > 0) else -u; six.append(rad(P, u) - beta(min(n, MS)))
    order = -(P[:-1, 0] * P[1:, 1] - P[:-1, 1] * P[1:, 0]) - 1e-5      # increasing polar angle (star-shaped polygon)
    return np.concatenate([cr, order, dist - MU, MS - nr, six])
def run(r0, sign, rng, starts):
    best = (np.inf, None)
    for _ in range(starts):
        k, l = rng.integers(0, 4, 2); 
        if k + l == 0: k = 1
        re = rng.uniform(.6, min(1.2, np.sqrt(np.pi ** 2 / 4 - r0 ** 2))); aR = np.sort(rng.uniform(.05, 1.5, k)); aL = np.sort(rng.uniform(.05, 1.5, l)); g = lambda a: rng.uniform(.95, 1.15) * np.c_[np.sin(a), np.cos(a)] * (np.cos(a) ** 2 * r0 + np.sin(a) ** 2 * re)[:, None]
        q0 = np.concatenate([[re], g(aR).ravel(), g(aL).ravel()]); f = lambda q: sign * (half(unpack(q, k, l)[1], q[0], r0) + half(unpack(q, k, l)[2], q[0], r0)); per = lambda q: np.hypot(*np.diff(poly(q, k, l, r0), axis=0).T).sum() - np.pi
        try: R = minimize(f, q0, method='SLSQP', bounds=[(MU, MS)] + [(1e-4, 1.3)] * (2 * (k + l)), constraints=[dict(type='eq', fun=per), dict(type='ineq', fun=cons, args=(k, l, r0))], options=dict(maxiter=300, ftol=1e-11))
        except Exception: continue
        if R.fun < best[0] and abs(per(R.x)) < 1e-6 and cons(R.x, k, l, r0).min() > -1e-6: best = (R.fun, np.round(poly(R.x, k, l, r0), 4).tolist())
    return best
if __name__ == '__main__':
    import warnings; warnings.filterwarnings('ignore'); rng = np.random.default_rng(int(sys.argv[1])); starts = int(sys.argv[2])
    for r0 in map(float, sys.argv[3:]):
        v, P = run(r0, 1, rng, starts); L = np.interp(np.log(r0), T[:, 0], T[:, 1]); print('rho0 %.4f  smallest a(S) found %.4f   table L %.4f   difference %.4f %s' % (r0, v, L, v - L, 'BELOW L-0.04' if v < L - .04 else ('below L' if v < L else '')), P, flush=True)
