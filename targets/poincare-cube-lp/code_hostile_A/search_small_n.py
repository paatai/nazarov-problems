"""Evidence only: independent multi-start search for min R_p over ALL f on {-1,1}^n (n <= 5), plus structured
adversarial starts (dictator + spike, dictator + majority, products, thresholds). Different optimizer from code_A
(scipy BFGS on log R with analytic gradient of N and D written from scratch)."""
import itertools, sys
import numpy as np
from scipy.optimize import minimize

def setup(n):
    pts = np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)
    idx = {tuple(x): i for i, x in enumerate(pts.astype(int))}
    nbr = np.array([[idx[tuple(np.where(np.arange(n) == j, -x, x).astype(int))] for j in range(n)] for x in pts])
    return pts, nbr

def R_and_grad(f, p, nbr):
    M = len(f)
    d = (f[:, None] - f[nbr]) / 2                     # d[x, j] = partial_j f(x)
    g2 = (d**2).sum(1)
    N = np.mean(g2**(p/2)); m = f.mean()
    D = np.mean(np.abs(f)**p) - abs(m)**p
    W = np.where(g2 > 0, (p/2) * g2**(p/2 - 1), 0.0)  # dN/dg2 per point (times 1/M)
    dN = np.zeros(M)
    # g2(x) = sum_j ((f(x)-f(y_j))/2)^2 ; d g2(x)/d f(x) = sum_j d[x,j], d g2(x)/d f(y_j) = -d[x,j]
    dN += (W[:, None] * d).sum(1)
    np.add.at(dN, nbr.ravel(), -(W[:, None] * d).ravel())
    dN /= M
    dD = (p * np.abs(f)**(p-1) * np.sign(f) - p * abs(m)**(p-1) * np.sign(m)) / M
    return N / D, (dN - (N / D) * dD) / D

def run(n, p, starts, rng):
    pts, nbr = setup(n)
    best = (np.inf, None)
    def obj(f):
        R, g = R_and_grad(f, p, nbr)
        if not np.isfinite(R) or R <= 0:
            return 1e6, np.zeros_like(f)
        return np.log(R), g / R
    S = pts.sum(1)
    structured = [pts[:, 0] + 0.0 * S, pts[:, 0] + 0.3 * np.sign(S + 0.5), pts[:, 0] * (1 + 0.5 * pts[:, 1]),
                  np.sign(S + 0.5), np.clip(S / np.sqrt(n), -1, 1), pts[:, 0] + 0.8 * (pts[:, 1:] == 1).all(1),
                  pts[:, 0] + pts[:, 1] + 0.7, np.abs(S) - 1.0, np.minimum(pts[:, 0], pts[:, 1]),
                  (pts == 1).all(1) * 1.0]
    for t in range(starts):
        if t < len(structured):
            f0 = structured[t] + 1e-3 * rng.standard_normal(len(pts))
        else:
            kind = t % 4
            if kind == 0: f0 = rng.standard_normal(len(pts))
            elif kind == 1: f0 = rng.standard_cauchy(len(pts))
            elif kind == 2: f0 = rng.choice([-1.0, 1.0], len(pts)) + 0.1 * rng.standard_normal(len(pts))
            else: f0 = pts[:, 0] + rng.uniform(0, 1) * rng.standard_normal(len(pts))
        res = minimize(obj, f0, jac=True, method='BFGS', options={'maxiter': 3000, 'gtol': 1e-11})
        R = np.exp(res.fun)
        if R < best[0]:
            best = (R, res.x)
    f = best[1]
    # distance of the minimiser from the dictators c*x_j (relative L2)
    dist = min(min(np.linalg.norm(f - c * pts[:, j]) for c in [np.dot(f, pts[:, j]) / len(f)]) for j in range(n)) / np.linalg.norm(f)
    return best[0], dist

if __name__ == '__main__':
    rng = np.random.default_rng(7)
    for n in (3, 4, 5):
        for p in (1.05, 1.2, 1.5, 1.8, 1.95, 1.99):
            R, dist = run(n, p, 60 if n < 5 else 40, rng)
            print(f'n={n} p={p}: min R_p found = {R:.10f}; relative distance of minimiser to nearest c*x_j = {dist:.2e}', flush=True)
