"""Simulation of the plane wave on the square [0,R]^2 (illustration only, no part of the proof).
For each level l: slope of N against E = int (g^2-1), compared with c = -(l/2) nu'(l);
Var N / R^3 compared with I l^2 nu'(l)^2; residual variance after subtracting c E.
Usage: simulate.py R samples seed
"""
import sys, numpy as np
from scipy.ndimage import label
R, ns, seed = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
h, dl = 0.25, 0.05
levels = np.array([0., .5, 1., 1.5, 2.])
rng = np.random.default_rng(seed)
x = np.arange(0, R + h/2, h); n = len(x)
M = int(1.1*R*np.sqrt(2)) + 40                 # directions: covariance error 2 J_M(|z|), negligible
th = 2*np.pi*np.arange(M)/M
Ex, Ey = np.exp(1j*np.outer(x, np.cos(th))), np.exp(1j*np.outer(x, np.sin(th))).T
hexa = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]])   # triangulated grid: same rule for both signs
def inside(mask):
    lab, k = label(mask, structure=hexa)
    bd = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return k - np.count_nonzero(bd)
w = np.ones(n); w[0] = w[-1] = .5
E = np.zeros(ns); NES = np.zeros((ns, len(levels), 3)); NLS = np.zeros_like(NES)
for i in range(ns):
    z = rng.standard_normal(M) + 1j*rng.standard_normal(M)
    g = ((Ex*z) @ Ey).real/np.sqrt(M)
    E[i] = w @ (g*g - 1) @ w*h*h
    for j, l in enumerate(levels):
        for k, s in enumerate((-dl, 0., dl)):
            m = g >= l + s
            a = inside(m); NES[i, j, k] = a; NLS[i, j, k] = a + inside(~m)
I = (4/3*(1 - np.sqrt(2)) + 4*np.log(1 + np.sqrt(2)))/(2*np.pi)
print("R=%g samples=%d h=%g  Var E/R^3=%.3f (limit 4I=%.3f)" % (R, ns, h, E.var()/R**3, 4*I))
print("kind level    nu        nu'      c=-l nu'/2  slope+-err        corr   VarN/R^3  I l^2 nu'^2  resid/R^3  resid/R^2")
for name, N in (("ES", NES), ("LS", NLS)):
    for j, l in enumerate(levels):
        y = N[:, j, 1]; nu = y.mean()/R**2
        nup = (N[:, j, 2].mean() - N[:, j, 0].mean())/(2*dl*R**2)
        c = -l*nup/2; e0 = E - E.mean(); y0 = y - y.mean()
        b = (e0@y0)/(e0@e0); r = y0 - b*e0; err = np.sqrt((r@r)/(ns - 2)/(e0@e0))
        res = np.var(y - c*E)
        print("%s %5.1f  %.5f  %9.5f  %9.5f  %9.5f+-%.5f  %6.3f  %.2e   %.2e   %.2e   %.2e" % (
            name, l, nu, nup, c, b, err, np.corrcoef(E, y)[0, 1], y.var()/R**3, I*l*l*nup**2, res/R**3, res/R**2))
