"""Simulation of the plane wave (illustration only, no part of the proof).
Window [0,R]^2 inside a square with margin m. N counts the components (not touching the outer boundary)
whose first grid point in reading order lies in the window. This differs from N_*(R,l) by O(R) in L^2 and has
no boundary bias in the mean. E = int over the window of (g^2-1).
Predicted: slope of N against E -> c = -(l/2) nu'(l), and Var N / R^3 -> I l^2 nu'(l)^2.
Usage: simulate_bulk.py R samples seed shifts   (shifts=1: also estimate nu' by a central difference, saved to nup.npy)
"""
import os, sys, time, numpy as np
from scipy.ndimage import label
R, ns, seed, shifts = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
h, dl, m = 0.4, 0.05, 12.0
levels = np.array([0., .5, 1., 1.5, 2.])
rng = np.random.default_rng(seed)
x = np.arange(-m, R + m + h/2, h); n = len(x)
i0, i1 = int(round(m/h)), int(round((R + m)/h))
M = int(1.1*(R + 2*m)*np.sqrt(2)) + 40
th = 2*np.pi*np.arange(M)/M
Ex, Ey = np.exp(1j*np.outer(x, np.cos(th))), np.exp(1j*np.outer(x, np.sin(th))).T
hexa = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])
def count(mask):
    lab, k = label(mask, structure=hexa)
    f = lab.ravel(); idx = np.flatnonzero(f)
    first = np.zeros(k + 1, dtype=np.int64); first[f[idx][::-1]] = idx[::-1]
    r, c = np.divmod(first, n)
    ok = (r >= i0) & (r < i1) & (c >= i0) & (c < i1); ok[0] = False
    for b in (lab[0], lab[-1], lab[:, 0], lab[:, -1]): ok[b] = False
    return np.count_nonzero(ok)
w = np.ones(i1 - i0 + 1); w[0] = w[-1] = .5
sh = (-dl, 0., dl) if shifts else (0.,)
E = np.zeros(ns); NES = np.zeros((ns, len(levels), len(sh))); NLS = np.zeros_like(NES)
for i in range(ns):
    z = rng.standard_normal(M) + 1j*rng.standard_normal(M)
    g = ((Ex*z) @ Ey).real/np.sqrt(M)
    q = g[i0:i1 + 1, i0:i1 + 1]
    E[i] = w @ (q*q - 1) @ w*h*h
    for j, l in enumerate(levels):
        for k, s in enumerate(sh):
            mk = g >= l + s; a = count(mk)
            NES[i, j, k] = a; NLS[i, j, k] = a + count(~mk)
I = (4/3*(1 - np.sqrt(2)) + 4*np.log(1 + np.sqrt(2)))/(2*np.pi)
if shifts:
    nup = np.array([(A[:, :, 2] - A[:, :, 0]).mean(0)/(2*dl*R*R) for A in (NES, NLS)])
    se = np.array([(A[:, :, 2] - A[:, :, 0]).std(0)/np.sqrt(ns)/(2*dl*R*R) for A in (NES, NLS)])
    np.save('nup.npy', nup)
else:
    while not os.path.exists('nup.npy'): time.sleep(5)
    time.sleep(1); nup = np.load('nup.npy'); se = np.full_like(nup, np.nan)
mid = 1 if shifts else 0
C0 = 4*np.pi*np.sqrt(2*np.pi)
print("R=%g samples=%d h=%g margin=%g  Var E/R^3=%.3f (limit 4I=%.3f)" % (R, ns, h, m, E.var()/R**3, 4*I))
print("kind level   nu        nu' (+-)            c=-l nu'/2  slope (+-)          corr    VarN/R^3  I l^2 nu'^2  resid/R^3")
for a, (name, N) in enumerate((("ES", NES), ("LS", NLS))):
    for j, l in enumerate(levels):
        y = N[:, j, mid]; c = -l*nup[a, j]/2
        e0, y0 = E - E.mean(), y - y.mean()
        b = (e0@y0)/(e0@e0); r = y0 - b*e0; err = np.sqrt((r@r)/(ns - 2)/(e0@e0))
        print("%s  %4.1f  %.5f  %9.5f (%.5f)  %9.5f  %9.5f (%.5f)  %6.3f  %.3e  %.3e   %.3e" % (
            name, l, y.mean()/R**2, nup[a, j], se[a, j], c, b, err, np.corrcoef(E, y)[0, 1],
            y.var()/R**3, I*l*l*nup[a, j]**2, np.var(y - c*E)/R**3))
print("bracket for -nu' of ES from Section 7 (l>0: d_max - d_saddle <= -nu' <= d_max):",
      ["l=%.1f: [%.5f, %.5f]" % (l, (l*l - 1)*np.exp(-l*l/2)/C0, (l*l - 1 + np.exp(-l*l))*np.exp(-l*l/2)/C0) for l in levels[1:]])
