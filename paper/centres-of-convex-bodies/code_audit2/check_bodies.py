# Curated by Paata Ivanisvili
# Random and nearly extremal polytopes in dimension 3 and 4 against all upper bounds of Table 1 and Theorems 2, 3, 5.
# Floating point, own code: volume and boundary moments from a triangulation, Steiner point and mean width by a
# product rule on the sphere, incentre by linear programming, circumcentre by Welzl's method.
import numpy as np, sys, math
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
from scipy.special import gamma as G
rng = np.random.default_rng(12)
def sphere(d):
    if d == 3:
        z, w = np.polynomial.legendre.leggauss(90); ph = (np.arange(180)+.5)*2*np.pi/180
        Z, P = np.meshgrid(z, ph, indexing='ij'); W = np.repeat(w[:, None], 180, 1)/180/2
        s = np.sqrt(1-Z**2); return np.stack([s*np.cos(P), s*np.sin(P), Z], -1).reshape(-1, 3), W.ravel()
    x, w = np.polynomial.legendre.leggauss(34); ch = (x+1)*np.pi/2; wc = w*np.pi/2*np.sin(ch)**2*2/np.pi   # d=4: chi in [0,pi], density 2/pi sin^2
    T, W3 = None, None
    z, wz = np.polynomial.legendre.leggauss(24); ph = (np.arange(48)+.5)*2*np.pi/48
    Z, P = np.meshgrid(z, ph, indexing='ij'); Wz = (np.repeat(wz[:, None], 48, 1)/48/2).ravel(); s = np.sqrt(1-Z**2)
    S2 = np.stack([s*np.cos(P), s*np.sin(P), Z], -1).reshape(-1, 3)
    pts = np.concatenate([np.concatenate([np.full((len(S2), 1), math.cos(c)), math.sin(c)*S2], 1) for c in ch]); ww = np.concatenate([a*Wz for a in wc]); return pts, ww
def ball(P, tol=1e-10):                    # smallest enclosing ball: active sets, small numbers of points
    d = P.shape[1]
    def circ(B):
        if len(B) == 0: return np.zeros(d), -1.
        A = B[1:]-B[0]
        if len(A) == 0: return B[0].copy(), 0.
        x = np.linalg.lstsq(2*A@A.T, (A*A).sum(1), rcond=None)[0]; c = x@A; return B[0]+c, float(np.sqrt(c@c))
    def welzl(n, B):
        c, r = circ(np.array(B)) if B else (np.zeros(d), -1.)
        if len(B) == d+1: return c, r
        for i in range(n):
            if np.linalg.norm(Q[i]-c) > r+tol: c, r = welzl(i, B+[Q[i]])
        return c, r
    Q = P[rng.permutation(len(P))]; return welzl(len(Q), [])
def centres(V, TH, W):
    d = V.shape[1]; H = ConvexHull(V, qhull_options='QJ' if d == 4 else 'Qt'); V = V[H.vertices]; H = ConvexHull(V, qhull_options='QJ' if d == 4 else 'Qt')
    c0 = V.mean(0); vol = 0; m = np.zeros(d); ar = 0; mb = np.zeros(d)
    for s in H.simplices:
        A = V[s]; v = abs(np.linalg.det(A-c0))/math.factorial(d); vol += v; m += v*(A.sum(0)+c0)/(d+1)
        E = A[1:]-A[0]; a = math.sqrt(max(np.linalg.det(E@E.T), 0))/math.factorial(d-1); ar += a; mb += a*A.mean(0)
    g, b = m/vol, mb/ar
    sup = (V@TH.T); h = sup.max(0); wd = h-sup.min(0); st = d*((W*h)@TH); mw = float(W@wd)
    A = H.equations; r = linprog(np.r_[np.zeros(d), -1], A_ub=np.c_[A[:, :-1], np.ones(len(A))], b_ub=-A[:, -1], bounds=[(None, None)]*d+[(0, None)]); inc = r.x[:d]
    o, R = ball(V); D = max(np.linalg.norm(V-v, axis=1).max() for v in V)
    return dict(V=V, g=g, b=b, s=st, i=inc, o=o, R=R, D=D, mw=mw, vol=vol, ar=ar, eq=A)
def bodies(d):
    k = rng.integers(0, 7); n = int(rng.integers(d+1, 14))
    if k == 0: P = rng.normal(size=(n, d))
    elif k == 1: P = rng.normal(size=(n, d)); P /= np.linalg.norm(P, axis=1)[:, None]
    elif k == 2: P = rng.normal(size=(n, d))*np.exp(rng.uniform(-4, 0, d))
    elif k == 3:                            # antipodal contact points and a cap: extremal for R
        e = np.eye(d); a = rng.uniform(.5, 1.1); f = rng.uniform(.02, .6); L = [e[0], -e[0]]
        for _ in range(3*n):
            t = rng.uniform(-a, a); y = np.r_[1, f*rng.uniform(-1, 1, d-2)]; y /= np.linalg.norm(y); L.append(math.sin(t)*e[0]+math.cos(t)*np.r_[0, y])
        P = np.array(L)
    elif k == 4:                            # thin cone or double cone: extremal for the mean width and the diameter
        q = rng.normal(size=(n, d-1)); q /= np.linalg.norm(q, axis=1)[:, None]; f = 10**rng.uniform(-2, -.3); h = rng.uniform(.6, 1)
        P = np.r_[np.c_[np.full(n, h), f*q], [np.r_[-1, np.zeros(d-1)]], [np.r_[1, np.zeros(d-1)]]]
    elif k == 5:                            # wedge over an edge: extremal for the width
        f = 10**rng.uniform(-2, 0); P = np.array([np.r_[0, a*np.ones(1), np.zeros(d-2)] for a in (-1, 1)]+[np.r_[1, f*rng.normal(size=d-1)] for _ in range(n)])*np.r_[10**rng.uniform(-2, 1), np.ones(d-1)]
    else: P = np.r_[rng.normal(size=(n, d))*.2, np.eye(d)[:1]*3]*np.exp(rng.uniform(-2, 0, d))
    return P@np.linalg.qr(rng.normal(size=(d, d)))[0]
def run(d, N, cd, Dd):
    TH, W = sphere(d); gd = G(d/2)/math.sqrt(math.pi)/G((d+1)/2); wm = (d-1)/d; wb = (2*d-3)/(2*d-2); inf = float('nan')
    err = abs(d*((W*np.abs(TH[:, 0]))@TH)).max(), abs(W@np.abs(TH[:, 0])-gd); print('d=%d rule: %.1e %.1e' % (d, *err))
    T = {('g', 'b'): (Dd, Dd, Dd/gd, 2*Dd), ('g', 'i'): (wm, wm, wm/gd, 2*wm), ('b', 'i'): (wm, wm, wm/gd, 2*wm), ('i', 'o'): (1, math.sqrt((d-1)/(2*d)), 1/(2*gd), 1), ('g', 'o'): (wm, math.sqrt(d/(2*d+2))*cd, (d-1)/(2*(d+1)*gd) if d >= 4 else inf, cd),
         ('b', 'o'): (wb, inf, inf, inf), ('s', 'g'): (wm, inf, inf, inf), ('s', 'b'): (wb, inf, inf, inf), ('s', 'i'): (1, inf, 1/(2*gd), inf), ('s', 'o'): (1, inf, inf, inf)}
    best = {(p, j): 0. for p in T for j in range(4)}; t5a = -9; t5b = 0; q = 0; l24 = -9
    for _ in range(N):
        try: B = centres(bodies(d), TH, W)
        except Exception: continue
        q += 1; V = B['V']
        U = rng.normal(size=(60, d)); U /= np.linalg.norm(U, axis=1)[:, None]
        for (x, y), C in T.items():
            v = B[x]-B[y]; n = np.linalg.norm(v); UU = np.r_[U, [v/max(n, 1e-300)], B['eq'][:, :-1]]; S = V@UU.T; w = S.max(0)-S.min(0)
            rat = (np.abs(UU@v)/w).max(), n/B['D'], n/B['mw'], n/B['R']
            for j in range(4):
                if C[j] == C[j]: best[(x, y), j] = max(best[(x, y), j], rat[j]/C[j])
        lam = rng.dirichlet(np.ones(len(V))*.3, 20); pp = np.r_[lam@V, V]; dist = np.maximum(-(pp@B['eq'][:, :-1].T+B['eq'][:, -1]).max(1), 0); UU = np.r_[U, B['eq'][:, :-1]]
        h = (V@UU.T).max(0); L = d*(B['b']@UU.T-pp@UU.T)-(d-1)*(h-pp@UU.T)-d*B['vol']/B['ar']+dist[:, None]; t5a = max(t5a, L.max()/B['D'])
        t5b = max(t5b, max(np.linalg.norm(V-B['s'], axis=1))*2*gd/B['mw'])
        hm = (-(V@UU.T)).max(0); l24 = max(l24, ((2*d*(B['b']@UU.T)-(2*d-1)*h+hm)/(h+hm)).max())
    print('d=%d, %d bodies: largest quotient (left side)/(bound) for width, diameter, mean width, R' % (d, q))
    for p in T: print('  %s,%s ' % p, ' '.join('%.4f' % best[p, j] if T[p][j] == T[p][j] else '  --  ' for j in range(4)))
    print('  Theorem 5(a): largest (left - right)/diam = %.2e (must be <= 0);  Theorem 5(b): largest quotient %.4f;  2d<b,u> - (2d-1)h_+ + h_- over the width: %.4f (< 0)' % (t5a, t5b, l24), flush=True)
run(3, int(sys.argv[1]), 0.5970825, 1-math.sqrt(2/3)); run(4, int(sys.argv[2]), 0.6896416, 0.1892464)
