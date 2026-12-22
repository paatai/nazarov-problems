# Curated by Paata Ivanisvili
# d = 3.  Numerical construction of a pair K_1, K_2 as in Theorem 1 (version with a simple zero of T(z)-z and finite smoothness).
# K_1: H_1 = 1 + eps*a, a an odd polynomial of degree 11.  K_2 = K_zeta: p_2(+-y)^2 = p_1(+-y)^2 +- zeta(y) for y >= y0, so P_{K_1}=P_{K_2} exactly.
# Unknown: zeta(y) = W(y) * sum c_j T_j(v(y)), with W ~ (y-y0)^kz near y0 (kz = log nu/log mu - 3/2, the exponent predicted by the functional equation).
# The equation M_{K_2} = M_{K_1} is solved by collocation and Newton's method and then tested at other directions.
# All differences M_{K_2}-M_{K_1} are computed with small RELATIVE error (homotopy formula of Lemma 1.5), not as differences of large numbers.
# usage: python3 pair_d3.py eps nc amp w0 slope u0 bound
import numpy as np, sys
from math import comb
from numpy.polynomial import polynomial as Po, chebyshev as Ch
from scipy.optimize import brentq, linprog

arg = [float(v) for v in sys.argv[1:]]
dflt = [0.005, 16, 1e-6, 0.5, 0.1, 0.15, 2.5]
eps, nc, amp, w0, slope, u0, CC = (arg+dflt[len(arg):]); nc = int(nc)
cj = lambda j: comb(2*j, j)/4**j
# profile: delta(w)=A-mean A, polynomial in w=y^2 of degree 5, simple zero at w0 with slope `slope`, (mean A)'(w0) maximal under |delta|<=CC
J = np.arange(1, 6); rj = np.array([cj(j)/(1-cj(j)) for j in J]); Aub = []; bub = []
for w in np.linspace(w0, 1, 60)[1:]: Aub.append(-w**(J*1.0)); bub.append(-0.7*slope*(w-w0))
for w in np.linspace(0, 1, 80): Aub += [w**(J*1.0), -w**(J*1.0)]; bub += [CC, CC]
res = linprog(-(rj*J*w0**(J-1.0)), A_ub=Aub, b_ub=bub, A_eq=[w0**(J*1.0), J*w0**(J-1.0)], b_eq=[0, slope], bounds=[(None, None)]*5)
dl = -np.concatenate([[0], np.round(res.x, 3)]); dl[5] = -sum(dl[j]*w0**j for j in range(5))/w0**5
a = np.zeros(12)
for j in range(1, 6): a[2*j+1] = dl[j]/(1-cj(j))/(2*j+1)
H1 = eps*a; H1[0] = 1; H1p = Po.polyder(H1); H1pp = Po.polyder(H1p)
print("K_1: delta(w) =", np.array2string(dl, precision=6), " eps =", eps)

def base(y):
    H = Po.polyval(y, H1); h1 = Po.polyval(y, H1p); h2 = Po.polyval(y, H1pp); p = H-y*h1
    return p, p+(1-y*y)*h2, y*H+(1-y*y)*h1

gl, gw = np.polynomial.legendre.leggauss(20); gl2, gw2 = np.polynomial.legendre.leggauss(28); g3, w3 = np.polynomial.legendre.leggauss(3)
BR = np.array([0, .01, .02, .04, .08, .16, .32, .64, 1.0]); LAM = np.log1p(1/u0)

class Zeta:
    def __init__(s, y0, kz, c):
        s.y0, s.kz, s.c = y0, kz, np.asarray(c, float); s.dc = Ch.chebder(s.c) if len(s.c) > 1 else np.zeros(1)
    def f(s, y):
        u = np.maximum((y-s.y0)/(1-s.y0), 0); v = 2*np.log1p(u/u0)/LAM-1
        return (u*(1+u0)/(u+u0))**s.kz*Ch.chebval(v, s.c)
    def fd(s, y):
        u = np.maximum((y-s.y0)/(1-s.y0), 1e-300); v = 2*np.log1p(u/u0)/LAM-1
        W = (u*(1+u0)/(u+u0))**s.kz; P = Ch.chebval(v, s.c); dP = Ch.chebval(v, s.dc)*2/LAM/(u+u0)
        return W*P, (W*dP+W*P*s.kz*u0/(u*(u+u0)))/(1-s.y0)

def cumint(fun, y0, ym):
    b = y0+(1-y0)*BR; L = np.diff(b)/2; T = (b[1:]+b[:-1])[:, None]/2+L[:, None]*gl[None, :]
    cum = np.concatenate([[0], np.cumsum(L*(fun(T)@gw))]); k = np.clip(np.searchsorted(b, ym, side='right')-1, 0, len(L)-1)
    l = (ym-b[k])/2; T = b[k][:, None]+l[:, None]*(1+gl[None, :])
    return cum[k]+l*(fun(T)@gw)

def diffs(z, y, linear=False):
    """G=H_2-H_1, dp=p_2-p_1, dq=q_2-q_1, dX=X_2-X_1 at points y (all with small relative error); linear=True: first order in zeta"""
    G = np.zeros_like(y); dp = np.zeros_like(y); dq = np.zeros_like(y); dX = np.zeros_like(y); p1 = base(y)[0]
    for sg in (1, -1):
        m = sg*y > z.y0
        if not m.any(): continue
        ym = sg*y[m]
        def dpf(t):
            pp = base(sg*t)[0]; zz = z.f(t)
            return sg*zz/(2*pp) if linear else sg*zz/(np.sqrt(pp*pp+sg*zz)+pp)
        G[m] = -ym*cumint(lambda t: dpf(t)/t**2, z.y0, ym); dp[m] = dpf(ym)
        if linear: continue
        yv = y[m]; zz, dz = z.fd(ym); p2 = p1[m]+dp[m]; p1p = -yv*Po.polyval(yv, H1pp)
        ddp = (0.5*dz-p1p*dp[m])/p2                     # (p_2-p_1)' from 2 p_2 p_2' = 2 p_1 p_1' + zeta'(|y|)
        dq[m] = dp[m]-(1-yv**2)*ddp/yv; dX[m] = yv*G[m]+(1-yv**2)*(G[m]-dp[m])/yv
    return G, dp, dq, dX

def quad_nodes(x, tau, y0, r=0.0, z=None):
    """nodes for int_{-y_-}^{y_+} F N^{-1/2} dy for the body H_1+r(H_2-H_1); returns y, weights (including N^{-1/2}), p,q,X and differences"""
    def Nv(y):
        p, q, X = base(y)
        if z is not None:
            G, dp, dq, dX = diffs(z, y); p = p+r*dp; q = q+r*dq; X = X+r*dX
        return x*(1-y*y)*p**2-(1-x)*(tau-X)**2
    f = lambda y: Nv(np.array([y]))[0]; rt = np.sqrt(x)
    ym = brentq(f, -1.0, -0.5*rt, xtol=1e-15, rtol=1e-15); yp = brentq(f, 0.5*rt, 1.0, xtol=1e-15, rtol=1e-15)
    c = (ym+yp)/2; h = (yp-ym)/2; b = y0+(1-y0)*BR
    pts = np.concatenate([[ym], -b[::-1][b[::-1] < -ym], b[b < yp], [yp]]); br = np.arcsin(np.clip((pts-c)/h, -1, 1))
    l = np.diff(br)/2; mm = (br[1:]+br[:-1])/2
    th = (mm[:, None]+l[:, None]*gl2[None, :]).ravel(); wt = (l[:, None]*gw2[None, :]).ravel()
    y = c+h*np.sin(th); Q = Nv(y)/(h*np.cos(th))**2
    return y, wt/np.sqrt(Q)

def Dfun(x, tau, y0):                                    # D_{H_1}(x,tau)
    y, w = quad_nodes(x, tau, y0); p, q, X = base(y); return np.sum(w*(tau-X)*q)
def dA1(x, tau, y0): return -2*(1-x)/x*Dfun(x, tau, y0)  # d/dtau A_{H_1}

def tau1(x, y0):
    return brentq(lambda t: Dfun(x, t, y0), -0.2, 0.2, xtol=1e-16, rtol=1e-15)

def Adiff(z, x, tau):                                    # A_{H_2}(x,tau)-A_{H_1}(x,tau)
    s = 0.0
    for t, w in zip(g3, w3):
        r = (1+t)/2; y, wt = quad_nodes(x, tau, z.y0, r, z); p, q, X = base(y); G, dp, dq, dX = diffs(z, y)
        s += w/2*2*np.sum(wt*(p+r*dp)*(q+r*dq)*G)
    return s

def Mdiff(z, x, t1):                                     # M_{K_2}-M_{K_1} at x
    h = 2e-3
    D = {k: Adiff(z, x, t1+k*h) for k in (-2, -1, 0, 1, 2)}
    D1 = (8*(D[1]-D[-1])-(D[2]-D[-2]))/(12*h); D2 = (-D[2]+16*D[1]-30*D[0]+16*D[-1]-D[-2])/(12*h*h)
    e = 1e-4; b = -(dA1(x, t1+e, z.y0)-dA1(x, t1-e, z.y0))/(2*e)
    s = D1/(b-D2)                                        # position of the new maximal plane, second order accurate
    return D[0]+D1*s+0.5*D2*s*s-0.5*b*s*s

# ---- critical latitude of K_1
Y0 = np.sqrt(w0)
def lat(x, t):
    f = lambda y: x*(1-y*y)*base(y)[0]**2-(1-x)*(t-base(y)[2])**2; r = np.sqrt(x)
    return -brentq(f, -1.0, -0.5*r, xtol=1e-15, rtol=1e-15), brentq(f, 0.5*r, 1.0, xtol=1e-15, rtol=1e-15)
gap = lambda x: (lambda r: r[1]-r[0])(lat(x, tau1(x, Y0)))
x0 = brentq(gap, w0-0.012, w0+0.012, xtol=1e-14); t0 = tau1(x0, Y0); y0 = np.mean(lat(x0, t0)); h = 1e-4
rp = lat(x0+h, tau1(x0+h, Y0)); rm = lat(x0-h, tau1(x0-h, Y0)); mu = (rp[1]-rm[1])/(rp[0]-rm[0])
def kk(y):
    p, q, X = base(y); dN = -2*x0*y*p*q+2*(1-x0)*(t0-X)*q; return abs(dN)**(-0.5)*q/abs(y)
nu = kk(-y0)/kk(y0); kz = np.log(nu)/np.log(mu)-1.5
print("critical direction x0 = %.8f, y0 = %.8f, mu-1 = %.4e, nu-1 = %.4e, log nu/log mu = %.4f" % (x0, y0, mu-1, nu-1, kz+1.5))

nx = 2*nc; vc = (1-np.cos(np.pi*(np.arange(nx)+0.5)/nx))/2; xc = x0+(1-x0)*u0*(np.exp(LAM*vc)-1)
I = np.eye(nc)
def linrow(x, t1, cs):                                   # linearization at K_1; (total, right cap alone)
    y, wt = quad_nodes(x, t1, y0); p, q, X = base(y); out = []
    for c in cs:
        G = diffs(Zeta(y0, kz, c), y, linear=True)[0]; v = 2*wt*p*q*G; out.append((v.sum(), v[y > 0].sum()))
    return np.array(out)
t1c = [tau1(x, y0) for x in xc]
rows = np.array([linrow(x, t, I)[:, 0] for x, t in zip(xc, t1c)])
ux = (xc-x0)/(1-x0); wgt = 1/(eps*(1-xc)*((ux*(1+u0)/(ux+u0))**(kz+1.5)+1e-3))
L = rows*wgt[:, None]; U, S, V = np.linalg.svd(L, full_matrices=False)
print("collocation matrix %d x %d: singular values max %.2e, second smallest %.2e, smallest %.2e" % (nx, nc, S[0], S[-2], S[-1]))
c0 = V[-1]; yg = np.linspace(y0, 1, 4001); zg = Zeta(y0, kz, c0).f(yg); im = np.argmax(abs(zg)); c0 *= amp/zg[im]
print("kernel element: maximum at y = %.4f, zeta(1)/max = %.4f" % (yg[im], zg[-1]/zg[im]))
nf = np.array([Zeta(y0, kz, I[j]).f(np.array([yg[im]]))[0] for j in range(nc)]); fac = S[0]/np.linalg.norm(nf)
pin = np.linalg.pinv(np.vstack([L, nf*fac]), rcond=1e-13); c = c0.copy()
def resid(c, X, T): return np.array([Mdiff(Zeta(y0, kz, c), x, t) for x, t in zip(X, T)])
for it in range(5):
    R = resid(c, xc, t1c); print("   Newton step %d: max |M_{K_2}-M_{K_1}| at the collocation directions = %.3e" % (it, abs(R).max()))
    c = c-pin@np.concatenate([R*wgt, [(nf@c-amp)*fac]])
xt = x0+(1-x0)*np.array([0.02, 0.06, 0.13, 0.22, 0.35, 0.48, 0.61, 0.74, 0.86, 0.94, 0.985]); tt = [tau1(x, y0) for x in xt]
R = resid(c, xt, tt)
print("max |zeta| = %.1e.  Other directions:  x = 1-<u,e>^2,  M_{K_2}-M_{K_1},  contribution of the right cap alone" % amp)
for x, t, r in zip(xt, tt, R): print("      %.5f   %+.3e   %+.3e" % (x, r, linrow(x, t, [c])[0, 1]))
