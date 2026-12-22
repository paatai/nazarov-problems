# Curated by Paata Ivanisvili
"""Illustration of Theorem H of constructor_A6.md in the plane: Var N(R)/R^2 for squares of side R.

Fields on a torus (FFT, spacing 0.2, side 204.8), normalized to variance 1:
  annulus : uniform spectral density on 1 <= |xi| <= 1.3 (it vanishes near 0, so int K = 0);
  mixture : sqrt(0.8) (A cos x_1 + B sin x_1) (atoms, not ergodic) + sqrt(0.2) * annulus.
The variance is estimated from disjoint windows of the independent samples (about the pooled mean).
"""
import sys
import numpy as np
import contourpy

rng = np.random.default_rng(3)
n, h = 1024, 0.2
T = n * h
k = 2 * np.pi * np.fft.fftfreq(n, h)
K = np.hypot(k[:, None], k[None, :])
mask = ((K >= 1) & (K <= 1.3)).astype(float)
amp = np.sqrt(mask / mask.sum())
x = np.arange(n) * h
q1 = 2 * np.pi / T * round(T / (2 * np.pi))
SAMPLES = int(sys.argv[1]) if len(sys.argv) > 1 else 150
sizes = [64, 128, 256, 512]


def sample():
    z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    f = np.fft.fft2(z * amp)
    return f.real, f.imag


def loops(U, lev):
    """bounding boxes (grid units) and orientation of all closed contour lines in the fundamental square"""
    out = []
    for c in contourpy.contour_generator(np.arange(n), np.arange(n), U.T).lines(lev):
        if np.abs(c[0] - c[-1]).max() < 1e-9:
            a = np.sum(c[:-1, 0] * c[1:, 1] - c[1:, 0] * c[:-1, 1])
            out.append((*c.min(0), *c.max(0), a > 0))
    return np.array(out).reshape(-1, 5)


levels = [0.0, 1.5]
res = {}
for s in range(SAMPLES):
    for f in sample():
        a, b = rng.normal(size=2)
        mix = np.sqrt(0.8) * (a * np.cos(q1 * x) + b * np.sin(q1 * x))[:, None] + np.sqrt(0.2) * f
        for name, U in (("annulus", f), ("mixture", mix)):
            for lev in levels:
                L = loops(U, lev)
                for m in sizes:
                    i0, i1 = np.floor(L[:, 0] / m).astype(int), np.floor(L[:, 2] / m).astype(int)
                    j0, j1 = np.floor(L[:, 1] / m).astype(int), np.floor(L[:, 3] / m).astype(int)
                    q = n // m
                    ok = (i0 == i1) & (j0 == j1) & (i0 < q) & (j0 < q)
                    for typ, sel in (("LS", ok), ("ES", ok & (L[:, 4] > 0))):
                        cnt = np.bincount(i0[sel] * q + j0[sel], minlength=q * q)
                        res.setdefault((name, lev, typ, m), []).append(cnt)
print("samples:", 2 * SAMPLES, "of the torus; columns: side R; entries: mean/R^2 | Var/R^2")
print("%-22s" % "" + "".join("%20.1f" % (m * h) for m in sizes))
for name in ("annulus", "mixture"):
    for lev in levels:
        for typ in ("LS", "ES"):
            row = ""
            for m in sizes:
                c = np.concatenate(res[(name, lev, typ, m)]).astype(float)
                row += "%10.5f |%8.5f" % (c.mean() / (m * h) ** 2, c.var() / (m * h) ** 2)
            print("%-8s l=%.1f %s   " % (name, lev, typ) + row)
