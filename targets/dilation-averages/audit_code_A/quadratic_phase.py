# Curated by Paata Ivanisvili
# Second (deterministic) construction for Step 3 of Theorem 1: G = {x : frac(j|x|^2+theta) < g(x)}.  Along x+t(y-x) the phase is quadratic with leading coefficient j|x-y|^2,
# so mu_J(G) -> mu_J(g) uniformly over all segments with |x-y| >= d and all theta.  Largest error over many segments in [0,1]^2 (also radial and tangential ones), d = 0.1.
import numpy as np
rng = np.random.default_rng(7); g = lambda x: .5+.45*np.sin(5*x[..., 0])*np.cos(4*x[..., 1])
def err(j, M=400, T=200000):
    t = (np.arange(T)+rng.random())/T; e = 0
    for k in range(M):
        x = rng.random(2)
        if k % 4 == 1: y = x*rng.uniform(0, 1/x.max())                          # radial
        elif k % 4 == 2: y = x+np.array([-x[1], x[0]])*rng.uniform(-1, 1)        # tangential, stationary point of the phase at x
        elif k % 4 == 3: m = rng.random(2); v = np.array([-m[1], m[0]])*rng.uniform(.1, 1); x, y = m-v, m+v   # stationary point in the middle
        else: y = rng.random(2)
        if np.linalg.norm(x-y) < .1 or min(x.min(), y.min()) < 0 or max(x.max(), y.max()) > 1: continue
        z = x+np.outer(t, y-x); f = (j*(z**2).sum(1)+rng.random()) % 1; e = max(e, abs((f < g(z)).mean()-g(z).mean()))
    return e
for j in (1e2, 1e3, 1e4, 3e4): print('j = %6d: largest |mu_J(G)-mu_J(g)| = %.4f, times j^(1/2): %.3f' % (j, err(j), err(j)*j**.5), flush=True)
