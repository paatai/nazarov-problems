# Curated by Paata Ivanisvili
# Claim B1: sum|c_j| <= 2^(N/m) exp( (1/m) int_F log|f| ) for every F of measure m.
# For fixed f and m the right side is smallest for the sublevel set {|f| <= lambda}; this set is tested.
# Also checks |c_j| <= C(N,j) M(f) (Akhtari-Vaaler, Theorem 1.1).
import numpy as np
from math import comb, log
from scipy.optimize import minimize

rng = np.random.default_rng(1)
L = 1 << 14
t = (np.arange(L) + 0.5) / L

def logratio(c, m_exp, ms):
    f = np.exp(2j * np.pi * np.outer(t, m_exp)) @ c
    la = np.sort(np.log(np.abs(f) + 1e-300))
    N = len(c) - 1
    W = np.log(np.abs(c).sum())
    out = []
    for m in ms:
        n = max(1, int(round(m * L)))
        out.append(W - (N / m) * log(2) - la[:n].mean())   # must be <= 0
    mahler = la.mean()
    av = max(np.log(abs(c[j]) + 1e-300) - log(comb(N, j)) - mahler for j in range(N + 1))
    return max(out), av

ms = [0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.9, 1.0]
worst, worst_av = -1e9, -1e9
for trial in range(400):
    N = int(rng.integers(1, 9))
    e = np.sort(rng.choice(np.arange(0, 40), N + 1, replace=False))
    c = (rng.normal(size=N + 1) + 1j * rng.normal(size=N + 1)) * np.exp(rng.normal(size=N + 1))
    a, b = logratio(c, e, ms)
    worst, worst_av = max(worst, a), max(worst_av, b)
print("random sparse polynomials: max of log(lhs/rhs) = %.4f (B1), %.4f (Theorem 1.1); both must be <= 0" % (worst, worst_av))
for N in [1, 2, 4, 8, 16]:                      # f = (1+z)^N: log|f| = N log|2 cos(pi t)| exactly
    la = np.sort(N * np.log(np.abs(2 * np.cos(np.pi * t))))
    r = [N * log(2) - (N / m) * log(2) - la[: int(round(m * L))].mean() for m in ms]
    print("(1+z)^%d: m=1 -> %.5f (equality expected), max over m<1 -> %.4f" % (N, r[-1], max(r[:-1])))
best = -1e9
for trial in range(3):
    N = int(rng.integers(2, 6))
    e = np.sort(rng.choice(np.arange(0, 14), N + 1, replace=False))
    obj = lambda z: -logratio(z[: N + 1] + 1j * z[N + 1:], e, ms)[0]
    r = minimize(obj, rng.normal(size=2 * N + 2), method="Nelder-Mead", options={"maxiter": 300})
    best = max(best, -r.fun)
print("after optimisation over the coefficients: max of log(lhs/rhs) = %.4f" % best)
