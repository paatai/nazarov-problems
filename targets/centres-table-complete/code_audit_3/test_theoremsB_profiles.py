# Curated by Paata Ivanisvili
# N121, audit 3: search for bodies of revolution against Theorem B of HIGHER_2 (|c(bd)-o|, d>=12) and of HIGHER_1 (|s-c(bd)|, d>=6); floating point.  All quotients are divided by the constant.
import sys, numpy as np
from math import gamma, sqrt, pi
rng = np.random.default_rng(int(sys.argv[1])); M = 1500; ch = (np.arange(M)+.5)/M*pi-pi/2; S, C = np.sin(ch), np.cos(ch)
def quot(d, y, r):                                        # profile r>=0 concave through the nodes y (y[0]=0, y[-1]=1)
    n = d-1; dy = np.diff(y); dr = np.diff(r); sl = np.sqrt(dy**2+dr**2); G, W = np.polynomial.legendre.leggauss(12); t = (G+1)/2; W = W/2
    R = r[:-1, None]+dr[:, None]*t; Y = y[:-1, None]+dy[:, None]*t; f = n*(R**(n-1)*W)*sl[:, None]; A = f.sum()+r[0]**n+r[-1]**n; cb = ((f*Y).sum()+y[-1]*r[-1]**n)/A
    h = (y[None]*S[:, None]+r[None]*C[:, None]).max(1); w = C**(n-1); w = w/w.sum(); wb = 2*(h*w).sum(); s = d*(h*S*w).sum()
    lo, hi = 0., 1.; F = lambda x: ((y-x)**2+r**2).max()
    for _ in range(60): a, b = lo+(hi-lo)/3, hi-(hi-lo)/3; lo, hi = (lo, b) if F(a) < F(b) else (a, hi)
    g = gamma(d/2)/(sqrt(pi)*gamma((d+1)/2)); c = (d-2)/(2*d*g); return abs(cb-(lo+hi)/2)/wb/c, abs(s-cb)/wb/c
def hull(y, r):
    idx = [0]
    for i in range(1, len(y)):
        while len(idx) > 1 and (r[idx[-1]]-r[idx[-2]])*(y[i]-y[idx[-2]]) <= (r[i]-r[idx[-2]])*(y[idx[-1]]-y[idx[-2]]): idx.pop()
        idx.append(i)
    return np.interp(y, y[idx], r[idx])
for d in (4, 5, 6, 7, 8, 10, 11, 12, 13, 16, 24):
    best = [0, 0]
    for which in (0, 1):
        for start in range(5):
            m = rng.integers(3, 9); y = np.r_[0, np.sort(rng.random(m-2)), 1]; r = hull(y, np.abs(rng.normal(size=m))*10**rng.uniform(-2.5, 0)); q = quot(d, y, r); f = q[which]; st = .5
            for _ in range(500):
                y2 = y.copy(); y2[1:-1] = np.sort(np.clip(y[1:-1]+st*.3*rng.normal(size=m-2), 1e-4, 1-1e-4)); r2 = hull(y2, np.abs(r*np.exp(st*rng.normal(size=m)*(rng.random(m) < .5))+st*.02*r.max()*rng.normal(size=m)))
                if np.min(np.diff(y2)) < 1e-6 or r2.max() < 1e-3: continue
                q = quot(d, y2, r2); best = [max(best[0], q[0]), max(best[1], q[1])]
                if q[which] > f: f, y, r = q[which], y2, r2; st = min(1, st*1.3)
                else: st = max(.01, st*.97)
    print("d=%2d: largest quotient/constant: |c(bd)-o|: %.4f   |s-c(bd)|: %.4f" % (d, *best), flush=True)
