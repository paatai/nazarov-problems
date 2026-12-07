"""Exact computation of I_tau(y_0,...,y_q) (Andrievskii-Nazarov eq. (1)) by dynamic programming,
and a numerical check of the Moebius transfer inequality I_tau(y) <= I_tau(phi(y)) for points on a circle
(phi = Cayley map with pole at the antipode of y_0).

F(j,s) = min over strategies of sum_{i<=j} log|X_i - y_i| + (#switches) log(1/tau), given X_j = y_s (s > j).
F(j,s) = log|y_s - y_j| + min(F(j-1,s), F(j-1,j) + log(1/tau)),  F(0,s) = log|y_s - y_0|.
log I = F(q-1,q) + log(1/tau) - sum_{j=1}^q log|y_0 - y_j|.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np


def log_I(y, tau=1.0):
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    lt = np.log(1.0 / tau)
    # F[s] holds F(j, s) for s > j (entries s <= j unused)
    F = np.log(np.abs(y - y[0]))  # F(0, s)
    for j in range(1, q):
        sw = F[j] + lt  # F(j-1, j) + log(1/tau)
        s = np.arange(j + 1, q + 1)
        F[s] = np.log(np.abs(y[s] - y[j])) + np.minimum(F[s], sw)
    return F[q] + lt - np.sum(np.log(np.abs(y[0] - y[1:])))


def cayley_antipode(y, c=0.0, r=1.0):
    """phi(z) = tan((theta - theta_0)/2) for z = c + r e^{i theta}; pole at the antipode of y[0]."""
    u = (np.asarray(y) - c) / (y[0] - c)
    return np.real(1j * (1 - u) / (1 + u))


def check_transfer(trials=2000, seed=1):
    rng = np.random.default_rng(seed)
    worst = -np.inf
    for t in range(trials):
        q = rng.integers(2, 40)
        tau = rng.choice([1.0, 0.9, 0.5])
        mode = rng.integers(0, 3)
        if mode == 0:
            th = rng.uniform(-np.pi, np.pi, q + 1)
        elif mode == 1:
            th = rng.uniform(-1.2, 1.2, q + 1)
        else:
            th = np.concatenate([[0.0], rng.normal(np.pi, 0.3, q)])
        c, r = complex(rng.normal(), rng.normal()), rng.uniform(0.3, 3)
        y = c + r * np.exp(1j * th)
        t_img = cayley_antipode(y, c, r)
        if not np.all(np.isfinite(t_img)):
            continue
        a, b = log_I(y, tau), log_I(t_img.astype(complex), tau)
        worst = max(worst, a - b)
    return worst


if __name__ == "__main__":
    # sanity: AN example x_0=0, x_j=(-2)^{j-1}, tau=1  ->  I = (3/2)^{q-1}  (Pouchol, Remark 2.1)
    for q in (5, 10, 20):
        x = np.array([0.0] + [(-2.0) ** (j - 1) for j in range(1, q + 1)])
        print("q=%d  log I = %.6f   (q-1) log 1.5 = %.6f" % (q, log_I(x), (q - 1) * np.log(1.5)))
    print("max over trials of log I(circle) - log I(image) =", check_transfer())
