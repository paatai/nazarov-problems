# Curated by Paata Ivanisvili
"""Independent test for the audit (evidence only).  V_eps = d1 x1^2 + d2 x2^2 + d3 x3^2 + eps x1^4, polar axis e1.
Operator: the FULL operator -Delta + t V, restricted to degrees n-L..n+L (several clusters), not only Pi_n V Pi_n; t=0 means Pi_n V Pi_n.
Matrices from ladder formulas (no quadrature).  (A) nodal domains: sign components on a grid, ambiguous cells are decided by the value at the
saddle point (local polynomial of degree 5, Newton); saddle values below 1e-6 of the local size are exact crossings and are not joined.  (B) amplitudes: at random points x with four transversal intersections the function is fitted on a disc
by two plane waves with the wave vectors omega_i x x, and the fitted amplitudes are compared with a_i = 2 (c_*/(2 pi |d_tau Vbar(omega_i)|))^(1/2),
c_* = 1/(2 period of X_V on Gamma).
usage: own_test.py count n L t eps step ppw | own_test.py amp n L t eps nfun npts [lo hi: window of E minus saddle value] | own_test.py bp n p step ppw (the paper's V_0) | own_test.py weinstein eps"""
import sys, time
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix, bmat
from scipy.sparse.csgraph import connected_components
D = np.array([-1.0, 0.0, 1.0])

def Vbar(w, eps):  return 0.5*(D.sum()-(w**2)@D)+3*eps/8*(1-w[..., 0]**2)**2
def gVbar(w, eps):  # tangential gradient
    g = -w*D; g = g.copy(); g[..., 0] += 3*eps/8*2*(1-w[..., 0]**2)*(-2*w[..., 0])
    return g-np.sum(g*w, -1, keepdims=True)*w

def a_(l, m): return np.sqrt(np.maximum((l-m)*(l+m), 0)/((2*l-1.)*(2*l+1.)))
def build(n, L, t, eps):
    """blocks (kind, parity of m, parity of l-n); returns list of (E, coeff array [l][m], kind) for the n-th cluster"""
    M = 6; lo, hi = max(0, n-L-M), n+L+M
    # generic sparse construction
    full = [(l, m) for l in range(lo, hi+1) for m in range(0, l+1)]; pos = {k: i for i, k in enumerate(full)}; N = len(full)
    l = np.array([k[0] for k in full]); m = np.array([k[1] for k in full])
    def mat(r, c, v): return coo_matrix((v, (r, c)), shape=(N, N)).tocsr()
    r, c, v = [], [], []
    for i, (ll, mm) in enumerate(full):
        if (ll+1, mm) in pos: r.append(pos[(ll+1, mm)]); c.append(i); v.append(a_(ll+1, mm))
        if (ll-1, mm) in pos: r.append(pos[(ll-1, mm)]); c.append(i); v.append(a_(ll, mm))
    X = mat(r, c, v)
    r, c, v = [], [], []
    for i, (ll, mm) in enumerate(full):   # Theta>0 convention: overall sign (-1)^m removed
        if (ll+1, mm+1) in pos: r.append(pos[(ll+1, mm+1)]); c.append(i); v.append(np.sqrt((ll+mm+1.)*(ll+mm+2.)/((2*ll+1.)*(2*ll+3.))))
        if (ll-1, mm+1) in pos: r.append(pos[(ll-1, mm+1)]); c.append(i); v.append(-np.sqrt((ll-mm)*(ll-mm-1.)/((2*ll-1.)*(2*ll+1.))))
    S = mat(r, c, v)
    X2 = X@X; X4 = X2@X2; S2 = S@S          # S2: (l,m)->(l',m+2), matrix of sin^2 between Theta_{lm} and Theta_{l',m+2}
    I = mat(range(N), range(N), np.ones(N)); sin2 = I-X2
    # V = d1 x1^2 + (d2+d3)/2 sin^2 + (d2-d3)/2 sin^2 cos 2phi + eps x1^4
    diag = D[0]*X2+(D[1]+D[2])/2*sin2+eps*X4
    wt = np.where(m == 0, np.sqrt(.5), .5)
    C2 = S2@mat(range(N), range(N), wt); C2 = C2+C2.T
    one = mat(range(N), range(N), np.where(m == 1, .5, 0.)); w1 = one@sin2  # cos phi cos 2phi = (cos phi+cos 3phi)/2 ; sin: minus
    res = []
    for kind in "cs":
        Vm = (diag+(D[1]-D[2])/2*(C2+(w1 if kind == "c" else -w1))).tocsr()
        for pm in (0, 1):
            for pl in ((0, 1) if t > 0 else (0,)):
                ok = (m % 2 == pm) & ((l-n) % 2 == pl) & (np.abs(l-n) <= (L if t > 0 else 0)) & ((m > 0) | (kind == "c"))
                ii = np.nonzero(ok)[0]; A = Vm[ii][:, ii].toarray(); A = (A+A.T)/2
                if t > 0: A = np.diag(l[ii]*(l[ii]+1.)-n*(n+1.))/t+A
                e, U = np.linalg.eigh(A)
                for j in np.nonzero(np.abs(e) <= np.abs(D).max()+abs(eps)+1e-9)[0]:
                    if t > 0 and np.sum(U[l[ii] == n, j]**2) < .5: continue
                    co = np.zeros((2*L+1, n+L+1)); co[l[ii]-n+L, m[ii]] = U[:, j]; res.append((e[j], co, kind))
    res.sort(key=lambda q: q[0]); return res

def build_bp(n, p):
    """Pi_n V_0 Pi_n, V_0 = (x1^2-x3^2) sum c_k x2^(2k) with mean b_p; axis e2; the c_k are found by solving for the means numerically"""
    from fractions import Fraction as Fr
    from math import comb
    # mean over C_w of x2^(2k)(x1^2-x3^2) = (w1^2-w3^2) g_k(w2^2): g_k from beta integrals, derived independently: (1-s)^(k-1) c_k ((2k+1)s-1)/(2k+2)
    g = [[Fr(-1, 2)]]
    for k in range(1, p):
        q = [Fr(0)]*(k+1); I = Fr(comb(2*k, k), 4**k*(2*k+2))
        for r in range(k): q[r] -= I*comb(k-1, r)*(-1)**r; q[r+1] += I*comb(k-1, r)*(-1)**r*(2*k+1)
        g.append(q)
    rest = [Fr(1)]*p; c = [Fr(0)]*p
    for k in reversed(range(p)):
        c[k] = rest[k]/g[k][k]
        for r in range(k+1): rest[r] -= c[k]*g[k][r]
    lo, hi = max(0, n-2*p-2), n+2*p+2; full = [(l, m) for l in range(lo, hi+1) for m in range(l+1)]; pos = {q: i for i, q in enumerate(full)}; N = len(full); r_, c_, v_ = [], [], []; r2, c2, v2 = [], [], []
    for i, (l, m) in enumerate(full):
        for d, a in ((1, a_(l+1, m)), (-1, a_(l, m))):
            if (l+d, m) in pos: r_.append(pos[(l+d, m)]); c_.append(i); v_.append(a)
        for d, a in ((1, np.sqrt((l+m+1.)*(l+m+2.)/((2*l+1.)*(2*l+3.)))), (-1, -np.sqrt(max((l-m)*(l-m-1.), 0)/((2*l-1.)*(2*l+1.))) if l else 0)):
            if (l+d, m+1) in pos: r2.append(pos[(l+d, m+1)]); c2.append(i); v2.append(a)
    X = coo_matrix((v_, (r_, c_)), shape=(N, N)).tocsr(); S = coo_matrix((v2, (r2, c2)), shape=(N, N)).tocsr(); X2 = X@X; S2 = S@S
    ln = [i for i, q in enumerate(full) if q[0] == n]; Id = np.zeros((N, len(ln))); Id[ln, range(len(ln))] = 1; Y = np.zeros_like(Id)
    for k in reversed(range(p)): Y = X2@Y+float(c[k])*Id           # Horner: P(x2^2) applied to the degree-n harmonics
    G = (S2@Y)[ln]                                                  # G[m',m]: only m'=m+2
    sin2 = (Y-X2@Y)[ln]; res = []
    for kind in "cs":
        A = np.zeros((n+1, n+1))
        for m in range(n-1): A[m, m+2] = A[m+2, m] = G[m+2, m]*(np.sqrt(.5) if m == 0 else .5)
        A[1, 1] = sin2[1, 1]*(.5 if kind == "c" else -.5)
        for par in (0, 1):
            ms = [m for m in range(par, n+1, 2) if m > 0 or kind == "c"]; e, U = np.linalg.eigh(A[np.ix_(ms, ms)])
            for q in range(len(ms)): co = np.zeros((1, n+1)); co[0, ms] = U[:, q]; res.append((e[q], co, kind))
    res.sort(key=lambda q: q[0]); return res

def theta_table(n, L, x):
    """T[l-n+L][m] for normalised Theta_{lm}(x), upward recursion in l"""
    s = np.sqrt(np.maximum(1-x*x, 0)); T = np.zeros((2*L+1, n+L+1, len(x))); lead = np.full(len(x), np.sqrt(.5))
    for m in range(n+L+1):
        if m: lead = lead*s*np.sqrt((2*m+1.)/(2*m))
        p0, p1 = np.zeros(len(x)), lead
        for l in range(m, n+L+1):
            if l > m: p0, p1 = p1, (x*p1-a_(l-1, m)*p0)/a_(l, m)
            if l >= n-L: T[l-n+L, m] = p1
    return T

VI = np.linalg.inv(np.vander(np.arange(6)-2.5, 6, increasing=True))
def saddle(f, i, j, tol=1e-6):
    """cells (i,i+1)x(j,j+1) with alternating corners: tensor polynomial of degree 5 on 6x6 points, Newton from the centre to the saddle point.
    returns joined (False if the saddle value is below tol times the local size: exact crossing) and the sign of the saddle value"""
    Nt, Np = f.shape; ii = np.clip(i[:, None]+np.arange(-2, 4), 0, Nt-1); jj = (j[:, None]+np.arange(-2, 4)) % Np
    S = f[ii[:, :, None], jj[:, None, :]]; sc = np.abs(S).max((1, 2)); A = np.einsum('ab,nbc,dc->nad', VI, S/sc[:, None, None], VI); u = np.zeros(len(i)); v = np.zeros(len(i)); k = np.arange(6)
    P = lambda x, d: np.stack([np.prod([q-r for r in range(d)])*(x**max(q-d, 0)) if q >= d else 0*x for q in k], 1)
    ev = lambda a, b: np.einsum('na,nab,nb->n', P(u, a), A, P(v, b))
    for _ in range(6):
        gu, gv, a, b, c = ev(1, 0), ev(0, 1), ev(2, 0), ev(1, 1), ev(0, 2); D_ = a*c-b*b; D_ = np.where(np.abs(D_) < 1e-14, -1e-14, D_)
        u = np.clip(u-(c*gu-b*gv)/D_, -.6, .6); v = np.clip(v-(a*gv-b*gu)/D_, -.6, .6)
    w = ev(0, 0); return np.abs(w) > tol, w > 0

def count(n, L, t, eps, step, ppw, R=None):
    t0 = time.time(); R = build(n, L, t, eps) if R is None else R; print(f"n={n} L={L} t={t} eps={eps}: {len(R)} functions in the cluster (2n+1={2*n+1}), E in [{R[0][0]:.4f},{R[-1][0]:.4f}] [{time.time()-t0:.0f}s]", flush=True)
    Nt, Np = n*ppw//2, n*ppw; th = (np.arange(Nt)+.5)*np.pi/Nt; ph = (np.arange(Np)+.5)*2*np.pi/Np
    T = theta_table(n, L, np.cos(th)); mm = np.arange(n+L+1)[:, None]
    nm = np.where(mm == 0, 1/np.sqrt(2*np.pi), 1/np.sqrt(np.pi)); out = []; ncross = 0
    for E, co, kind in R[::step]:
        g = np.cos if kind == "c" else np.sin
        rad = np.einsum('lm,lmx->mx', co, T); f = rad.T@(nm*g(mm*ph)); pos = f > 0; M = np.abs(f).max()
        l1, k1 = ndimage.label(pos); l2, k2 = ndimage.label(~pos); lab = np.where(pos, l1, l2+k1)-1; e = []
        q = pos[:, 0] == pos[:, -1]; e.append(np.stack([lab[q, 0], lab[q, -1]]))
        P = np.roll(pos, -1, 1); LL = np.roll(lab, -1, 1)
        i, j = np.nonzero((pos[:-1] == P[1:]) & (P[:-1] == pos[1:]) & (pos[:-1] != P[:-1]))
        if len(i):
            joined, cross = saddle(f, i, j); k = joined & (cross == pos[i, j]); e.append(np.stack([lab[i[k], j[k]], LL[i[k]+1, j[k]]]))
            k = joined & (cross != pos[i, j]); e.append(np.stack([LL[i[k], j[k]], lab[i[k]+1, j[k]]])); ncross += np.sum(~joined)
        for row, x0 in ((0, 1.), (-1, -1.)):
            pv = float(np.sum(co[:, 0]*np.array([np.sqrt((2*(n-L+a)+1)/2.)*x0**(n-L+a) for a in range(2*L+1)])))*(kind == "c")
            u = np.unique(lab[row][pos[row] == (pv > 0)])
            if abs(pv) > 1e-9*M and len(u): e.append(np.stack([np.full(len(u), u[0]), u]))
        e = np.concatenate(e, 1); _, comp = connected_components(coo_matrix((np.ones(e.shape[1], np.int8), (e[0], e[1])), shape=(k1+k2, k1+k2)), directed=False)
        big = np.bincount(lab[np.abs(f) > 1e-10*M].ravel(), minlength=k1+k2) > 0
        out.append((E, len(np.unique(comp[big])), np.mean(np.abs(f) <= 1e-10*M)))
    r = np.array(out); b0 = np.array([0., 0.5]); print(f"   all: D/n^2 mean {np.mean(r[:,1])/n**2:.4f} max {r[:,1].max()/n**2:.4f}; D/n mean {np.mean(r[:,1])/n:.2f}; unresolved area {r[:,2].mean():.3f}; exact crossings per function {ncross/len(r):.0f} [{time.time()-t0:.0f}s]")
    lo, hi = Vbar(np.array([0., 1., 0.]), eps), Vbar(np.array([1., 0., 0.]), eps); qs = np.quantile(r[:, 0], np.linspace(0, 1, 9))
    for a, b in zip(qs[:-1], qs[1:]):
        k = (r[:, 0] >= a) & (r[:, 0] <= b)
        print(f"      E in [{a:+.3f},{b:+.3f}]: {k.sum():3d} functions, D/n^2 mean {np.mean(r[k,1])/n**2:.4f} max {r[k,1].max()/n**2:.4f}, D/n mean {np.mean(r[k,1])/n:.2f}", flush=True)

def zeros_on_circle(x, E, eps, K=4000):
    u = np.cross(x, [0, 0, 1.] if abs(x[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); w = np.cross(x, u); th = np.arange(K+1)*2*np.pi/K
    F = lambda s: Vbar(np.outer(np.cos(s), u)+np.outer(np.sin(s), w), eps)-E
    v = F(th); i = np.nonzero(v[:-1]*v[1:] < 0)[0]; z = []
    for k in i:
        a, b = th[k], th[k+1]; fa = v[k]
        for _ in range(50):
            c = (a+b)/2; fc = F(np.array([c]))[0]
            if fc*fa > 0: a, fa = c, fc
            else: b = c
        z.append((a+b)/2)
    z = np.array(z); om = np.outer(np.cos(z), u)+np.outer(np.sin(z), w); ta = np.outer(-np.sin(z), u)+np.outer(np.cos(z), w)
    return om, np.abs(np.sum(gVbar(om, eps)*ta, 1))

def period(E, eps):
    # one component of {Vbar=E}; start on an arc from a max to a min of Vbar, integrate X_V by RK4 until return
    s = np.linspace(0, np.pi/2, 20001); arc = np.stack([np.cos(s), np.sin(s), 0*s], 1); v = Vbar(arc, eps)-E; k = np.nonzero(v[:-1]*v[1:] <= 0)[0]
    if len(k) == 0: arc = np.stack([0*s, np.sin(s), np.cos(s)], 1); v = Vbar(arc, eps)-E; k = np.nonzero(v[:-1]*v[1:] <= 0)[0]
    p = arc[k[0]]; g = gVbar(p, eps); p = p-g*(Vbar(p, eps)-E)/(g@g); p /= np.linalg.norm(p); p0 = p.copy(); X = lambda y: np.cross(y, gVbar(y, eps)); d = X(p0); h = 1e-3/np.linalg.norm(d); T = 0; prev = 0
    while True:
        k1 = X(p); k2 = X(p+h/2*k1); k3 = X(p+h/2*k2); k4 = X(p+h*k3); q = p+h/6*(k1+2*k2+2*k3+k4); q /= np.linalg.norm(q); cur = (q-p0)@d
        if T > 0 and prev < 0 <= cur and np.linalg.norm(q-p0) < .1: return T+h*(-prev)/(cur-prev)
        p, prev, T = q, cur, T+h

def evalf(n, L, co, kind, pts):
    x = np.clip(pts[:, 0], -1, 1); ph = np.arctan2(pts[:, 2], pts[:, 1]); T = theta_table(n, L, x); mm = np.arange(n+L+1)[:, None]
    nm = np.where(mm == 0, 1/np.sqrt(2*np.pi), 1/np.sqrt(np.pi)); g = np.cos if kind == "c" else np.sin
    return np.sum(np.einsum('lm,lmx->mx', co, T)*nm*g(mm*ph), 0)

def amp(n, L, t, eps, nfun, npts, lo=.05, hi=.30):
    rng = np.random.default_rng(3); R = build(n, L, t, eps); beta = Vbar(np.array([0., 1., 0.]), eps); top = Vbar(np.array([1., 0., 0.]), eps)
    cand = [r for r in R if beta+lo < r[0] < beta+hi]; allr = []
    for r in cand[::max(1, len(cand)//nfun)][:nfun]:
        E, co, kind = r; cst = 1/(2*period(E, eps)); rows = []
        while len(rows) < npts:
            x = rng.normal(size=3); x /= np.linalg.norm(x); om, sl = zeros_on_circle(x, E, eps)
            if len(om) != 4 or sl.min() < .15: continue
            i2 = [i for i in range(1, 4) if abs(om[0]@om[i]+1) > 1e-6]
            if len(i2) != 2: continue
            s = np.array([sl[0], sl[i2[0]]]); et = np.stack([np.cross(om[0], x), np.cross(om[i2[0]], x)]); det = abs(np.linalg.norm(np.cross(et[0], et[1])))
            if det < .35: continue
            u = et[0]; w = np.cross(x, u); rad = np.sqrt(rng.uniform(0, 1, 700))*7./n; an = rng.uniform(0, 2*np.pi, 700); z = (rad*np.cos(an))[:, None]*u+(rad*np.sin(an))[:, None]*w
            nz = np.linalg.norm(z, axis=1, keepdims=True); pts = x*np.cos(nz)+z*np.sinc(nz/np.pi)
            k = np.sqrt(n*(n+1.)); B = np.concatenate([np.stack([np.cos(k*z@e), np.sin(k*z@e)], 1) for e in et], 1)
            f = evalf(n, L, co, kind, pts); c, *_ = np.linalg.lstsq(B, f, rcond=None); res = np.linalg.norm(f-B@c)/np.linalg.norm(f)
            rows.append((np.hypot(c[0], c[1]), np.hypot(c[2], c[3]), *(2*np.sqrt(cst/(2*np.pi*s))), res))
        q = np.array(rows); allr.append(q); lr = np.log(q[:, 0]/q[:, 1]); lp = np.log(q[:, 2]/q[:, 3]); ab = np.concatenate([q[:, 0]/q[:, 2], q[:, 1]/q[:, 3]])
        print(f"  n={n} t={t} eps={eps} E={E:+.4f}: median rel. residual {np.median(q[:,4]):.3f}; fitted/predicted amplitude: median {np.median(ab):.3f}, 10-90% [{np.quantile(ab,.1):.3f},{np.quantile(ab,.9):.3f}]; "
              f"log ratio a1/a2: correlation {np.corrcoef(lr,lp)[0,1]:.3f}, slope {np.sum(lr*lp)/np.sum(lp*lp):.3f}", flush=True)
    q = np.concatenate(allr); lr = np.log(q[:, 0]/q[:, 1]); lp = np.log(q[:, 2]/q[:, 3]); ab = np.concatenate([q[:, 0]/q[:, 2], q[:, 1]/q[:, 3]])
    print(f"n={n} t={t} eps={eps} ALL {len(q)} points: residual median {np.median(q[:,4]):.3f}; amplitude quotient median {np.median(ab):.3f}, 10-90% [{np.quantile(ab,.1):.3f},{np.quantile(ab,.9):.3f}]; ratio: corr {np.corrcoef(lr,lp)[0,1]:.3f} slope {np.sum(lr*lp)/np.sum(lp*lp):.3f}", flush=True)

def weinstein(eps):
    """Lemma 4.1: moments of the shifts E_{n,j}(t) against the moments of Vbar on the sphere, for t = 0.001, 1, 10"""
    x, w = np.polynomial.legendre.leggauss(60); ph = np.arange(120)*2*np.pi/120; W = np.stack([np.repeat(x, 120), np.tile(np.cos(ph), 60)*np.repeat(np.sqrt(1-x*x), 120), np.tile(np.sin(ph), 60)*np.repeat(np.sqrt(1-x*x), 120)], 1); v = Vbar(W, eps); ww = np.repeat(w, 120)/240
    for n in (20, 40, 80, 160):
        for t in (0.001, 1., 10.):
            e = np.array([r[0] for r in build(n, 6, t, eps)]); print(f"n={n:4d} t={t:6.3f}: number {len(e)}; mean of E^m minus mean of Vbar^m, m=1..4, times n: "+" ".join(f"{n*(np.mean(e**m)-np.sum(ww*v**m)):+.4f}" for m in (1, 2, 3, 4)), flush=True)

if __name__ == "__main__":
    if sys.argv[1] == "weinstein": weinstein(float(sys.argv[2])); sys.exit()
    if sys.argv[1] == "bp":
        n, p, step, ppw = map(int, sys.argv[2:6]); print("V_0 with mean b_%d, Pi_n V_0 Pi_n" % p); count(n, 0, 0., 0., step, ppw, R=build_bp(n, p))
    elif sys.argv[1] == "count": count(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]))
    else: amp(int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), *map(float, sys.argv[8:10]))
