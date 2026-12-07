"""Exact evaluation of the AN quantity I_tau and of R_n for complex configurations.

I_tau(y_0..y_q) = min over 0=n_0<...<n_m=q of tau^{-m} R_n(y),
R_n(y) = prod_{l<m} prod_{n_l<=j<n_{l+1}} |y_{n_{l+1}}-y_j| / prod_{j=1}^q |y_0-y_j|.
Reference point X_j for j=q-1..0: X_{q-1}=y_q, X_{j-1} in {X_j, y_j} (switch costs a factor 1/tau).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np


def log_I_tau(y, tau=1.0, return_path=False):
    """log I_tau(y) by dynamic programming over the current reference index (O(q^2))."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    if q < 1:
        raise ValueError("need q>=1")
    lt = np.log(1.0 / tau)
    # cost[r] for reference index r; inactive = +inf
    cost = np.full(q + 1, np.inf)
    cost[q] = lt
    parent = [None] * q  # for path reconstruction: at step j, best predecessor of the switch state
    for j in range(q - 1, -1, -1):
        act = np.arange(j + 1, q + 1)
        cost[act] += np.log(np.abs(y[act] - y[j]))
        if j >= 1:
            r = int(np.argmin(cost))
            parent[j] = r
            cost[j] = cost[r] + lt  # switching to reference y_j for step j-1
    best = float(np.min(cost))
    val = best - float(np.sum(np.log(np.abs(y[0] - y[1:]))))
    if not return_path:
        return val
    return val, cost


def R_n(y, nvec):
    """Direct evaluation of R_n(y) for a switching sequence nvec=(0=n_0<...<n_m=q)."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    assert nvec[0] == 0 and nvec[-1] == q and all(a < b for a, b in zip(nvec, nvec[1:]))
    num = 0.0
    for l in range(len(nvec) - 1):
        ref = y[nvec[l + 1]]
        for j in range(nvec[l], nvec[l + 1]):
            num += np.log(abs(ref - y[j]))
    den = np.sum(np.log(np.abs(y[0] - y[1:])))
    return np.exp(num - den)


def brute_I_tau(y, tau=1.0):
    """Brute force over all 2^{q-1} switching sequences (small q only)."""
    q = len(y) - 1
    best = np.inf
    inner = list(range(1, q))
    for mask in range(1 << (q - 1)):
        nvec = [0] + [inner[i] for i in range(q - 1) if mask >> i & 1] + [q]
        m = len(nvec) - 1
        best = min(best, tau ** (-m) * R_n(y, nvec))
    return best


def e_exponents(q, nvec):
    """Exponents e_i (i=1..q) of L1(a): e_i = #{j: X_j=y_i} for i<q, e_q = that count minus 1."""
    c = np.zeros(q + 1, dtype=int)
    for l in range(len(nvec) - 1):
        c[nvec[l + 1]] += nvec[l + 1] - nvec[l]
    e = c.copy()
    e[q] -= 1
    return e[1:]


LAM = None


def lam_AN():
    """lambda: positive root of e^{e^l}(e^l-1)=1."""
    global LAM
    if LAM is None:
        from scipy.optimize import brentq
        LAM = brentq(lambda l: np.exp(np.exp(l)) * (np.exp(l) - 1) - 1, 0.01, 1.0, xtol=1e-15)
    return LAM


def kappa(tau):
    return 9.0 / 8.0 + 2.0 / lam_AN() * np.log(1.0 / tau)
