# Curated by Paata Ivanisvili
# N121, audit of Theorem 1 (constructor_A.md): floating point tests, not a proof.  (A) sheared bodies K={(y,x'): |x'-y a|<=r(y)}, r concave piecewise linear, 0<=y<=1, by quadrature:
# the inequality behind (1.2), (1.4), (1.5), (1.6), (1.7), (1.8), (1.9), and the theorem for u and -u.  (B) Lemma 1.1 on random polytopes in R^5.   Usage: python3 theorem1_examples.py seed seconds
import sys, time, numpy as np
from math import gamma, pi, sqrt
from scipy.spatial import ConvexHull
rng = np.random.default_rng(int(sys.argv[1])); Tm = float(sys.argv[2])
def gl(a, b, m): x, w = np.polynomial.legendre.leggauss(m); return (a+b)/2+(b-a)/2*x, (b-a)/2*w
def setup(d):
    n = d-1; ka = sqrt(2*pi)*(.5-1/d); De = max(0, sqrt(2/pi)-ka); EG = sqrt(2)*gamma((d+1)/2)/gamma(d/2); kp = ka-n*De; cs = 1-De*d/sqrt(2*pi); Ds = .5*De*d*EG; g = sqrt(2)*gamma((n+1)/2)/gamma(n/2)
    t, wt = gl(0, 6.5, 40); wt = wt*np.exp(-t*t/2)/sqrt(2*pi); z, wz = gl(-6.5, 6.5, 48); wz = wz*np.exp(-z*z/2)/sqrt(2*pi); q, wq = gl(0, 7.5, 36); wq = wq*q**(n-2)*np.exp(-q*q/2); wq /= wq.sum()
    Z, R = np.meshgrid(z, q, indexing="ij"); W = (wz[:, None]*wq).ravel(); c, wc = gl(-1, 1, 60); wc = wc*(1-c*c)**((n-3)/2); wc /= wc.sum(); return dict(n=n, ka=ka, De=De, EG=EG, kp=kp, cs=cs, Ds=Ds, c1=(1/sqrt(2*pi)+kp/2)*g, c=.5+kp/sqrt(2*pi), t=t, wt=wt, Z=Z.ravel(), R=np.hypot(Z, R).ravel(), W=W, cc=c, wc=wc)
TT = lambda al, kp: (al-np.arctan(al)+kp*sqrt(pi/2)*(sqrt(1+al*al)-1))/2/pi
def test(d, P, y, r, a, sl):
    n = P["n"]; om = pi**(n/2)/gamma(n/2+1); lin = lambda x: np.interp(x, y, r); x, w = [], []
    for u, v_ in zip(y, y[1:]): X, W_ = gl(u, v_, 16); x.append(X); w.append(W_)
    x, w = np.concatenate(x), np.concatenate(w); rp = np.repeat(np.diff(r)/np.diff(y), 16); rx = lin(x); lat = n*om*rx**(n-1)*(np.sqrt(1+(a*P["cc"][None]+rp[:, None])**2) @ P["wc"]); v = om*rx**n; p = n*om*rx**(n-1)
    S = om*r[0]**n+om*r[-1]**n+(lat*w).sum(); vol = (v*w).sum(); Q = vol/S; be = (om*r[-1]**n+(lat*x*w).sum())/S
    base = a*P["Z"][:, None]*y[None]+P["R"][:, None]*r[None]; cm = np.array([P["W"] @ (base-tt*y[None]).max(1) for tt in P["t"]]); cp = np.array([P["W"] @ (base-tt*(1-y[None])).max(1) for tt in P["t"]]); t, wt = P["t"], P["wt"]
    sw = 1/d+(wt*(t-P["ka"])*cp).sum()-(wt*(t+P["ka"])*cm).sum(); AA = (wt*(t+P["kp"])*cm).sum(); lam_w = None; Eh = (wt*(t+cp)).sum()+(wt*cm).sum(); wb = 2*Eh/P["EG"]; ga = sqrt(2/pi)/P["EG"]; lam = (d-2)/(2*d*ga)
    def low(k, val): sl[k] = min(sl.get(k, 9), float(val))
    low("theorem, (b-s)_u/(lam w)+1", (be-sw)/(lam*wb)); su = sw+lam*wb; low("theorem, other side", 1-(be-su)/(lam*wb)); low("(1.2)", be-sw-(P["cs"]*(be-1/d)+AA-P["Ds"]*Q)); rm = rx.max(); T = x[rx.argmax()]
    low("(1.6)", max(r)/n-Q); low("(1.8)", AA-max(P["c1"]*r-P["c"]*y)); low("(1.9)", AA-TT(a, P["kp"]))
    for h in rng.uniform(.02, .95, 3):
        X, W_ = [], []
        for u, v_ in zip(np.r_[y[y < h], h], np.r_[y[y < h], h][1:]): i, j = gl(u, v_, 16); X.append(i); W_.append(j)
        X, W_ = np.concatenate(X), np.concatenate(W_); k = np.searchsorted(y, X)-1; rh = lin(X); sp = (np.diff(r)/np.diff(y))[k]; below = om*r[0]**n+(n*om*rh**(n-1)*(np.sqrt(1+(a*P["cc"][None]+sp[:, None])**2) @ P["wc"])*W_).sum(); up_ = S-below+om*lin(h)**n
        A = sqrt(1+a*a); bound = ((A*n*om*rh**(n-1)+2*n*om*rh**n/(1-X))*W_).sum(); low("(1.5)/S", (bound-(S-up_))/S); f = (up_/S)**(1/n); D = (h*sum(f**j for j in range(n))-(1-f**n))/d; low("(1.4)", be-(1/d-Q+D))
        rmx = max(r); Ty = y[r.argmax()]
        if h <= Ty: Xi = n*((rh/rmx)**(n-1)*(A+2*rh/(1-X))*W_).sum(); low("(1.7)", f**n-(1-h)/(1-h+Xi))
def conc(y, r):
    idx = [0]
    for i in range(1, len(y)):
        while len(idx) > 1 and (r[idx[-1]]-r[idx[-2]])*(y[i]-y[idx[-2]]) <= (r[i]-r[idx[-2]])*(y[idx[-1]]-y[idx[-2]]): idx.pop()
        idx.append(i)
    return np.interp(y, y[idx], r[idx])
for d in (5, 6, 8):
    P = setup(d); sl = {}; cnt = 0; t0 = time.time()
    while time.time()-t0 < Tm/4:
        m = rng.integers(2, 7); y = np.r_[0, np.sort(rng.random(m-1)), 1]; 
        if np.diff(y).min() < 1e-3: continue
        r = conc(y, np.abs(rng.normal(size=m+1))*(rng.random(m+1) < .8)*10**rng.uniform(-2.5, .3)+1e-9); test(d, P, y, r, rng.choice([0, 1])*10**rng.uniform(-1.5, .7), sl); cnt += 1
    print("(A) d=%d, %d bodies, smallest slacks:" % (d, cnt), {k: float("%.3g" % v) for k, v in sl.items()}, flush=True)
low = 9; cnt = 0; t0 = time.time(); d = 5
while time.time()-t0 < Tm/4:
    m = rng.integers(6, 11); V = rng.normal(size=(m, d))*10**rng.uniform(-1.5, .3, d); H = ConvexHull(V); F = V[H.simplices]; ce = V.mean(0); M = F[:, 1:]-F[:, :1]; ar = np.sqrt(np.abs(np.linalg.det(M @ M.transpose(0, 2, 1))))/gamma(d); hg = -(H.equations[:, :d] @ ce+H.equations[:, d]); S = ar.sum(); Q = (ar*hg).sum()/d/S; b = (ar[:, None]*F.mean(1)).sum(0)/S
    G = np.vstack([rng.normal(size=(200, d)), H.equations[:, :d], -H.equations[:, :d]]); hp, hm = (G @ V.T).max(1), (-G @ V.T).max(1); s = ((d-1)*hm+d*(G @ b)+d*np.linalg.norm(G, axis=1)*Q-hp)/(hp+hm); low = min(low, s.min()); cnt += 1
print("(B) Lemma 1.1, %d polytopes in R^5: smallest (right side - left side)/width: %.2e" % (cnt, low))
