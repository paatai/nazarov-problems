"""Experiment 9: skeleton loop (bridge of the dual graph) for g(z) = z exp(c z), c > 0.

U = log|z| + c Re z - |z|^2/2 = log|z| - |z - c|^2/2 + c^2/2.
Critical points: 1/zbar = z - c  =>  z real, x^2 - c x - 1 = 0:
  x+ = (c + sqrt(c^2+4))/2 > 1  (|q| = 1/x^2 < 1: maximum m),
  x- = (c - sqrt(c^2+4))/2 in (-1,0)  (|q| > 1: saddle s, q < -1 so the ascending direction is vertical).
U -> -infinity at infinity, so ascending curves cannot escape: both ascending separatrices of s end at
the only maximum m (deterministic).  They enclose the basin B(0); S(0) = 1.  Check: area of B(0) = pi.
"""
import numpy as np
from flow import Landscape


def polygon_area(path):
    x, y = path.real, path.imag
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


for c in [0.3, 1.0, 2.0]:
    L = lambda z, c=c: 1 / z + c
    dL = lambda z: -1 / z ** 2
    logabs = lambda z, c=c: np.log(abs(z)) + c * z.real
    ls = Landscape(L, dL, zeros=[0j], logabs=logabs)
    xp, xm = (c + np.sqrt(c * c + 4)) / 2, (c - np.sqrt(c * c + 4)) / 2
    m, s = ls.newton(xp + 0j), ls.newton(xm + 0j)
    cs = ls.classify(s)
    paths = []
    for sg in (1, -1):
        p, st, info = ls.trace(s + 1e-8 * sg * cs['h_asc'], direction=+1, crit=[m], crit_tol=1e-6,
                               rmax=30, tmax=60, max_step=0.002)
        paths.append(p)
        print(f'c={c}: m={m.real:.6f} ({ls.classify(m)["kind"]}), s={s.real:.6f} ({cs["kind"]}); '
              f'ascending separatrix {sg:+d} -> {st} {info}')
    loop = np.concatenate([paths[0], paths[1][::-1]])
    print(f'      area enclosed by the two ascending separatrices = {abs(polygon_area(loop)):.6f}  (pi = {np.pi:.6f})')
