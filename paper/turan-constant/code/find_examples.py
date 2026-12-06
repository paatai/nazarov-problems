"""Floating-point search for exponential sums that beat the Chebyshev bound near r = 1.

Used only to FIND the coefficients that are then rounded and certified rigorously by
certify_counterexamples.py; nothing here is a proof.

Setting: J = [-1, 1], I = [-1, x0], r = (x0 + 1)/2, so T_{n-1}(2r - 1) = T_{n-1}(x0).
Confluent family: P(t) + b e^{i Lam t}, where P is a polynomial of degree <= n - 2 (the limit of
n - 1 coalescing frequencies) and Lam is one far frequency. For fixed Lam the best value
V = max{ Re p(x0) : sup_J |p| <= 1 } is a second-order cone program; the constraint is imposed on
a grid of J with exchange refinement on a fine grid.

Run: python3 -B find_examples.py > find_examples.txt
"""
import numpy as np
import cvxpy as cp

FINE = np.unique(np.concatenate([np.cos(np.linspace(0, np.pi, 40001)), np.linspace(-1, 1, 40001)]))


def basis(n, lam, t):
    t = np.asarray(t, dtype=float)
    cols = [t ** k for k in range(n - 1)] + [np.exp(1j * lam * t)]
    return np.stack(cols, axis=-1).astype(complex)


def socp_value(n, x0, lam):
    B = basis(n, lam, FINE)
    b0 = basis(n, lam, np.array([x0]))[0]
    idx = np.unique(np.searchsorted(FINE, np.cos(np.linspace(0, np.pi, 800))).clip(0, len(FINE) - 1))
    for _ in range(15):
        a = cp.Variable(n, complex=True)
        prob = cp.Problem(cp.Maximize(cp.real(b0 @ a)), [cp.abs(B[idx] @ a) <= 1])
        prob.solve(solver="CLARABEL")
        v = np.abs(B @ a.value)
        if v.max() <= 1 + 1e-10:
            break
        idx = np.unique(np.concatenate([idx, np.where(v > 1 + 1e-10)[0]]))
    av = a.value
    return abs(b0 @ av) / np.abs(B @ av).max(), av


def cheb(m, x):
    return np.cosh(m * np.arccosh(x))


def best_lambda(n, x0, lam_lo, lam_hi, steps=40):
    grid = np.linspace(lam_lo, lam_hi, steps)
    vals = [socp_value(n, x0, L)[0] for L in grid]
    k = int(np.argmax(vals))
    lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
    g = (np.sqrt(5) - 1) / 2
    for _ in range(30):
        c1, c2 = hi - g * (hi - lo), lo + g * (hi - lo)
        if socp_value(n, x0, c1)[0] > socp_value(n, x0, c2)[0]:
            hi = c2
        else:
            lo = c1
    return (lo + hi) / 2


if __name__ == "__main__":
    cases = [(3, 1.03, 15, 30), (3, 1.05, 8, 20), (3, 1.10, 6, 14), (3, 1.12, 4, 9),
             (4, 1.03, 25, 45), (4, 1.05, 15, 35), (4, 1.10, 10, 25), (5, 1.01, 80, 130), (5, 1.05, 30, 55)]
    for n, x0, lo, hi in cases:
        lam = best_lambda(n, x0, lo, hi)
        lam_r = round(lam, 2)
        v, av = socp_value(n, x0, lam_r)
        print(f"n={n} x0={x0} Lam={lam_r}: V/T_{n-1}(x0) = {v / cheb(n - 1, x0):.6f}")
        print("   coefficients a_0..a_{n-2}, b:", ", ".join(f"({z.real:+.6f}{z.imag:+.6f}j)" for z in av))
