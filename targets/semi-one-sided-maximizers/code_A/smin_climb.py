# Curated by Paata Ivanisvili
"""Usage: smin_climb.py seconds seed [nmax topmax min_mass].
Search for violations of (S-min): min_{supp mu} |v|^2 <= Psi_n(|v|_2^2), n = |K|, v = minimizer for cost_mu(K), over all measures (floating point,
evidence only).  Psi_n(sum_{q<=n} E_q(t)^2) = (sum_{q<=n} E_q(t))^2.  For comparison the same quotient with the average int |v|^2 dmubar in place of the
minimum (this is (S), which is false).  Candidates with the largest quotients are recomputed with 200 bits (mpmath)."""
import sys, time, warnings
import numpy as np
from scipy.optimize import minimize
from maxi import solve, val, cost2
import mpmath as mp
warnings.filterwarnings('ignore')
def E(M, n):
    e = [1.0]
    for q in range(1, n + 1): e.append(2 * M / q * sum(j * e[q - j] for j in range(1, q + 1)))
    return e
def psi(c, n):
    lo, hi = 0.0, 1.0
    while sum(x * x for x in E(hi, n)) < c: hi *= 2
    for _ in range(100):
        t = (lo + hi) / 2
        if sum(x * x for x in E(t, n)) < c: lo = t
        else: hi = t
    return sum(E((lo + hi) / 2, n)) ** 2
def quotients(t, m, K):
    v = solve(t, m, K); a = np.abs(val(v, t)) ** 2; p = psi(cost2(v), len(K)); return a.min() / p, float(np.dot(a, m) / m.sum()) / p
def exact(t, m, K, bits=200):
    """the same minimum quotient in multiple precision"""
    mp.mp.prec = bits; N = max(K); T = [mp.mpf(float(x)) for x in t]; W = [mp.mpf(float(x)) for x in m]
    mu = [sum(w * mp.expj(-2 * mp.pi * q * x) for x, w in zip(T, W)) for q in range(N + 1)]; d = [mp.mpc(1)]
    for k in range(1, N + 1): d.append(-mp.mpf(2) / k * sum(q * mu[q] * d[k - q] for q in range(1, k + 1)))
    idx = [0] + list(K); C = {j: [mp.conj(d[j - i]) if i <= j else mp.mpc(0) for i in range(N + 1)] for j in idx}
    A = mp.matrix(len(idx)); b = mp.matrix(len(idx), 1); b[0] = 1
    for r, i in enumerate(idx):
        for s, j in enumerate(idx): A[r, s] = sum(C[j][l] * mp.conj(C[i][l]) for l in range(N + 1))
    q = mp.lu_solve(A, b); v = [sum(q[s] * C[j][l] for s, j in enumerate(idx)) for l in range(N + 1)]
    c = sum(abs(x) ** 2 for x in v); at = min(abs(sum(v[l] * mp.expj(2 * mp.pi * l * x) for l in range(N + 1))) ** 2 for x in T)
    n = len(K); e = lambda M: [mp.mpf(1)] if n == 0 else (lambda L: L)(_E(M, n))
    lo, hi = mp.mpf(0), mp.mpf(1)
    while sum(x * x for x in _E(hi, n)) < c: hi *= 2
    for _ in range(bits):
        t0 = (lo + hi) / 2
        if sum(x * x for x in _E(t0, n)) < c: lo = t0
        else: hi = t0
    return at / sum(_E((lo + hi) / 2, n)) ** 2
def _E(M, n):
    e = [mp.mpf(1)]
    for q in range(1, n + 1): e.append(2 * M / q * sum(j * e[q - j] for j in range(1, q + 1)))
    return e
if __name__ == '__main__':
    seconds = float(sys.argv[1]); rng = np.random.default_rng(int(sys.argv[2])); nmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4; topmax = int(sys.argv[4]) if len(sys.argv) > 4 else 20; lmin = np.log(float(sys.argv[5])) if len(sys.argv) > 5 else -50.; T0 = time.time(); best = []; smax = 0; nc = 0
    while time.time() - T0 < seconds:
        n = int(rng.integers(1, nmax + 1)); top = int(rng.integers(n, topmax + 1)); K = sorted(rng.choice(np.arange(1, top + 1), n, replace=False).tolist()); J = int(rng.integers(1, min(top, 6) + 1))
        x0 = np.concatenate([rng.random(J), rng.normal(0, 1, J), [rng.uniform(-1, 2.6)]])
        def f(x):
            m = np.exp(x[J:2 * J] - x[J:2 * J].max()); m = m / m.sum() * np.exp(np.clip(x[-1], lmin, 3.2)); return -quotients(x[:J] % 1, m, K)[0]
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=1500, maxfev=2000, xatol=1e-7, fatol=1e-10)); nc += 1
        x = r.x; m = np.exp(x[J:2 * J] - x[J:2 * J].max()); m = m / m.sum() * np.exp(np.clip(x[-1], lmin, 3.2)); t = x[:J] % 1
        q = quotients(t, m, K); smax = max(smax, q[1]); best.append((q[0], K, float(m.sum()), J, t, m, cost2(solve(t, m, K))))
    best.sort(key=lambda b: -b[0]); nd = [b for b in best if b[6] > 1.5]; print('%d climbs; largest min-quotient %.10f; largest average quotient seen on the way %.4f' % (nc, best[0][0], smax))
    print('largest min-quotient among climbs with |v|^2 > 1.5 (%d of them): %.6f' % (len(nd), max([b[0] for b in nd], default=float('nan'))))
    for b in best[:6]: print('  %.10f (200 bits: %s) K=%s M=%.3f atoms=%d |v|^2=%.6f' % (b[0], mp.nstr(exact(b[4], b[5], b[1]), 12), b[1], b[2], b[3], b[6]))
