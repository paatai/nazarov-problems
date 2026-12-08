"""Evidence only: sign changes of g = Y + eps E + t h along the meridian phi = pi/m' (centre of an h-column, where
cos m'phi = -1, cos m phi = cos n phi = 1), for theta in [0.002, 0.5] (north cap up to the band, tau_1 > 0.52).
On this line g = p_n^m - eps sin^n - t p_h.  Compares the number of zeros with the zeros of p_h in I_n (rows used by
the proof) and with the proved lower bound for rho_n.  Grid step 1/(40 n), then the sign pattern is reported.
"""
import sys
import mpmath as mp
import numpy as np
from spot2d import pbar

N = int(sys.argv[1]) if len(sys.argv) > 1 else 1008
m, mh = N // 2, N // 28
mp.mp.dps = 60 + int(N * 0.31)
eps = mp.mpf(N) ** -6
t = mp.mpf(2) ** (-N) * mp.mpf(N) ** -10
ths = np.arange(0.002, 0.5, 1.0 / (40 * N))
signs, dom = [], []
for th in ths:
    x = mp.mpf(th)
    p = pbar(N, m, x)[0]
    q = pbar(N, mh, x)[0]
    g = p - eps * mp.sin(x) ** N - t * q
    signs.append(int(mp.sign(g)))
    dom.append(bool(abs(t * q) > abs(p)))
ch = [0.5 * (ths[k] + ths[k + 1]) for k in range(len(ths) - 1) if signs[k] != signs[k + 1]]
last_dom = max((ths[k] for k in range(len(ths)) if dom[k]), default=None)
print(f"n = {N}: sign changes of g on phi = pi/m', theta in [0.002, 0.5]: {len(ch)}")
print("   at theta =", ", ".join(f"{c:.5f}" for c in ch))
print(f"   last grid point where |t p_h| > p_n^m: theta = {last_dom:.5f}  (theta_1 = 0.09706, theta_1 - n^-1/2 = {0.0970632485 - N ** -0.5:.5f})")
