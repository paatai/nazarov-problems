"""Corollary 2 for several angles theta_0 = pi l/N (evidence only).
(a) A = (x-x0)^6:           H(v)/t^6 -> 2 pi W(3 theta0)/(16 sin^4 theta0),        H(v')/t^8 bounded;
(b) A = (x-2)^2 (x-x0)^4:   H(v)/(b^2c^4) -> 2 pi W(2 theta0)/(4 sin^4(theta0/2)) if c^3 << b c^2,  H(v'')/(b^8+c^6) bounded.
"""
import numpy as np
from check_reduction import H, Wcoef
for N, l in ((4, 1), (4, 3), (5, 1), (5, 2), (5, 3), (7, 2), (6, 1), (5, 4)):
    P = 2 * N; th = np.pi * l / N; n = np.arange(P); x0 = 2 * np.cos(th)
    crit = {0, N, l, P - l}
    f, _ = Wcoef([(x0, 6)])
    line = f'theta0 = {l}pi/{N}: '
    if (3 * l) % P not in crit:
        r = []
        for t in (.02, .01):
            v = 2 * t * np.cos(th * n); vp = v - t ** 3 * np.cos(3 * th * n) / (2 * np.sin(th) ** 2)
            r += [H(v, f)[0] / t ** 6, H(vp, f)[0] / t ** 8]
        line += '(a) H/t^6 = %.4g, %.4g (limit %.4g), H\'/t^8 = %.4g, %.4g; ' % (r[0], r[2], 2 * np.pi * f(3 * th) / (16 * np.sin(th) ** 4), r[1], r[3])
    if (2 * l) % P not in crit:
        f, _ = Wcoef([(2, 2), (x0, 4)]); r = []
        for c in (1e-3, 1e-4):
            b = c ** .75
            v = b + 2 * c * np.cos(th * n); vp = v - b * c * c * np.cos(2 * th * n) / np.sin(th / 2) ** 2
            r += [H(v, f)[0] / (b * b * c ** 4), H(vp, f)[0] / (b ** 8 + c ** 6)]
        line += '(b) H/(b^2c^4) = %.4g, %.4g (limit %.4g), H\'\'/(b^8+c^6) = %.4g, %.4g' % (r[0], r[2], 2 * np.pi * f(2 * th) / (4 * np.sin(th / 2) ** 4), r[1], r[3])
    print(line, flush=True)
