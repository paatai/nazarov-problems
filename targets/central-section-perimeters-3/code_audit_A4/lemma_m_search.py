# Curated by Paata Ivanisvili
# Audit: Lemma M of PLANAR_INTERFACE.md (version 2), direct search.  (1) the averaging inequality tested on random bodies: mean over planes through x_m of (1/2) int rho W
# equals (1/4) int_0^{y0} b [mean over the tilt b of R rho] db; (2) minimum of (1/2) int rho_S W / (pi y0^2/4) - 1 over polygons S of the class (values from above).
import numpy as np, sys
from scipy.optimize import minimize
MS = np.sqrt(np.pi ** 2 / 4 - 1); from search_lower import beta
def binv(x):
    if x >= 1: return MS
    lo, hi = 1., MS
    for _ in range(50):
        m = (lo + hi) / 2
        if beta(m) < x: lo = m
        else: hi = m
    return hi
gx, gw = np.polynomial.legendre.leggauss(24)
_x = np.linspace(.4, 1.0005, 1200); _b = np.array([binv(x) for x in _x])
def binvv(x): return np.where(x >= 1, MS, np.interp(x, _x, _b))
def avgtest(y0, rng):   # rho = 1 + even polynomial, arbitrary pole x_m = e3
    A = rng.normal(size=(5, 3)); A /= np.linalg.norm(A, axis=1)[:, None]; c = .1 * rng.normal(size=5); d = np.array([2, 2, 4, 4, 6]); rho = lambda P: 1 + ((P @ A.T) ** d) @ c; ph = np.arange(64) * 2 * np.pi / 64
    al = np.arcsin(y0); u = (gx + 1) / 2 * al; wu = gw / 2 * al; y = y0 * np.sin((gx + 1) * np.pi / 4); wy = gw * np.pi / 4 * y0 * np.cos((gx + 1) * np.pi / 4)      # y = cos r
    left = sum(w * np.sqrt(y0 ** 2 - yy ** 2) * rho(np.stack([np.sqrt(1 - yy ** 2) * np.cos(ph), np.sqrt(1 - yy ** 2) * np.sin(ph), 0 * ph + yy], 1)).mean() for yy, w in zip(y, wy)); right = 0; tt = np.arange(96) * 2 * np.pi / 96
    for a, w in zip(u, wu):    # tilt a, b = sin a, b db = sin a cos a da
        b = np.sin(a); m = np.mean([rho(np.cos(tt)[:, None] * np.array([-np.sin(q), np.cos(q), 0]) + np.sin(tt)[:, None] * np.array([np.cos(a) * np.cos(q), np.cos(a) * np.sin(q), b])).sum() * 2 * np.pi / 96 for q in ph]); right += w * np.cos(a) * b * m
    return left, right / 4
def Wint(P, y0):        # (1/2) int rho_S W over the polygon (upper half -E ... E), exact in rho, Gauss in y
    y = y0 * np.sin((gx + 1) * np.pi / 4); wy = gw * np.pi / 4 * y0 ** 2 * np.cos((gx + 1) * np.pi / 4) ** 2; r = np.arccos(y); tot = 0
    for sg in (1, -1):
        u = np.c_[sg * np.sin(r), np.cos(r)]; a, b = P[:-1], P[1:]; ang = np.arctan2(P[:, 0], P[:, 1]); i = np.clip(np.searchsorted(ang, sg * r, side='right') - 1, 0, len(P) - 2); e = b[i] - a[i]
        tot += (wy * (a[i, 0] * e[:, 1] - a[i, 1] * e[:, 0]) / (u[:, 0] * e[:, 1] - u[:, 1] * e[:, 0])).sum()
    return tot / 2
def search(mu, y0, rng, starts):
    best = (9, None); bi = binv(mu)
    for it in range(starts):
        k, l = rng.integers(1, 5, 2); a0 = rng.uniform(.8, bi)
        pol = lambda q: np.concatenate([[[-q[0], 0.]], np.c_[-q[1 + 2 * k:][::2][::-1], q[1 + 2 * k:][1::2][::-1]], [[0., mu]], q[1:1 + 2 * k].reshape(k, 2), [[q[0], 0.]]])
        def cons(q):
            P = pol(q); F = np.concatenate([P, [-P[1]]]); e = np.diff(F, axis=0); cr = -(e[:-1, 0] * e[1:, 1] - e[:-1, 1] * e[1:, 0]); o = -(P[:-1, 0] * P[1:, 1] - P[:-1, 1] * P[1:, 0]) - 1e-6; n = np.hypot(*P.T); out = [cr, o, MS - n, mu - P[:, 1], [bi - q[0]]]
            s = np.abs(P[:, 0]) / n; lim = binvv(mu / np.maximum(s, 1e-9)); ed = np.diff(P, axis=0); L_ = np.hypot(*ed.T); dist = (np.abs(P[:-1, 0] * ed[:, 1] - P[:-1, 1] * ed[:, 0]) - mu * L_)      # S contains the disc of radius mu'
            return np.concatenate(out + [lim - n, dist])
        aR, aL = np.sort(rng.uniform(.3, 1.5, k)), np.sort(rng.uniform(.3, 1.5, l)); pt = lambda a: np.minimum(mu / np.maximum(np.cos(a), .1), a0 * 1.05)[:, None] * np.c_[np.sin(a), np.cos(a)] * .97; q0 = np.concatenate([[a0], pt(aR).ravel(), pt(aL).ravel()])
        per = lambda q: np.hypot(*np.diff(pol(q), axis=0).T).sum() - np.pi
        try: R = minimize(lambda q: Wint(pol(q), y0), q0, method='SLSQP', constraints=[dict(type='eq', fun=per), dict(type='ineq', fun=cons)], options=dict(maxiter=150, ftol=1e-10))
        except Exception: continue
        v = R.fun / (np.pi * y0 ** 2 / 4) - 1
        if abs(per(R.x)) < 1e-6 and cons(R.x).min() > -1e-6 and v < best[0]: best = (v, np.round(pol(R.x), 4).tolist())
    return best
if __name__ == '__main__':
    import warnings; warnings.filterwarnings('ignore'); rng = np.random.default_rng(3)
    print('(1) averaging identity, random rho:', *['y0=%.2f: %.12f = %.12f ;' % (y0, *avgtest(y0, rng)) for y0 in (.5, .66)])
    for mu in map(float, sys.argv[2:]):
        for y0 in (.5, .66): v, P = search(mu, y0, rng, int(sys.argv[1])); print('(2) mu\' = %.3f, y0 = %.2f: smallest value found of (1/2) int rho W/(pi y0^2/4) - 1: %.5f' % (mu, y0, v), P, flush=True)
