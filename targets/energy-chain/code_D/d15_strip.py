"""D15: strip hypothesis (S1) for D-LE at cut points xs closer to the front, split into early (s < 10) and late (s >= 10)
times: min of (u_i'/u_i) / 2^{beta (x_i - xs)} and min/max of u_i over strip sites x_i(s) in [xs-1, xs).
Also the IMS bound (d14 setting, xb=-10, ell=10) with the tail cut at xs."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from coreD import run_snaps_const
import d06_zq as Z

beta = 0.5
dt = 0.0005
U = run_snaps_const(np.zeros(260), 1.0, dt, int(round(40.0 / dt)), 10)
hh = 10 * dt
for xs in [-1.0, -0.5, 0.0, 0.5, 1.0]:
    res = {}
    for lab, (s0, s1) in {"early": (0.0, 10.0), "late": (10.0, 40.0)}.items():
        mr, mx, mn = np.inf, 0.0, np.inf
        for n in range(max(1, int(s0 / hh)), int(s1 / hh)):
            s = n * hh; u = U[n]
            i = np.arange(1, u.size - 1); x = i - 2 * s
            sel = (x >= xs - 1) & (x < xs) & (u[i] > 1e-280)
            if not sel.any():
                continue
            ii = i[sel]
            r = (u[ii - 1] ** 2 - u[ii] * u[ii + 1]) / u[ii] / 2 ** (beta * (x[sel] - xs))
            mr = min(mr, r.min()); mx = max(mx, u[ii].max()); mn = min(mn, u[ii].min())
        res[lab] = (mr, mx, mn)
    print(f"xs={xs:+.1f}: early: lambda_*={res['early'][0]:.3f}, max u={res['early'][1]:.2e} | late: lambda_*={res['late'][0]:.3f}, "
          f"u in [{res['late'][2]:.1e}, {res['late'][1]:.1e}]", flush=True)

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16].copy(), wt[16], 0.0, wt[18]
i1 = int(np.where(Z.X == 1.0)[0][0]); vals[i1:] = vals[i1]


def lmax(d, o):
    m = len(d)
    return d[0] if m == 1 else eigh_tridiagonal(d, o, select="i", select_range=(m - 1, m - 1))[0][0]


xb, ell = -10.0, 10.0
for xs in [0.0, 1.0]:
    worst = -np.inf; parts = None
    for n in range(int(10 / Z.h), int(39.5 / Z.h)):
        P = Z.prep(n)
        d, o, _ = Z.matrix(P, vals, k1, k2, q)
        x = P["x"]
        B = np.where(x < xb)[0]; W = np.where((x >= xb - ell) & (x < xs))[0]; T = np.where(x >= xs)[0]
        rs = d[B].copy(); oB = np.abs(o[B[:-1]]); rs[:-1] += oB; rs[1:] += oB
        lB, lW, lT = rs.max(), lmax(d[W], o[W[:-1]]), lmax(d[T], o[T[:-1]])
        th = np.clip((x - (xb - ell)) / ell, 0, 1) * np.pi / 2
        chiB, chiW = np.cos(th), np.sin(th)
        chiB[x >= xb] = 0.0; chiW[x < xb - ell] = 0.0; chiW[x >= xs] = 0.0
        chiT = (x >= xs).astype(float)
        err = np.max(np.abs(o) * (np.diff(chiB) ** 2 + np.diff(chiW) ** 2 + np.diff(chiT) ** 2))
        b = max(lW, lB, lT) + err
        if b > worst:
            worst = b; parts = (lW, lB, lT, err)
    print(f"IMS with tail cut xs={xs:+.0f}: worst bound {worst: .4f} (window {parts[0]: .4f}, bulk {parts[1]: .4f}, "
          f"tail {parts[2]: .3f}, error {parts[3]:.4f})", flush=True)
