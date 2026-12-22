# Curated by Paata Ivanisvili
"""Floating point search for bodies of revolution in R^n that violate (J-) or (J+) of NOTE_explicit.md: hill climbing for J-/E_nu log(1/cos alpha) or -J+/E_nu log(1/cos alpha)
in the position r_2 = 0; a violation is a value > 0.  Bodies with R < 5e-4 are rejected (discretization error).  In the output L = J- or J+, R = E_nu log(1/cos alpha).
usage: python3 J_revolution.py n seconds seed amplitude minus|plus   (start from log rho = +-amplitude*P_6, for plus +-amplitude*P_4)"""
import numpy as np, sys, time
from math import comb
n, T, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
M = 220; b = (np.arange(M)+.5)/M*np.pi/2           # angle from the axis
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
MODE = sys.argv[5]
def quot(f):
    rho0 = np.exp(f); x, y = rho0*np.cos(b), rho0*np.sin(b)
    lo, hi = -.3, .3
    for _ in range(13):
        s = (lo+hi)/2; h, rho = hull(x*np.exp(s), y)
        r = rho**(n-1); r /= (w*r).sum(); c2 = (w*r*PP[0]).sum()
        if c2 > 0: hi = s
        else: lo = s
    c = PP@(w*r); rk = dim*c**2; a = 1+(lam*dim*c)@PP
    v = np.log(h)+np.log(a); base = np.log((w*rho**(n-1)).sum())-np.log((w*rho**n).sum())
    Q1 = np.where(C > 1e-3, h[None, :]/np.maximum(C, 1e-3), 1e9); C2 = np.cos(b[:, None]+b[None, :])
    Q2 = np.where(C2 > 1e-3, h[None, :]/np.maximum(C2, 1e-3), 1e9)
    Q = np.minimum(Q1, Q2); iu = Q.argmin(1)
    rs = w*rho**n; rs /= rs.sum(); ho = w*h**(-n); ho /= ho.sum()
    den = (rs*np.log(np.maximum(rho/h[iu], 1))).sum()
    Jm = (rs*v[iu]).sum()+base; Jp = (ho*v).sum()+base
    if den < 5e-4: return -9, rk, 1., Jm, den
    return (Jm/den if MODE == "minus" else -Jp/den), rk, rho.max()/rho.min(), Jm if MODE == "minus" else Jp, den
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
        f = sg*float(sys.argv[4])*P[6 if MODE == 'minus' else 4]; q = quot(f); cnt += 1
        print('n=%d start %+.3f P: quotient %.3f, max/min rho %.3f' % (n, sg*float(sys.argv[4]), q[0], q[2]))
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
