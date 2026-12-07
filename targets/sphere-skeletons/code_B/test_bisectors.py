"""Numerical test (evidence only): are the bisector rays (30, 150, 330 deg), which h0 maps into the barrier lines,
crossed in one direction by the descending flow for every c in Ch0?  The field direction at w is that of the
g_c-geodesic from w to h0(w); we compute it in the round picture (z = M(w)) and pull it back to the w-chart."""
import numpy as np
from n3lib import *
from check_fold import config_from_ball

def field_dir_w(M, Minv, w):
    z = mob(M, w); hz = mob(M, 1 / w ** 2)
    x = istereo(z); y = istereo(hz)
    v = y - x * (x @ y); v /= np.linalg.norm(v)          # initial tangent of the shorter arc x -> y
    eps = 1e-7
    x2 = x * np.cos(eps) + v * np.sin(eps)
    return (mob(Minv, stereo(x2)) - w) / eps

if __name__ == '__main__':
    rng = np.random.default_rng(3)
    stats = {30: [0, 0], 150: [0, 0], 330: [0, 0]}
    worst = {}
    for it in range(4000):
        # random c in Ch0: hyperbolic distance s, direction uniform in the chamber's solid angle
        s = rng.exponential(1.5)
        th = np.arccos(rng.uniform(0, 1)); ph = rng.uniform(0, np.pi / 3)
        u = np.array([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)])
        cb = np.tanh(s / 2) * u
        M = config_from_ball(cb); Minv = np.linalg.inv(M)
        for ang in (30, 150, 330):
            e = np.exp(1j * np.radians(ang))
            for t in np.exp(rng.uniform(-4, 4, 25)):
                w = t * e
                d = field_dir_w(M, Minv, w)
                sgn = np.sign((np.conj(e) * d).imag)      # + : counterclockwise crossing
                stats[ang][0 if sgn > 0 else 1] += 1
                key = (ang, sgn > 0)
                if key not in worst: worst[key] = (s, np.degrees(th), np.degrees(ph), t)
    print({k: ('ccw', v[0], 'cw', v[1]) for k, v in stats.items()})
    print(worst)
