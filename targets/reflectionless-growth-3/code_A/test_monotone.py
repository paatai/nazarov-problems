"""Sanity check (no proof uses it): gap ratios of equilibria of the first n and the first n+1 particles
(same ordered weights, harmonic confinement), as a function of the index of the gap.
Equilibrium: sum_{j != i} w_j k(p_i-p_j) = theta p_i + c.  Damped Newton on the convex energy."""
# Curated by Paata Ivanisvili
import numpy as np
rng = np.random.default_rng(1)

def equilibrium(w, beta, p0=None):
    n = len(w)
    p = np.cumsum(np.r_[0, 0.5*(w[1:]+w[:-1])]) if p0 is None else p0.copy()
    p = p/p[-1]*n
    p -= (w@p)/w.sum()
    def energy(p):
        d = np.abs(p[:,None]-p[None,:])
        return -0.5*w@(d**(1-beta))@w/(1-beta) + 0.5*w@p**2
    for it in range(500):
        d = p[:,None]-p[None,:]
        ad = np.abs(d)+np.eye(n)
        F = (np.sign(d)*ad**(-beta))@w - p
        A = beta*ad**(-1-beta); np.fill_diagonal(A,0)
        L = -A*w[None,:]*w[:,None]
        L[np.diag_indices(n)] = -L.sum(1)+w
        s = np.linalg.solve(L, w*F)
        t = 1.0
        g = np.diff(p); ds = np.diff(s)
        neg = ds < 0
        if neg.any(): t = min(1.0, 0.9*np.min(-g[neg]/ds[neg]))
        e0 = energy(p)
        while energy(p+t*s) > e0 + 1e-13*abs(e0) and t > 1e-12: t *= 0.5
        p = p+t*s
        if np.max(np.abs(F)) < 1e-11*max(1,np.max(np.abs(p))): break
    return p, np.max(np.abs(F))

worst = 0
if __name__ != "__main__": TRIALS = 0
else: TRIALS = 60
for beta in (0.15,0.5,0.85):
    for trial in range(TRIALS):
        n = rng.integers(4,25)
        w = np.exp(rng.uniform(-3,3,n+1)*rng.choice([0.1,0.5,1]))
        p1, r1 = equilibrium(w[:-1], beta)
        p2, r2 = equilibrium(w, beta)
        g1, g2 = np.diff(p1), np.diff(p2)[:n-1]
        r = g2/g1; r = r/r[0]
        inc = np.diff(r)
        worst = max(worst, inc.max()/r.max())
        if trial < 2: print(beta, n, "res", f"{r1:.1e} {r2:.1e}", "ratios", np.round(r,4)[:12])
if TRIALS: print("largest increase of the ratio g(n+1 particles)/g(n particles) along the gaps (rounding level = monotone decreasing):", worst)
