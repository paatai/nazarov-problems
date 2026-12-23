# Curated by Paata Ivanisvili
# End-to-end test: a body K_1 with an exact double zero of T(z)-z at y0 and nu(y0)>1; the linear functional
# equation (4.8) with f=0, E(1)=1 is solved numerically; then the direction eta = D^{m+1}E is inserted into the
# bodies K_{r eta} of (3.1) and the maximal sections and the projections are computed from the definitions.
import numpy as np, sys, os
from scipy.optimize import fsolve
from kern import *

d = int(sys.argv[1]) if len(sys.argv) > 1 else 3
eps = float(sys.argv[2]) if len(sys.argv) > 2 else 1e-3
y0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.75
sl = float(sys.argv[4]) if len(sys.argv) > 4 else 50.0
m = (d-2)/2
gam = [1.0]
for i in range(12): gam.append(gam[-1]*(2*i+1)/(2*i+d-1))
# Delta(w) = w (w-1)^2 q(w)  (another profile than in the paper: larger sigma)
QS = [float(v) for v in os.environ.get('QS', f'1,{sl}').split(',')]      # q in powers of (w-1)
q_ = np.array([0.0])
for c_ in QS[::-1]: q_ = P.polyadd(P.polymul(q_, [-1, 1]), [c_])
Dl = P.polymul([0, 1], P.polymul([1, -2, 1], q_))
be = np.array([0]+[Dl[j]/(1-gam[j]) for j in range(1, len(Dl))])
sigma = P.polyval(1.0, P.polyder(be))
print(f"d={d} eps={eps} y0={y0} sigma={sigma:.5f}")

def Hcoef(mu, lam):
    al = np.zeros(2*len(be)-1)
    for j in range(1, len(be)): al[2*j] = -be[j]/(y0**2*(1+mu))**j
    al[2] -= lam
    a = P.polyint(al)
    c = eps*a; c[0] = 1
    return c

def xofz(H, z):
    f = lambda x: ends(H, x, tauH(H, d, x))[0]-z
    if z >= 1: return 1.0
    return brentq(f, max(0.13, (z-0.12)**2), min(1-1e-13, (z+0.12)**2), xtol=1e-16, rtol=1e-15)
def T(H, z):
    x = xofz(H, z)
    return ends(H, x, tauH(H, d, x))[1] if x < 1 else 1.0

def eqs(v):
    H = Profile(Hcoef(*v)); h = 2e-3
    t0 = T(H, y0); tp = (8*(T(H, y0+h)-T(H, y0-h))-(T(H, y0+2*h)-T(H, y0-2*h)))/(12*h)
    return [(t0-y0)/eps, (tp-1)/eps]
v = np.load(f'chain_d{d}.npz')['v'] if len(sys.argv)>5 else fsolve(eqs, [0, 0], xtol=1e-12)
H1 = Profile(Hcoef(*v))
yy = np.linspace(-1, 1, 2001); p, q, X = H1.pqX(yy)
print("mu, lambda =", v, " residual", eqs(v), "  min p,q =", p.min(), q.min(), " max =", p.max(), q.max())

# ---- mesh: panels graded towards y0, Chebyshev-Lobatto nodes shared
nd = 14
br = [0.0]
g0 = float(os.environ.get('G0','0.012'))
s = g0
while s < 1-y0: br.append(s); s *= 1.45
br[-1] = 1-y0 if (1-y0)-br[-1] < 0.3*br[-1] else br[-1]
if br[-1] < 1-y0: br.append(1-y0)
br = y0+np.array(br); br[-1] = 1.0
xs = -np.cos(np.pi*np.arange(nd+1)/nd)
nodes = [y0]
for a_, b_ in zip(br[:-1], br[1:]): nodes += list(a_+(b_-a_)*(xs[1:]+1)/2)
nodes = np.array(nodes); nodes[-1] = 1.0; n = len(nodes)
bw = np.ones(nd+1)*(-1.0)**np.arange(nd+1); bw[0] *= .5; bw[-1] *= .5
def row(z):
    """interpolation row for the value at z"""
    k = min(max(np.searchsorted(br, z, side='right')-1, 0), len(br)-2)
    a_, b_ = br[k], br[k+1]; s = 2*(z-a_)/(b_-a_)-1
    r = np.zeros(n); idx = np.arange(k*nd, k*nd+nd+1)
    dd = s-xs
    if np.min(np.abs(dd)) < 1e-14: r[idx[np.argmin(np.abs(dd))]] = 1; return r
    w = bw/dd; r[idx] = w/w.sum(); return r
gl, gw = np.polynomial.legendre.leggauss(16)
def quad_pts(a_, b_):
    pts = [a_]+[b for b in br if a_ < b < b_]+[b_]
    t = []; w = []
    for lo, hi in zip(pts[:-1], pts[1:]):
        t.append(lo+(hi-lo)*(gl+1)/2); w.append(gw*(hi-lo)/2)
    return np.concatenate(t), np.concatenate(w)

import os
CACHE=f'chain_d{d}.npz'; USE=len(sys.argv)>5 and os.path.exists(CACHE)
A = np.zeros((n, n)); rhs = np.zeros(n)
Tz = np.zeros(n); nuz = np.zeros(n); xz = np.zeros(n)
for i, z in enumerate(nodes):
    if USE: break
    if i == n-1: A[i, i] = 1; rhs[i] = 1; Tz[i] = 1; nuz[i] = 1; xz[i] = 1; continue
    x = xofz(H1, z); tau = tauH(H1, d, x); ym, yp = ends(H1, x, tau); xz[i] = x
    if i == 0: yp = y0
    Tz[i] = yp
    cp = taylor_at(H1, d, x, yp, 0.5, 1, tau); cm = taylor_at(H1, d, x, ym, 0.5, -1, tau)
    kp, km = cp[0], cm[0]; nuz[i] = km/kp
    A[i] += row(yp)-nuz[i]*row(z)
    if i > 0:
        ka = kappa_from(cp, m+1); t, w = quad_pts(y0, yp)
        for tt, ww in zip(t, w): A[i] += ka(yp-tt)/kp*ww*row(tt)      # -L_1
        ka = kappa_from(cm, m+1); t, w = quad_pts(y0, z)
        for tt, ww in zip(t, w): A[i] -= ka(z-tt)/kp*ww*row(tt)       # -L_2
if USE:
    Z=np.load(CACHE); E=Z['E']; Tz=Z['Tz']; nuz=Z['nuz']; xz=Z['xz']; v=Z['v']; assert np.allclose(Z['nodes'],nodes)
else:
  print("min (T-z)/((z-y0)^2(1-z)eps) =", np.min((Tz-nodes)[1:-1]/((nodes-y0)**2*(1-nodes))[1:-1])/eps, "  nu(y0)-1 =", nuz[0]-1, " in units of eps:", (nuz[0]-1)/eps)
if not USE:
  E = np.linalg.solve(A, rhs)
  print("condition number", np.linalg.cond(A))
print("E:", " ".join(f"{z:.3f}:{e:.3e}" for z, e in list(zip(nodes, E))[::nd//2]))
np.savez(f"chain_d{d}.npz", nodes=nodes, E=E, br=br, v=v, eps=eps, y0=y0, d=d, sl=sl, Tz=Tz, nuz=nuz, xz=xz)

# ---- u = D^{m} E (so that u = int eta), needed for G ; for half integers by Gauss-Jacobi and differentiation on panels
Ef = lambda z: float(row(z)@E)
def pw(vals):
    """piecewise interpolant from nodal values"""
    return lambda z: float(row(z)@vals)
Dm = np.zeros((nd+1, nd+1))
for i in range(nd+1):
    for j in range(nd+1):
        if i != j: Dm[i, j] = bw[j]/bw[i]/(xs[i]-xs[j])
    Dm[i, i] = -np.sum(Dm[i])
def deriv(vals):
    out = np.zeros(n)
    for k in range(len(br)-1):
        idx = np.arange(k*nd, k*nd+nd+1); o = Dm@vals[idx]*2/(br[k+1]-br[k])
        out[idx[1:]] = o[1:]
        if k == 0: out[idx[0]] = o[0]
    return out
def half_int(vals):
    """I^{1/2} at the nodes; panels before the last one by Gauss-Legendre with sqrt substitution"""
    out = np.zeros(n)
    for i, z in enumerate(nodes):
        if i == 0: continue
        L = np.sqrt(z-y0)                        # t = z - s^2, (z-t)^{-1/2} dt = 2 ds
        pts = sorted(set([0.0, L]+[np.sqrt(z-b) for b in br if y0 < b < z]))
        tot = 0
        for lo, hi in zip(pts[:-1], pts[1:]):
            ss = lo+(hi-lo)*(gl+1)/2
            tot += np.sum(gw*(hi-lo)/2*2*np.array([row(z-s_*s_)@vals for s_ in ss]))
        out[i] = tot/gamma(0.5)
    return out
u = E.copy()
if d % 2: u = half_int(u); k = int(np.ceil(m))
else: k = int(m)
for _ in range(k): u = deriv(u)
eta = deriv(u)
np.savez(f"chain_d{d}_eta.npz", u=u, eta=eta)
print("eta: max", np.max(np.abs(eta)), " eta near y0:", eta[:8])

# ---- the bodies K_{r eta}
W = Profile(H1.c)
etaf = lambda t: np.array([row(tt)@eta for tt in np.atleast_1d(t)])
p1 = lambda y: H1.pqX(y)[0]
def make(rr):
    """H_{r eta}: p_zeta^{d-1} = p_1^{d-1}+O(r eta); values of H,H',H'' by (3.1)"""
    pz = lambda y: (p1(y)**(d-1)+np.sign(y)*rr*etaf(np.abs(y)))**(1/(d-1))
    # tabulate int_0^y (p_zeta-p_1)/t^2 dt at the nodes for both signs
    tab = {}
    for sg in (1, -1):
        cum = np.zeros(n)
        for k in range(len(br)-1):
            idx = np.arange(k*nd, k*nd+nd+1)
            for ii in idx[1:]:
                lo, hi = nodes[idx[0]], nodes[ii]
                t = lo+(hi-lo)*(gl+1)/2
                cum[ii] = cum[idx[0]]+np.sum(gw*(hi-lo)/2*(pz(sg*t)-p1(sg*t))/t**2)
        tab[sg] = cum
    dp = {sg: deriv(np.array([float(pz(np.array([sg*z]))[0]-p1(sg*z)) for z in nodes])) for sg in (1, -1)}   # d/d|y|
    def f(y):
        y = np.atleast_1d(np.asarray(y, float)); g = np.zeros(y.shape); g1 = np.zeros(y.shape); g2 = np.zeros(y.shape)
        it = np.nditer(y, flags=['multi_index'])
        for v_ in it:
            v_ = float(v_); a_ = abs(v_); sg = 1 if v_ > 0 else -1
            if a_ <= y0: continue
            r_ = row(a_); J = r_@tab[sg]; dq = float(pz(np.array([v_]))[0]-p1(v_)); dpr = sg*(r_@dp[sg])
            i_ = it.multi_index
            g[i_] = -v_*sg*J                    # H_zeta-H_1 = -y int_0^y ; int_0^{-|y|} = -int_0^{|y|} of the reflected function
            g1[i_] = -sg*J-dq/v_                # derivative
            g2[i_] = -dpr/v_                    # p' = -y H''
        return g, g1, g2
    return Profile(H1.c, (1.0, f))

print("directions: x=1-<u,e>^2 ; the two parts of dM (upper and lower end) and their sum ; M(K_{r eta})-M(K_0) for r=r0, r0/2")
Gd = {}
def Gfun(y):
    y = np.atleast_1d(y); out = np.zeros(y.shape)
    it = np.nditer(y, flags=['multi_index'])
    for v_ in it:
        v_ = float(v_); a_ = abs(v_); sg = 1 if v_ > 0 else -1
        if a_ <= y0: continue
        t, w = quad_pts(y0, a_)
        out[it.multi_index] = -sg*a_*np.sum(w*etaf(t)/((d-1)*p1(sg*t)**(d-2)*t**2))
    return out
scale = float(os.environ.get('SCALE','0.02'))/np.max(np.abs(eta))
xx = [xz[i] for i in range(nd, n-1, max(1, (n-1-nd)//7))]
brk = tuple(br)
Ka, Kb = make(scale), make(scale/2)
for x in xx:
    tau = tauH(H1, d, x)
    F = lambda y: H1.pqX(y)[0]*H1.pqX(y)[1]*Gfun(y)
    up = integ(H1, x, tau, m-1, lambda y: F(y)*(y > 0), n=24, breaks=brk)
    lo = integ(H1, x, tau, m-1, lambda y: F(y)*(y < 0), n=24, breaks=brk)
    M0 = S(H1, d, x, tau, n=24, breaks=brk)
    res = []
    for K in (Ka, Kb):
        t = tauH(K, d, x, n=24, breaks=brk); res.append(S(K, d, x, t, n=24, breaks=brk)-M0)
    lin = 2*m*kap(d)*x**((3-d)/2)*scale*abs(up)
    print(f" x={x:.4f}  parts {up:+.6e} {lo:+.6e} sum/part {(up+lo)/abs(up):+.1e}   dM/|one part|: {res[0]/lin:+.2e} {res[1]/lin*2:+.2e}  ratio of the two dM {res[0]/res[1] if res[1] else 0:.2f}")
print("min p, min q of K_{r eta}:", Ka.pqX(yy)[0].min(), Ka.pqX(yy)[1].min())
if d == 3:
    print("projections of K_{r eta} and K_1 (from the support functions, d=3):", " ".join(f"{proj_geom3(Ka, x, 2000)-proj_geom3(H1, x, 2000):+.1e}" for x in (0.2, 0.6, 0.7, 0.8, 0.9, 1.0)))
    print("sup-distance of the profiles:", np.max(np.abs(Ka.jets(yy)[0]-H1.jets(yy)[0])), " min p,q of K_{r eta}:", Ka.pqX(yy)[0].min(), Ka.pqX(yy)[1].min())
