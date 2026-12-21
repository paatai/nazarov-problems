"""Curated by Paata Ivanisvili.
Monte Carlo (evidence only), variants of one_box_tail.py: (a) F at level ell = 1 (in units of the standard deviation); (b) the derivative
field d_1 F at level 0 (spectral density vanishing on a line, Theorem 7).  Same torus, grid, boxes and counting rule; prints the one-box tail."""
import sys

import numpy as np
from scipy import ndimage

kind, nsamp = sys.argv[1], int(sys.argv[2])
rng = np.random.default_rng(17)
T, n, m = 32.0, 640, 64
freq = 2 * np.pi * np.fft.fftfreq(n, d=T / n)
kx, ky = np.meshgrid(freq, freq, indexing="ij")
amp = np.exp(-0.5 * np.hypot(kx, ky)) * (np.abs(kx) if kind == "d1" else 1.0)
amp *= n / np.sqrt((amp**2).sum())
level = 0.0 if kind == "d1" else 1.0
st4 = ndimage.generate_binary_structure(2, 1)
hist = np.zeros(60, dtype=np.int64)
for _ in range(nsamp):
    z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    f = np.fft.ifft2(z * amp) * n
    for g in (f.real - level, f.imag - level):
        for a in range(0, n, m):
            for b in range(0, n, m):
                box = g[a:a + m, b:b + m]
                tot = 0
                for s in (box > 0, box < 0):
                    lab, k = ndimage.label(s, structure=st4)
                    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
                    tot += k - (edge > 0).sum()
                hist[tot] += 1
N = hist.sum()
print("kind %s, level %.1f, boxes %d, mean %.4f" % (kind, level, N, (hist * np.arange(60)).sum() / N))
for k in range(1, int(np.max(np.nonzero(hist))) + 1):
    p = hist[k:].sum() / N
    print("%d %8d %.3e  -log P/k = %.3f  -log P/k^1.5 = %.3f" % (k, hist[k:].sum(), p, -np.log(p) / k, -np.log(p) / k**1.5))
