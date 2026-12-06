"""D14: IMS localization bound for N(t) (flat-tail weight):
<xi,N xi> <= [max(lambda_W, -gamma_B, -gamma_T) + max_j |N_{j,j+1}| D_j] |xi|^2, with chi_B = cos(theta), chi_W = sin(theta),
theta linear from 0 to pi/2 on the ramp [xb - ell, xb] (bulk side to window side), sharp cut at xs between window and tail.
lambda_W = top eigenvalue of the principal block x in [xb - ell, xs); gamma_B = Gershgorin margin of the block x < xb;
gamma_T = top eigenvalue of the block x >= xs. Max over every snapshot t in [10, 39.5].
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import d06_zq as Z

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16].copy(), wt[16], 0.0, wt[18]
i1 = int(np.where(Z.X == 1.0)[0][0]); vals[i1:] = vals[i1]


def lmax(d, o):
    m = len(d)
    return d[0] if m == 1 else eigh_tridiagonal(d, o, select="i", select_range=(m - 1, m - 1))[0][0]


xs = 2.0
for xb in [-10.0, -8.0]:
    for ell in [6.0, 10.0, 14.0]:
        worst = -np.inf; parts = None
        for n in range(int(10 / Z.h), int(39.5 / Z.h)):
            P = Z.prep(n)
            d, o, _ = Z.matrix(P, vals, k1, k2, q)
            x = P["x"]
            B = np.where(x < xb)[0]; W = np.where((x >= xb - ell) & (x < xs))[0]; T = np.where(x >= xs)[0]
            rs = d[B].copy(); oB = np.abs(o[B[:-1]]); rs[:-1] += oB; rs[1:] += oB
            lB = rs.max()
            lW = lmax(d[W], o[W[:-1]])
            lT = lmax(d[T], o[T[:-1]])
            th = np.clip((x - (xb - ell)) / ell, 0, 1) * np.pi / 2
            chiB, chiW = np.cos(th), np.sin(th)
            chiB[x >= xb] = 0.0; chiW[x < xb - ell] = 0.0
            chiW[x >= xs] = 0.0
            chiT = (x >= xs).astype(float)
            Dj = (np.diff(chiB) ** 2 + np.diff(chiW) ** 2 + np.diff(chiT) ** 2)
            err = np.max(np.abs(o) * Dj)
            bound = max(lW, lB, lT) + err
            if bound > worst:
                worst = bound; parts = (lW, lB, lT, err)
        print(f"xb={xb:+.0f} ell={ell:4.1f}: worst IMS bound {worst: .4f}  (lambda_W {parts[0]: .4f}, Gershgorin bulk "
              f"{parts[1]: .4f}, tail {parts[2]: .2f}, localization error {parts[3]:.4f})", flush=True)
