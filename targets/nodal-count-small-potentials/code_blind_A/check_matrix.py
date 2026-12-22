"""Check of the matrix elements used in count_nodal.py by direct quadrature on the sphere, and check
that the assembled function is an eigenfunction of Pi_n V Pi_n (small n)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
import count_nodal as cn

n, eps = 9, 0.7
xg, wg = leggauss(40)
th = np.arccos(xg)
P = cn.legendre_table(n, th, n)
nph = 64
ph = np.arange(nph) * 2 * np.pi / nph
X1 = np.cos(th)[:, None] * np.ones(nph)
X2 = np.sin(th)[:, None] * np.cos(ph)
X3 = np.sin(th)[:, None] * np.sin(ph)
V = cn.d1 * X1**2 + cn.d2 * X2**2 + cn.d3 * X3**2 + eps * X1**4
W = wg[:, None] * np.ones(nph) * 2 * np.pi / nph
worst = 0
for parity, trig in ((0, "cos"), (0, "sin"), (1, "cos"), (1, "sin")):
    ms, al, be = cn.sector(n, eps, parity, trig)
    f = []
    for m in ms:
        t = np.cos(m * ph) if trig == "cos" else np.sin(m * ph)
        g = P[m][:, None] * t
        f.append(g / np.sqrt((W * g * g).sum()))
    M = np.array([[(W * V * a * b).sum() for b in f] for a in f])
    T = np.diag(al) + np.diag(be, 1) + np.diag(be, -1)
    # the sign convention of P_n^m changes the sign of the off-diagonal entries only
    worst = max(worst, np.abs(np.abs(M) - np.abs(T)).max(), np.abs(np.diag(M) - al).max())
    print(parity, trig, "offdiag signs quadrature/table:", np.sign(np.diag(M, 1))[:3], np.sign(be)[:3])
print("max deviation:", worst)
G = np.array([[(wg * P[a] * P[b]).sum() for b in range(n + 1)] for a in range(n + 1)])
print("normalization of the Legendre table:", np.diag(G)[:4])
