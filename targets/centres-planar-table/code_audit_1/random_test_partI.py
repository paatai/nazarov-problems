# Curated by Paata Ivanisvili
# N121, audit 1: random test of Lemma I.3 and of every case of Proposition I.4, of V >= 2k, Lemma I.5 and Theorem I(a).
# Random polygons K in the unit disc with 0 in the hull of the contact points (many shapes: few/many contact points, thin, one-sided, overhangs).
import numpy as np, math, sys
from scipy.spatial import ConvexHull
def A(k): return 2*math.sqrt(1-k*k)-2*k*math.acos(k)
def eta(k, sg):
    if sg <= -k/2: return -sg
    lo, hi = k/2, k*(1-1e-15); ct = math.sqrt(1-sg*sg)
    for _ in range(70):
        e = (lo+hi)/2; c = e*(k-e); f = c*(math.acosh((k+sg)/c)-math.acosh(1/e))-ct+math.sqrt(1-e*e)
        if f > 0: lo = e
        else: hi = e
    return (lo+hi)/2
def Cfun(k, sg):
    e = eta(k, sg); c = e*(k-e); P = lambda s: (s*math.sqrt(max(s*s-c*c, 0))+c*c*math.acosh(max(s/c, 1)))/2
    return (P(k+sg)-P(k-e) if sg > -k/2 else 0)+k*(math.asin(k)-math.asin(e))-(math.sqrt(1-e*e)-math.sqrt(1-k*k))
def m(k): return A(k)-2*k-2*Cfun(k, 0.)
rng = np.random.default_rng(int(sys.argv[1])); N = int(sys.argv[2]); cnt = dict(A=0, B1=0, B2=0, C=0); mar = dict(A=9, B1=9, B2=9, C=9, V=9, Pi=9, Ia=9, lem3=9)
while sum(cnt.values()) < N:
    kind = rng.integers(6)
    if kind == 0: a = rng.uniform(0, 2*np.pi, 3)
    elif kind == 1: s = rng.uniform(-np.pi, np.pi); a = np.array([s, s+np.pi])
    elif kind == 2: a = rng.uniform(0, 2*np.pi, rng.integers(4, 9))
    elif kind == 3: s = rng.normal()*.3; a = np.array([s, np.pi-s+rng.normal()*.2, rng.uniform(0, np.pi)])
    elif kind == 4: s = rng.uniform(-1.5, 0); a = np.r_[s, s+np.pi+rng.uniform(-.3, .3), rng.uniform(0, 2*np.pi, 2)]
    else: a = np.r_[-np.pi/2+rng.normal()*.5, rng.uniform(0, np.pi, 2)]
    S = np.sort(a % (2*np.pi)); g = np.diff(np.r_[S, S[0]+2*np.pi])
    if g.max() > np.pi+1e-12: continue
    P = np.stack([np.cos(a), np.sin(a)], 1); q = rng.integers(0, 12); r = rng.random(q)**.5; f = rng.uniform(0, 2*np.pi, q); X = np.r_[P, np.stack([r*np.cos(f), r*np.sin(f)], 1)]
    if np.linalg.matrix_rank(X-X[0], tol=1e-9) < 2: X = np.r_[X, [[X[0, 1]*.1+1e-3, .1*X[0, 0]]]]
    H = X[ConvexHull(X).vertices]; W = np.roll(H, -1, 0); l = np.hypot(*(W-H).T); k = rng.uniform(.01, .78)
    I = (l*((H[:, 1]+W[:, 1])/2-k)).sum(); hp = H[:, 1].max()
    # contact points of this polygon = the points P (0 in their hull): lowest crossing of the y-axis
    best = None
    R_, L_ = P[P[:, 0] >= -1e-15], P[P[:, 0] <= 1e-15]
    for p in R_:
        for z in L_:
            w = p[0]-z[0]; y0 = min(p[1], z[1]) if w < 1e-14 else (p[0]*z[1]-z[0]*p[1])/w
            if best is None or y0 < best[0]-1e-14: best = (y0, p, z)
    y0, p, z = best; t1 = math.asin(max(-1, min(1, -p[1]))); t2 = math.asin(max(-1, min(1, -z[1])))
    if t1 > t2: t1, t2 = t2, t1
    mar['lem3'] = min(mar['lem3'], t2-abs(t1)+1e-9)
    s1, s2, t, d = math.sin(t1), math.sin(t2), (t1+t2)/2, (t2-t1)/2
    if hp <= k: b = -k*k-2*k; c = 'A'
    elif s2 >= k:
        V = 2*k*s2/math.sin(d) if s1 <= -k else 2*math.cos(t)*(k+math.sin(t)*math.cos(d))+(k+s1)**2/2
        mar['V'] = min(mar['V'], V-2*k); b = A(k)-(k+s2)**2/2-V; c = 'B1' if s1 <= -k else 'B2'
    else: b = A(k)-Cfun(k, s1)-Cfun(k, s2)-2*math.cos(t)*(k+math.sin(t)*math.cos(d)); c = 'C'; mar['Pi'] = min(mar['Pi'], m(k)-b)
    cnt[c] += 1; mar[c] = min(mar[c], b-I); mar['Ia'] = min(mar['Ia'], m(k)-I)
print('cases', cnt, '\nsmallest margins (bound minus value; must be >= -1e-9):', {a: float(f'{v:.3g}') for a, v in mar.items()})
