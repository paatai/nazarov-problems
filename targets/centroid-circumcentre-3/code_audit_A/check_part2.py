# Own tests for constructor_A2.md (evidence only, except part 1: ball arithmetic).
import numpy as np, functools
from scipy.spatial import ConvexHull
from flint import arb, ctx
print = functools.partial(print, flush=True)
ctx.prec = 128; rng = np.random.default_rng(4)
# 1. ball arithmetic: end points for d = 4, 5, d >= 6, and the planar example (d)
for d, cb in ((4, arb(6897)/10000), (5, arb(7482)/10000)):
    cs = (d+1)*cb/(d-1); q = (2*cs-1)**2-1; a = cs-d*q.sqrt()/(d-1); b = cs-(d-(1-q).sqrt())/(d-1); assert a > 0 and b > 0 and q < 1 and q > 0
    print('1. d=%d  c*=%s q=%s  end point values %s, %s' % (d, cs.str(6), q.str(6), a.str(5), b.str(5)))
assert arb(1)/2+arb(2).sqrt()/2-arb(6)/5 > arb(7)/1000
a = (arb(3)/5).acos(); y = (arb(39)/125+arb(128)/375); ratio = arb.pi()*y/((arb(3)/5+a)*(2+2*a+2*(arb(2)/5).sqrt())); assert ratio > arb.pi()/12
print('   d=2 example: |g-o|/wbar = %s > pi/12 = %s' % (ratio.str(8), (arb.pi()/12).str(8)))
# 2. the two-variable inequality: (d+1)|g|/(d-1) <= Omega on the whole triangle, with |g| <= min((dt-s)/(d+1), cbar_d)
for d in range(3, 13):
    t = np.linspace(0, 1, 2001)[:, None]; s = t*np.linspace(0, 1, 2001)[None]; Om = .5*(1+np.sqrt(1+t*t-s*s)); c = {3: .5970826, 4: .6897, 5: .7482}.get(d, 1.)
    G = np.minimum((d*t-s)/(d-1), c*(d+1)/(d-1)); print('2. d=%2d  min(Omega - bound) = %+.5f' % (d, (Om-G).min()), end=';' if d % 3 else '\n')
print()
# 3. bodies: maximize (d+1)|g-o|/((d-1)W)
def centroid(P):
    H = ConvexHull(P); c0 = P[H.vertices].mean(0); V = P[H.simplices]-c0; w = np.abs(np.linalg.det(V)); return c0+(w[:, None]*V.sum(1)).sum(0)/(P.shape[1]+1)/w.sum()
def W3(P):   # exact mean width in R^3: sum of length * exterior angle / (4 pi); divided by 2 gamma_3 = 1
    H = ConvexHull(P); tot = 0
    for f, nb in enumerate(H.neighbors):
        for j, g in enumerate(nb):
            if g > f:
                e = np.delete(H.simplices[f], j); tot += np.linalg.norm(P[e[0]]-P[e[1]])*np.arccos(np.clip(H.equations[f, :3]@H.equations[g, :3], -1, 1))
    return tot/(4*np.pi)
def contact(d, k, rng):
    while True:
        Q = rng.normal(size=(k-1, d)); Q /= np.linalg.norm(Q, axis=1)[:, None]; z = -(rng.dirichlet(np.ones(k-1))@Q); n = np.linalg.norm(z)
        if n > 1e-6: return np.r_[Q, [z/n]]
def clip(X): n = np.linalg.norm(X, axis=1); return X/np.maximum(n, 1)[:, None]
for d in (3, 4, 5, 6):
    Gs = rng.normal(size=(6000 if d > 3 else 1, d)); Gs = np.r_[Gs, -Gs]; Eg = np.sqrt(2/np.pi)
    def W(P): return W3(P) if d == 3 else 1+np.maximum((P@Gs.T).max(0)-(P@Gs.T).min(0)-2*np.abs(P[:2]@Gs.T).mean(0), 0).mean()/(2*Eg)    # W-1 = E(w-2A)/(2E|g|), needs P[:2] = +-p
    best = 0
    for run in range(10 if d < 6 else 5):
        p = np.zeros((2, d)); p[0, 0] = 1; p[1, 0] = -1
        X = clip(rng.normal(size=(rng.integers(d, d+5), d))*np.r_[1, np.ones(d-1)*rng.choice([.1, .5, 1])])
        def f(X):
            P = np.r_[p, clip(X)]; return (d+1)*np.linalg.norm(centroid(P))/((d-1)*W(P))
        v = f(X); st = .3
        for it in range(1500):
            Y = X+st*rng.normal(size=X.shape)*rng.choice([.03, .3, 1])*np.r_[1, np.ones(d-1)*rng.choice([.1, 1])]
            try: z = f(Y)
            except Exception: continue
            if z > v: X, v = clip(Y), z
            else: st = max(st*.998, 1e-3)
        best = max(best, v)
    print('3. d=%d, +-e_1 in K: largest (d+1)|g-o|/((d-1)W) = %.4f (claimed < 1)' % (d, best))
d = 3; best = 0
for run in range(16):   # general contact sets, d = 3 (not claimed; numerical statement of Section 6)
    k = rng.integers(3, 5); Q = contact(3, k, rng); X = clip(rng.normal(size=(rng.integers(2, 6), 3)))
    def f(Q, X): P = np.r_[Q, clip(X)]; return 2*np.linalg.norm(centroid(P))/W3(P)
    v = f(Q, X); st = .3
    for it in range(1500):
        Y = X+st*rng.normal(size=X.shape)*rng.choice([.03, .3, 1]); q = Q[:-1]+st*.3*rng.normal(size=Q[:-1].shape)*rng.choice([0, .1, 1]); q /= np.linalg.norm(q, axis=1)[:, None]
        z = -(rng.dirichlet(np.ones(k-1)*3)@q); q = np.r_[q, [z/np.linalg.norm(z)]]; Qn = q if rng.random() < .5 else Q
        try: z = f(Qn, Y)
        except Exception: continue
        if z > v: X, Q, v = clip(Y), Qn, z
        else: st = max(st*.998, 1e-3)
    best = max(best, v)
print('3. d=3, general contact sets: largest 2|g-o|/W = %.4f (conjecture: < 1)' % best)
