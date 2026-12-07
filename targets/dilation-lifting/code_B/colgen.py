"""Column generation for the gap LP with general log-concave pieces (constructor B).

Pricing: given dual prices y (cells), maximize over log-concave probability rho the reduced cost
R^delta - R - <y, rho>.  Candidates: (i) kinked exponential pieces (two slopes, kink at any grid edge),
sampled randomly and refined; (ii) local optimization over concave log-densities on the grid.
"""
import numpy as np
from scipy.optimize import minimize
from gaplp import GapLP, kink_piece_masses


def concave_piece(theta, i, j, ncell):
    """concave log-density on cells i..j-1 (cell-center values), parametrized by theta:
    theta[0] = initial slope, theta[1:] = log of slope decrements; returns cell masses (approx: value*width handled outside)"""
    n = j - i
    d0 = theta[0]
    dec = np.exp(theta[1:n])  # n-1 decrements
    slopes = d0 - np.concatenate([[0.0], np.cumsum(dec)])[: n - 1]
    psi = np.concatenate([[0.0], np.cumsum(slopes)])
    psi -= psi.max()
    v = np.zeros(ncell)
    v[i:j] = np.exp(psi)
    return v


def price_kinked(lp, rng, n_samples=20000, slope_scale=30.0):
    e = lp.edges
    ne = len(e)
    kb = lp.kb
    out = []
    for _ in range(n_samples):
        i = rng.integers(0, kb)
        j = rng.integers(kb + 1, ne)
        k = rng.integers(i, j + 1)
        a1 = np.sinh(rng.normal() * 3) * slope_scale / 10
        a2 = a1 - np.abs(np.sinh(rng.normal() * 3)) * slope_scale / 10
        ms = kink_piece_masses(e, i, k, j, a1, a2)
        if not np.all(np.isfinite(ms)) or ms.sum() <= 0:
            continue
        rc = lp.reduced_cost(ms)
        if rc > 1e-10:
            out.append((rc, ms, ('kink', int(i), int(k), int(j), float(a1), float(a2))))
    out.sort(key=lambda t: -t[0])
    return out


def run(lp, n_iter=30, n_add=300, seed=0, verbose=True, n_samples=20000):
    rng = np.random.default_rng(seed)
    val = lp.solve()
    hist = [val]
    for it in range(n_iter):
        cands = price_kinked(lp, rng, n_samples=n_samples)
        for rc, ms, par in cands[:n_add]:
            lp.add(ms, par)
        val = lp.solve()
        hist.append(val)
        if verbose:
            print(f"    colgen iter {it}: LP = {val:.10f}  cols={len(lp.vals)}  improving={len(cands)}"
                  f"  best rc={cands[0][0] if cands else 0:.2e}", flush=True)
        if not cands:
            break
    return val, hist
