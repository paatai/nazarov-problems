# Curated by Paata Ivanisvili
# Hostile audit of n129_C4, Lemma 3.1: (i) renewal density u of the law of xi = log(1/sigma), sigma arcsine: decreasing, u(oo) = 1/log 4,
# u(t) = O(t^{-1/2}); (ii) the identity psi(rho0-eta)-psi(rho0) = ... for a real p; (iii) V for random real sums: is V > m log 4 possible,
# and where is the supremum attained (b = a or b < a)?
import sys
sys.path.insert(0, '/tmp/pylib')
import mpmath as mp, numpy as np
mp.mp.dps = 25
fh = lambda l: mp.gamma(l+mp.mpf(1)/2)/(mp.sqrt(mp.pi)*mp.gamma(l+1))
uh = lambda l: fh(l)/(1-fh(l))
u = lambda t: mp.invertlaplace(uh, t, method='talbot')
ts = [0.01, .03, .1, .3, .6, 1, 2, 3, 5, 8]
v = [u(t) for t in ts]
print('u(t):', [mp.nstr(x, 7) for x in v], ' 1/log 4 =', mp.nstr(1/mp.log(4), 8))
print('decreasing:', all(v[i] > v[i+1] for i in range(len(v)-1)), '  sqrt(t) u(t) at .01:', mp.nstr(mp.sqrt(.01)*v[0], 6), ' pi^{-1} =', mp.nstr(1/mp.pi, 6))
# (iii) canonical functional on intervals:  D(a,b) = h(b)-int h dw_[a,e]-m log((e-b)/(e-a)), e = 0 (translation), scale free in the frequencies
th = (np.arange(4000)+.5)*np.pi/4000; sg = np.sin(th/2)**2
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
top = {}
for t in range(1500):
    m = int(rng.integers(1, 6)); n = m+1
    lam = np.sort(rng.uniform(-1, 1, n))*rng.choice([1, 3, 10])*m
    # choose m real zeros near the right end or random, solve for coefficients
    z = -np.sort(rng.uniform(0, 1, m))*rng.choice([.3, 1, 2])
    A = np.exp(1j*np.outer(z, lam)); U, S, Vh = np.linalg.svd(A); c = np.conj(Vh[-1])
    P = lambda x: np.abs(np.exp(1j*np.multiply.outer(x, lam)) @ c)
    La = np.exp(np.linspace(np.log(.02), np.log(6), 60))
    I = np.array([np.mean(np.log(P(-L*sg)+1e-300)) for L in La])       # mean over E = [-L,0]
    best = (-9,)
    for i, L in enumerate(La):
        b = np.concatenate([[-L], -L*np.exp(np.linspace(1e-3, 3, 200))])
        f = np.log(P(b)+1e-300)-I[i]-m*np.log(-b/L)
        j = int(np.argmax(f))
        if f[j] > best[0]: best = (f[j], L, b[j], j)
    q = best[0]/(m*np.log(4))
    if q > top.get(m, (0,))[0]: top[m] = (q, best[1], best[2], 'b=a' if best[3] == 0 else 'b<a')
for m in sorted(top): print('m=%d  largest V/(m log 4) = %.4f  |E|=%.3f b=%.3f  %s' % (m, *top[m]))
