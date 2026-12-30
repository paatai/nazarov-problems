# Curated by Paata Ivanisvili
# Paper audit 1: the bound of Remez, sup_I |p| <= T_N(2|I|/|E|-1) sup_E |p|, for p(t) = prod sin(pi(t-x_k)/d) and complex zeros.
# Exact linear programme on a grid: E = union of grid cells in [0,L]; maximize q(L) subject to |q| <= 1 on E, q in the real space T_N.
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(3)


def basis(N, t, d):
    h = 2 * np.pi / d
    fr = np.arange(0, N + 1, 2) if N % 2 == 0 else np.arange(1, N + 1, 2)
    cols = []
    for f in fr:
        cols.append(np.cos(f * h * t / 2))
        if f:
            cols.append(np.sin(f * h * t / 2))
    return np.stack(cols, 1)


def cheb(N, y):
    return np.cosh(N * np.arccosh(np.maximum(y, 1)))


def best(N, L, d, E, x0):
    A = basis(N, E, d); b = basis(N, np.array([x0]), d)[0]
    s = np.abs(A).max(0); s[s == 0] = 1
    r = linprog(-b / s, A_ub=np.vstack([A / s, -A / s]), b_ub=np.ones(2 * len(E)), bounds=[(None, None)] * A.shape[1], method='highs')
    return -r.fun if r.status == 0 else np.nan


def trial(N, lam, k, end=True):
    """L = lam*d; E = k random intervals in [0,L]; the point x0 is the end point L or an interior point outside of E"""
    d = 1.0; L = lam * d
    e = np.sort(rng.random(2 * k)) * L
    if rng.random() < 0.3:
        e[0] = 0
    iv = e.reshape(-1, 2); beta = (iv[:, 1] - iv[:, 0]).sum()
    if beta < 0.08 * L:
        return None
    E = np.concatenate([np.linspace(a, b, max(3, int(260 * (b - a) / beta))) for a, b in iv])
    x0 = L if end else None
    if x0 is None:
        g = [(iv[i, 1], iv[i + 1, 0]) for i in range(k - 1)]
        if not g:
            return None
        a, b = g[rng.integers(len(g))]; x0 = a + (b - a) * rng.random()
    v = best(N, L, d, E, x0)
    if not np.isfinite(v):
        return None
    return v / cheb(N, 2 * L / beta - 1), v / cheb(N, np.sin(np.pi * (L - beta / 2) / d) / np.sin(np.pi * beta / (2 * d))), (beta / L)


if __name__ == '__main__':
    for lam in (0.1, 0.3, 0.5, 0.7, 0.9, 1.0):
        for N in (1, 2, 3, 4, 5):
            a = [r for r in (trial(N, lam, int(rng.integers(1, 5)), True) for _ in range(120)) if r]
            b = [r for r in (trial(N, lam, int(rng.integers(2, 5)), False) for _ in range(120)) if r]
            print('|I| = %.1f period, N=%d: end point: value/T_N(2r-1) max %.4f, value/(trigonometric bound) max %.4f; interior point: value/T_N(2r-1) max %.4f' % (lam, N, max(r[0] for r in a), max(r[1] for r in a), max(r[0] for r in b)), flush=True)
