# Curated by Paata Ivanisvili
# Sanity check of Theorems A', B: for small N and moderately large L maximize
#   mu(p) = |{t in [0,1] : |p(t)| <= e^{-LN} sup|p|}| * e^L        over sums p with N+1 real frequencies and N real zeros z_k,
# and compare with the Chebyshev value 4*2^{-1/N}/(1+...)  (= 2/(T_N^{-1}(e^{LN})+1) * e^L) for polynomials.
import sys, numpy as np
from scipy.optimize import minimize
N = int(sys.argv[1]); L = float(sys.argv[2]); trials = int(sys.argv[3]); seed = int(sys.argv[4])
rng = np.random.default_rng(seed)
q = np.exp(-L * N)
grid = np.linspace(0, 1, 40001)

def coeff(lam, z):
    # null vector by divided differences would be ill conditioned; use SVD in long double free form
    M = np.exp(1j * np.outer(z, lam))
    vh = np.linalg.svd(M)[2]
    return vh[-1].conj()

def mu(lam, z):
    c = coeff(lam, z)
    v = np.abs(np.exp(1j * np.outer(grid, lam)) @ c)
    m = v.max()
    # linear interpolation of the sublevel set on the grid (log scale is not needed: the set is a union of short intervals)
    a = v <= q * m
    s = a.mean()
    # refine around the zeros: exact crossing by a fine local grid
    tot = 0.0
    idx = np.where(a[1:] != a[:-1])[0]
    return s, m

def f(x):
    lam = np.concatenate([[0.0], np.cumsum(np.abs(x[:N]) + 0.3)])
    z = np.clip(x[N:], 0, 1)
    if np.min(np.diff(np.sort(z))) < 1e-3 / 4 if N > 1 else False:
        z = np.sort(z) + np.arange(N) * 2.5e-4
    try:
        s, m = mu(lam, z)
    except Exception:
        return 0.0
    return -s * np.exp(L)

# Chebyshev value for polynomials: |E| = 2/(1+X), X = T_N^{-1}(1/q) on [-1, X], relative measure 2/(X+1)
X = np.cosh(np.arccosh(1 / q) / N)
cheb = 2 / (X + 1) * np.exp(L)
best = (0, None)
for tr in range(trials):
    kind = rng.integers(0, 3)
    if kind == 0:   # nearly polynomial
        g = rng.uniform(0, 2, size=N)
    elif kind == 1: # progression
        g = np.full(N, rng.uniform(2, 40)) - 0.3
    else:
        g = rng.uniform(0, 60, size=N)
    z0 = rng.uniform(0, 1)
    z = z0 + rng.normal(size=N) * np.exp(-L) * 1.0
    x = np.concatenate([g, z])
    r = minimize(f, x, method='Nelder-Mead', options=dict(maxiter=250, initial_simplex=None, xatol=1e-5, fatol=1e-4))
    if -r.fun > best[0]:
        best = (-r.fun, r.x)
x = best[1]
print('N', N, 'L', L, 'max found |E|e^L = %.4f' % best[0], ' Chebyshev %.4f' % cheb, ' 4*2^{-1/N} = %.4f' % (4 * 2 ** (-1 / N)),
      'lam', np.round(np.concatenate([[0.0], np.cumsum(np.abs(x[:N]) + 0.3)]), 2), 'z', np.round(np.sort(x[N:]), 4))
