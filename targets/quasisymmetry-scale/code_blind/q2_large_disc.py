"""Q2, last sentence, fails for caps larger than a hemisphere (evidence for the analytic example).

n even >= 4, th = theta_{n,1}.  x = (1,0,0), Gamma = equator {x3=0}, ell = arc of Gamma centred at x with
half-length r = pi - th/4, w/2 = pi/2 - th/2, S = {dist(., ell) < w/2}, D = B(x, r).
Then r > 2 th + w/2, but f = -P_n(x3) (nonzero, in H_n) is <= 0 on D \\ S.
"""
import numpy as np
from scipy.special import roots_legendre, eval_legendre

rng = np.random.default_rng(0)


def dist_to_arc(Y, r):
    t = np.arctan2(Y[:, 1], Y[:, 0])
    d_gc = np.arcsin(np.clip(np.abs(Y[:, 2]), 0, 1))
    e1 = np.array([np.cos(r), np.sin(r), 0.0])
    e2 = np.array([np.cos(r), -np.sin(r), 0.0])
    d_end = np.minimum(np.arccos(np.clip(Y @ e1, -1, 1)), np.arccos(np.clip(Y @ e2, -1, 1)))
    return np.where(np.abs(t) <= r, d_gc, d_end)


for n in (4, 6, 10, 30):
    th = np.arccos(roots_legendre(n)[0].max())
    r = np.pi - th / 4
    half_w = np.pi / 2 - th / 2
    hyp = r > 2 * th + half_w
    # random points + points concentrated near the poles (where D \ S lives)
    Y = rng.normal(size=(400000, 3))
    P = rng.normal(size=(400000, 3)) * np.array([0.6 * th, 0.6 * th, 1.0])
    P[:, 2] = np.abs(P[:, 2]) * np.sign(rng.normal(size=400000)) + np.sign(rng.normal(size=400000)) * 3
    Y = np.vstack([Y, P])
    Y /= np.linalg.norm(Y, axis=1, keepdims=True)
    inD = np.arccos(np.clip(Y[:, 0], -1, 1)) <= r
    outS = dist_to_arc(Y, r) >= half_w
    sel = inD & outS
    f = -eval_legendre(n, Y[:, 2])
    maxdist_pole = np.arccos(np.clip(np.abs(Y[sel, 2]), -1, 1)).max()
    print("n=%2d th=%.4f r=%.4f w/2=%.4f  hyp r>2th+w/2: %s  #pts in D\\S=%d  max f on D\\S=%.3e  "
          "max dist to poles=%.4f (< th: %s)" % (n, th, r, half_w, hyp, sel.sum(), f[sel].max(), maxdist_pole,
                                                  maxdist_pole < th))
