"""Evidence only.  Random plane wave (wave number 1) on a grid: probability that the nodal domain of q = (-1,0)
in the plane slit along r = {(s,0): s >= 0} reaches distance R.  Theorem 2 says that it tends to 0.
Critical percolation would suggest a power law with exponent 1/6 (boundary one-arm exponent 1/3, opening angle 2 pi)."""
import sys
import numpy as np
from scipy import ndimage

rng = np.random.default_rng(1)
h, n = 0.5, 421                        # mesh, grid points per side; the origin is a grid point
x = h * (np.arange(n) - n // 2)
waves, trials = 160, int(sys.argv[1]) if len(sys.argv) > 1 else 6000
X, Y = np.meshgrid(x, x)               # Y = row, X = column
dist = np.hypot(X, Y)
i0 = n // 2
Rs = [2, 4, 8, 16, 32, 64, 100]
hit = np.zeros(len(Rs)); hit_half = np.zeros(len(Rs)); cnt = 0
for _ in range(trials):
    t = rng.uniform(0, 2 * np.pi, waves)
    c = rng.normal(size=waves) + 1j * rng.normal(size=waves)
    F = ((np.exp(1j * np.outer(x, np.sin(t))) * c) @ np.exp(1j * np.outer(np.cos(t), x))).real
    iq = i0 - int(round(1 / h))
    s = F[i0, iq] > 0
    A = (F > 0) == s
    up = A.copy()
    A[i0, i0:] = False                 # the slit, one row of the grid
    lab, _ = ndimage.label(A)
    d = dist[lab == lab[i0, iq]].max()
    hit += np.array([d >= R for R in Rs])
    up[i0 + 1:, :] = False             # closed half-plane {y <= 0}, q on its boundary
    lab, _ = ndimage.label(up)
    d = dist[lab == lab[i0, iq]].max()
    hit_half += np.array([d >= R for R in Rs])
    cnt += 1
p, ph = hit / cnt, hit_half / cnt
print('trials', cnt)
print('R                     ', Rs)
print('slit plane  P(D >= R) ', np.round(p, 4))
print('half-plane  P(D >= R) ', np.round(ph, 4))
print('local exponents, slit ', np.round(-np.diff(np.log(p)) / np.diff(np.log(Rs)), 3), ' (1/6 = 0.167)')
print('local exponents, half ', np.round(-np.diff(np.log(ph)) / np.diff(np.log(Rs)), 3), ' (1/3 = 0.333)')
