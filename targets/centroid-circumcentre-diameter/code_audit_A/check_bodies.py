# Curated by Paata Ivanisvili
# Tests with true convex bodies in R^3 (floating point).  usage: nice python3 check_bodies.py seconds seed
import sys, time, numpy as np
from scipy.spatial import ConvexHull
T, rng = float(sys.argv[1]), np.random.default_rng(int(sys.argv[2])); c3 = .597082517059; t0 = time.time()
def cen(P):                                      # centroid, volume
    h = ConvexHull(P); F = P[h.simplices]; o = P[h.vertices].mean(0); G = F-o; v = np.abs(np.linalg.det(G))/6; return o+(v[:, None]*G.sum(1)/4).sum(0)/v.sum(), v.sum()
def diam(P): return np.sqrt(max(((P[:, None]-P[None])**2).sum(2).max(), 0))
def ball(X): n = np.linalg.norm(X, axis=1); return X/np.maximum(n, 1)[:, None]
def climb(fix, X, obj, budget):                  # random search over the free points
    best = obj(np.vstack([fix, X])); st = .3; t1 = time.time()
    while time.time()-t1 < budget and st > 1e-4:
        ok = 0
        for _ in range(40):
            Y = X.copy(); m = rng.random(len(X)) < rng.choice([.15, .5, 1]); m[rng.integers(len(X))] = True; Y[m] += st*rng.standard_normal((m.sum(), 3))*(rng.random((m.sum(), 1)) < .8); Y = ball(Y)
            try: o = obj(np.vstack([fix, Y]))
            except Exception: continue
            if o > best: best, X, ok = o, Y, ok+1
        st *= 1.5 if ok > 6 else .6 if ok < 2 else 1; st = min(st, .5)
    return best, X
def unit(x): return x/np.linalg.norm(x)
# 1. Theorem 1: contact points with 0 in their convex hull (3 on a great circle, or 4), free points in the unit ball with max|x-y| free
top = {}; n1 = 0
while time.time()-t0 < .3*T:
    k = rng.choice([3, 3, 4])
    if k == 3: b = rng.choice([.1, .2, .4, .7, np.pi/3])*rng.uniform(.9, 1.0); A = np.array([0, np.pi-b, 0]); A[2] = rng.uniform(np.pi, 2*np.pi-b) if b < 1.0 else 4*np.pi/3; P = np.c_[np.cos(A), np.sin(A), 0*A]
    else:
        while True:
            P = np.array([unit(x) for x in rng.standard_normal((4, 3))]); l = np.linalg.solve(np.vstack([P.T, np.ones(4)]), [0, 0, 0, 1.])
            if l.min() > 0: break
    if diam(P) > 1.9999: continue
    obj = lambda Q: np.linalg.norm(cen(Q)[0])/(c3/2*diam(Q)); X = ball(rng.standard_normal((rng.integers(4, 11), 3))); X = np.array([unit(x) for x in X]) if rng.random() < .5 else X
    try: o, X = climb(P, X, obj, .015*T)
    except Exception: continue
    n1 += 1; d = diam(np.vstack([P, X])); key = (k, round(diam(P), 1)); top[key] = max(top.get(key, (0, 0)), (round(o, 4), round(d, 3)))
print('1. Theorem 1, %d optimised polytopes: largest |g-o|/((c_3/2) diam), by (number of contact points, their diameter):' % n1, {(int(k[0]), float(k[1])): (float(x[0]), float(x[1])) for k, x in sorted(top.items())}, flush=True)
# 2. the statement that the covering proves: K in B contains 0,p1,p2,p3 with -av in conv; D replaced by D_- of (3.3)
mx = 0; n2 = 0; t1 = time.time(); out = open(sys.argv[3], 'w') if len(sys.argv) > 3 else None
while time.time()-t1 < .45*T:
    P = np.array([unit(x) for x in rng.standard_normal((3, 3))]); l = rng.dirichlet([1, 1, 1])
    if n2 % 2: a = rng.uniform(.1, .9)*np.pi/3; P = np.array([[np.cos(t), np.sin(t), h] for t, h in zip([0, np.pi-a, np.pi+rng.uniform(0, 1)*(np.pi/3-a)+a], rng.uniform(-.3, .3, 3))]); P = np.array([unit(x) for x in P])
    q = l@P
    if np.linalg.norm(q) < 1e-3: continue
    v = -unit(q); y = np.sort(P@v)[::-1]; s = -y[2]; Dm = max(np.sqrt(8/3), diam(P), 4*s/(3-2*c3))
    if 2*c3*Dm >= 3-s or s > .824: continue
    obj = lambda Q: cen(Q)[0]@v/(c3/2*Dm); X = ball(np.array([unit(x+1.0*v) for x in rng.standard_normal((8, 3))])); o, X = climb(np.vstack([P, 0*v]), X, obj, 1.); n2 += 1
    if out: i = np.argsort(-(P@v)); R = P[i]; h = R-(R@v)[:, None]*v; an = lambda a, b: np.arccos(np.clip(h[a]@h[b]/np.linalg.norm(h[a])/np.linalg.norm(h[b]), -1, 1)); print(*(R@v), an(0, 1), an(1, 2), o, file=out, flush=True)
    if o > mx: mx = o; arg = (P.round(3).tolist(), v.round(3).tolist(), round(Dm, 3))
print('2. Lemma B with D_- in place of diam K, %d random triples, optimised: largest quotient %.4f' % (n2, mx), arg, flush=True)
# 3. Lemma A: p,q with b<=.15, <q,v> <= c<p,v>, 0 in K; start from thin bodies (known extremal type), then optimise
t1 = time.time(); res = {}
def arcbody(p, q, v, f0, f1, a, n=13):           # chord, 0 and two arcs of the sphere in the half-planes at the angles f0,f1 from v
    e = unit(p-q); m = (p+q)/2; w = unit(v-(v@e)*e); u = np.cross(e, w); L = [p, q, 0*p]
    for f in (f0, f1):
        o = np.cos(f)*w+np.sin(f)*u; mo = m@o; R = np.sqrt(max(1-(m@m-mo*mo), 0)); th = np.linspace(-a, a, n); L += [m+(-mo)*o+R*(np.sin(t)*e+np.cos(t)*o) for t in th]
    return ball(np.array(L))
while time.time()-t1 < .25*T:
    b = rng.choice([.02, .05, .1, .15]); m = b/np.sqrt(1+b*b); r = np.sqrt(1-m*m); p, q = np.array([r, -m, 0]), np.array([-r, -m, 0]); c = p@q
    be = rng.choice([0, 0, rng.uniform(-.3, .3)]); al = rng.choice([0, rng.uniform(0, 1.2)]); v = np.array([np.sin(be), -np.cos(be)*np.sin(al)*rng.choice([-1, 1]), np.cos(be)*np.cos(al)])
    if q@v > c*(p@v): continue
    Dq = np.linalg.norm(p-q); f = lambda z: cen(arcbody(p, q, v, z[0], z[0]+abs(z[1])+1e-4, abs(z[2])))[0]@v/(c3/2*Dq); z = np.array([rng.uniform(-.2, .2), rng.uniform(0, .3), rng.uniform(.3, 1.2)]); best = f(z); st = .2
    for _ in range(250):
        y = z+st*rng.standard_normal(3)*[.5, .5, 1]
        try: o = f(y)
        except Exception: continue
        if o > best: best, z, st = o, y, min(st*1.5, .5)
        else: st = max(st*.93, 1e-3)
    K = arcbody(p, q, v, z[0], z[0]+abs(z[1])+1e-4, abs(z[2])); o2, X = climb(K[:3], K[3:], lambda Q: cen(Q)[0]@v/(c3/2*Dq), .01*T); res[b] = max(res.get(b, 0), best, o2)
print('3. Lemma A, largest <g,v>/((c_3/2)|p-q|) found, by b:', {float(k): round(float(x), 4) for k, x in sorted(res.items())}, flush=True)
