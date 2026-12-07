"""Numerical check of the fold-point formula c*(w) (numerical evidence for an identity that is proved by hand)."""
import numpy as np
from n3lib import *

def cstar(w):
    P = istereo(w); Q = istereo(1 / w ** 2)
    k2 = (1 + abs(w) ** 4) / (2 * abs(w) * (1 + abs(w) ** 2))     # 1/|h0'|_0(w) = kappa^2
    tau = 0.5 * np.log(k2)
    p = np.concatenate([[1.0], P]); q = np.concatenate([[1.0], Q])
    mink = lambda a, b: -a[0] * b[0] + a[1:] @ b[1:]
    X = (np.exp(-tau) * p + np.exp(tau) * q) / np.sqrt(-2 * mink(p, q))
    return X[1:] / (1 + X[0])          # ball model point

def config_from_ball(cb):
    """Moebius M (2x2) mapping the ball point cb to the origin, as a map of the boundary sphere; returns A = M^{-1}?"""
    r = np.linalg.norm(cb)
    if r < 1e-14:
        return np.eye(2, dtype=complex)
    u = cb / r; s = 2 * np.arctanh(r)          # hyperbolic distance
    zeta = stereo(u)
    k = np.array([[np.conj(zeta), 1], [1, -zeta]], complex)   # k(u) = infinity
    a = np.diag([np.exp(-s / 2), np.exp(s / 2)]).astype(complex)  # w -> e^{-s} w moves the point at distance s towards infinity to the origin
    return np.linalg.inv(k) @ a @ k

rng = np.random.default_rng(5)
worst = 0
for it in range(300):
    w = np.sqrt(rng.uniform(0.01, 0.99)) * np.exp(1j * rng.uniform(0, 2 * np.pi)) * (1 if rng.uniform() < 0.5 else 1 / rng.uniform(0.2, 0.99) ** 2)
    cb = cstar(w)
    M = config_from_ball(cb)      # M maps cb to the origin; configuration a_j = M(omega^j); point x = M(w)
    A = np.array([istereo(mob(M, om ** j)) for j in range(3)])
    al = np.array([mob(M, om ** j) for j in range(3)])
    z = mob(M, w)
    # check z is a critical point with |R'| = 1
    e1, e2, e3 = al.sum(), al[0]*al[1] + al[0]*al[2] + al[1]*al[2], al.prod()
    p = lambda t: t ** 3 - e1 * t ** 2 + e2 * t - e3
    dp = lambda t: 3 * t ** 2 - 2 * e1 * t + e2
    R = lambda t: dp(t) / (3 * p(t) - t * dp(t))
    hh = 1e-6
    Rp = (R(z + hh) - R(z - hh)) / (2 * hh)
    g = np.linalg.norm(sgrad(istereo(z), A))
    inCh0 = cb[2] > 0 and 0 < np.degrees(np.arctan2(cb[1], cb[0])) < 60
    inS0in = abs(w) < 1 and 0 < np.degrees(np.angle(w)) < 60
    worst = max(worst, abs(abs(Rp) - 1), g / 1e3)
    if inCh0 != inS0in:
        print('MISMATCH', w, cb)
print('max | |R\'|-1 | (and grad/1e3):', worst)
