"""Numerical: fraction of Omega covered by verified boxes for c uniform (Lebesgue) in the ball B^3, restricted to Ch and
then to Omega (m', s' present).  usage: python3 coverage2.py nomega boxfile1 [boxfile2 ...]"""
import sys
import numpy as np
from clib import named_crit, klein_to_uhs, in_Ch

n = int(sys.argv[1])
cells = []
for f in sys.argv[2:]:
    for line in open(f):
        s = line.split()
        if s[6] == 'certified' or s[6].isdigit():
            cells.append(list(map(float, s[:6])))
cells = np.array(cells)
rng = np.random.default_rng(23)
nch = 0; rows = []
while len(rows) < n:
    c = rng.uniform(-1, 1, 3)
    if c @ c >= 1:
        continue
    wc, rho = klein_to_uhs(c)
    if not in_Ch(wc, rho):
        continue
    nch += 1
    d = named_crit(wc, rho)
    if d['mp'] is None or d['sp'] is None:
        continue
    k = wc * rho ** 2; l = np.log(rho)
    hit = bool(np.any((cells[:, 0] <= k.real) & (k.real <= cells[:, 1]) & (cells[:, 2] <= k.imag) & (k.imag <= cells[:, 3])
                      & (cells[:, 4] <= l) & (l <= cells[:, 5])))
    rows.append((rho, abs(d['mp'] - d['sp']), hit))
R = np.array(rows, float)
print(f"uniform c in Ch: {nch} samples, {len(R)} in Omega (fraction {len(R) / nch:.3f}); covered fraction of Omega {R[:, 2].mean():.3f}")
for lo, hi in [(0, .02), (.02, .05), (.05, .1), (.1, .2), (.2, 2)]:
    m = (R[:, 1] >= lo) & (R[:, 1] < hi)
    if m.any():
        print(f"|m' - s'| in [{lo},{hi}): n={m.sum():5d}  covered fraction {R[m, 2].mean():.3f}")
for lo, hi in [(0, .8), (.8, 1.0), (1.0, 1.2), (1.2, 1.65), (1.65, 1e9)]:
    m = (R[:, 0] >= lo) & (R[:, 0] < hi)
    if m.any():
        print(f"rho in [{lo},{hi}): n={m.sum():5d}  covered fraction {R[m, 2].mean():.3f}")
