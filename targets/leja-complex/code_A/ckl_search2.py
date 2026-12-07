"""Stronger search for the weak complex Key Lemma  I_tau <= C (q D/Delta)^A :
simulated annealing on configurations y_0=0, 1<=|y_j|<=R (j<q), |y_q|<=R; reports max log I and log I / log q.
Also the golden-rotation family on the unit circle (D/Delta = 1), whose log I grows with q.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from ikey import log_I
from ckl_search import project

np.seterr(divide="ignore")


def anneal(q, R, tau, iters, rng, T0=0.5):
    y = project(np.concatenate([[0], rng.uniform(1, R, q) * np.exp(2j * np.pi * rng.random(q))]), R)
    cur = log_I(y, tau)
    best, by = cur, y
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-3
        z = y.copy()
        k = rng.integers(1, q + 1, size=rng.integers(1, 3))
        sc = 0.5 * (1 - it / iters) + 0.02
        z[k] += sc * (rng.normal(size=len(k)) + 1j * rng.normal(size=len(k)))
        z = project(z, R)
        v = log_I(z, tau)
        if not np.isfinite(v):
            continue
        if v > cur or rng.random() < np.exp((v - cur) / T):
            y, cur = z, v
            if v > best:
                best, by = v, z
    return best, by


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    phi = (np.sqrt(5) - 1) / 2
    print("golden rotation on unit circle, y_0=0 (D/Delta=1), tau=1:")
    for q in (10, 40, 160, 640, 2560):
        y = np.concatenate([[0], np.exp(2j * np.pi * phi * np.arange(q))])
        v = log_I(y)
        print("  q=%5d  log I=%.3f  log I/log q=%.3f" % (q, v, v / np.log(q)))
    for tau in (1.0, 0.5):
        for q in (10, 20, 40, 80):
            vals = [anneal(q, 2.0, tau, 30000, rng)[0] for _ in range(2)]
            m = max(vals)
            print("anneal tau=%.1f R=2 q=%3d  max log I=%.3f  /q=%.3f  /log q=%.3f" % (tau, q, m, m / q, m / np.log(q)), flush=True)
