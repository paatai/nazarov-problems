"""Curated by Paata Ivanisvili

Theorem 2 of constructor_A.md, sanity check: per period of the scale, W = int theta^2 dr/r and D = int int_1^2 |theta(lambda r)-theta(r)|^2 dlambda dr/r,
averaged over mu, for self-similar measures on R (m equal maps x -> ratio x + pos_i, equal weights), s = log m/log(1/ratio) not an integer.
The distribution function of mu is computed exactly (digits), scales far below the top scale.
"""
import numpy as np
rng = np.random.default_rng(0)

def cdf(x, ratio, m, pos, depth=25):
    x = np.array(x, float); F = np.zeros_like(x); w = 1.0; act = (x > 0) & (x < 1); F[x >= 1] = 1.0
    for _ in range(depth):
        k = np.minimum(np.floor(np.maximum(x, 0)*m).astype(int), m-1); lo = pos[k]; below = x <= lo; above = x >= lo+ratio
        F = np.where(act, F+w*(k+above)/m, F); act = act & ~below & ~above; x = np.where(act, (x-lo)/ratio, x); w /= m
        if not act.any(): break
    return F

def test(m, ratio, n=300, npts=120):
    s = np.log(m)/np.log(1/ratio); pos = np.arange(m)*(1-ratio)/(m-1)
    x = np.sum(pos[rng.integers(0, m, size=(n, 25))]*ratio**np.arange(25)[None, :], axis=1)
    per = np.log(1/ratio); t = -5*per+np.arange(npts)*per/npts; lam = np.linspace(1, 2, 21)
    def theta(tt): r = np.exp(tt)[None, :]; X = x[:, None]; return (cdf(X+r, ratio, m, pos)-cdf(X-r, ratio, m, pos))/r**s
    base = theta(t); W = np.mean(base**2)*per; w = np.ones(21)/20; w[0] = w[-1] = 1/40
    D = sum(wi*np.mean((theta(t+np.log(l))-base)**2) for wi, l in zip(w, lam))*per
    print(f"m={m} ratio={ratio:.4f} s={s:.4f}: theta in [{base.min():.3f}, {base.max():.3f}], W per period {W:.4f}, D per period {D:.4f}, W/D = {W/D:.2f}", flush=True)

for m, ratio in ((2, 1/3), (2, .45), (2, .1), (3, .2), (3, .3), (10, .05), (5, .19)): test(m, ratio)
