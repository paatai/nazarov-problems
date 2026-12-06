"""c05: (a) check the 2^{-j}-weighted two-solution identity
     d/dt sum_j 2^{-j}(u_j-v_j)^2 = (f-g)*2(u_0-v_0)... (same forcing: 0) - sum_j 2^{-j}(u_{j+1}+v_{j+1})(u_j-v_j)^2;
(b) explicit site-wise constants from the weighted relative entropy (Theorem S)."""
import numpy as np
from coreC import run_snaps

rng = np.random.default_rng(5)
dt = 1e-3; N = 300; NM = N - 80; every = 5
for trial in range(3):
    T = 20.0; ns = int(T / dt)
    blocks = rng.integers(0, 2, size=int(T / 0.53) + 2).astype(float) if trial == 2 else np.ones(int(T / 0.53) + 2)
    sv = blocks[(np.arange(ns) * dt / 0.53).astype(int)]
    u0 = rng.random(N); v0 = np.zeros(N) if trial == 0 else rng.random(N)
    U = run_snaps(u0, sv, dt, every); V = run_snaps(v0, sv, dt, every)
    w = 0.5 ** np.arange(NM)
    E = ((U[:, :NM] - V[:, :NM]) ** 2 * w).sum(axis=1)
    pred = -(((U[:, 1:NM + 1] + V[:, 1:NM + 1]) * (U[:, :NM] - V[:, :NM]) ** 2) * w).sum(axis=1)
    fd = (E[2:] - E[:-2]) / (2 * every * dt)
    print("two-solution 2^-j identity, trial %d: |fd-pred| = %.1e, E(0)=%.3f, E(T)=%.2e, max increment %.1e"
          % (trial, np.abs(fd - pred[1:-1]).max(), E[0], E[-1], np.diff(E).max()))


def site_bound_any_f(k):
    """min over c, theta of c + theta^{-k/2} sqrt(max(W0, W*)) for arbitrary f in [0,1], data in [0,1]."""
    best = np.inf
    for c in np.linspace(0.3, 1.0, 141):
        F = max(c * c, 1 - c * c); m = max(c, 1 - c)
        for th in np.linspace(0.5, 0.99999, 4000):
            kap = c * (1 - th) / th
            Ws = 4 * F * F / (c * c) if th <= 2 / 3 else F * F / (kap * (c - kap))
            W = max(m * m / (1 - th), Ws)
            b = c + th ** (-k / 2) * np.sqrt(W)
            if b < best:
                best = b
    return best


for k in [0, 1, 2, 5, 10, 100, 1000]:
    print("k=%5d: any f: u_k <= %.3f ; f==1 (flat+halving weight): u_k <= %.3f" % (k, site_bound_any_f(k), 1 + np.sqrt(k + 2)))
# largest k with bound <= 100 (any f): bisection on monotone bound
lo, hi = 100, 20000
while hi - lo > 1:
    mid = (lo + hi) // 2
    if site_bound_any_f(mid) <= 100:
        lo = mid
    else:
        hi = mid
print("any f: u_k(t) <= 100 for all t and all k <= %d ; f==1: for all k <= %d" % (lo, int(99 ** 2 - 2)))
