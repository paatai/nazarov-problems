"""D16/D17: wake closeness to 1 behind the front (max |u-1|, |w-1| over x <= xb+1, t in [10,39.5]) and the IMS block bound
with bulk cut xb=-16, ramp ell=10, tail cut xs=1 (flat-tail weight), every snapshot t in [12,39.5].
Outputs reproduce d16_wake.log (first loop with xb in {-6,-8,-9,-10,-12}) and d17_bulk.log."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import d06_zq as Z

U, h, k = Z.U, Z.h, Z.k
for xb in [-6.0, -8.0, -9.0, -10.0, -12.0, -14.0, -16.0, -18.0]:
    m = 0.0
    for n in range(int(10 / h), int(39.5 / h), 5):
        t = n * h; u = U[n, :-1]; w = U[n + k, 1:]
        j = np.arange(u.size); sel = (j - 2 * t <= xb + 1)
        m = max(m, np.abs(u[sel] - 1).max(), np.abs(w[sel] - 1).max())
    print(f"max |u-1|,|w-1| over x<=xb+1, xb={xb:+.0f}: {m:.2e}  -> crude bulk bound -0.1404+18*eps = {-0.1404 + 18 * m:.4f}")

wt = np.load("d06_weight_final.npy"); vals, k1, q = wt[:16].copy(), wt[16], wt[18]
i1 = int(np.where(Z.X == 1.0)[0][0]); vals[i1:] = vals[i1]


def lmax(d, o):
    m = len(d)
    return d[0] if m == 1 else eigh_tridiagonal(d, o, select="i", select_range=(m - 1, m - 1))[0][0]


xs, ell, xb = 1.0, 10.0, -16.0
worst = -np.inf; parts = None
for n in range(int(12 / h), int(39.5 / h)):
    P = Z.prep(n); d, o, _ = Z.matrix(P, vals, k1, 0.0, q); x = P["x"]
    B = np.where(x < xb)[0]; W = np.where((x >= xb - ell) & (x < xs))[0]; T = np.where(x >= xs)[0]
    rs = d[B].copy(); oB = np.abs(o[B[:-1]]); rs[:-1] += oB; rs[1:] += oB
    lB, lW, lT = rs.max(), lmax(d[W], o[W[:-1]]), lmax(d[T], o[T[:-1]])
    th = np.clip((x - (xb - ell)) / ell, 0, 1) * np.pi / 2; cB, cW = np.cos(th), np.sin(th)
    cB[x >= xb] = 0; cW[x < xb - ell] = 0; cW[x >= xs] = 0; cT = (x >= xs).astype(float)
    err = np.max(np.abs(o) * (np.diff(cB) ** 2 + np.diff(cW) ** 2 + np.diff(cT) ** 2))
    b = max(lW, lB, lT) + err
    if b > worst:
        worst = b; parts = (lW, lB, lT, err, len(W))
print(f"IMS xb={xb:+.0f}, ell={ell}, xs={xs}: worst {worst:.4f} (window {parts[0]:.4f} [{parts[4]} sites], bulk {parts[1]:.4f}, "
      f"tail {parts[2]:.2f}, err {parts[3]:.4f}), t in [12,39.5]")
