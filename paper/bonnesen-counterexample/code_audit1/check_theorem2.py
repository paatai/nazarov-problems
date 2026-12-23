# Curated by Paata Ivanisvili
"""Theorem 2 (d = 3), numerically: solve (8.2) for phi = psi' with the printed polynomial Delta = w(w-1)^2(w-4/5), y0^2 = w0 = 1/4,
then evaluate B(a,b)(u) from its definition (1.1) on great circles.  Double precision; evidence only."""
import numpy as np, math
g = np.array([1 / 2, 3 / 8, 5 / 16, 35 / 128]); De = np.array([-4 / 5, 13 / 5, -14 / 5, 1.0]); be = De / (1 - g); bb = g * be; w0 = 0.25
beta = lambda w: sum(be[j] * w ** (j + 1) for j in range(4)); bbar = lambda w: sum(bb[j] * w ** (j + 1) for j in range(4))
sig = sum((j + 1) * be[j] for j in range(4)); print('sigma_3 = beta\'(1) =', sig, ' 184/25575 =', 184 / 25575)
kap = 0.5 * sig / w0 / (0.5 * 0.4 / w0 ** 2); L = 1 - w0; de = [L]                   # gamma/delta ~ kap/(r-w0)^2
while kap / (de[-1] / 2) < 8: de.append(de[-1] / 2)
r = kap / de[-1]
while r < 56: r += 8; de.append(kap / r)
de = np.array(de[::-1]); e = w0 + de; K = len(e) - 1; n = 14; N1 = n - 1; gx, gw = np.polynomial.legendre.leggauss(24); mid = (e[1:] + e[:-1]) / 2; hw = (e[1:] - e[:-1]) / 2
ln = -np.cos(np.pi * np.arange(n) / N1); V = np.cos(np.outer(np.arccos(ln), np.arange(n))); Vi = np.linalg.inv(V); cz = -np.cos(np.pi * (np.arange(2 * n) + .5) / (2 * n)); rr = (mid[:, None] + hw[:, None] * cz).ravel()
def basis(k, t): return np.cos(np.outer(np.arccos(np.clip((t - mid[k]) / hw[k], -1, 1)), np.arange(n))) @ Vi
A = np.zeros((len(rr), K * n)); nor = np.zeros(K * n)
for k in range(K):
    t = mid[k] + hw[k] * gx; nor[k * n:(k + 1) * n] = (gw * hw[k]) @ basis(k, t)
    for i, R in enumerate(rr):
        if R <= e[k]: continue
        a, b = math.sqrt(max(R - e[k + 1], 0)), math.sqrt(R - e[k]); v = (a + b) / 2 + (b - a) / 2 * gx; t = R - v * v; A[i, k * n:(k + 1) * n] = (gw * (b - a) * (beta(t / w0) - bbar(R / w0))) @ basis(k, t)
P = np.zeros((K * n, K * N1))
for k in range(K):
    P[k * n + 1:(k + 1) * n, k * N1:(k + 1) * N1] = np.eye(N1)
    if k: P[k * n, k * N1 - 1] = 1
A = A @ P; nor = nor @ P; om = np.exp(-kap / np.repeat(de[1:], N1)); sc = np.exp(-kap / np.repeat(de[1:], 2 * n)) * np.minimum(1, np.repeat(de[1:], 2 * n) ** 2 / kap) ** .5
M = np.vstack([A / np.maximum(np.sqrt(sc), 1e-5)[:, None], 100 * nor[None]]) * om; u = np.linalg.lstsq(M, np.r_[np.zeros(len(rr)), 100.0], rcond=1e-15)[0]; ph = P @ (u * om)
print('residual of (8.2) at the', len(rr), 'points:', np.max(np.abs(A @ (u * om))), '  psi(1) =', nor @ (u * om), ' max|psi\'| =', np.abs(ph).max())
co = (Vi @ ph.reshape(K, n).T).T
def dpsi(t):
    k = np.clip(np.searchsorted(e, t, side='right') - 1, 0, K - 1); x = np.clip((t - mid[k]) / hw[k], -1, 1); val = np.zeros_like(t); T0, T1 = np.ones_like(t), x
    for j in range(n): val += co[k, j] * T0; T0, T1 = T1, 2 * x * T1 - T0
    return np.where(t > e[0], val, 0)
rng = np.random.default_rng(3); M_ = 400000; th = 2 * np.pi * (np.arange(M_) + .5) / M_; print('B(a,b)(u) from (1.1), trapezoidal rule on the circle C_u:')
for s in (0.05, 0.2, 0.4, 0.6, 0.75, 0.84, 0.9):        # s = <u,e>; latitudes on C_u: sqrt(1-s^2) cos(theta); support of b: |latitude| > 1/2, i.e. s < 0.866
    y = math.sqrt(1 - s * s) * np.cos(th); da = s * beta(y * y / w0); db = s * 2 * np.abs(y) * dpsi(y * y); f = 2 * np.pi / M_; B = f * (da * db).sum() - f * da.sum() * f * db.sum() / (2 * np.pi)
    print(f'   s = {s}: B = {B:+.2e}   the two terms: {f*(da*db).sum():+.6e}, {f*da.sum()*f*db.sum()/(2*np.pi):+.6e}')
