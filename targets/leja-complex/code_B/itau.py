"""Exact evaluation of the Andrievskii-Nazarov quantity

    I_tau(y_0,...,y_q) = min over 0=n_0<n_1<...<n_m=q of
        tau^{-m} prod_{l<m} prod_{n_l<=j<n_{l+1}} |y_{n_{l+1}} - y_j|  /  prod_{j=1}^q |y_0 - y_j| .

Independent implementation (constructor B).  Write sigma(j) = first switching point > j.
G[s] (after processing index j) = min over switching structures on {0..j} with sigma(j) = s of
    sum_{i<=j} log|y_{sigma(i)} - y_i| + log(1/tau) * #(switching points <= j).
Transition j-1 -> j:  either sigma(j-1) = s (no switching point at j) or sigma(j-1) = j (j is a switching point).
"""
import itertools
import numpy as np


def log_itau(y, tau=1.0):
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    if q < 1:
        raise ValueError("need q >= 1")
    c = np.log(1.0 / tau)
    G = np.full(q + 1, np.inf)
    G[1:] = np.log(np.abs(y[1:] - y[0]))          # j = 0: sigma(0) = s
    for j in range(1, q):
        via_switch = G[j] + c                        # sigma(j-1) = j, j becomes a switching point
        s = slice(j + 1, q + 1)
        G[s] = np.log(np.abs(y[s] - y[j])) + np.minimum(G[s], via_switch)
    return G[q] + c - np.sum(np.log(np.abs(y[1:] - y[0])))   # + log(1/tau) for the switching point q


def log_itau_brute(y, tau=1.0):
    """Brute force over all switching sequences (q <= 14)."""
    y = np.asarray(y, dtype=complex)
    q = len(y) - 1
    den = np.sum(np.log(np.abs(y[1:] - y[0])))
    best = np.inf
    inner = list(range(1, q))
    for r in range(len(inner) + 1):
        for S in itertools.combinations(inner, r):
            n = (0,) + S + (q,)
            val = (len(n) - 1) * np.log(1.0 / tau)
            for l in range(len(n) - 1):
                for j in range(n[l], n[l + 1]):
                    val += np.log(abs(y[n[l + 1]] - y[j]))
            best = min(best, val - den)
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    worst = 0.0
    for t in range(300):
        q = int(rng.integers(1, 11))
        tau = float(rng.choice([1.0, 0.8, 0.4]))
        y = rng.normal(size=q + 1) + 1j * rng.normal(size=q + 1)
        worst = max(worst, abs(log_itau(y, tau) - log_itau_brute(y, tau)))
    print("max |DP - brute force| over 300 random configurations:", worst)
    for q in (5, 10, 20):
        x = np.array([0.0] + [(-2.0) ** (j - 1) for j in range(1, q + 1)])
        print("AN/Pouchol example q=%d: log I_1 = %.12f, (q-1) log(3/2) = %.12f" % (q, log_itau(x), (q - 1) * np.log(1.5)))
