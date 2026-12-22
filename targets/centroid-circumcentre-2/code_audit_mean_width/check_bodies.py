# Own tests on bodies (evidence only): Theorem 1 (d = 3,...,6), Theorem 2 (a), (b), and the bound M(K) >= sum lam_j J(tau_j) behind Theorem 1.
import numpy as np, functools, math
from scipy.spatial import ConvexHull
from test_formulas import phi_def
print = functools.partial(print, flush=True); rng = np.random.default_rng(31); Eg = math.sqrt(2/math.pi)
CD = {3: .6025, 4: .6954, 5: .7540, 6: .7950}
def centroid(P):
    H = ConvexHull(P); c0 = P[H.vertices].mean(0); V = P[H.simplices]-c0; w = np.abs(np.linalg.det(V)); return c0+(w[:, None]*V.sum(1)).sum(0)/(P.shape[1]+1)/w.sum()
def contact(Q, lam):           # close the configuration: last point = -(lam Q)/|lam Q|
    Q = Q/np.linalg.norm(Q, axis=1)[:, None]; z = -(lam@Q); n = np.linalg.norm(z)
    return (np.r_[Q, [z/n]], np.r_[lam, n]/(1+n)) if n > 1e-7 else (Q, lam)
def clip(X): return X/np.maximum(np.linalg.norm(X, axis=1), 1)[:, None]
T = (np.arange(4000)+.5)/4000*np.pi-np.pi/2
for d in (3, 4, 5, 6):
    N = 5000; Gs = rng.normal(size=(N, d)); Gs = np.r_[Gs, -Gs]; top = [0, 0, 0]; slack = 9; mJ = 9
    for run in range(24 if d < 6 else 12):
        k = rng.integers(2, d+2); lam = rng.dirichlet(np.ones(k-1)*3); Q = rng.normal(size=(k-1, d)); X = rng.normal(size=(rng.integers(d, d+4), d))*np.r_[1, np.ones(d-1)*rng.choice([.1, .4, 1])]; obj = run % 2
        if run % 4 < 2: Q[0] = [1]+[0]*(d-1); lam = np.ones(1) if k == 2 else lam
        def ev(Q, X):
            p, l = contact(Q, lam); P = np.r_[p, clip(X)]; g = centroid(P); G = np.linalg.norm(g); a = Gs@P.T; W = 1+np.maximum(a.max(1)-a.min(1)-2*np.abs(a[:, :len(p)])@l, 0).mean()/(2*Eg); return G, W, g, p, l
        def f(Q, X): G, W = ev(Q, X)[:2]; return ((d+1)*G/((d-1)*W), G/CD[d])[obj]
        try: v = f(Q, X)
        except Exception: continue
        st = .3
        for it in range(500):
            Y = X+st*rng.normal(size=X.shape)*rng.choice([.03, .3, 1])*np.r_[1, np.ones(d-1)*rng.choice([.1, 1])]; q = Q+st*.3*rng.normal(size=Q.shape)*rng.choice([0, .1, 1])
            try: z = f(q, Y)
            except Exception: continue
            if z > v: X, Q, v = clip(Y), q, z
            else: st = max(st*.995, 2e-3)
            if it % 50 == 0 or it == 499:
                G, W, g, p, l = ev(Q, X); u = g/G; tau = p@u; t = -tau.min(); slack = min(slack, d*d-1-(d+1)**2*G*G-2*(1+d*t)*G); r = (d+1)*G/(d-1)
                if r <= 1: top[0] = max(top[0], (d+1)*G/((d-1)*W)); top[1] = max(top[1], G); continue
                F = phi_def(d, (d-1)*r/d)[0]
                Jv = [(np.cos(T)*F(tt+math.sqrt(max(1-tt*tt, 0))*np.tan(T))).mean()*np.pi/4 for tt in np.clip(tau, -1, 1)]; mJ = min(mJ, W-l@np.array(Jv)); top[0] = max(top[0], (d+1)*G/((d-1)*W)); top[1] = max(top[1], G)
    print('d=%d: largest |g-o|/(kappa_d wbar) = %.4f (claimed < 1); largest |g-o|/R = %.4f (C_d = %.4f); Theorem 2 (a): smallest slack %.3f; smallest M(K)-sum lam J over the bodies with r > 1: %.4f (9 = no such body)' % (d, top[0], top[1], CD[d], slack, mJ))
