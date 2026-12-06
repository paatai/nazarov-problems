"""D12: (a) the Lyapunov margin with the weight made flat for x >= xf (phi(x) = phi(xf)), so the tail slope is L_T = 0;
(b) the strip hypothesis (S1) of D-LE along the zero-data orbit: for strip sites x_i(s) in [xs-1, xs), the minimum of
u_i'/u_i / 2^{beta (x_i - xs)} and the maximum of u_i, over s in (0, 40]; (c) the constant C1 in a_{j+1} <= C1 a_j^2 for x_j >= xs.
"""
import numpy as np
import d06_zq as Z
from coreD import run_snaps_const

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16], wt[16], wt[17], wt[18]
X = Z.X

print("(a) flat tail beyond xf:")
for xf in [1.0, 2.0, 3.0]:
    v2 = vals.copy()
    i = int(np.where(X == xf)[0][0])
    v2[i:] = vals[i]
    worst = -np.inf
    for t0 in [10.0, 20.0, 30.0, 39.0]:
        for n in range(int(round(t0 / Z.h)), int(round((t0 + 0.5) / Z.h))):
            worst = max(worst, Z.maxeig(Z.prep(n), v2, k1, 0.0, q)[0])
    print(f"   xf={xf:.0f}: max eig over 4 half-periods {worst: .5f}")

print("(b) strip hypothesis along the orbit, fine early times:")
dt = 0.0005
U = run_snaps_const(np.zeros(260), 1.0, dt, int(round(40.0 / dt)), 10)
hh = 10 * dt
beta = 0.5
for xs in [1.0, 2.0, 3.0]:
    minrate = np.inf; maxu = 0.0; argmin = None
    for n in range(1, U.shape[0]):
        s = n * hh
        u = U[n]
        i = np.arange(1, u.size - 1)
        x = i - 2 * s
        sel = (x >= xs - 1) & (x < xs) & (u[i] > 1e-280)
        if not sel.any():
            continue
        ii = i[sel]
        rate = (u[ii - 1] ** 2 - u[ii] * u[ii + 1]) / u[ii] / 2 ** (beta * (x[sel] - xs))
        if rate.min() < minrate:
            minrate = rate.min(); argmin = s
        maxu = max(maxu, u[ii].max())
    print(f"   xs={xs:.0f}: min over s of rate/2^(beta(x-xs)) = {minrate:.3f} (at s={argmin:.3f});  max u in strip = {maxu:.3e}")

print("(c) C1 = max a_{j+1}/a_j^2 over sites with x_j >= xs, t in [10, 39.5]:")
Uz, h, k = Z.U, Z.h, Z.k
for xs in [0.0, 1.0, 2.0]:
    c1 = 0.0
    for n in range(int(10 / h), int(39.5 / h), 7):
        t = n * h
        u = Uz[n, :-1]; w = Uz[n + k, 1:]
        a = u + w
        j = np.arange(a.size - 1)
        sel = (j - 2 * t >= xs) & (a[1:] > 1e-300) & (a[:-1] > 1e-150)
        if sel.any():
            c1 = max(c1, (a[1:][sel] / a[:-1][sel] ** 2).max())
    print(f"   xs={xs:.0f}: C1 = {c1:.4f}")
