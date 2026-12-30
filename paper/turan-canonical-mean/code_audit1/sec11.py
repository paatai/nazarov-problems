# Curated by Paata Ivanisvili
# Section 11 of turan-measurable-progressions: constants, and a random test of Theorem 11.1 (all coefficients) with exact mean of log|p| over intervals by fine quadrature.
import numpy as np, mpmath as mp
G = mp.catalan; a = lambda y: mp.quad(lambda u: -mp.log(mp.sin(u)), [0, y]) / y
print('log2-2G/pi', mp.log(2) - 2*G/mp.pi, '> .11;  log(4/3.6)', mp.log(4/mp.mpf('3.6')), ';  a(.7)', a(mp.mpf('.7')), '<= 1.028-log .7 =', 1.028 - mp.log(.7), '< log 4 =', mp.log(4))
print('threshold for D|I| in Remark 11.6:', 4*mp.findroot(lambda y: a(y) - mp.log(4), .698))
rng = np.random.default_rng(5); worst = {}
def test(DI, K, trials=6000):
    best = 0
    for _ in range(trials):
        n = rng.integers(2, 6); lam = np.sort(rng.choice(rng.integers(6, 14), n, replace=False)); c = rng.normal(size=n) + 1j*rng.normal(size=n); c *= 10**rng.uniform(-1, 1, n)
        N = 4000; t = (np.arange(N) + .5)/N; p = abs((c[:, None]*np.exp(1j*DI*lam[:, None]*t)).sum(0)); L = np.log(p + 1e-300)
        o = np.sort(L); m = rng.integers(N//20, N + 1); gm = np.exp(o[:m].mean()); r = m/N       # sublevel set, the worst set of its measure
        q = abs(c)/(np.array([mp.binomial(n-1, j) for j in range(n)], float)*(K/(2*r))**(n-1)*gm); best = max(best, q.max()**(1/(n-1)), (abs(c).sum()/((K/r)**(n-1)*gm))**(1/(n-1)))
    return best
for DI, K in ((2*np.pi, 2.), (np.pi, 3.6), (4.1, 3.6), (9., 3.6), (2.8, 4.), (3.0, 4.)): print('D|I|=%.3f K=%.1f largest quotient per factor %.4f' % (DI, K, test(DI, K)))
