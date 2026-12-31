"""Curated by Paata Ivanisvili
Independent numerical test (no proof) of (T8): S = K u N, N within 1/4 of K, T arbitrary, |T| = 1:
rate(S,T) against rate(S,[0,1]) (limit m(S)); (T8) says that no T beats the interval (up to O(log t/t))."""
import numpy as np, time
from step2_rates import A, loginvdelta
rng = np.random.default_rng(5)
t1, t2, dens = 10, 20, 60
def rate(S, T):
    return (loginvdelta(S, T, t2, dens)-loginvdelta(S, T, t1, dens))/(2*np.pi*(t2-t1))
Ns = [[(0.55, 0.65)], [(-0.74, -0.6), (0.52, 0.6)], [(0.51, 0.53), (0.58, 0.62), (0.7, 0.75)]]
t0 = time.time()
for N in Ns:
    S = A((-0.5, 0.5), *N)
    base = rate(S, A((-0.5, 0.5)))
    size = 1+sum(b-a for a, b in N)
    print('N', N, '|S|/2 %.3f  rate(S, interval) %.4f' % (size/2, base), flush=True)
    worst = -9
    for k in range(12):
        n = int(rng.integers(2, 5))
        L = rng.dirichlet(np.ones(n)*1.5)
        gaps = np.exp(rng.uniform(np.log(.01), np.log(1.5), n-1))
        T = []; x = 0.0
        for i in range(n):
            T.append((round(x, 6), round(x+L[i], 6))); x += L[i]+(gaps[i] if i < n-1 else 0)
        tot = sum(b-a for a, b in T)
        rr = rate(S, A(*T))
        worst = max(worst, rr-base)
    print('   12 random T (2 to 4 components, |T| = 1): largest rate(S,T)-rate(S,interval) = %.4f   %.0fs' % (worst, time.time()-t0), flush=True)
