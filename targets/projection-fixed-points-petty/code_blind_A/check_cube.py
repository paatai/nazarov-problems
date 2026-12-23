"""Check of the expansion (7.2) near the cube: int Psi dN^4 = 12 (sum of the min-terms) + O(omega^2) (evidence only)."""
import numpy as np
from itertools import product
rng = np.random.default_rng(3)
phi = lambda z: np.sum(np.abs(z), -1) - np.max(np.abs(z), -1)
def total(V, w):
    n = len(V); I = np.array(list(product(range(n), repeat=4))); a, b, c, d = (V[I[:, k]] for k in range(4)); W = np.prod(w[I], axis=1)
    det = lambda x, y, z: np.sum(x * np.cross(y, z), -1)
    z = lambda x, y, u, v: np.cross(np.cross(x, y), np.cross(u, v))
    Psi = phi(z(a, b, c, d)) + phi(z(a, c, b, d)) + phi(z(a, d, b, c)) - phi(a) * abs(det(b, c, d)) - phi(b) * abs(det(a, c, d)) - phi(c) * abs(det(a, b, d)) - phi(d) * abs(det(a, b, c))
    T = np.array(list(product(range(n), repeat=3))); vol = 4 / 3 * np.sum(np.prod(w[T], 1) * abs(det(V[T[:, 0]], V[T[:, 1]], V[T[:, 2]])))
    lhs = 8 * np.sum(W * phi(z(a, b, c, d))) - 8 * vol * np.sum(w * phi(V))
    return np.sum(W * Psi), lhs
for trial in range(4):
    base = rng.normal(size=(3, 3, 3)); ws = rng.random((3, 3)) + .2; ws /= ws.sum(1)[:, None]
    for h in (.1, .05, .025, .0125):
        V = []; w = []
        for i in range(3):
            r = h * base[i].copy(); r[:, i] = 1; V.append(r); w.append(ws[i])
        V, w = np.concatenate(V), np.concatenate(w); P, L = total(V, w)
        m = 0
        for i in range(3):
            k, l = [x for x in range(3) if x != i]; r = h * base[i]
            m += sum(ws[i, a] * ws[i, b] * min(abs(r[a, k] - r[b, k]), abs(r[a, l] - r[b, l])) for a in range(3) for b in range(3))
        for k in range(3):
            i, l = [x for x in range(3) if x != k]; r, s = h * base[i], h * base[l]
            m += sum(ws[i, a] * ws[i, b] * ws[l, c] * ws[l, d] * min(abs(r[a, k] - r[b, k]), abs(s[c, k] - s[d, k])) for a, b, c, d in product(range(3), repeat=4))
        om = np.sum(w * phi(V))
        print('h=%.4f  int Psi = %.6f  12*mins = %.6f  difference/omega^2 = %.3f   identity (8/3) int Psi - lhs = %.1e' % (h, P, 12 * m, (P - 12 * m) / om ** 2, 8 / 3 * P - L))
