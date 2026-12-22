# Own tests for constructor_A.md, Theorems 1-3 (evidence only).
import numpy as np, functools
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
print = functools.partial(print, flush=True)
rng = np.random.default_rng(12)

def hull(P): return ConvexHull(P)
def merged(P, H):
    """surface data: list of (normal, area, centroid of the simplex)"""
    out = []; d = P.shape[1]; c0 = P[H.vertices].mean(0); vol = 0; cen = np.zeros(d); F = []
    for s, eq in zip(H.simplices, H.equations):
        V = P[s]; E = V[1:]-V[0]; A = np.sqrt(max(np.linalg.det(E@E.T), 0))/np.prod(np.arange(1, d)) if d > 1 else 1
        F.append((eq[:-1], A, V.mean(0), -eq[-1]))
        t = abs(np.linalg.det(V-c0))/np.prod(np.arange(1, d+1)); vol += t; cen += t*(V.sum(0)+c0)/(d+1)
    return F, vol, cen/vol
def incentre(H):
    A = H.equations[:, :-1]; b = -H.equations[:, -1]; d = A.shape[1]
    r = linprog(np.r_[np.zeros(d), -1], A_ub=np.c_[A, np.ones(len(b))], b_ub=b, bounds=[(None, None)]*d+[(0, None)], method='highs'); return r.x[:d], r.x[d]
def meb(P):
    """smallest enclosing ball by an active set of the farthest points (Welzl-like, small sizes)"""
    from itertools import combinations
    d = P.shape[1]; c = P.mean(0)
    for k in range(3000):
        j = np.argmax(((P-c)**2).sum(1)); c = c+(P[j]-c)/(k+2)
    # polish: solve on the near-active set
    D = np.sqrt(((P-c)**2).sum(1)); idx = np.argsort(-D)[:d+3]; best = None
    for m in range(2, d+2):
        for S in combinations(idx, m):
            Q = P[list(S)]; M = Q[1:]-Q[0]
            try: y = np.linalg.lstsq(2*M@M.T, (M**2).sum(1), rcond=None)[0]
            except Exception: continue
            x = Q[0]+M.T@y; R = np.sqrt(((P-x)**2).sum(1)).max()
            if best is None or R < best[1]: best = (x, R)
    return best
def poly2(P):
    H = ConvexHull(P); return P[H.vertices]
def steiner2(V):
    n = len(V); e = np.roll(V, -1, 0)-V; a = np.arctan2(e[:, 1], e[:, 0]); ext = (a-np.roll(a, 1)) % (2*np.pi); return (ext[:, None]*V).sum(0)/(2*np.pi), np.linalg.norm(e, axis=1).sum()
diam = lambda V: np.sqrt(((V[:, None]-V[None])**2).sum(-1).max())

print('1. inequality (3.1), Theorem 1 (a): random polytopes, incl. flat and needle-like ones')
for d in (2, 3, 4, 5):
    w31 = 1e9; best = 0
    for t in range(400 if d < 5 else 120):
        P = rng.normal(size=(rng.integers(d+1, d+7), d))*np.exp(rng.normal(size=d)*rng.choice([0, 1, 2.5]))
        try: H = hull(P); i, r = incentre(H)
        except Exception: continue
        F, vol, g = merged(P, H); S = sum(f[1] for f in F); b = sum(f[1]*f[2] for f in F)/S
        for v in list(rng.normal(size=(6, d)))+[b-i, i-b]:
            v = v/np.linalg.norm(v); x = (P-i)@v; h = x.max(); w = h-x.min()
            rhs = (d-1)*h*S+sum(f[1]*(v@f[0])*(f[3]-i@f[0]) for f in F); lhs = d*S*((b-i)@v)
            w31 = min(w31, (rhs-lhs)/(S*w)); best = max(best, (b-i)@v/w*d/(d-1))
            assert vol < r*S*(1+1e-9) and (b-i)@v < (d-1)/d*(h+r)*(1+1e-9)
    print('  d=%d  min (rhs-lhs of (3.1), normalized) = %.2e;  largest <b-i,v>/((d-1)/d w) = %.4f' % (d, w31, best))
print('2. optimality: the bodies K_eps (ball replaced by a polytope inside, d=2,3,4)')
for d in (2, 3, 4):
    for e in (.3, .1, .03, .01):
        u = rng.normal(size=(4000 if d > 2 else 400, d)); u /= np.linalg.norm(u, axis=1)[:, None]; u = np.r_[u, np.eye(d), -np.eye(d)]
        if d == 2: Z = np.zeros((1, 0))
        elif d == 3: Z = np.array([[1.], [-1.]])
        else: a = np.linspace(0, 2*np.pi, 60, endpoint=False); Z = np.c_[np.cos(a), np.sin(a)]
        T = np.array([np.r_[1, y*(1-e)*e*e, e*z] for y in (1, -1) for z in Z]); P = np.r_[u*e*e, T]
        H = ConvexHull(P, qhull_options='QJ Pp'); F, vol, g = merged(P, H); S = sum(f[1] for f in F); b = sum(f[1]*f[2] for f in F)/S; i, r = incentre(H)
        x = P[:, 0]; print('  d=%d eps=%.2f  r/eps^2=%.4f |i|=%.1e  <b-i,e1>/w = %.4f   (limit %.4f)' % (d, e, r/e/e, np.linalg.norm(i), (b-i)[0]/(x.max()-x.min()), (d-1)/d))
print('3. plane: Steiner point against incentre and circumcentre; stochastic ascent')
def ratios(P):
    V = poly2(P); s, per = steiner2(V); H = ConvexHull(V); i, r = incentre(H); o, R = meb(V); D = diam(V)
    a = np.linspace(0, np.pi, 91)[:-1]; U = np.c_[np.cos(a), np.sin(a)]; W = (V@U.T).max(0)-(V@U.T).min(0)
    def q(c):
        z = s-c; n = np.linalg.norm(z); wv = (V@z).max()/n-(V@z).min()/n if n > 1e-12 else 1; return max((abs(U@z)/W).max(), n/wv)
    far = np.sqrt(((V-s)**2).sum(1).max())
    return np.array([q(i)/.5, np.linalg.norm(s-i)/(.5*D), np.linalg.norm(s-i)/R, q(o)/.5, np.linalg.norm(s-o)*2*np.pi/D, np.linalg.norm(s-o)*np.pi/R, far/(np.pi*per/np.pi/4)])
names = ['<s-i,v>/(w/2)', '|s-i|/(D/2)', '|s-i|/R', '<s-o,v>/(w/2)', '|s-o|/(D/2pi)', '|s-o|/(R/pi)', 'max|s-x|/(pi w/4)']
for j, nm in enumerate(names):
    best = 0
    for start in range(6):
        P = rng.normal(size=(rng.integers(4, 9), 2))*[1, rng.choice([.05, .3, 1])]; f = ratios(P)[j]; step = .3
        for t in range(1500):
            Q = P+step*rng.normal(size=P.shape)*rng.choice([.01, .1, 1])*[1, rng.choice([.05, 1])]
            try: fq = ratios(Q)[j]
            except Exception: continue
            if fq > f: P, f = Q, fq
            else: step = max(step*.997, 1e-4)
        best = max(best, f)
    print('  sup found of %-20s : %.5f  (claimed: <= 1)' % (nm, best))
n = 4000; a = np.linspace(0, np.pi, n); V = np.c_[np.cos(a), np.sin(a)]; print('  half-disc:', dict(zip(names[3:6], np.round(ratios(V)[3:6], 5))))
