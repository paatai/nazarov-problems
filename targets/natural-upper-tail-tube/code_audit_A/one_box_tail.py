"""Curated by Paata Ivanisvili.
Monte Carlo (evidence only): number of nodal components in one box and in pairs of separated boxes for a planar field of the class
of constructor_A.md: spectral density proportional to exp(-|xi|), i.e. covariance (1+|x|^2)^(-3/2), q = const (1/4+|x|^2)^(-3/2).
Sampling: Fourier series on a torus of side T (periodised field), grid step h.  A component of Z(F) contained in a box corresponds to
exactly one component of {F != 0} in the box that does not touch the boundary of the box (the domain adjacent to it from inside).
Prints the empirical tail of the one-box count, -log P{N>=k}/k and /k^{3/2}, and the ratio P{N1>=k, N2>=k}/P{N>=k}^2 for boxes at
distance >= 2 box sides.
"""
import sys

import numpy as np
from scipy import ndimage

seed = int(sys.argv[1])
nsamp = int(sys.argv[2])
rng = np.random.default_rng(seed)
T, n = 32.0, 640                 # step 0.05
L = 3.2                          # box side: 64 grid steps
m = int(round(L / T * n))
freq = 2 * np.pi * np.fft.fftfreq(n, d=T / n)
kx, ky = np.meshgrid(freq, freq, indexing="ij")
amp = np.exp(-0.5 * np.hypot(kx, ky))
amp *= n * n / np.sqrt((amp**2).sum()) / n
st4 = ndimage.generate_binary_structure(2, 1)
counts = []
for _ in range(nsamp):
    z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    f = np.fft.ifft2(z * amp) * n
    for g in (f.real, f.imag):
        row = []
        for a in range(0, n, m):
            for b in range(0, n, m):
                box = g[a:a + m, b:b + m]
                tot = 0
                for s in (box > 0, box < 0):
                    lab, k = ndimage.label(s, structure=st4)
                    edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
                    tot += k - (edge > 0).sum()
                row.append(tot)
        counts.append(row)
np.save("/tmp/audit_tube/onebox_%d.npy" % seed, np.array(counts))
print("seed", seed, "variance check", f.real.var(), "mean count", np.mean(counts), "boxes", np.size(counts))
