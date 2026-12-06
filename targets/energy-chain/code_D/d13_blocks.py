"""D13: block decomposition of N(t) with the flat-tail weight (phi constant for x >= 1):
bulk B = {x < xb} (Gershgorin bound within B), window W = {xb <= x < xs} (eigenvalue), tail T = {x >= xs} (eigenvalue, and the
analytic D-LE + D-T bound), single-entry couplings, and the 3x3 comparison bound. Max over every snapshot t in [10, 39.5].
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
import d06_zq as Z

wt = np.load("d06_weight_final.npy")
vals, k1, k2, q = wt[:16].copy(), wt[16], 0.0, wt[18]
i1 = int(np.where(Z.X == 1.0)[0][0]); vals[i1:] = vals[i1]


def lmax(d, o):
    m = len(d)
    if m == 1:
        return d[0]
    return eigh_tridiagonal(d, o, select="i", select_range=(m - 1, m - 1))[0][0]


for xb in [-10.0, -6.0]:
    xs = 2.0
    stats = dict(gB=np.inf, gW=np.inf, gT=np.inf, bBW=0.0, bWT=0.0, l3=-np.inf, full=-np.inf)
    for n in range(int(10 / Z.h), int(39.5 / Z.h)):
        P = Z.prep(n)
        d, o, _ = Z.matrix(P, vals, k1, k2, q)
        x = P["x"]
        B = np.where(x < xb)[0]; W = np.where((x >= xb) & (x < xs))[0]; T = np.where(x >= xs)[0]
        dB, oB = d[B], o[B[:-1]]
        rs = dB.copy()
        rs[:-1] += np.abs(oB); rs[1:] += np.abs(oB)
        gB = -rs.max()
        gW = -lmax(d[W], o[W[:-1]])
        gT = -lmax(d[T], o[T[:-1]])
        bBW = abs(o[B[-1]]); bWT = abs(o[W[-1]])
        M3 = np.array([[-gB, bBW, 0], [bBW, -gW, bWT], [0, bWT, -gT]])
        l3 = np.linalg.eigvalsh(M3).max()
        stats["gB"] = min(stats["gB"], gB); stats["gW"] = min(stats["gW"], gW); stats["gT"] = min(stats["gT"], gT)
        stats["bBW"] = max(stats["bBW"], bBW); stats["bWT"] = max(stats["bWT"], bWT)
        stats["l3"] = max(stats["l3"], l3); stats["full"] = max(stats["full"], lmax(d, o))
    print(f"xb={xb:+.0f}, xs={xs:.0f}: min gamma_B (Gershgorin) {stats['gB']:.4f}; min gamma_W {stats['gW']:.4f}; "
          f"min gamma_T {stats['gT']:.2f}; max |coupling| B-W {stats['bBW']:.4f}, W-T {stats['bWT']:.2e}; "
          f"max 3x3 bound {stats['l3']:.4f}; max full lambda {stats['full']:.5f}", flush=True)
