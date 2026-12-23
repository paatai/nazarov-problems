"""Evidence only (not proof) for the mechanism of P1 and P5.

A planar stationary field G = F + A*cos(l0.x) is sampled on a grid, where F has covariance exp(-|x|^2/2)
(Bargmann-Fock) and the plane wave stands for the Cameron-Martin shift by a spectral bump at l0, |l0| >= 1.
Proxy for N_S(R; G) with S the unit disc and R = 28: the number of nodal domains (components of {G>0} and
of {G<0} on the grid) that do not reach the complement of the disc. A compact component of Z(G) inside the
disc is the outer boundary of exactly one such domain, so the proxy counts compact components.
The same 12 fields F are used for every amplitude A.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 -B stripe_shift_check.py > stripe_shift_check.out
"""
import numpy as np
from scipy import ndimage

rng = np.random.default_rng(20261221)
N, dx = 640, 0.1           # periodic box of side 64
R = 28.0                   # disc radius
x = (np.arange(N) - N / 2) * dx
X, Y = np.meshgrid(x, x, indexing="ij")
disc = X**2 + Y**2 < R**2
k = 2 * np.pi * np.fft.fftfreq(N, d=dx)
KX, KY = np.meshgrid(k, k, indexing="ij")
dens = np.exp(-(KX**2 + KY**2) / 2)          # spectral density of exp(-|x|^2/2), up to normalisation


def sample_bf():
    w = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    f = np.fft.ifft2(np.sqrt(dens) * w).real
    return f / f.std()


def inner_domains(G):
    cnt = 0
    for sign in (1, -1):
        lab, n = ndimage.label(sign * G > 0)
        if n == 0:
            continue
        touching = np.unique(lab[~disc])
        inside = np.setdiff1d(np.arange(1, n + 1), touching, assume_unique=False)
        cnt += inside.size
    return cnt


l0 = np.array([3.0, 1.0])  # |l0| = sqrt(10) >= 1
wave = np.cos(l0[0] * X + l0[1] * Y)
samples = 12
print(f"grid {N}x{N}, dx={dx}, disc radius R={R}, |l0|={np.linalg.norm(l0):.3f}, samples={samples}")
print("A      mean_count   min   max   #samples_with_0")
fields = [sample_bf() for _ in range(samples)]
for A in [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]:
    counts = [inner_domains(f + A * wave) for f in fields]
    print(f"{A:4.1f}   {np.mean(counts):10.2f}   {min(counts):4d}  {max(counts):4d}   {sum(c == 0 for c in counts):3d}")
supF = max(np.abs(f[disc]).max() for f in fields)
print(f"max over samples of sup_disc |F| = {supF:.2f}")
