# Curated by Paata Ivanisvili
# Direct check of Lemma 7.1 in dimension n = 3 for radial data: M_0^N 1_E' >= V_N/D, E' = unit ball B, step s, N <= 24.
# M_0^N is computed (from below) as in radial_n3.py, V_N by a radial transition matrix on a fine grid.  Numerical evidence only.
import numpy as np
from radial_n3 import PiecePow, GridFun, M0
rho = np.exp(np.linspace(np.log(0.02), np.log(60.0), 1100))
f = PiecePow([0, 1], [1], [0]); w = M0(f, rho, nr=700); W = {1: w}
for N in range(2, 25):
    w = np.maximum(w, M0(GridFun(rho, w), rho, nr=500)); W[N] = w
for s in (0.5, 1.0, 2.0):
    h = s / 40; L = 40.0 if s > 0.5 else 25.0
    x = np.arange(h / 2, L, h); R, U = np.meshgrid(x, x, indexing='ij')
    T = np.where(U < s - R, 4*np.pi*U**2, np.where((U > abs(s-R)) & (U < s+R), np.pi*U*(s**2-(R-U)**2)/R, 0.0)) * h
    ok = x < L - s - h; T[ok] /= T[ok].sum(1)[:, None]; T[~ok] /= (4*np.pi/3*s**3)
    g = np.where(x < 1, 1.0, 0.0); V = g.copy(); t = g.copy()
    for N in range(1, 25):
        t = T @ t; V = V + t
        if N in (1, 2, 4, 8, 16, 24):
            D = V[x < 1].max(); q = np.interp(rho, x, V / D); sel = (rho > 1.05) & (rho < 15)
            m = W[N][sel] - q[sel]
            i = np.argmin(abs(rho - 3))
            print('s=%.1f N=%2d D=%.3f  min over 1.05<|x|<15 of (M_0^N 1_B - V_N/D) = %+.2e   at |x|=3: M_0^N 1_B=%.4f  V_N/D=%.4f' % (s, N, D, m.min(), W[N][i], q[i]))
