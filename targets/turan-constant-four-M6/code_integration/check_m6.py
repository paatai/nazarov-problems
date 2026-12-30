# Curated by Paata Ivanisvili
# Integrator's tests for Theorem M6 (a), (c) and for the corrected number in Lemma 9B.3. Tests, not proofs.
# (1) log 2 - 2G/pi > 0.11 (G = Catalan's constant).
# (2) p(x) = sum c_j e^{i D m_j x}, m_j different integers, I = [0,1], E = union of at most 4 intervals. Statement:
#     log sum|c_j| - mean_E log|p| <= (n-1) log(K/|E|), K = 4 if D >= 2.8 and K = 2 if D = 2 pi. Local search for the largest value of
#     (log sum|c_j| - mean_E log|p|)/(n-1) - log(1/|E|); it must not exceed log K.
#     K = 2 holds also for D = 4 pi: apply the case of one period to the two halves of I and use the concavity of log.
# (3) n = 2, E = I, p(x) = 1 - e^{iD(x-1/2)}: the exact constant exp(log 2 - int_0^1 log|p|). It is below 4 only for D > 2.7937.
import numpy as np, sys, time
from math import log, pi
G = 0.915965594177219015
print('log 2 - 2G/pi = %.6f' % (log(2)-2*G/pi))
t = (np.arange(400000)+.5)/400000
for D in (2.7, 2.7937, 2.8, pi, 5.0, 2*pi): print('n = 2, E = I, D|I| = %.4f: constant %.4f' % (D, np.exp(log(2)-np.mean(np.log(np.abs(2*np.sin(D*(t-.5)/2)))))))
rng = np.random.default_rng(7); N = 6000
def nodes(ends):                                      # midpoint rule on a union of intervals
    x, w = [], []
    L = sum(b-a for a, b in ends)
    for a, b in ends:
        k = max(20, int(N*(b-a)/L)); h = (b-a)/k; x.append(a+h*(np.arange(k)+.5)); w.append(np.full(k, h))
    return np.concatenate(x), np.concatenate(w), L
def value(par, m, D, k):
    n = len(m); c = par[:n]*np.exp(1j*par[n:2*n]); y = np.sort(np.abs(par[2*n:2*n+2*k]) % 1.0)
    ends = [(y[2*i], y[2*i+1]) for i in range(k) if y[2*i+1]-y[2*i] > 1e-3]
    if not ends or np.abs(c).sum() == 0: return -9
    x, w, L = nodes(ends)
    p = np.abs(np.exp(1j*D*np.outer(x, m)) @ c)
    return (log(np.abs(c).sum())-np.sum(w*np.log(p+1e-300))/L)/(n-1)-log(1/L)
def search(D, tmax):
    best = -9; t0 = time.time()
    while time.time()-t0 < tmax:
        n = int(rng.integers(2, 7)); k = int(rng.integers(1, 5)); m = np.sort(rng.choice(np.arange(0, 4*n), n, replace=False))
        par = np.concatenate([np.exp(rng.normal(size=n)), rng.uniform(0, 2*pi, n), rng.random(2*k)]); v = value(par, m, D, k); s = .3
        for it in range(250):
            q = par+s*rng.normal(size=len(par))*(rng.random(len(par)) < .4)*np.concatenate([np.ones(n), np.ones(n), .3*np.ones(2*k)]); u = value(q, m, D, k)
            if u > v: par, v = q, u; s = min(.5, s*1.3)
            else: s = max(1e-3, s*.97)
        if v > best: best = v; arg = (n, k, list(m))
    return best, arg
T = float(sys.argv[1]) if len(sys.argv) > 1 else 40
for D, K in ((2.8, 4), (pi, 4*np.exp(-.11)), (5.0, 4*np.exp(-.11)), (2*pi, 2), (9.0, 4*np.exp(-.11)), (4*pi, 2)):
    b, a = search(D, T); print('D|I| = %.4f: largest value %.4f, i.e. constant %.4f; allowed %.4f  (n, number of intervals, m) = %s' % (D, b, np.exp(b), K, (a[0], a[1], [int(z) for z in a[2]])), flush=True)
