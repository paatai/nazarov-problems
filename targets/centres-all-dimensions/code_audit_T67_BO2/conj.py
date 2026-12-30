# Curated by Paata Ivanisvili
# T67, remark after Theorem 7 (conjecture: thin cones are optimal for s,g and D if d<=6, for s,g and R if d<=8).  Floating point search in a larger
# family: L in R^m is a body of revolution (profile R(y), bottom ball of radius a), K_eps = conv(L x {0} u aB^{m-1} x eps B^k), d = m+k, m = 2 is the family of the text.
# Only a >= .01 is admitted, so that the thin cones (difference 0, a -> 0) are not found again.
import numpy as np, sys
from scipy.optimize import minimize
gx, gw = np.polynomial.legendre.leggauss(80); gx = (gx + 1) / 2; gw = gw / 2


def seg(a, b): return a + (b - a) * gx, (b - a) * gw


def value(kind, m, k, a, mu, what='g'):
    """|s-g|/size (what='g') or |s-b|/size for eps -> 0 (what='b', k>=2) ; kind D: arcs of radius 1 about the opposite bottom points; kind R: part of the unit ball"""
    if kind == 'D':
        H = np.sqrt(1 - a * a); q = 1 + mu * mu; T = (-2 * a * mu + np.sqrt(max(0, 4 * a * a * mu * mu + q * (1 - 4 * a * a)))) / q
        if not 0 < T < H: return -9
        y1, w1 = seg(0, T); t0, t1 = np.arcsin(T), np.arcsin(H); th, wt = seg(t0, t1); y = np.r_[y1, np.sin(th)]; w = np.r_[w1, wt * np.cos(th)]; R = np.r_[a + mu * y1, np.cos(th) - a]; arc = (th, wt, np.sin(th)); top = H
        if (2 * (a + mu * T) > 1 and mu > 0) or a + mu * T < 0: return -9
    else:
        h0 = np.sqrt(1 - a * a); c = mu; H = 1 + h0; T = c + h0; wd = np.sqrt(1 - c * c); mu = (wd - a) / T; y1, w1 = seg(0, T); t0, t1 = np.arcsin(c), np.pi / 2; th, wt = seg(t0, t1); y = np.r_[y1, np.sin(th) + h0]; w = np.r_[w1, wt * np.cos(th)]; R = np.r_[a + mu * y1, np.cos(th)]; arc = (th, wt, np.sin(th) + h0); top = H
    nu = np.arctan(mu); C = lambda p: np.cos(p) ** (m - 2); den = 0; num = 0
    for lo, hi, yy in ((-np.pi / 2, -nu, 0.), (-nu, t0, T), (t1, np.pi / 2, top)):
        p, wp = seg(lo, hi); den += (wp * C(p)).sum(); num += yy * (wp * C(p)).sum()
    den += (arc[1] * C(arc[0])).sum(); num += (arc[2] * arc[1] * C(arc[0])).sum(); s = num / den
    kk = k if what == 'g' else k - 1
    if kk == 0: g = (w * y * R ** (m - 1)).sum() / (w * R ** (m - 1)).sum()
    else:
        t = gx; Rt = (1 - t)[:, None] * R[None] + t[:, None] * a; pw = gw * t ** (kk - 1); g = (pw * (1 - t) ** 2 * (Rt ** (m - 1) @ (w * y))).sum() / (pw * (1 - t) * (Rt ** (m - 1) @ w)).sum()
    return s - g


if __name__ == '__main__':
    print('check (text: 3.9e-4, 1.7e-3): %.6e %.6e' % (value('D', 2, 5, .0646, .5198) - 3 / 8, value('R', 2, 7, .131, .7543) - 4 / 5))
    for kind, ds in (('D', (3, 4, 5, 6, 7, 8)), ('R', (3, 4, 5, 6, 7, 8, 9, 10))):
        for d in ds:
            row = []
            for m in range(2, d + 1):
                k = d - m; cone = (.5 - 1 / (d + 1)) * (1 if kind == 'D' else 2); best = (9, None)
                for a0 in (.02, .06, .12, .2):
                    for m0 in ((.05, .3, .5, .8) if kind == 'D' else (.2, .5, .8, .95)):
                        f = lambda p: 9 if not (.01 <= p[0] < .49 and (-.2 < p[1] < 3 if kind == 'D' else -.5 < p[1] < .9999)) else -(value(kind, m, k, p[0], p[1]) - cone)
                        r = minimize(f, [a0, m0], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-11, maxiter=800)); best = min(best, (r.fun, (round(float(r.x[0]), 4), round(float(r.x[1]), 4))))
                row.append('m=%d: %+.4f %s' % (m, -best[0], best[1]))
            print('%s d=%d, max of |s-g|/size minus the value of thin cones: ' % (kind, d) + ';  '.join(row), flush=True)
