# Curated by Paata Ivanisvili
# Monte Carlo: density of nodal components of monochromatic Gaussian waves with spectral density 1 + eps cos(k theta) (k even) on the unit circle.
# F(x) = Re sum_j a_j exp(i xi_j x), M equidistributed directions (random offset), complex Gaussian a_j with variance proportional to the density.
# Count: sign components of the grid function that do not touch the boundary of the window (each is bounded from outside by one nodal component).
# usage: aniso.py samples seed
import sys, time
import numpy as np
from scipy import ndimage
S, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed); t0 = time.time()
ppw, n = 14, 900
h = 2*np.pi/ppw; x = np.arange(n)*h; area = (n*h)**2; M = 1400
print(f"window {n*h:.0f} x {n*h:.0f}, {ppw} points per wavelength, {M} directions, {S} samples per case", flush=True)
cases = [(0, 0.0), (2, 0.5), (2, 0.95), (4, 0.5), (4, 0.95), (6, 0.95)]
acc = {c: [] for c in cases}
for s in range(S):
    th = (np.arange(M)+rng.random())*2*np.pi/M
    z = (rng.normal(size=M)+1j*rng.normal(size=M))
    E1, E2 = np.exp(1j*np.outer(x, np.cos(th))), np.exp(1j*np.outer(x, np.sin(th)))
    for k, e in cases:
        w = np.sqrt(1+e*np.cos(k*th)) if k else np.ones(M)
        # density must be pi-periodic for the real field: only the average over theta, theta+pi matters, k even is fine
        F = ((E1*(z*w))@E2.T).real
        pos = F > 0; tot = 0
        for g in (pos, ~pos):
            lab, q = ndimage.label(g)
            edge = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
            tot += q-np.count_nonzero(edge)
        acc[(k, e)].append(tot/area*4*np.pi)
base = np.array(acc[(0, 0.0)])
for c in cases:
    v = np.array(acc[c]); d = v-base
    print(f"density 1+{c[1]}cos({c[0]}theta): 4 pi * density = {v.mean():.5f} +- {v.std(ddof=1)/np.sqrt(S):.5f}; difference to the isotropic case {d.mean():+.5f} +- {d.std(ddof=1)/np.sqrt(S):.5f}"
          + (f"; difference/eps^2 = {d.mean()/c[1]**2:+.5f}" if c[1] else ""), flush=True)
print(f"[{time.time()-t0:.0f}s]")
