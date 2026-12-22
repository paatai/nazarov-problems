# Curated by Paata Ivanisvili
# Monte Carlo (evidence only): number of nodal components of plane waves with spectral density a(theta) on the unit circle in squares of side 101, 202, 404.
# F(x) = Re sum_j sqrt(a(theta_j)) z_j exp(i xi(theta_j) x), M equidistributed directions with a random offset, z_j complex Gaussian, the same z_j for all a.
# Count: sign components of the grid function that do not touch the boundary of the square. usage: varR.py samples seed
import sys, time
import numpy as np
from scipy import ndimage
S, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed); t0 = time.time()
ppw, n, M = 14, 900, 1400
h = 2*np.pi/ppw; x = np.arange(n)*h
cases = [("1", lambda t: 1+0*t), ("1+0.5cos2t", lambda t: 1+.5*np.cos(2*t)), ("1+0.95cos2t", lambda t: 1+.95*np.cos(2*t))]
sizes = [225, 450, 900]
def count(F):
    pos = F > 0; tot = 0
    for g in (pos, ~pos):
        lab, q = ndimage.label(g)
        e = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
        tot += q-np.count_nonzero(e)
    return tot
def report(K):
    print(f"{K} samples, {ppw} points per wavelength, {M} directions  [{time.time()-t0:.0f}s]")
    for c, _ in cases:
        for m in sizes:
            v = np.array(acc[(c, m)], float); L = m*h; b = np.array(acc[("1", m)], float)
            d = (v.mean(1)-b.mean(1))*4*np.pi/L**2
            var = v.var(ddof=1); r2 = np.random.default_rng(5); bs = [v[r2.integers(0, K, K)].var(ddof=1) for _ in range(300)]
            print(f"  a={c:12s} side {L:5.0f}: 4 pi mean/area {v.mean()*4*np.pi/L**2:.5f}; difference to a=1: {d.mean():+.5f} +- {d.std(ddof=1)/np.sqrt(K):.5f}; Var/side^2 = {var/L**2:.5f} +- {np.std(bs)/L**2:.5f}", flush=True)
acc = {(c, m): [] for c, _ in cases for m in sizes}
for s in range(S):
    th = (np.arange(M)+rng.random())*2*np.pi/M
    z = rng.normal(size=M)+1j*rng.normal(size=M)
    E1, E2 = np.exp(1j*np.outer(x, np.cos(th))), np.exp(1j*np.outer(x, np.sin(th)))
    for c, a in cases:
        F = ((E1*(z*np.sqrt(a(th))))@E2.T).real
        for m in sizes:
            acc[(c, m)].append([count(F[i:i+m, j:j+m]) for i in range(0, n, m) for j in range(0, n, m)])
    if (s+1) % 40 == 0: report(s+1)
