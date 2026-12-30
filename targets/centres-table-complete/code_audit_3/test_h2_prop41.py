# Curated by Paata Ivanisvili
# N121, audit 3: Proposition 4.1 of HIGHER_2.md: |c(K)-o(K)| <= (3/5) R(K) for d=3.  Bodies: intersections of the unit ball with cones conv(ray hull) as in the proof, K = {r*theta: r <= min(1, facets)}:
# (i) K = B cap (half-spaces through the edges of a base triangle/segment of contact points) ; numerically: random contact sets P with 0 in conv P, K = B cap (convex hull cone above), maximised over the
# family K = conv(P u (B cap {x_v >= s(x)})).  Floating point: K is given by many points on the sphere (geodesic grid) that lie above a plane through contact points.
import numpy as np, sys, time
from scipy.spatial import ConvexHull
rng = np.random.default_rng(int(sys.argv[1])); n = 2500; i = np.arange(n)+.5; ph = np.arccos(1-2*i/n); th = np.pi*(1+5**.5)*i; G = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]
def cen(P):
    H = ConvexHull(P); T = P[H.simplices]; m = P[H.vertices].mean(0); V = np.abs(np.einsum('ij,ij->i', T[:, 0]-m, np.cross(T[:, 1]-m, T[:, 2]-m))); return (V[:, None]*(T.sum(1)+m)/4).sum(0)/V.sum()
best = 0; t0 = time.time(); keep = None
def val(x):                                                # contact points: k points at heights h_j and azimuths; K = conv(contacts, cap points above the cone planes): take all grid points z>=c0
    k = 3; az = np.array([0, x[0], x[1]]); h = np.clip(x[2:5], -.75, .3); P = np.c_[np.cos(az)*np.sqrt(1-h*h), np.sin(az)*np.sqrt(1-h*h), h]
    try: lam = np.linalg.solve(np.vstack([P[:, :2].T, np.ones(3)]), [0, 0, 1])
    except np.linalg.LinAlgError: return 0, None
    if lam.min() < 0: return 0, None
    zc = lam @ P[:, 2]                                       # 0 must lie in the hull: the plane of P below 0 and points above it
    if zc > 1e-9: return 0, None
    K = np.vstack([P, G[G[:, 2] >= np.sin(np.clip(x[5], -1.2, 1.5))]]); 
    if len(K) < 5: return 0, None
    c = cen(K); return np.linalg.norm(c), P
while time.time()-t0 < float(sys.argv[2]):
    x = np.r_[2*np.pi/3+rng.normal()*.5, 4*np.pi/3+rng.normal()*.5, rng.uniform(-.7, .1, 3), rng.uniform(-.3, 1.4)]; f, _ = val(x); s = .3
    for _ in range(120):
        y = x+s*rng.normal(size=6)*(rng.random(6) < .5); g, P = val(y)
        if g > f: x, f = y, g; s = min(.5, s*1.3)
        else: s = max(.004, s*.95)
        if g > best: best, keep = g, y
print("largest |c-o|/R found: %.4f (claim <= 0.6), parameters" % best, np.round(keep, 3))
# greedy search: contact points P fixed, K = conv(P u selected sphere points); a point is added or removed if the height of the centroid grows
def greedy(P, n, passes=6):
    i = np.arange(n)+.5; ph = np.arccos(1-2*i/n); th = np.pi*(1+5**.5)*i; g = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]; g = g[g[:, 2] > -.55]; g = g[np.argsort(-g[:, 2])]; on = np.zeros(len(g), bool); on[:4] = True
    f = cen(np.vstack([P, g[on]]))[2]
    for _ in range(passes):
        ch = 0
        for k in rng.permutation(len(g)):
            on[k] ^= True
            try: h = cen(np.vstack([P, g[on]]))[2]
            except Exception: h = -1
            if h > f: f = h; ch += 1
            else: on[k] ^= True
        if ch == 0: break
    return f, on.sum()
seg = np.array([[1, 0, 0], [-1., 0, 0]])
for n in (150, 400): print("greedy, contact segment, %d sphere points: height %.4f (selected %d)" % ((n,)+greedy(seg, n)), flush=True)
for h in ((-.3, .3), (-.5, .5)):
    P = np.array([[np.sqrt(1-h[0]**2), 0, h[0]], [-np.sqrt(1-h[1]**2), 0, h[1]]]); print("greedy, tilted segment %s: %.4f" % (h, greedy(P, 150)[0]), flush=True)
a = 2*np.pi*np.arange(3)/3; print("greedy, equilateral triangle: %.4f" % greedy(np.c_[np.cos(a), np.sin(a), 0*a], 150)[0])
