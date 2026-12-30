# Curated by Paata Ivanisvili
# Second paper audit of N121: numerical test (evidence only) of every formula of Section 9.4 on random polygons:
# (9.5), the identities for s_2, g_2, |K| <= S(D), (9.7), (9.8), Lemma 9.3(b), Lemma 9.3(c) with the V and T of the proof.
import numpy as np, math
rng = np.random.default_rng(11)
A = np.arctan
def hull(P):
    P = P[np.lexsort((P[:, 1], P[:, 0]))]
    def half(Q):
        h = []
        for p in Q:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    a, b = half(P), half(P[::-1]); return np.array(a[:-1]+b[:-1])
def centres(H):
    N = np.roll(H, -1, 0); c = H[:, 0]*N[:, 1]-H[:, 1]*N[:, 0]; a = c.sum()/2; g = ((H+N)*c[:, None]).sum(0)/(6*a)
    e2 = N-H; e1 = np.roll(e2, 1, 0); ang = np.arctan2(e1[:, 0]*e2[:, 1]-e1[:, 1]*e2[:, 0], (e1*e2).sum(1)); return a, g, (H*ang[:, None]).sum(0)/(2*math.pi)
def Psi(V, t): return t*math.atan(V/t) if t > 0 else 0.0
def Sf(D): return math.sqrt(D*D-1)/2+D*D/2*math.asin(1/D)
worst = dict(e95=0, eg=0, area=-9, e97=-9, b=-9, c=-9, e98=0); n = 0; best = 0
for it in range(20000):
    k = rng.integers(3, 9); P = rng.normal(size=(k, 2)); P[:, 0] *= 10**rng.uniform(-2, 0.5)
    H = hull(P)
    if len(H) < 3: continue
    a, g, s = centres(H)
    if a < 1e-6: continue
    u = (s-g)/np.linalg.norm(s-g); R = np.array([[u[1], -u[0]], [u[0], u[1]]]); X = (H-H[0])@R.T   # second coordinate = <x,u>
    y0, y1 = X[:, 1].min(), X[:, 1].max(); X = (X-np.array([0, y0]))/(y1-y0); X = X.copy()
    a, g, s = centres(X); D = max(np.linalg.norm(p-q) for p in X for q in X)
    lo, hi = X[np.argmin(X[:, 1])].copy(), X[np.argmax(X[:, 1])].copy(); m = hi[0]-lo[0]
    if m < 0: X[:, 0] *= -1; X = X[::-1]; m = -m; lo = lo*np.array([-1, 1]); g = g*np.array([-1, 1]); s = s*np.array([-1, 1])
    x0 = lo[0]; ys = np.unique(np.concatenate([[0, 1], X[:, 1]])); ys = ys[np.concatenate([[True], np.diff(ys) > 1e-12])]
    ys[0], ys[-1] = 0.0, 1.0
    N = np.roll(X, -1, 0)
    def ext(y):
        xs = []
        for p, q in zip(X, N):
            if min(p[1], q[1])-1e-12 <= y <= max(p[1], q[1])+1e-12: xs += ([p[0], q[0]] if abs(p[1]-q[1]) < 1e-12 else [p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])])
        return min(xs), max(xs)
    E = np.array([ext(y) for y in ys]); xL, xR = -E[:, 0], E[:, 1]; dy = np.diff(ys)
    sR, sL = np.diff(xR)/dy, np.diff(xL)/dy
    e95 = 0.5+((A(sR)+A(sL))*dy).sum()/(2*math.pi)-s[1]
    r, l = xR-x0-m*ys, xL+x0+m*ys
    def Nf(f):   # 2*int (3y-1) f, f piecewise linear: Simpson is exact for quadratics
        ym = (ys[1:]+ys[:-1])/2; fm = (f[1:]+f[:-1])/2; G = lambda y, f: (3*y-1)*f
        return 2*((G(ys[1:], f[1:])+4*G(ym, fm)+G(ys[:-1], f[:-1]))*dy/6).sum()
    Nr, Nl = Nf(r), Nf(l); FR, FL = (A(m+np.diff(r)/dy)*dy).sum(), (A(-m+np.diff(l)/dy)*dy).sum()
    lam = math.pi/3/Sf(D); eg = g[1]-1/3-(Nr+Nl)/(6*a)
    worst['e95'] = max(worst['e95'], abs(e95)); worst['eg'] = max(worst['eg'], abs(eg)); worst['area'] = max(worst['area'], a-Sf(D))
    left = FR-lam*(m+Nr)+FL-lam*(-m+Nl)
    if D < 3: worst['e97'] = max(worst['e97'], left-math.pi/3*(D-1)); best = max(best, (s[1]-g[1])/D)
    worst['b'] = max(worst['b'], FR-math.atan(m+Nr))
    # the V, T of the proof for f = l, mu = -m
    f1 = -m+np.diff(l)/dy; pos = f1 > 0; T = dy[pos].sum(); V = l[0]+(f1*dy)[pos].sum(); 
    kint = lambda y: y+y*y-y**3
    ik = np.diff(kint(ys)); worst['e98'] = max(worst['e98'], abs(l[0]+(f1*ik).sum()-(-m+Nl)))
    c = 1/lam-1; Phi0 = 0 if c <= 0 else math.atan(math.sqrt(c))-lam*math.sqrt(c)
    ts = np.linspace(T, 1, 400)[:-1]; rhs = max([Phi0]+[Psi(V, t)-Psi(V+m, 1-t)-lam*(t*t*V-(1-t*t)*m) for t in ts])
    worst['c'] = max(worst['c'], FL-lam*(-m+Nl)-rhs); n += 1
print("polygons:", n, "; largest (s2-g2)/D with D<3:", best)
print("identity errors (9.5), g_2, (9.8):", worst['e95'], worst['eg'], worst['e98'])
print("must be <= 0: |K|-S(D):", worst['area'], "; (9.7) left-right:", worst['e97'], "; Lemma 9.3(b) F_R-A(M_R):", worst['b'], "; Lemma 9.3(c), with the maximum over a grid of t >= T:", worst['c'])
