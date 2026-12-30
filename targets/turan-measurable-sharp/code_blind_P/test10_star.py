# Curated by Paata Ivanisvili
# Test 10: claim (*): I=[0,1], t0=1, one factor with zeros x_n=1-y, x_n-d, ...; mu_E = arcsine law of [0,|E|] pushed to E in linear order.
# Is int log min(1,S/S(1)) dmu_E >= log(|E|/4) for every E?  Minimum over E by dynamic programming on a grid of n cells.
import numpy as np, sys
n = 480; sub = 40
tt = (np.arange(n*sub)+.5)/(n*sub)
def cellavg(d, y):
    dist = np.abs((tt-(1-y)+d/2) % d - d/2); r0 = min(y, d-y)
    s = np.log(np.minimum(1, np.sin(np.pi*np.maximum(dist, 1e-12)/d)/np.sin(np.pi*r0/d)))
    return s.reshape(n, sub).mean(1)
def om(m):
    return np.diff(2/np.pi*np.arcsin(np.sqrt(np.arange(m+1)/m)))
def minV(g, m):
    w = om(m); D = np.full(m+1, np.inf); D[0] = 0.
    for i in range(n):
        D[1:] = np.minimum(D[1:], D[:-1]+w*g[i])
    return D[m]
ms = [12, 24, 48, 96, 160, 240, 320, 400, 460]
glob = []
for d in (2., 1.2, 1.0, .98, .95, .9, .85, .8, .75, .7, .667, .6, .55, .5, .45, .4, .35, .3, .25, .2, .15):
    best = (9, None)
    for th in np.arange(.05, 1, .05):
        y = th*d
        if y > 1: continue
        g = cellavg(d, y)
        for m in ms:
            v = minV(g, m)-np.log(m/n/4)
            if v < best[0]: best = (v, (round(float(th), 2), m/n))
    glob.append((best[0], d)); print(f"d={d:6.3f}  min over y,|E|,E of V-log(|E|/4) = {best[0]:8.4f}  at (y/d,|E|) = {best[1]}", flush=True)
