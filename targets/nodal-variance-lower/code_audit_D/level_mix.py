# Curated by Paata Ivanisvili
# Side remark of the audit (evidence only): density of nodal components for the spectral measures (1-p) delta_0 + p mu on the closed unit disc,
# mu = uniform measure on the circle.  F = sqrt(p) (f + s Z), s^2 = (1-p)/p, so the density is E c(f, s Z), c(f,l) = density of the components of {f = l}.
# c(f,l) is computed by Monte Carlo on a grid of levels (count and boundary correction as in density.py), then averaged over the Gaussian level.
# Proved lower bound (Euler characteristic density, |chi(l)| = |l| exp(-l^2/2)/(2 (2 pi)^(3/2))):  E|chi(sZ)| = s/(4 pi^2 (1+s^2)) <= 1/(8 pi^2).
# usage: level_mix.py samples seed
import sys, time
import numpy as np
from scipy import ndimage
S, seed = int(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
ppw, n, M = 16, 640, 900; h = 2*np.pi/ppw; x = np.arange(n)*h; side = n*h; c8 = np.ones((3, 3), int); L = np.arange(0, 3.21, .2)
def count(P):
    tot = 0
    for g, st in ((P, None), (~P, c8)):
        lab, q = ndimage.label(g, structure=st); e = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); tot += q-np.count_nonzero(e)
    return tot
acc = []
for s in range(S):
    th = (np.arange(M)+rng.random())*2*np.pi/M; z = (rng.normal(size=M)+1j*rng.normal(size=M))/np.sqrt(M)
    F = ((np.exp(1j*np.outer(x, np.cos(th)))*z)@np.exp(1j*np.outer(x, np.sin(th))).T).real; row = []
    for l in L:
        P = F > l; m = n//2
        row.append(2*count(P)/side**2-np.mean([count(P[i:i+m, j:j+m]) for i in (0, m) for j in (0, m)])/(side/2)**2)
    acc.append(row)
acc = np.array(acc); c = acc.mean(0); e = acc.std(0, ddof=1)/np.sqrt(S); chi = L*np.exp(-L**2/2)/(2*(2*np.pi)**1.5)
print(f"{S} samples, side {side:.0f} [{time.time()-t0:.0f}s]; level, 4 pi c(f,l), error, 4 pi chi(l):")
for a in zip(L, 4*np.pi*c, 4*np.pi*e, 4*np.pi*chi): print("   %.1f  %.4f +- %.4f   %.4f" % a)
for s in (.25, .5, .75, 1., 1.25, 1.5):
    u = np.linspace(0, L[-1], 3201); w = 2*np.exp(-u*u/2/s/s)/np.sqrt(2*np.pi)/s; v = 4*np.pi*(np.interp(u, L, c)*w).sum()*(u[1]-u[0])
    print(f"s={s:.2f} (mass of delta_0: {s*s/(1+s*s):.2f}): 4 pi density = {v:.4f} (levels above {L[-1]} left out); proved lower bound {4*np.pi*s/(4*np.pi**2*(1+s*s)):.4f}")
