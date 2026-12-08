"""Corollary B' needs r <= pi/2: counterexample for r close to pi (evidence for the audit; single-threaded).

x = north pole, C = great circle in the x1-x3 plane, l = arc of C of length 2r centred at x, w = r,
S = {d(., l) < w/2}. f = -P_n(<e2, .>) with n even. Check that f <= 0 on B(x, r) minus S.
"""
import numpy as np
from scipy.special import eval_legendre
from scipy.optimize import brentq

rng = np.random.default_rng(1)


def theta1(n):
    return brentq(lambda t: eval_legendre(n, np.cos(t)), 1e-9, 2.4048 / (n + 0.5) + 1e-12)


def dist_to_arc(Y, r):
    # arc of C (x1-x3 plane) centred at (0,0,1), angular coordinate phi in [-r, r], point (sin phi, 0, cos phi)
    phi = np.arctan2(Y[:, 0], Y[:, 2])
    proj = np.clip(phi, -r, r)
    P = np.stack([np.sin(proj), np.zeros_like(proj), np.cos(proj)], axis=1)
    d_proj = np.arccos(np.clip(np.sum(Y * P, axis=1), -1, 1))
    # nearest point of the arc: the clipped projection, or an endpoint
    E1 = np.array([np.sin(r), 0, np.cos(r)])
    E2 = np.array([-np.sin(r), 0, np.cos(r)])
    d1 = np.arccos(np.clip(Y @ E1, -1, 1))
    d2 = np.arccos(np.clip(Y @ E2, -1, 1))
    return np.minimum(d_proj, np.minimum(d1, d2))


for n in [10, 20, 40]:
    t1 = theta1(n)
    eta = t1 / 2
    r = np.pi - eta
    w = r
    Y = rng.normal(size=(2_000_000, 3))
    Y /= np.linalg.norm(Y, axis=1)[:, None]
    inB = np.arccos(np.clip(Y[:, 2], -1, 1)) <= r
    offS = dist_to_arc(Y, r) >= w / 2
    sel = Y[inB & offS]
    f = -eval_legendre(n, sel[:, 1])
    print("n=%d theta_{n,1}=%.4f r=pi-%.4f (4j01/(n+1/2)=%.3f): points of B(x,r) off S: %d, max f there = %.4f, "
          "max distance to {+-e2} = %.4f" % (n, t1, eta, 4 * 2.4048 / (n + 0.5), len(sel), f.max(),
                                             np.arccos(np.abs(sel[:, 1])).max()))
