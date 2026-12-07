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

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    wr, wg, mism, n = 0, 0, 0, 0
    for it in range(2000):
        w = rng.uniform(0.05, 3) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        cb = cstar(w)
        M = config_from_ball(cb)          # maps cb to the centre; configuration a_j = M(omega^j), point z = M(w)
        al = np.array([mob(M, om ** j) for j in range(3)])
        z = mob(M, w)
        if not (np.all(np.isfinite(al)) and np.isfinite(z)):
            continue
        e1, e2, e3 = al.sum(), al[0] * al[1] + al[0] * al[2] + al[1] * al[2], al.prod()
        p = z ** 3 - e1 * z ** 2 + e2 * z - e3
        dp = 3 * z ** 2 - 2 * e1 * z + e2
        d2p = 6 * z - 2 * e1
        D = 3 * p - z * dp; Dp = 2 * dp - z * d2p
        Rz = dp / D; Rp = (d2p * D - dp * Dp) / D ** 2
        wr = max(wr, abs(abs(Rp) - 1)); wg = max(wg, abs(Rz - np.conj(z)) / (1 + abs(z) ** 2))
        inCh0 = cb[2] > 0 and 0 < np.degrees(np.arctan2(cb[1], cb[0])) < 60
        inS0in = abs(w) < 1 and 0 < np.degrees(np.angle(w)) < 60
        mism += inCh0 != inS0in; n += 1
    print(n, "samples; max ||R'|-1| =", wr, "; max chordal |R(z)-conj z| =", wg, "; Ch0 vs S_0^in mismatches:", mism)
