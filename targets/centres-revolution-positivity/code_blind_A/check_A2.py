# Curated by Paata Ivanisvili
# Tests for A2 (evidence only).
import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.integrate import quad
import scipy.sparse as sp

q = lambda a: (np.cos(a) + a / 2 * np.sin(a)) / (2 + np.pi - 2 * a + 4 * np.sin(a / 2))
r = minimize_scalar(lambda a: -q(a), bounds=(0, np.pi / 2), method='bounded', options=dict(xatol=1e-12))
a0, C = r.x, q(r.x)
print('alpha0, C =', a0, C, ' q(0) =', q(0))

# (1) formula F'' = (p+q)/2 sin(phi) - C/2 (sin p + sin q) for a contact point phi between fixed contact points
rng = np.random.default_rng(0)
def J_hull(T):                       # J = int h (C - sin) for the hull of points on the circle (angles T sorted)
    T = np.sort(np.asarray(T)); s = 0
    for i in range(len(T)):
        lo = (T[i - 1] - (2 * np.pi if i == 0 else 0) + T[i]) / 2
        hi = (T[(i + 1) % len(T)] + (2 * np.pi if i == len(T) - 1 else 0) + T[i]) / 2
        t = T[i]
        # int cos(th-t)(C - sin th) dth, closed form
        G = lambda th: C * np.sin(th - t) - (-np.cos(2 * th - t) / 4 + th * np.sin(t) / 2)
        s += G(hi) - G(lo)
    return s
err = 0
for _ in range(200):
    T = np.sort(rng.random(4) * 2 * np.pi)
    e = 1e-3
    f = [J_hull([T[0], T[1], T[2] + k * e, T[3]]) for k in (-1, 0, 1)]
    num = (f[0] - 2 * f[1] + f[2]) / e ** 2
    p, qq = (T[2] - T[1]) / 2, (T[3] - T[2]) / 2
    err = max(err, abs(num - ((p + qq) / 2 * np.sin(T[2]) - C / 2 * (np.sin(p) + np.sin(qq)))))
print('max error of the formula for F'':', err)

# (2) LP: minimize J over all convex K with T0 subset K subset disc; h on a grid, discrete convexity
def lp(T0, N=720):
    th = np.arange(N) * 2 * np.pi / N; d = 2 * np.pi / N
    idx = np.unique(np.round(np.asarray(T0) / d).astype(int) % N)
    # h_{i-1} + h_{i+1} - 2 cos d h_i >= 0
    A = sp.diags([np.full(N, 2 * np.cos(d))], [0]).tolil()
    for i in range(N):
        A[i, (i - 1) % N] = -1; A[i, (i + 1) % N] = -1
    bounds = [(0, 1)] * N
    for i in idx: bounds[i] = (1, 1)
    res = linprog((C - np.sin(th)) * d, A_ub=A.tocsr(), b_ub=np.zeros(N), bounds=bounds, method='highs')
    return res.fun, res.x, th
print('LP, contacts (0, pi): min J =', lp([0, np.pi])[0])
vals = []
for psi in np.linspace(-np.pi / 2, np.pi / 2, 13):
    vals.append((round(psi, 3), round(lp([psi % (2 * np.pi), psi + np.pi])[0], 5)))
print('antipodal contacts psi: min J', vals)
m = 9
for _ in range(60):
    T = np.sort(rng.random(3) * 2 * np.pi)
    g = np.diff(np.r_[T, T[0] + 2 * np.pi])
    if g.max() > np.pi: continue
    m = min(m, lp(T, 360)[0])
print('random acute triples: smallest min J =', m)
# (3) the three-parameter family
best = 0
A = lambda p: np.cos(2 * p) + p * np.sin(2 * p); B = lambda p: p * (1 + np.cos(2 * p)) - np.sin(2 * p)
l = lambda p: 1 + np.pi / 2 - 2 * p + 2 * np.sin(p)
P = np.linspace(0, np.pi / 2, 1201); P1, P2 = np.meshgrid(P, P, indexing='ij'); ok = P1 + P2 <= np.pi / 2 + 1e-12
R = np.sqrt((A(P1) + A(P2)) ** 2 + (B(P1) - B(P2)) ** 2) / (2 * (l(P1) + l(P2))); R[~ok] = 0
k = np.unravel_index(R.argmax(), R.shape); print('family: max ratio', R.max(), 'at 2p =', 2 * P1[k], 2 * P2[k])
D = 2 * C * l(P) - A(P); b = B(P) - B(a0 / 2); mask = (P <= 1.1) & (np.abs(P - a0 / 2) > 1e-2)
print('max of b^2/D on [0,1.1]:', (b[mask] ** 2 / D[mask]).max(), ' D(1.1) =', 2 * C * l(1.1) - A(1.1), ' max|B| =', np.abs(B(P)).max())
