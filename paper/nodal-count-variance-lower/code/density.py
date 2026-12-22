# Curated by Paata Ivanisvili
# Monte Carlo estimate (evidence only) of the density nu(a) of nodal components of the plane wave F_a with spectral density a on the unit circle,
# for some densities a, and of the variance of the count in squares. Used only in the numerical remark in Section 1.5 of the paper.
# F(x) = Re sum_j sqrt(a(theta_j-phi)) z_j exp(i xi(theta_j) x), z_j complex Gaussian (the same for all a), M equidistributed directions with random
# offset; the density a is rotated by a random angle phi in every sample, so that the grid directions cause no systematic error.
# Count of nodal loops in a square: components of {F>0} (4-neighbours) and of {F<0} (8-neighbours) that do not touch the boundary. This is the
# topology of a triangulated surface, so no artificial components arise. The boundary error O(1/S) is removed by comparing side S and side S/2.
# usage: density.py samples seed
import sys, time
import numpy as np
from scipy import ndimage
S, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed); t0 = time.time()
ppw, n, M = 16, 768, 1100
h = 2*np.pi/ppw; x = (np.arange(n)-n/2)*h; side = n*h; c8 = np.ones((3, 3), int)
def bumps(k, w):                                   # k directions modulo pi, von Mises bumps of width w
    return lambda t: sum(np.exp((np.cos(2*(t-np.pi*i/k))-1)/(4*w*w)) for i in range(k))
def norm(f):
    t = np.arange(4096)*2*np.pi/4096; m = f(t).mean(); return lambda s: f(s)/m
cases = [("1", lambda t: 1+0*t), ("1+0.5cos2t", lambda t: 1+.5*np.cos(2*t)), ("1+0.9cos2t", lambda t: 1+.9*np.cos(2*t)),
         ("1+0.5cos4t", lambda t: 1+.5*np.cos(4*t)), ("1+0.9cos4t", lambda t: 1+.9*np.cos(4*t)),
         ("1+0.5cos6t", lambda t: 1+.5*np.cos(6*t)), ("1+0.9cos6t", lambda t: 1+.9*np.cos(6*t)),
         ("3 dir, w=0.15", norm(bumps(3, .15))), ("3 dir, w=0.05", norm(bumps(3, .05))), ("2 dir, w=0.15", norm(bumps(2, .15)))]
def count(P):
    tot = 0
    for g, st in ((P, None), (~P, c8)):
        lab, q = ndimage.label(g, structure=st)
        e = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); tot += q-np.count_nonzero(e)
    return tot
N1 = {c: [] for c, _ in cases}; N2 = {c: [] for c, _ in cases}
def report(K):
    print(f"{K} samples, squares of side {side:.0f} and {side/2:.0f}, {ppw} points per wavelength, {M} directions [{time.time()-t0:.0f}s]")
    ref = None
    for c, _ in cases:
        a = np.array(N1[c], float)*4*np.pi/side**2; b = np.array(N2[c], float)*4*np.pi/(side/2)**2
        e = 2*a-b.mean(1); ref = e if ref is None else ref; d = e-ref
        v1 = np.array(N1[c], float).var(ddof=1)/side**2; v2 = np.array(N2[c], float).var(ddof=1)/(side/2)**2
        print(f"  a = {c:14s} 4 pi nu = {e.mean():.4f} +- {e.std(ddof=1)/np.sqrt(K):.4f}; minus isotropic {d.mean():+.4f} +- {d.std(ddof=1)/np.sqrt(K):.4f}; Var/area: side {side/2:.0f}: {v2:.5f}, side {side:.0f}: {v1:.5f} (+-{v1*np.sqrt(2/K):.5f})", flush=True)
for s in range(S):
    th = (np.arange(M)+rng.random())*2*np.pi/M; phi = rng.random()*2*np.pi
    z = rng.normal(size=M)+1j*rng.normal(size=M)
    E1, E2 = np.exp(1j*np.outer(x, np.cos(th))), np.exp(1j*np.outer(x, np.sin(th)))
    for c, a in cases:
        P = ((E1*(z*np.sqrt(a(th-phi))))@E2.T).real > 0
        N1[c].append(count(P)); m = n//2
        N2[c].append([count(P[i:i+m, j:j+m]) for i in (0, m) for j in (0, m)])
    if (s+1) in (10, 40, 80, 120, 160, 200, 300, 400): report(s+1)
