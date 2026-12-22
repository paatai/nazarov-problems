# Curated by Paata Ivanisvili
"""Hostile audit A5, test 4: Corollary 2 and Lemma 4 (lambda = 0) for non-radial f in dimension 3.
f = sum of truncated poles a_i (1/|x-x_i| - 1/R_i)^+ capped at radius r_i (each is a difference of potentials, so all ball averages are explicit):
the mean of the pole over B(y,r) is computed from the potentials of uniform spheres.  g = M_0 f - f by a search over radii; integrals by Monte Carlo with an importance density."""
import numpy as np
rng = np.random.default_rng(7)
def ball_mean_newton(D, r):
    """mean over B(y,r) of 1/|x-x0|, D=|y-x0|"""
    return np.where(D >= r, 1/np.maximum(D, 1e-300), (3*r*r-D*D)/(2*r**3))
def mean_cap(D, r, rho):
    """mean over B(y,r) of min(1/|x-x0|, 1/rho) = potential of the uniform measure on the sphere of radius rho about x0: average of ball_mean_newton over this sphere"""
    m = 24; c = (np.arange(m)+.5)/m*2-1; s = np.sqrt(np.maximum(D[..., None]**2+rho**2-2*D[..., None]*rho*c, 0)); return ball_mean_newton(s, r[..., None]).mean(-1)
def value(D, a, r0, R0): return a*np.maximum(np.minimum(1/np.maximum(D, 1e-300), 1/r0)-1/R0, 0)
def mean(D, r, a, r0, R0): return a*(mean_cap(D, r, r0)-mean_cap(D, r, R0))      # min(1/|x|,1/r0) - min(1/|x|,1/R0) = truncated pole
res = []
for trial in range(24):
    k = rng.integers(2, 7); X = rng.normal(size=(k, 3))*10**rng.uniform(-1, .7); r0 = 10**rng.uniform(-2.5, -.7, k); R0 = r0*10**rng.uniform(.5, 2.7, k); a = rng.uniform(.2, 1.5, k)
    M = 9000                                                                       # sample: log-uniform distance from a random pole
    i = rng.integers(0, k, M); L = np.stack([np.log(r0*.2), np.log(R0*40)]); ell = rng.uniform(L[0][i], L[1][i]); w = rng.normal(size=(M, 3)); w /= np.linalg.norm(w, axis=1)[:, None]
    y = X[i]+np.exp(ell)[:, None]*w; D = np.linalg.norm(y[:, None]-X[None], axis=2)
    dens = sum(((D[:, j] > .2*r0[j]) & (D[:, j] < 40*R0[j]))/(4*np.pi*D[:, j]**3*(L[1][j]-L[0][j])) for j in range(k))/k
    f = sum(value(D[:, j], a[j], r0[j], R0[j]) for j in range(k)); F = f.copy()
    dd = np.concatenate([D[:, [j]]*np.array([.5, .8, 1.05, 1.3, 1.7, 2.3, 3.5, 6.]) for j in range(k)]+[np.tile(R0*q, (M, 1)) for q in (.5, 1., 1.6)], axis=1)
    for c in range(dd.shape[1]):
        r = np.maximum(dd[:, c], 1e-6); F = np.maximum(F, sum(mean(D[:, j], r, a[j], r0[j], R0[j]) for j in range(k)))
    gain = np.mean((F**3-f**3)/dens); norm = np.mean(f**3/dens)
    sup = 0                                                                          # sup of r^{n-2} * mean over balls centred at the poles and at random points
    for z in list(X)+list(X[rng.integers(0, k, 6)]+rng.normal(size=(6, 3))*.5):
        rr = np.geomspace(1e-2, 300, 60); Dz = np.linalg.norm(z-X, axis=1); sup = max(sup, (rr*sum(mean(np.full(60, Dz[j]), rr, a[j], r0[j], R0[j]) for j in range(k))).max())
    res.append((gain/sup**3, k, norm/sup**3))
res.sort(); print('n=3, lambda=0, 24 random sums of 2-6 truncated poles: smallest (||M_0 f||^3-||f||^3)/sup(r mean)^3 =', np.round([q[0] for q in res[:4]], 2), ' largest:', np.round(res[-1][0], 1), ' range of ||f||^3/sup^3: %.1f .. %.1f' % (min(q[2] for q in res), max(q[2] for q in res)))
