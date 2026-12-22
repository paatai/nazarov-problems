# Own tests of Theorem 2 (evidence only): sign of G for many d, and d = 3, 4 with product quadrature and stochastic ascent.
import numpy as np
from scipy.integrate import quad
from scipy.special import gammaln
gam = lambda d: np.exp(gammaln(d/2)-gammaln((d+1)/2))/np.sqrt(np.pi)       # mean of |<u,e>|
for d in (2, 3, 4, 7, 15, 40, 100):
    l = 1/(d*gam(d)); W = lambda t: (l-np.cos(t))*np.sin(t)**(d-2) if d > 2 else l-np.cos(t); b = np.linspace(0, np.pi, 61)
    G = np.array([quad(lambda t: np.sin(x-t)*W(t), np.pi/2, x, epsabs=1e-13, limit=200)[0] for x in b]); G1 = -quad(lambda t: np.cos(t)*W(t), 0, np.pi/2, epsabs=1e-13)[0]
    print('d=%3d lambda=%.4f G(0)=%.3e (claimed (pi/2-1)/d = %.3e) G\'(0)=%.1e  min of G off pi/2: %.1e' % (d, l, G[0], (np.pi/2-1)/d, G1, np.delete(G, 30).min()))
rng = np.random.default_rng(3); x, w = np.polynomial.legendre.leggauss(48); f = (np.arange(96)+.5)*2*np.pi/96
S = np.sqrt(1-x*x); U3 = np.c_[np.repeat(x, 96), np.outer(S, np.cos(f)).ravel(), np.outer(S, np.sin(f)).ravel()]; w3 = np.repeat(w, 96)/192
from numpy.polynomial.chebyshev import chebgauss
a = (np.arange(40)+.5)*np.pi/40; wa = np.sin(a)**2; U4 = np.concatenate([np.c_[np.full(len(U3), np.cos(t)), np.sin(t)*U3] for t in a]); w4 = np.concatenate([q*w3 for q in wa]); w4 /= w4.sum(); U4 = U4[::1]
for d, U, w in ((3, U3, w3), (4, U4, w4)):
    best = 0
    def F(P): h = (P@U.T).max(0); s = d*(h*w)@U; return np.sqrt(((P-s)**2).sum(1).max())*gam(d)/((h*w).sum())     # |s-x| 2 gamma/(wbar), wbar = 2 int h
    for run in range(5 if d == 3 else 2):
        P = rng.normal(size=(rng.integers(d+1, d+4), d))*np.r_[1, np.ones(d-1)*rng.choice([.1, .5, 1])]; v = F(P); st = .3
        for t in range(1500 if d == 3 else 250):
            Q = P+st*rng.normal(size=P.shape)*rng.choice([.05, .3, 1])*np.r_[1, np.ones(d-1)*rng.choice([.1, 1])]; y = F(Q)
            if y > v: P, v = Q, y
            else: st = max(st*.997, 1e-3)
        best = max(best, v)
    print('d=%d: largest |s-x| 2 gamma_d/wbar found: %.4f (claimed < 1; quadrature error about 1e-3, see below)' % (d, best))
# d = 3 with exact formulas (no quadrature): s(K) = sum of x * (solid angle of the normal cone)/(4 pi), wbar = sum of length*exterior angle/(4 pi), gamma_3 = 1/2
from scipy.spatial import ConvexHull
def solid(a, b, c): return 2*np.arctan2(abs(np.dot(a, np.cross(b, c))), 1+a@b+b@c+c@a)
def exact(P):
    H = ConvexHull(P); wb = 0; s = np.zeros(3)
    for f, nb in enumerate(H.neighbors):
        for j, g in enumerate(nb):
            if g > f: e = np.delete(H.simplices[f], j); wb += np.linalg.norm(P[e[0]]-P[e[1]])*np.arccos(np.clip(H.equations[f, :3]@H.equations[g, :3], -1, 1))
    wb /= 4*np.pi; tot = 0
    for v in H.vertices:
        n = np.unique(np.round(H.equations[[v in q for q in H.simplices], :3], 12), axis=0); c = n.sum(0)/np.linalg.norm(n.sum(0)); t = np.cross(c, [1, 0, 0] if abs(c[0]) < .9 else [0, 1, 0]); t /= np.linalg.norm(t); r = np.cross(c, t)
        n = n[np.argsort(np.arctan2(n@r, n@t))]; w = sum(solid(n[0], n[i], n[i+1]) for i in range(1, len(n)-1)); tot += w; s += w*P[v]
    assert abs(tot-4*np.pi) < 1e-6; s /= 4*np.pi; return np.sqrt(((P-s)**2).sum(1).max())/wb           # = |s-x| 2 gamma_3 / wbar
seg = np.array([[0, 0, 0], [1., 0, 0]]); h = (seg@U3.T).max(0); s = 3*(h*w3)@U3; print('quadrature value for the segment itself (exact value 1): %.5f' % (np.sqrt(((seg-s)**2).sum(1).max())*gam(3)/((h*w3).sum())))
best = 0
for run in range(12):
    P = rng.normal(size=(rng.integers(4, 7), 3))*np.r_[1, np.ones(2)*rng.choice([.02, .1, .5, 1])]
    try: v = exact(P)
    except Exception: continue
    st = .3
    for t in range(1200):
        Q = P+st*rng.normal(size=P.shape)*rng.choice([.05, .3, 1])*np.r_[1, np.ones(2)*rng.choice([.03, 1])]
        try: y = exact(Q)
        except Exception: continue
        if y > v: P, v = Q, y
        else: st = max(st*.997, 1e-3)
    best = max(best, v)
print('d=3, exact formulas: 1 - (largest value found) = %.2e' % (1-best))
