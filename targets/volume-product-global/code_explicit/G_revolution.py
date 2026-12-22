# Curated by Paata Ivanisvili
"""Floating point search for bodies of revolution in R^n that violate (G) of NOTE_explicit.md: random start and hill climbing for the quotient
(-sum_{k>=4} E_k lam_k |r_k|^2) / ((n-1) E[r a (1-rho/h)]), in the position r_2 = 0 (axis scaled by bisection).
usage: python3 G_revolution.py n seconds seed [amplitude]   (with an amplitude: start from log rho = +-amplitude*P_6 instead of random bodies)"""
import numpy as np, sys, time
from math import comb
n, T, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
M = 500; b = (np.arange(M)+.5)/M*np.pi/2           # angle from the axis
w = np.sin(b)**(n-2); w /= w.sum()
C = np.cos(b[:, None]-b[None, :]); Cm = np.abs(np.cos(b[:, None]+b[None, :])); CC = np.maximum(C, Cm)
K = 40; t = np.cos(b); P = [np.ones(M), t]
for k in range(1, K): P.append(((2*k+n-2)*t*P[k]-k*P[k-1])/(k+n-2))
ks = np.arange(2, K+1, 2); PP = np.array([P[k] for k in ks])
dim = np.array([comb(n+k-1, k)-(comb(n+k-3, k-2)) for k in ks], float)
lam = []
for k in ks:
    r = 1.
    for i in range(k//2): r *= (2*i+1)/(n-1+2*i)
    lam.append((-1)**(k//2)*r)
lam = np.array(lam); E = ks*(ks+n-2.)
def hull(x, y):
    """points (x axis coordinate, y radial) -> h, rho on the grid"""
    R = np.hypot(x, y); B = np.arctan2(y, x)
    h = np.max(R[None, :]*np.maximum(np.cos(b[:, None]-B[None, :]), np.abs(np.cos(b[:, None]+B[None, :]))), 1)
    with np.errstate(divide='ignore'):
        rho = np.min(np.where(C > 1e-3, h[None, :]/np.maximum(C, 1e-3), 1e9), 1)
        rho = np.minimum(rho, np.min(np.where(np.cos(b[:, None]+b[None, :]) > 1e-3, h[None, :]/np.maximum(np.cos(b[:, None]+b[None, :]), 1e-3), 1e9), 1))
    return h, rho
def quot(f):
    rho0 = np.exp(f); x, y = rho0*np.cos(b), rho0*np.sin(b)
    lo, hi = -1.5, 1.5
    for _ in range(18):
        s = (lo+hi)/2; h, rho = hull(x*np.exp(s), y)
        r = rho**(n-1); r /= (w*r).sum(); c2 = (w*r*PP[0]).sum()
        if c2 > 0: hi = s
        else: lo = s
    c = PP@(w*r); rk = dim*c**2; a = 1+(lam[1:]*dim[1:]*c[1:])@PP[1:]
    L = -(E[1:]*lam[1:]*rk[1:]).sum(); R = (n-1)*(w*r*a*(1-rho/h)).sum()
    return L/R if R > 1e-7 else -9, rk, rho.max()/rho.min(), L, R
def rand():
    kind = rng.integers(3)
    if kind == 0: return sum(rng.normal()*rng.uniform(.01, .2)/k*np.cos(2*k*b+0) for k in range(1, 8))
    if kind == 1:
        f = np.zeros(M)
        for _ in range(rng.integers(1, 5)): f = np.minimum(f, np.log(rng.uniform(.6, 1.)/np.maximum(np.abs(np.cos(b-rng.uniform(0, np.pi/2))), 1e-2)))
        return f
    f = -.3*np.ones(M)*rng.uniform(0, 1)
    for _ in range(rng.integers(1, 6)): f[rng.integers(M)] = rng.uniform(0, .3)
    return f
t0 = time.time(); best = (-9,); cnt = 0
if len(sys.argv) > 4:
    for sg in (1, -1):
        f = sg*float(sys.argv[4])*P[6]; q = quot(f); cnt += 1
        print('n=%d start %+.3f P_6: quotient %.3f, max/min rho %.3f' % (n, sg*float(sys.argv[4]), q[0], q[2]))
        if q[0] > best[0]: best = q; bf = f
while len(sys.argv) <= 4 and time.time()-t0 < T*.4:
    f = rand(); q = quot(f); cnt += 1
    if q[0] > best[0]: best = q; bf = f
print("n=%d: random phase %d bodies, best quotient %.3f (max/min rho %.3f)" % (n, cnt, best[0], best[2]))
step = .03 if len(sys.argv) <= 4 else .3*float(sys.argv[4])
while time.time()-t0 < T:
    c = rng.uniform(0, np.pi/2); s = rng.uniform(.03, .5)
    g = bf+rng.normal()*step*rng.uniform(.05, 1)*np.exp(-(b-c)**2/(2*s*s)) if rng.random() < .8 else bf*(1+rng.normal()*.1)
    q = quot(g); cnt += 1
    if q[0] > best[0] and q[4] > 1e-5: best = q; bf = g
print("n=%d: after hill climbing (%d bodies): quotient %.3f, max/min rho %.3f, L=%.5f, R=%.5f, r_k^2 for k=4,6,8,10: %s" % (n, cnt, best[0], best[2], best[3], best[4], np.round(best[1][1:5], 5)))
np.savez('/tmp/G_revolution_n%d_s%d.npz' % (n, seed), b=b, f=bf)
# check of the best body on a finer grid (3 times as many points)
M2 = 3*M; b2 = (np.arange(M2)+.5)/M2*np.pi/2; f2 = np.interp(b2, b, bf); best0 = best[0]
M, b = M2, b2; w = np.sin(b)**(n-2); w /= w.sum(); C = np.cos(b[:, None]-b[None, :]); t = np.cos(b); P = [np.ones(M), t]
for k in range(1, K): P.append(((2*k+n-2)*t*P[k]-k*P[k-1])/(k+n-2))
PP = np.array([P[k] for k in ks]); q = quot(f2)
print("n=%d: the same body on a grid of %d points: quotient %.4f (before: %.4f), L=%.6f, R=%.6f, r_2^2=%.1e" % (n, M, q[0], best0, q[3], q[4], q[1][0]))
