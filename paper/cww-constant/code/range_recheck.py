"""Re-evaluates with 40 significant digits the sample points of every box flagged 'RANGE INVALID' by
upper_selftest.py (its floating-point sampling uses an absolute tolerance of 1e-15, below the rounding error of
b = (y+tau)/sqrt(1-tau^2) ~ 7 at tau > 0.92) and checks that the exact values of m, a, b lie in the ranges computed
by upper_verify.Wfun.ranges.
usage: python3 range_recheck.py out_selftest1.txt rf2f.npz 21 14"""
import sys
import numpy as np
from mpmath import mp, mpf, sqrt
import upper_verify as UV

mp.dps = 40
log, cert, p, nbr = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, nbr, p)
eps = 1 / (1 - mpf(2) ** -p) ** 2 - 1
boxes = [tuple(map(float, s.split()[2:6])) for s in open(log) if s.startswith('RANGE INVALID')]
print('boxes flagged by the floating-point self-test:', len(boxes))
ok = True
for y0, y1, t0, t1 in boxes:
    mlo, mhi, alo, ahi, blo, bhi = W.ranges(y0, y1, t0, t1)
    worst = -1.0
    for y in np.linspace(y0, y1, 25):
        for t in np.linspace(t0, t1, 25):
            y_, t_ = mpf(float(y)), mpf(float(t))
            m = y_ / sqrt(1 + eps * t_ * t_)
            a = (y_ - t_) / sqrt(1 - t_ * t_)
            b = (y_ + t_) / sqrt(1 - t_ * t_)
            worst = max(worst, float(max(mlo - m, m - mhi, alo - a, a - ahi, blo - b, b - bhi)))
    ok = ok and worst <= 0
    print('y in [%.10f, %.10f], tau in [%.10f, %.10f]: largest exact excess over the ranges %.2e'
          % (y0, y1, t0, t1, worst))
print('all exact sample values inside the computed ranges:', ok)
