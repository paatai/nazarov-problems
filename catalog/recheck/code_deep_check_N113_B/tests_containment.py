# Curated by Paata Ivanisvili
"""Adversarial search (floating point): bodies of revolution T in R^n with C_T = I and T contained in gamma*Gamma(T), gamma < 1.
Lemma 5.2 excludes them for A = vol(T)/vol(B) >= A_0 (and gamma <= A^zeta).  We minimise k(T) = max r/h_{Gamma T} over
r = exp(sum a_j G_j(t)/G_j(1)), j = 4,...,12 (convexity not imposed, so the search is wider), with A <= A_cap to keep away from the ball."""
import numpy as np, sys
from scipy.special import roots_gegenbauer, eval_gegenbauer, gammaln
from scipy.optimize import minimize
rng = np.random.default_rng(1)
def setup(n, N=80):
    x, w = roots_gegenbauer(N, (n-2)/2); w = w/w.sum(); lam = (n-2)/2
    J = list(range(0, 41, 2)); G = {j: eval_gegenbauer(j, lam, x)/eval_gegenbauer(j, lam, 1.) for j in J}; g2 = {j: (w*G[j]**2).sum() for j in J}
    c = {0: 1.}
    for j in J[:-1]: c[j+2] = -(j-1)/(n+j+1)*c[j]
    return x, w, J, G, g2, c
def k_of(n, S, a, deg):
    x, w, J, G, g2, c = S; prof = lambda t: sum(ai*eval_gegenbauer(j, (n-2)/2, t)/eval_gegenbauer(j, (n-2)/2, 1.) for ai, j in zip(a, deg))
    s1 = s2 = 0.; lr = lambda t: prof(t)
    for _ in range(6):                      # covariance position
        q = lambda t: np.exp(2*s1)*t*t+np.exp(2*s2)*(1-t*t); lr = lambda t: prof(t*np.exp(s1)/np.sqrt(q(t)))-.5*np.log(q(t))
        r = np.exp(lr(x)); V = (w*r**n).sum(); c1 = n*(w*r**(n+2)*x*x).sum()/V; c2 = n*(w*r**(n+2)*(1-x*x)).sum()/(n-1)/V; s1 += .5*np.log(c1); s2 += .5*np.log(c2)
    D = r**(n+1); h = sum(c[j]*(w*D*G[j]).sum()/g2[j]*G[j] for j in J)/V; return (r/h).max(), V
for n in (3, 6, 10, 22):
    S = setup(n); deg = [4, 6, 8, 10, 12]; best = (9, None)
    for cap in (.98, .9):
        res = []
        for trial in range(12):
            f = lambda a: (lambda kv: kv[0]+50*max(kv[1]-cap, 0))(k_of(n, S, a, deg)) if np.abs(a).max() < 1.5 else 9.
            o = minimize(f, rng.normal(size=5)*rng.choice([.05, .2]), method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-5, fatol=1e-7)); res.append((o.fun, k_of(n, S, o.x, deg)))
        b = min(res, key=lambda q: q[0]); print("n=%d, A <= %.2f: smallest k(T) found = %.5f (A = %.4f)" % (n, cap, b[1][0], b[1][1]), flush=True)
