# Curated by Paata Ivanisvili
# Maximisation of the ratio R of Theorem W over all parameters (mu, coefficients, x), to look for R > 1.
import numpy as np, sys
from scipy.optimize import minimize
from w_test import ratio, ratio_mp

def unpack(v, k, degs):
    mu = np.cumsum(np.concatenate([[0], np.exp(np.clip(v[:k-1], -6, 3))])); mu = mu-mu.mean()
    x = np.cumsum(np.concatenate([[0], np.exp(np.clip(v[k-1:2*k-2], -6, 3))])); x = x-x.mean()
    pos = 2*k-2; polys = []
    for d in degs:
        c = v[pos:pos+d]+1j*v[pos+d:pos+2*d]; pos += 2*d
        polys.append(np.concatenate([c, [1.0+0j]]))
    return mu, polys, x

def main(seed, k, degs, trials):
    rng = np.random.default_rng(seed)
    n = 2*k-2+2*sum(degs); best = []
    for tr in range(trials):
        v0 = np.concatenate([rng.uniform(-1.5, 1.5, 2*k-2), rng.normal(size=2*sum(degs))*10**rng.uniform(-0.7, 0.7)])
        # random order of the degrees with respect to the order of mu
        dg = list(rng.permutation(degs))
        def f(v):
            try:
                R, t = ratio(*unpack(v, k, dg)); return -R if np.isfinite(R) else 0.0
            except Exception:
                return 0.0
        r = minimize(f, v0, method='BFGS', options=dict(maxiter=300))
        mu, polys, x = unpack(r.x, k, dg)
        try: R = float(ratio_mp(mu, polys, x, 60)[0])
        except Exception as e: R = float('nan')
        best.append((R, tuple(np.round(mu, 3)), tuple(np.round(x, 3))))
    best.sort(key=lambda z: -z[0] if z[0] == z[0] else 9)
    print("k", k, "degs", degs, "trials", trials, "top ratios", [f"{b[0]:.10f}" for b in best[:4]], "at mu", best[0][1], "x", best[0][2], flush=True)

if __name__ == "__main__":
    s = int(sys.argv[1])
    for k, degs, tr in ((2, (1, 1), 30), (2, (0, 3), 30), (2, (2, 2), 30), (3, (1, 1, 0), 20), (3, (1, 1, 1), 20), (3, (3, 0, 0), 20), (3, (2, 1, 1), 12), (4, (1, 1, 0, 0), 12), (4, (1, 1, 1, 1), 8), (4, (0, 3, 0, 1), 8)):
        main(s, k, degs, tr)
