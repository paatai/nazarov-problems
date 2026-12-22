# Evidence for Claim 3 (m = 2). Usage: python3 simulate.py seed nrep outdir
# Field: uniform spectral density on the unit disc, rho = 1/pi, covariance 2 J_1(r)/r (square integrable, not integrable).
# It is simulated on a torus of side 1024 h, h = 0.4; every repetition gives two independent fields.
# For R = 64, 128, 256 grid points (sides 25.6, 51.2, 102.4) and the levels 0, 0.5, 1 the script counts the components
# of {F >= level} (ES) and of {F = level} (LS) in the interior of all disjoint squares of side R.
# LS = components of {F >= level} (4-neighbours) that do not meet the boundary + the same for {F < level} (8-neighbours);
# this identity holds in the plane for a regular level. Output: outdir/sim_<seed>.npz, evaluated by analyse.py.
import sys
import numpy as np
from scipy import ndimage as nd

seed, nrep, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
rng = np.random.default_rng(seed)
n, h = 1024, 0.4
k = 2 * np.pi * np.fft.fftfreq(n, h)
mask = (k[:, None] ** 2 + k[None, :] ** 2 <= 1)
M = mask.sum()
levels, Rs = (0., 0.5, 1.), (64, 128, 256)
S8 = np.ones((3, 3), int)
acc = {(R, l, s): [] for R in Rs for l in levels for s in ('ES', 'LS')}
I = {R: [] for R in Rs}


def touching(lab):
    return len(np.setdiff1d(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])), [0]))


for rep in range(nrep):
    a = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) * mask
    Z = np.fft.ifft2(a) * n * n / np.sqrt(M)
    for F in (Z.real, Z.imag):
        for R in Rs:
            for i in range(0, n, R):
                for j in range(0, n, R):
                    f = F[i:i + R, j:j + R]
                    I[R].append(f.sum() * h * h)
                    for l in levels:
                        p = f >= l
                        lp, cp = nd.label(p)
                        lm, cm = nd.label(~p, structure=S8)
                        es = cp - touching(lp)
                        acc[R, l, 'ES'].append(es)
                        acc[R, l, 'LS'].append(es + cm - touching(lm))
np.savez('%s/sim_%d.npz' % (outdir, seed), **{'N_%d_%g_%s' % q: np.array(v) for q, v in acc.items()},
         **{'I_%d' % R: np.array(v) for R, v in I.items()})
