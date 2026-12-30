# Curated by Paata Ivanisvili
# N121 audit DO3: attempt to refute Theorem 13. Bodies in R^4 that are infinitely thin in one direction, with a thickness proportional to y = <x,v>:
# {x+z z2 : x in K3, |z| <= delta y}, K3 convex in the half ball {y >= 0} of R^3. The centroid is the mean over K3 with the density y.
# K3 = hull of contact points p+- = (cos b,0,+-sin b), q+- = (-cos b2,0,+-sin b2), 0 or tilted, and a part of the sphere {y >= h', |z| <= dl*y}.
import numpy as np, math
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
c4 = 0.68964163521226
def ratio(V):
    H = ConvexHull(V, qhull_options='QJ'); c = V[H.vertices].mean(0); T = V[H.simplices]; A = T-c
    vol = np.abs(np.einsum('ij,ij->i', A[:, 0], np.cross(A[:, 1], A[:, 2])))/6; P = np.concatenate([T, np.repeat(c[None, None], len(T), 0)], 1); y = P[:, :, 1]; sy = y.sum(1)
    w = vol*sy/4; m = np.empty(3)
    for k in range(3):
        x = P[:, :, k]; m[k] = np.sum(vol*((x*y).sum(1)+x.sum(1)*sy)/20)
    g = m/w.sum(); hv = V[H.vertices]; D = math.sqrt(((hv[:, None]-hv[None])**2).sum(2).max()); return np.linalg.norm(g)/D, D
def body(b, b2, h1, dl, sh, n=60, nz=7):
    pts = [(math.cos(b), 0, math.sin(b)), (math.cos(b), 0, -math.sin(b)), (-math.cos(b2), 0, math.sin(b2)), (-math.cos(b2), 0, -math.sin(b2))]
    h1 = min(max(h1, .3), .97); dl = max(dl, 1e-5); hh = math.asin(h1); f = np.linspace(hh, math.pi-hh, n)+sh; psi = np.linspace(-math.atan(dl), math.atan(dl), nz)
    for p in psi:
        s = np.sin(f); pts += list(np.c_[np.cos(f), s*math.cos(p), s*math.sin(p)])
    V = np.array(pts); return V[V[:, 1] >= 0]
print('b=b2=0, thin: %.6f (c_4/2 = %.6f)' % (ratio(body(1e-9, 1e-9, .862, 1e-3, 0, 400, 3))[0], c4/2))
for one in (False, True):
    for b in (.001, .003, .01, .03, .1, .2, .3, .45, .6):
        best = (-1,)
        for dl0 in (.5*b**.5, b**(1/3.), .4):
            f = lambda q: -ratio(body(b, 0 if one else b, q[0], abs(q[1]), q[2]))[0]
            q = minimize(f, [.86, dl0, 0.], method='Nelder-Mead', options={'maxiter': 160, 'xatol': 1e-4, 'fatol': 1e-8})
            if -q.fun > best[0]: best = (-q.fun, q.x, ratio(body(b, 0 if one else b, *q.x))[1])
        print('spread %s b=%.3f: best |g|/D = %.6f, minus c_4/2 = %+.6f, D=%.5f, h=%.3f dl=%.3f; (c_4/2-ratio)/b^(2/3) = %.3f' % ('one side ' if one else 'both sides', b, best[0], best[0]-c4/2, best[2], best[1][0], abs(best[1][1]), (c4/2-best[0])/b**(2/3.)))
