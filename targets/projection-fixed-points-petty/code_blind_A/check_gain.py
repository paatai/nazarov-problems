"""spectral check: min over directions of 2 int dW min((u.e)^2/s^2,1) in isotropic position; simulation of the map T on point clouds"""
import numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(0)
def iso(dirs, W1):
    def J(p):
        L = np.array([[np.exp(p[0]), 0], [p[1], np.exp(-p[0])]]); return np.sum(W1 * np.log(np.sum((dirs @ L.T) ** 2, 1)))
    r = minimize(J, [0, 0], tol=1e-14); p = r.x; return np.array([[np.exp(p[0]), 0], [p[1], np.exp(-p[0])]])
for k in (3, 4, 5, 8):
    for _ in range(3):
        ph = np.sort(rng.random(k) * np.pi); m = rng.random(k) + .05; d = np.c_[np.cos(ph), np.sin(ph)]
        X = np.abs(np.outer(d[:, 0], d[:, 1]) - np.outer(d[:, 1], d[:, 0])); W = X * np.outer(m, m); W /= W.sum(); W1 = W.sum(1)
        L = iso(d, W1); e = d @ L.T; e /= np.linalg.norm(e, axis=1)[:, None]
        S = np.abs(np.outer(e[:, 0], e[:, 1]) - np.outer(e[:, 1], e[:, 0]))
        A = 2 * (e.T * W1) @ e
        us = np.linspace(0, np.pi, 721); g = []
        for u in np.c_[np.cos(us), np.sin(us)]:
            lam2 = (u[0] * -e[:, 1] + u[1] * e[:, 0]) ** 2
            with np.errstate(divide='ignore', invalid='ignore'): q = np.where(S > 1e-12, np.minimum(lam2[None, :] / S ** 2, 1), 0)
            g.append(2 * np.sum(W * q))
        print(k, 'max atom of W_1 %.4f' % W1.max(), ' isotropy error %.1e' % np.abs(A - np.eye(2)).max(), ' min gain g_0 = %.4f' % min(g))
