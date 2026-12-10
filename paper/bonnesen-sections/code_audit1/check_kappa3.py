"""Independent check of kappa_3 = min{osc V_g : g in H_3, ||g||_{L^2(S^2)} = 1} (Remark 7.1).

V_g(u) = int_{C_u} (d_u g)^2 ds - (Q g(u))^2 / (2 pi),  Q g(u) = int_{C_u} d_u g ds,
with d_u g(theta) = <grad Phi(theta), u> for theta in C_u (Phi the harmonic cubic).
Sampling the oscillation on a grid can only lower it, so
  min_g osc_grid(g)  <=  kappa_3  <=  osc_exact(g*)   for any g*.
The left side is computed by local search (global minimality not guaranteed);
the right side is a true upper bound once the extrema of V_{g*} are refined.
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(20261209)

mons = [e for e in itertools.product(range(4), repeat=3) if sum(e) == 3]
lin = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
Lap = np.zeros((3, len(mons)))
for j, (a, b, c) in enumerate(mons):
    for i, (p, q, r) in enumerate(lin):
        for axis, e in enumerate((a, b, c)):
            ee = [a, b, c]
            if e >= 2:
                ee[axis] -= 2
                if tuple(ee) == (p, q, r):
                    Lap[i, j] += e * (e - 1)
_, s, Vt = np.linalg.svd(Lap)
N0 = Vt[3:].T


def mon_vals(X):
    return np.stack([X[..., 0]**a * X[..., 1]**b * X[..., 2]**c for (a, b, c) in mons], -1)


def mon_grads(X):
    out = np.zeros(X.shape[:-1] + (len(mons), 3))
    for j, (a, b, c) in enumerate(mons):
        x, y, z = X[..., 0], X[..., 1], X[..., 2]
        out[..., j, 0] = a * x**max(a - 1, 0) * y**b * z**c if a else 0.0
        out[..., j, 1] = b * x**a * y**max(b - 1, 0) * z**c if b else 0.0
        out[..., j, 2] = c * x**a * y**b * z**max(c - 1, 0) if c else 0.0
    return out


zq, wz = np.polynomial.legendre.leggauss(12)
ph = 2 * np.pi * np.arange(24) / 24
Z, PH = np.meshgrid(zq, ph, indexing='ij')
R = np.sqrt(1 - Z**2)
Xq = np.stack([R * np.cos(PH), R * np.sin(PH), Z], -1).reshape(-1, 3)
Wq = (wz[:, None] * np.full(24, 2 * np.pi / 24)[None, :]).reshape(-1)
Pq = mon_vals(Xq) @ N0
G = Pq.T @ (Wq[:, None] * Pq)
Bas = N0 @ np.linalg.inv(np.linalg.cholesky(G)).T
Pq = mon_vals(Xq) @ Bas
print("orthonormality error of the H_3 basis:", np.abs(Pq.T @ (Wq[:, None] * Pq) - np.eye(7)).max())
assert np.abs(Lap @ Bas).max() < 1e-12

NT = 24
tt = 2 * np.pi * np.arange(NT) / NT


def Mmat(U):
    U = np.atleast_2d(U)
    a = np.where(np.abs(U[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - np.sum(a * U, 1, keepdims=True) * U
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(U, e1)
    TH = np.cos(tt)[None, :, None] * e1[:, None, :] + np.sin(tt)[None, :, None] * e2[:, None, :]
    grads = np.einsum('nkjd,ji->nkid', mon_grads(TH), Bas)
    D = np.einsum('nkid,nd->nik', grads, U)
    w = 2 * np.pi / NT
    S1 = w * D.sum(2)
    return w * np.einsum('nik,njk->nij', D, D) - np.einsum('ni,nj->nij', S1, S1) / (2 * np.pi), S1


Ut = rng.normal(size=(50, 3)); Ut /= np.linalg.norm(Ut, axis=1, keepdims=True)
_, S1t = Mmat(Ut)
x = rng.normal(size=7)
print("max |Q g + 3 pi g| (Lemma 6.2):", np.abs(S1t @ x + 3 * np.pi * (mon_vals(Ut) @ Bas) @ x).max())
Mq, _ = Mmat(Xq)
xm = x / np.linalg.norm(x)
print("mean of V_g, ||g||=1:", np.sum(Wq * np.einsum('i,nij,j->n', xm, Mq, xm)) / (4 * np.pi), "(predicted 3(4-6/4)/4 = 1.875)")


def fib(n):
    i = np.arange(n) + 0.5
    z = 1 - 2 * i / n
    r = np.sqrt(1 - z**2)
    p = np.pi * (1 + 5**0.5) * i
    return np.stack([r * np.cos(p), r * np.sin(p), z], -1)


def osc_on(M):
    def f(x):
        x = x / np.linalg.norm(x)
        v = np.einsum('i,nij,j->n', x, M, x)
        return v.max() - v.min()
    return f


U1 = fib(2000); M1, _ = Mmat(U1)
U2 = fib(40000); M2, _ = Mmat(U2)
f1, f2 = osc_on(M1), osc_on(M2)
cands = []
for s in range(60):
    r = minimize(f1, rng.normal(size=7), method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-11, 'maxiter': 6000})
    cands.append((r.fun, r.x / np.linalg.norm(r.x)))
cands.sort(key=lambda t: t[0])
print("coarse grid (2000 directions), 60 starts: best five minima:", [round(c[0], 5) for c in cands[:5]])
best = None
for val, x0 in cands[:6]:
    r = minimize(f2, x0, method='Nelder-Mead', options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 8000})
    if best is None or r.fun < best[0]:
        best = (r.fun, r.x / np.linalg.norm(r.x))
print(f"fine grid (40000 directions), min osc (lower estimate for kappa_3): {best[0]:.5f}")

xs = best[1]


def V_at(sph):
    th, p = sph
    u = np.array([[np.sin(th) * np.cos(p), np.sin(th) * np.sin(p), np.cos(th)]])
    M, _ = Mmat(u)
    return float(xs @ M[0] @ xs)


v2 = np.einsum('i,nij,j->n', xs, M2, xs)


def refine(sign):
    vals = []
    for idx in np.argsort(sign * v2)[:200:10]:
        u = U2[idx]
        th0, p0 = np.arccos(np.clip(u[2], -1, 1)), np.arctan2(u[1], u[0])
        r = minimize(lambda s: sign * V_at(s), [th0, p0], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-14})
        vals.append(sign * r.fun)
    return vals


mn = min(refine(+1)); mx = max(refine(-1))
print(f"exact osc at the computed minimizer (upper bound for kappa_3): {mx - mn:.5f}  (max {mx:.5f}, min {mn:.5f})")
print(f"osc of the same g sampled on the 2000-direction grid: {f1(xs):.5f}")
