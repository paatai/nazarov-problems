"""Two further sanity checks (floating point; evidence only).

A. Lemma 3.1 on the lattice Z and on Z^2 (sup-norm balls): the same proof applies to the discrete
   centred maximal operator, so M^J 1_E >= S_J/H must hold exactly at every point.
B. The integral inequality in the proof of Proposition 5 for d = k = 1, K_1 = K_2 = [-1,1], p = 2 and 3.
Run: nice -n 10 python3 hitting_product.py
"""
import numpy as np

rng = np.random.default_rng(11)


def box1(f, r):
    c = np.concatenate([[0.0], np.cumsum(np.concatenate([np.zeros(r), f, np.zeros(r)]))])
    return (c[2 * r + 1:] - c[:-(2 * r + 1)]) / (2 * r + 1)


def box2(f, r):
    return np.apply_along_axis(box1, 0, np.apply_along_axis(box1, 1, f, r), r)


worst = np.inf
for trial in range(30):
    n = 700
    E = np.zeros(n)
    for _ in range(rng.integers(1, 12)):
        a = rng.integers(300, 400); E[a:a + rng.integers(1, 6)] = 1
    s = int(rng.integers(1, 9)); J = int(rng.integers(2, 12))
    S, P, u = E.copy(), E.copy(), E.copy()
    for j in range(J):
        P = box1(P, s); S = S + P
        u = np.max([u] + [box1(u, r) for r in range(1, 260)], axis=0)
    worst = min(worst, float((u - S / S.max()).min()))
print('A. Z  : min of M^J 1_E - S_J/H over 30 random sets:', worst)
assert worst > -1e-12
worst = np.inf
for trial in range(3):
    n = 61
    E = np.zeros((n, n)); E[22:39, 22:39] = rng.random((17, 17)) < 0.08
    if E.sum() == 0:
        continue
    s, J = 2, 5
    S, P, u = E.copy(), E.copy(), E.copy()
    for j in range(J):
        P = box2(P, s); S = S + P
        u = np.max([u] + [box2(u, r) for r in range(1, 26)], axis=0)
    worst = min(worst, float((u - S / S.max()).min()))
print('A. Z^2: min of M^J 1_E - S_J/H over 3 random sets :', worst)
assert worst > -1e-12


def avg(c, r, L):
    """average of 1_[-L,L] over [c-r,c+r]"""
    return np.clip(np.minimum(c + r, L) - np.maximum(c - r, -L), 0, None) / (2 * r)


print('B. ratio ||M_K f_l||_p^p/||f_l||_p^p against the bound (u = 1_[-1,1])')
for p in (2.0, 3.0):
    for ell in (1.0, 5.0, 40.0):
        # quadrature points on the half lines (both variables are even)
        def grid(knee, top):
            a = np.linspace(0, 3 * knee, 241); b = np.geomspace(3 * knee, top, 201)
            x = np.concatenate([a, b[1:]]); m = (x[1:] + x[:-1]) / 2
            return m, np.diff(x)
        y, wy = grid(1.0, 1500.0 * max(1, ell)); t, wt = grid(ell, 1500.0 * max(1, ell))
        r = np.geomspace(1e-3, 6000 * max(1, ell), 1500)
        U = avg(y[:, None], r[None, :], 1.0)          # (y, r)
        lhs = 0.0
        for tt, w in zip(t, wt):
            lhs += w * np.sum(wy * np.max(U * avg(tt, r, ell)[None, :], axis=1)**p)
        lhs = 4 * lhs / (2 * 2 * ell)                 # ||f_l||_p^p = ||u||_p^p * 2 l = 4 l
        # right side, everything divided by ||u||_p^p = 2
        Phi = np.maximum.accumulate(U[:, ::-1], axis=1)[:, ::-1]      # sup over r >= r_i
        g = 2 * (wy[:, None] * Phi**p).sum(axis=0) / 2                 # g(tau) at tau = r_i
        sg = r / ell
        integrand = np.minimum(1, sg**(-p)) * g
        rhs = g[0] + np.sum((integrand[1:] + integrand[:-1]) / 2 * np.diff(sg)) + sg[0] * g[0]
        print('  p=%.0f l=%5.1f   left %.4f   right %.4f   ||M u||^p/||u||^p = %.4f' % (p, ell, lhs, rhs, g[0]))
        assert lhs <= rhs * 1.002
