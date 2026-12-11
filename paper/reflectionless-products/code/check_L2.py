"""Constructor L, scratch numerics (evidence only).

(1) Lemma L.2: Phi_1(t + kappa W) >= (1/W) int_t^{t+W} Phi_1 for t >= 0, t + W <= 1, kappa = (1-beta)^(1/beta).
    int_t^{t+W} Phi_1 = Vt(t) - Vt(t+W)  (Vt' = -Phi_1 on (0,1)).
(2) The barrier of Theorem L.4 (one atom W = p m, K particles m): fields at the medium particles are >= 0;
    compare the barrier gap kappa W with the true equilibrium gap (code_J/qmin.py solver).
"""
import sys
import numpy as np
sys.path.insert(0, "../code_J")
from qmin import phi, Vt, minimise


def check_L2(b, nW=200, nt=400):
    kap = (1 - b) ** (1 / b)
    worst = np.inf
    arg = None
    for W in np.geomspace(1e-6, 1 - 1e-9, nW):
        ts = np.concatenate([[0.0], np.geomspace(1e-9, 1 - W, nt)])
        ts = ts[ts <= 1 - W]
        avg = (Vt(ts, b) - Vt(ts + W, b)) / W
        val = phi(ts + kap * W, b) - avg
        # normalise by |avg| + |phi| to get a relative margin
        rel = val / (np.abs(avg) + np.abs(phi(ts + kap * W, b)) + 1e-300)
        i = np.argmin(rel)
        if rel[i] < worst:
            worst, arg = rel[i], (W, ts[i], val[i])
    return kap, worst, arg


def barrier_fields(b, p, K):
    N = K + p
    m = 1.0 / N
    W = p * m
    kap = (1 - b) ** (1 / b)
    g = kap * W
    # barrier: atom at 0, medium at g + j m
    q = np.concatenate([[0.0], g + m * np.arange(K)])
    c = np.concatenate([[W], m * np.ones(K)])
    F = np.array([np.sum(c * phi(q[r] - q, b)) for r in range(1, K + 1)])
    return g, F.min()


def true_gap(b, p, K):
    N = K + p
    m = 1.0 / N
    W = p * m
    q0 = np.concatenate([[0.0], (p + 1) * m / 2 + m * np.arange(K)])
    c = np.concatenate([[W], m * np.ones(K)])
    q, gn = minimise(q0.copy(), c, b)
    return q[1] - q[0], 1 + q[0] - q[-1], gn


if __name__ == "__main__":
    for b in [0.1, 0.3, 0.5, 0.7, 0.9, 0.97]:
        kap, worst, arg = check_L2(b)
        print(f"beta={b}: kappa={kap:.4f}  min relative margin of L.2 = {worst:.3e} at (W,t,val)={arg}", flush=True)
    print()
    for b in [0.3, 0.5, 0.9]:
        for (p, K) in [(2, 50), (5, 100), (20, 200), (100, 300), (400, 100)]:
            g, Fmin = barrier_fields(b, p, K)
            gr, gl, gn = true_gap(b, p, K)
            W = p / (K + p)
            print(f"beta={b} p={p} K={K}: barrier gap/W={g / W:.4f} min barrier field={Fmin:.3e} | "
                  f"true gaps/W = {gr / W:.4f},{gl / W:.4f} (residual {gn:.1e})", flush=True)
