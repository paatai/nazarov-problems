r"""Blind reconstruction A, further tests.

(1) second identity (7.1): lambda(Omega_y) = 2n |Omega_y|, lambda = d^n nu, for finite sets F. On the facets
    |z_i-z_j| dsigma = (R_i(w)^n + R_j(w)^n) dw, so lambda(Omega_y) = sum_i int R_i(w)^n 1{|z_i+R_i w-y| < R_i} dw,
    and |Omega_y| = (1/n) int r_y(w)^n dw with the radial function r_y of the Voronoi cell of y in F cup {y}.
(2) Theorem 3(b), n=2, discs: E = unit square cap strips of density 1/2; |{M1_E > 1/2}|/|E| on a pixel grid (FFT); claim: infimum 2."""
import numpy as np
from check_thm1_lib import leave, bounded_cell
rng = np.random.default_rng(11)

print('(1) lambda(Omega_y)/(2n|Omega_y|)')
for n, N, M in ((2, 6, 200000), (2, 25, 200000), (3, 12, 300000), (4, 25, 200000)):
    res = []
    for _ in range(3):
        while True:
            z = rng.normal(size=(N, n)); y = rng.normal(size=n) * .3
            if bounded_cell(z, y): break
        def dirs():
            if n == 2: th = (np.arange(M) + rng.random()) * 2 * np.pi / M; return np.c_[np.cos(th), np.sin(th)]
            w = rng.normal(size=(M, n)); return w / np.linalg.norm(w, axis=1)[:, None]
        L = 0
        for i in range(N):
            w = dirs(); R = leave(z, i, w); ok = np.isfinite(R); a = z[i] + R[ok, None] * w[ok]; L += np.sum(R[ok] ** n * (np.linalg.norm(a - y, axis=1) < R[ok])) / M
        r = leave(np.vstack([z, y]), N, dirs()); res.append(L / (2 * np.mean(r ** n)))
    print(f'  n={n}, #F={N}:', ', '.join(f'{x:.4f}' for x in res), flush=True)

print('(2) unit square with strips of density 1/2, discs')
from numpy.fft import rfft2, irfft2
for S in (64, 128, 256):
    G = 5 * S // 2; o = 3 * S // 4; f = np.zeros((G, G)); f[o:o + S, o:o + S] = ((np.arange(S) % 8) < 4)[:, None]; ff = rfft2(f); U = np.zeros((G, G), bool)
    x = np.fft.fftfreq(G, 1 / G); r2 = x[:, None] ** 2 + x[None] ** 2
    for r in np.unique(np.r_[np.arange(.5, 10, .5), np.geomspace(10, S * .6, 40)]):
        B = (r2 <= r * r).astype(float); fB = rfft2(B); C = irfft2(ff * fB, (G, G)) / B.sum() > .5 + 1e-9
        if C.any(): U |= irfft2(rfft2(C.astype(float)) * fB, (G, G)) > .5
    print(f'  period 1/{S // 8}: {U.sum() / f.sum():.4f}', flush=True)
