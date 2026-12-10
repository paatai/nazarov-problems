"""Evidence only. Minimize E|psi'|^p / Ent_p(psi) over piecewise-linear psi on [-L, L] (gamma_1 truncated to [-L, L]).
R2: nondecreasing psi (slopes exp(theta)), p in {1.9, 1.95, 1.99}; compare with 1/E|Z|^p (linear psi).
R4: arbitrary slopes with E psi' = 0 enforced exactly, p = 1.769 (and 1.5 for the extension suggested by the method)."""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm
from scipy.special import gamma

L = float(sys.argv[2]) if len(sys.argv) > 2 else 7.0
K = int(sys.argv[3]) if len(sys.argv) > 3 else 70
NG = 6
edges = np.linspace(-L, L, K + 1)
gx, gw = np.polynomial.legendre.leggauss(NG)
h = np.diff(edges)
xs = edges[:-1, None] + (gx[None, :] + 1) / 2 * h[:, None]
ws = (gw[None, :] / 2 * h[:, None]) * norm.pdf(xs)
mass = norm.cdf(edges[1:]) - norm.cdf(edges[:-1])
mid = K // 2  # edges[mid] = 0


def values(slopes, a0):
    # psi(0) = a0, piecewise linear with given slopes
    incr = slopes * h
    cum = np.concatenate([[0], np.cumsum(incr)])
    cum = cum - cum[mid]
    psi_edges = a0 + cum
    return psi_edges[:-1, None] + slopes[:, None] * (xs - edges[:-1, None])


def ratio(slopes, a0, p):
    v = values(slopes, a0)
    energy = np.sum(np.abs(slopes) ** p * mass)
    m = np.sum(v * ws)
    ent = np.sum(np.abs(v) ** p * ws) - abs(m) ** p
    return energy / ent


def run_R2(p, starts=8, seed=1):
    rng = np.random.default_rng(seed)
    best = np.inf
    for k in range(starts):
        th0 = 0.4 * rng.standard_normal(K) if k else np.zeros(K)
        a0 = [0.0, 0.3, -0.5, 1.0, 2.0, -0.2, 0.7, 5.0][k % 8]
        f = lambda z: ratio(np.exp(z[:-1]), z[-1], p)
        res = minimize(f, np.concatenate([th0, [a0]]), method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 400000})
        best = min(best, res.fun)
    return best


def run_R4(p, starts=8, seed=2):
    rng = np.random.default_rng(seed)
    best = np.inf
    for k in range(starts):
        s0 = rng.standard_normal(K)
        a0 = [0.0, 0.5, 1.0, 2.0, -1.0, 0.2, 3.0, -0.4][k % 8]

        def f(z):
            s = z[:-1]
            s = s - np.sum(s * mass) / np.sum(mass)  # E psi' = 0
            return ratio(s, z[-1], p)

        res = minimize(f, np.concatenate([s0, [a0]]), method="L-BFGS-B", options={"maxiter": 3000, "maxfun": 400000})
        best = min(best, res.fun)
    return best


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    print(f"grid: [-{L}, {L}], {K} cells", flush=True)
    if which in ("R2", "both"):
        for p in ([1.9, 1.95, 1.99] if K <= 70 else [1.9, 1.99]):
            EZp = 2 ** (p / 2) * gamma((p + 1) / 2) / np.sqrt(np.pi)
            b = run_R2(p)
            print(f"R2 p={p}: min ratio over nondecreasing PL psi = {b:.6f}; 1/E|Z|^p = {1/EZp:.6f}; (min-1)/delta = {(b-1)/(2-p):.4f}", flush=True)
    if which in ("R4", "both"):
        for p in [1.769, 1.5]:
            b = run_R4(p)
            print(f"R4 p={p}: min ratio over PL psi with E psi'=0 = {b:.6f}  (R4 proof gives >= 1/0.886 = 1.129 at p=1.769)", flush=True)
