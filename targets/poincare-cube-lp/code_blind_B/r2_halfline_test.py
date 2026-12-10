"""R2 exploration (evidence only). Decoupling at c = psi(0): Ent_p(psi) <= E D_p(psi, c), D_p(t,c) = |t|^p - |c|^p - p|c|^{p-2}c(t-c).
For nondecreasing psi = c + h, h(0)=0, the two half-lines decouple. Half-line lemma (right half-line, h >= 0 nondecreasing, h(0)=0):
    int_0^inf F_c(h) phi <= int_0^inf h'^p phi,   F_c(s) = |c+s|^p - |c|^p - p|c|^{p-2} c s.
Test 1: h = x, all c (first-order and exact).  Test 2: minimize over piecewise-linear h for c = -1 (and c = +1, 0)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.stats import norm


def F(c, s, p):
    return np.abs(c + s) ** p - abs(c) ** p - p * abs(c) ** (p - 2) * c * s if c != 0 else np.abs(s) ** p


def test_linear(p):
    worst = (None, 1e9)
    for c in np.concatenate([-np.logspace(-3, 2, 200), np.logspace(-3, 2, 50)]):
        g = lambda x: F(c, x, p) * norm.pdf(x)
        top = max(12.0, 2 * abs(c) + 12)
        if c < 0:
            val = quad(g, 0, abs(c), limit=200)[0] + quad(g, abs(c), top, limit=200)[0]
        else:
            val = quad(g, 0, top, limit=200)[0]
        slack = 0.5 - val
        if slack < worst[1]:
            worst = (c, slack)
    return worst


# piecewise-linear h on [0, L] with K cells, h' = exp(theta) >= 0 (nondecreasing), Gauss-Legendre per cell
L, K, NG = 8.0, 160, 8
edges = np.linspace(0, L, K + 1)
gx, gw = np.polynomial.legendre.leggauss(NG)
xs = (edges[:-1, None] + (gx[None, :] + 1) / 2 * (edges[1:, None] - edges[:-1, None]))
ws = gw[None, :] / 2 * (edges[1:, None] - edges[:-1, None])
phi = norm.pdf(xs)
cellmass = (norm.cdf(edges[1:]) - norm.cdf(edges[:-1]))
tail_mass = 1 - norm.cdf(L)


def halfline_obj(theta, c, p):
    slope = np.exp(theta)
    h_edges = np.concatenate([[0], np.cumsum(slope * np.diff(edges))])
    h = h_edges[:-1, None] + slope[:, None] * (xs - edges[:-1, None])
    energy = np.sum(slope ** p * cellmass) + slope[-1] ** p * tail_mass
    ent = np.sum(F(c, h, p) * phi * ws)
    # tail beyond L: continue linearly with last slope
    ent += quad(lambda x: F(c, h_edges[-1] + slope[-1] * (x - L), p) * norm.pdf(x), L, np.inf)[0]
    return energy - ent, energy


def minimize_halfline(c, p, starts=6, seed=0):
    rng = np.random.default_rng(seed)
    best = None
    for k in range(starts):
        lam = [0.5, 1, 2, 4, 0.25, 8][k % 6]
        th0 = np.log(lam) + 0.3 * rng.standard_normal(K)
        f = lambda th: halfline_obj(th, c, p)[0] / halfline_obj(th, c, p)[1]
        res = minimize(f, th0, method="L-BFGS-B", options={"maxiter": 400})
        if best is None or res.fun < best.fun:
            best = res
    return best


if __name__ == "__main__":
    for p in [1.9, 1.99]:
        c, s = test_linear(p)
        print(f"p={p}: h=x, worst c = {c:.4g}, slack 1/2 - int F_c(x) phi = {s:.6g}  (slack/delta = {s/(2-p):.4f})")
    for p in [1.9, 1.99]:
        for c in [-1.0, 0.0, 1.0]:
            res = minimize_halfline(c, p)
            print(f"p={p}, c={c}: min (energy - ent)/energy over PL h = {res.fun:.6g}")
