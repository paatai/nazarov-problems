"""Evidence only: probe of the 'smallest missing lemma' for R2 (blind_reconstruction_B.md):
   E[f^2 max(|a+Z|,|f|)^{-delta}] <= (1-eta) E[f'^2 (1+|f'|)^{-delta}]   for f ⊥ 1, x, f' >= -1.
We minimize Q = E[V^2 (1+|V|)^{-delta}] / E[f^2 max(|a+Z|,|f|)^{-delta}] over piecewise-constant V = f' on [-L, L]
(E V = 0 enforced, V >= -1 via V = exp(t) - 1 then recentred and clipped), a, and an overall scale. At delta = 0 the infimum is 2."""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

L, K, NG = 7.0, 70, 6
edges = np.linspace(-L, L, K + 1)
h = np.diff(edges)
gx, gw = np.polynomial.legendre.leggauss(NG)
xs = edges[:-1, None] + (gx[None, :] + 1) / 2 * h[:, None]
ws = (gw[None, :] / 2 * h[:, None]) * norm.pdf(xs)
mass = norm.cdf(edges[1:]) - norm.cdf(edges[:-1])
tot = mass.sum()


def Q(z, d):
    t, a, ls = z[:-2], z[-2], z[-1]
    V = np.exp(ls) * (np.exp(np.clip(t, -30, 30)) - 1)
    V = V - np.sum(V * mass) / tot
    V = np.maximum(V, -1.0)
    V = V - np.sum(V * mass) / tot  # tiny re-centring (may violate V>=-1 by a hair; fine for a probe)
    cum = np.concatenate([[0], np.cumsum(V * h)])
    f = cum[:-1, None] + V[:, None] * (xs - edges[:-1, None])
    f = f - np.sum(f * ws) / np.sum(ws)
    num = np.sum(V ** 2 * (1 + np.abs(V)) ** (-d) * mass)
    den = np.sum(f ** 2 * np.maximum(np.abs(a + xs), np.abs(f)) ** (-d) * ws)
    return num / den


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    for d in [0.0, 0.01, 0.05, 0.1]:
        best = np.inf
        for k in range(10):
            z0 = np.concatenate([0.5 * rng.standard_normal(K), [rng.normal(0, 1.5)], [rng.normal(0, 2)]])
            res = minimize(lambda z: Q(z, d), z0, method="L-BFGS-B", options={"maxiter": 2000, "maxfun": 300000})
            best = min(best, res.fun)
        print(f"delta={d}: min Q found = {best:.5f}  (lemma needs >= 1/(1-eta) > 1; delta=0 value should be 2)", flush=True)
