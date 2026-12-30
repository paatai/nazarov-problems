# Curated by Paata Ivanisvili
# T67, Theorem 7, remark: general symmetric planar profiles (concave piecewise linear R(y), N nodes) instead of the two parameters of the text; m = 2, d = k+2.
import numpy as np
from scipy.optimize import minimize
def run(kind, k, N, H0, a0, seed):
    """variables: H, R_0..R_N (R_0=a) on the equidistant heights; kind D: diameter <= 1; kind R: contained in the unit disc with the centre at height z (variable)"""
    rng = np.random.default_rng(seed); e = np.linspace(0, 1, N + 1)
    def obj(v):
        H = v[0]; R = v[2:]; h = H / N; y = e * H; A = 2 * h * ((R[1:] + R[:-1]) / 2).sum(); M = 2 * h * ((y[:-1] * (2 * R[:-1] + R[1:]) + y[1:] * (R[:-1] + 2 * R[1:])) / 6).sum(); s = H / 2 + (h * np.arctan(np.diff(R) / h)).sum() / np.pi
        l0 = 2 * R[0]; return -(s - (6 * M + k * l0 * H * H) / ((k + 3) * (2 * A + k * l0 * H)))
    I, J = np.triu_indices(N + 1)
    if kind == 'D': size = lambda v: 1 - (v[2:][I] + v[2:][J]) ** 2 - ((e[I] - e[J]) * v[0]) ** 2; cone = .5 - 1 / (k + 3)
    else: size = lambda v: 1 - v[2:] ** 2 - (e * v[0] - v[1]) ** 2; cone = 1 - 2 / (k + 3)
    cons = [dict(type='ineq', fun=size), dict(type='ineq', fun=lambda v: 2 * v[3:-1] - v[2:-2] - v[4:]), dict(type='ineq', fun=lambda v: v[2:])]
    y = e * H0
    if kind == 'D': R0 = np.minimum(a0 + .5 * y, np.sqrt(np.maximum(0, 1 - y * y)) - a0); z0 = 0
    else: z0 = np.sqrt(1 - a0 * a0); c = .76; R0 = np.where(y <= c + z0, a0 + (np.sqrt(1 - c * c) - a0) / (c + z0) * y, np.sqrt(np.maximum(0, 1 - (y - z0) ** 2)))
    v0 = np.r_[H0, z0, np.maximum(R0, 0) * .995 * (1 + .01 * rng.normal(size=N + 1))]; r = minimize(obj, v0, constraints=cons, method='SLSQP', options=dict(maxiter=400, ftol=1e-12)); viol = max(0, -min(c['fun'](r.x).min() for c in cons)); return -r.fun - cone, r.x, viol
for kind, k in (('D', 3), ('D', 4), ('D', 5), ('R', 5), ('R', 6), ('R', 7)):
    best = (-9,)
    for a0 in (.05, .08, .13):
        for sd in (0, 1):
            H0 = np.sqrt(1 - a0 * a0) if kind == 'D' else 1 + np.sqrt(1 - a0 * a0); r = run(kind, k, 36, H0 * .999, a0, sd)
            if r[2] < 1e-7 and r[0] > best[0]: best = r
    print('%s d=%d: excess over thin cones %.5f, a=%.4f, H=%.4f, max width %.4f, violation %.0e' % (kind, k + 2, best[0], best[1][2], best[1][0], 2 * best[1][2:].max(), best[2]), flush=True)
