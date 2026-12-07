"""Search for complex configurations violating a complex Key Lemma:
y_0 = 0, 1 <= |y_j| <= R (1 <= j <= q-1), |y_q| <= R, and log I_tau(y)/q bounded below as q grows (R fixed).
Structured families first, then random-restart hill climbing.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from ikey import log_I

np.seterr(divide="ignore")


def fam_spiral(q, theta, rho=1.0):
    j = np.arange(1, q + 1)
    return np.concatenate([[0], rho ** ((j - 1) % 2) * np.exp(1j * theta * (j - 1))])


def project(y, R):
    z = y.copy()
    a = np.abs(z[1:-1])
    a = np.clip(a, 1.0, R)
    z[1:-1] = a * np.exp(1j * np.angle(z[1:-1]))
    if abs(z[-1]) > R:
        z[-1] *= R / abs(z[-1])
    z[0] = 0
    return z


def climb(q, R, tau, iters, rng):
    y = project(np.concatenate([[0], rng.uniform(1, R, q) * np.exp(2j * np.pi * rng.random(q))]), R)
    best = log_I(y, tau)
    step = 0.3
    for it in range(iters):
        z = y.copy()
        k = rng.integers(1, q + 1, size=rng.integers(1, 4))
        z[k] += step * (rng.normal(size=len(k)) + 1j * rng.normal(size=len(k)))
        z = project(z, R)
        if len(np.unique(np.round(z, 12))) < len(z):
            continue
        v = log_I(z, tau)
        if v > best:
            y, best = z, v
        if it % 2000 == 1999:
            step *= 0.7
    return best, y


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("structured: points on unit circle, y_j = e^{i theta (j-1)}, tau=1")
    for theta in (2 * np.pi / 3, np.pi * (np.sqrt(5) - 1), 2.0, 2.5):
        print("  theta=%.4f " % theta, ["q=%d:%.3f" % (q, log_I(fam_spiral(q, theta)) / q) for q in (20, 80, 320)])
    print("structured: two radii 1 and 2 alternating, angle theta")
    for theta in (2 * np.pi / 3, 2.0, 2.5, np.pi * 0.9):
        print("  theta=%.4f " % theta, ["q=%d:%.3f" % (q, log_I(fam_spiral(q, theta, 2.0)) / q) for q in (20, 80, 320)])
    for tau in (1.0, 0.5):
        for R in (2.0, 4.0):
            for q in (10, 20, 40):
                vals = [climb(q, R, tau, 6000, rng)[0] for _ in range(3)]
                print("climb tau=%.1f R=%.0f q=%d  max log I/q = %.3f   log(R)=%.3f" % (tau, R, q, max(vals) / q, np.log(R)))
