# Curated by Paata Ivanisvili
# Audit A, own code (d = 3), 80-bit arithmetic.  Bodies of revolution given by h(v)=H(<v,e>).
#   p=H-yH', q=p+(1-y^2)H'', axial coordinate X=yH+(1-y^2)H', radius of the parallel sqrt(1-y^2) p.
# Section area in direction u, <u,e>^2=1-x, plane <z,u>=s*tau:  A(x,tau)=(2/x) int sqrt(N_+) q dy, N=x(1-y^2)p^2-(1-x)(tau-X)^2.
# A pair: K1 with polynomial H1; K2 with p2(+-y)^2=p1(+-y)^2 +- zeta(y) for y>=y0, zeta flat at y0.
import numpy as np
from mpmath import mp, mpf
LD = np.longdouble
mp.dps = 40
def ld(v): return LD(mp.nstr(mpf(v), 30))
def gauss(n):
    from mpmath.calculus.quadrature import GaussLegendre
    # nodes by Newton in mp
    xs, ws = [], []
    for i in range(n):
        x = mp.cos(mp.pi*(i + mpf(3)/4)/(n + mpf(1)/2))
        for _ in range(60):
            p0, p1 = mpf(1), x
            for k in range(2, n + 1): p0, p1 = p1, ((2*k - 1)*x*p1 - (k - 1)*p0)/k
            dp = n*(x*p1 - p0)/(x*x - 1); dx = p1/dp; x -= dx
            if abs(dx) < mpf(10)**-36: break
        xs.append(x); ws.append(2/((1 - x*x)*dp*dp))
    return np.array([ld(v) for v in xs][::-1]), np.array([ld(v) for v in ws][::-1])
GX, GW = gauss(24)
def pval(c, y):
    r = np.zeros_like(y)
    for a in c[::-1]: r = r*y + a
    return r
def pder(c): return np.array([k*c[k] for k in range(1, len(c))], LD)

# --- piecewise Chebyshev interpolation with exact antiderivative (degree ND on each panel)
ND = 22
_th = np.array([ld(mp.cos(mp.pi*(2*k + 1)/(2*(ND + 1)))) for k in range(ND + 1)])
_C = np.array([[ld((2 if j else 1)*mp.cos(mp.pi*j*(2*k + 1)/(2*(ND + 1)))/(ND + 1)) for k in range(ND + 1)] for j in range(ND + 1)])
def cheb_int(c):          # antiderivative coefficients (axis 0), vanishing at -1
    n = c.shape[0]; d = np.zeros((n + 1,) + c.shape[1:], LD); cc = np.concatenate([c, np.zeros((2,) + c.shape[1:], LD)])
    d[1] = cc[0] - cc[2]/2
    for j in range(2, n + 1): d[j] = (cc[j - 1] - cc[j + 1])/(2*j)
    s = np.array([LD((-1)**j) for j in range(1, n + 1)]).reshape((n,) + (1,)*(c.ndim - 1))
    d[0] = -(d[1:]*s).sum(axis=0); return d
def clen(c, t):           # c: (deg+1, npts) coefficients gathered per point
    b1 = np.zeros_like(t); b2 = np.zeros_like(t)
    for a in c[:0:-1]: b1, b2 = 2*t*b1 - b2 + a, b1
    return t*b1 - b2 + c[0]

class Weight:
    """W = g^{3/2} E0, E0(z)=z exp(-int_z^1 gm), gm=z beta'(w)/(y0^2 delta(w)), w=z^2/y0^2, g=gm+1/z: leading behaviour of D^{3/2}E, where
    E'/E = (nu-1)/(T-z) to first order in eps.  z=y0+u; everything is computed on geometrically graded panels in u."""
    def __init__(S, y0, de, be):
        S.y0 = LD(y0); S.u1 = 1 - S.y0; f = lambda c: np.array([ld(v) for v in c], LD); S.be1 = pder(f(be)); S.be2 = pder(S.be1)
        r = [mpf(v) for v in de]                                   # delta=(w-1)^2 r(w): divide twice by (w-1)
        for _ in range(2):
            q = [mpf(0)]*(len(r) - 1); q[-1] = r[-1]
            for i in range(len(q) - 2, -1, -1): q[i] = r[i + 1] + q[i + 1]
            r = q
        S.r = f(r); S.r1 = pder(S.r); S.c0 = pval(S.be1, np.array([LD(1)]))[0]*S.y0/(4*pval(S.r, np.array([LD(1)]))[0])
        umin = S.c0/(S.c0/S.u1 + 80); ub = [umin]
        while ub[-1]*LD(1.35) < S.u1*LD(0.9): ub.append(ub[-1]*LD(1.35))
        ub.append(S.u1); S.ub = np.array(ub, LD); S.mid = (S.ub[1:] + S.ub[:-1])/2; S.hl = (S.ub[1:] - S.ub[:-1])/2
        T = S.mid[None, :] + S.hl[None, :]*_th[:, None]; co = cheb_int(np.einsum('jk,kp->jp', _C, S.gm(T.ravel())[0].reshape(T.shape)))*S.hl[None, :]
        tot = co.sum(axis=0); co[0] += np.concatenate([[LD(0)], np.cumsum(tot)[:-1]]) - tot.sum(); S.G = co      # int_{u1}^{u} gm  (negative)
    def gm(S, u):
        z = S.y0 + u; w1 = u*(2*S.y0 + u)/S.y0**2; w = 1 + w1; b1 = pval(S.be1, w); b2 = pval(S.be2, w); r = pval(S.r, w); r1 = pval(S.r1, w); D = w1*w1*r
        g = z*b1/(S.y0**2*D); wz = 2*z/S.y0**2; dD = 2*w1*r + w1*w1*r1
        return g, g/z + z*wz/S.y0**2*(b2/D - b1*dD/D**2)
    def E0(S, u):
        k = np.clip(np.searchsorted(S.ub, u, side='right') - 1, 0, len(S.hl) - 1); ok = u >= S.ub[0]; uu = np.where(ok, u, S.ub[0])
        return np.where(ok, (S.y0 + uu)*np.exp(clen(S.G[:, k], (uu - S.mid[k])/S.hl[k])), 0)
    def log_derivs(S, u):
        """g=E0'/E0 and g'"""
        g, dg = S.gm(u); z = S.y0 + u; return g + 1/z, dg - 1/z**2

class Grid:
    """panels on [y0,1], nodes, and the basis  E_j=E0(z) T_j(v(z)),  zeta_j=D^{3/2}E_j=(1/sqrt pi) int_0^U (U-s)^{-1/2} E_j''(s) ds  (y=y0+U)"""
    def __init__(S, wt, vmap=0.15):
        S.wt = wt; S.y0 = wt.y0; S.u1 = wt.u1; S.b = LD(vmap); ub = [LD(0), wt.ub[0]]
        while ub[-1]*LD(1.35) < S.u1*LD(0.9): ub.append(ub[-1]*LD(1.35))
        last = ub[-1]; k = 3; ub += [last + (S.u1 - last)*LD(i)/k for i in range(1, k + 1)]
        S.ub = np.array(ub, LD); S.br = S.y0 + S.ub; S.br[-1] = LD(1); S.mid = (S.ub[1:] + S.ub[:-1])/2; S.hl = (S.ub[1:] - S.ub[:-1])/2
        S.U = S.mid[None, :] + S.hl[None, :]*_th[:, None]; S.T = S.y0 + S.U; S.cache = {}
    def vv(S, u): return 2*np.log1p(u/(S.b*S.u1))/np.log1p(1/S.b) - 1
    def uofv(S, v): return S.b*S.u1*np.expm1((v + 1)/2*np.log1p(1/S.b))
    def cheb(S, v, n):
        T = np.zeros((n, len(v)), LD); U = np.zeros((n, len(v)), LD); d1 = np.zeros((n, len(v)), LD); d2 = np.zeros((n, len(v)), LD); T[0] = 1
        if n > 1: T[1] = v; d1[1] = 1
        for j in range(2, n): T[j] = 2*v*T[j-1] - T[j-2]; d1[j] = 2*T[j-1] + 2*v*d1[j-1] - d1[j-2]; d2[j] = 4*d1[j-1] + 2*v*d2[j-1] - d2[j-2]
        return T, d1, d2
    def E(S, u, n, der=False):
        ok = u > S.wt.ub[0]; uu = np.where(ok, u, S.wt.ub[0]*LD(1.0001)); e0 = np.where(ok, S.wt.E0(uu), 0); v = np.clip(S.vv(uu), -1, 1); T, d1, d2 = S.cheb(v, n)
        if not der: return e0*T
        g, dg = S.wt.log_derivs(uu); L = np.log1p(1/S.b); v1 = 2/L/(S.b*S.u1 + uu); v2 = -v1/(S.b*S.u1 + uu)
        return e0*((g*g + dg)*T + 2*g*d1*v1 + d2*v1*v1 + d1*v2)
    def zeta_nodes(S, n):
        if n in S.cache: return S.cache[n]
        out = np.zeros((n,) + S.U.shape, LD); spi = 1/np.sqrt(ld(mp.pi))
        for ip in range(1, S.U.shape[1]):
            for ik in range(S.U.shape[0]):
                U = S.U[ik, ip]; ed = np.concatenate([S.ub[1:ip + 1], [U]])                          # s-panels; s=U(1-xi^2)
                xi = np.sqrt(np.maximum(1 - ed/U, 0)); lo, hi = xi[1:], xi[:-1]; h = (hi - lo)/2; md = (hi + lo)/2
                t = (md[:, None] + h[:, None]*GX[None, :]).ravel(); w = (h[:, None]*GW[None, :]).ravel()
                out[:, ik, ip] = 2*np.sqrt(U)*spi*(S.E(U*(1 - t*t), n, True)@w)
        S.cache[n] = out; return out

def cheb_der(c):          # derivative coefficients on [-1,1], axis 0
    n = c.shape[0]; d = np.zeros((n + 1,) + c.shape[1:], LD)
    for j in range(n - 1, 0, -1): d[j - 1] = (d[j + 1] if j + 1 < n else 0) + 2*j*c[j]
    d[0] = d[0]/2; return d[:n]

class Body:
    """K2: p2(+-y)^2=p1(+-y)^2 +- zeta(y) on y0<=y<=1, zeta=sum coef_j zeta_j (piecewise Chebyshev on the panels of the grid); coef=None: K1"""
    def __init__(S, H1, gr=None, coef=None):
        S.H1 = np.asarray(H1, LD); S.D1 = pder(S.H1); S.D2 = pder(S.D1); S.gr = gr; S.coef = coef; S.y0 = None
        if gr is None: return
        S.y0 = gr.y0
        if coef is None: return
        Z = np.tensordot(np.asarray(coef, LD), gr.zeta_nodes(len(coef)), axes=(0, 0)); S.Z = _C@Z; S.dZ = cheb_der(S.Z)/gr.hl[None, :]; S.J = {}
        for sg in (1, -1):
            p1 = S.base(sg*gr.T.ravel())[1].reshape(Z.shape); f = sg*Z/(np.sqrt(p1*p1 + sg*Z) + p1)/gr.T**2
            co = cheb_int(_C@f)*gr.hl[None, :]; tot = co.sum(axis=0); co[0] += np.concatenate([[LD(0)], np.cumsum(tot)[:-1]]); S.J[sg] = co
    def loc(S, a):
        k = np.clip(np.searchsorted(S.gr.br, a, side='right') - 1, 0, len(S.gr.hl) - 1); return k, np.clip((a - S.gr.y0 - S.gr.mid[k])/S.gr.hl[k], -1, 1)
    def base(S, y):
        H = pval(S.H1, y); h1 = pval(S.D1, y); h2 = pval(S.D2, y); return H, H - y*h1, h2
    def pqX(S, y):
        H, p, h2 = S.base(y); q = p + (1 - y*y)*h2; X = y*H + (1 - y*y)*pval(S.D1, y)
        if S.coef is None: return p, q, X
        for sg in (1, -1):
            i = sg*y > S.y0
            if not i.any(): continue
            a = np.minimum(sg*y[i], LD(1)); k, t = S.loc(a); z = clen(S.Z[:, k], t); dz = clen(S.dZ[:, k], t); J = clen(S.J[sg][:, k], t)
            p1 = p[i]; p2 = p1 + sg*z/(np.sqrt(p1*p1 + sg*z) + p1); H2 = H[i] - a*J             # H2(+-y)=H1(+-y)-y int dp(+-t)/t^2
            dp1 = -y[i]*h2[i]; dp2 = (2*p1*dp1 + dz)/(2*p2)
            p[i] = p2; q[i] = p2 - (1 - a*a)*dp2/y[i]; X[i] = (H2 - (1 - a*a)*p2)/y[i]
        return p, q, X
    def N(S, x, tau, y):
        p, q, X = S.pqX(y); return x*(1 - y*y)*p*p - (1 - x)*(tau - X)**2
    def ends(S, x, tau):
        r = []
        for sg in (1, -1):
            if x == 1: r.append(LD(1)); continue
            t = np.sqrt(x)
            for it in range(60):                                   # Newton; dN/dy=-2xypq+2(1-x)(tau-X)q
                y = np.array([sg*min(t, LD(1))], LD); p, q, X = [v[0] for v in S.pqX(y)]; y = y[0]
                f = x*(1 - y*y)*p*p - (1 - x)*(tau - X)**2; d = -2*x*y*p*q + 2*(1 - x)*(tau - X)*q; e = -f/(sg*d); t = sg*y + e
                if abs(e) < LD('3e-19') or it > 12 and abs(e) < LD('2e-18'): break
            r.append(min(t, LD(1)))
        return r[1], r[0]
    def nodes(S, x, tau):
        ym, yp = S.ends(x, tau); c = (yp - ym)/2; h = (yp + ym)/2
        pts = [-h + c, h + c]
        if S.y0 is not None:
            g = [t for t in S.gr.br if t < yp]; g2 = [-t for t in S.gr.br if t < ym]; pts += g + g2
        pts = np.unique(np.array(pts, LD)); ph = np.arcsin(np.clip((pts - c)/h, -1, 1)); ph[0] = -np.arcsin(LD(1)); ph[-1] = np.arcsin(LD(1))
        # split long panels
        q = [ph[0]]
        for a, b in zip(ph[:-1], ph[1:]):
            k = max(1, int(np.ceil(float((b - a)/0.45)))); q += [a + (b - a)*LD(i)/k for i in range(1, k + 1)]
        ph = np.array(q, LD); hl = (ph[1:] - ph[:-1])/2; md = (ph[1:] + ph[:-1])/2
        t = (md[:, None] + hl[:, None]*GX[None, :]).ravel(); w = (hl[:, None]*GW[None, :]).ravel()
        y = c + h*np.sin(t); cs = h*np.cos(t); return y, w, cs
    def AD(S, x, tau):
        """A(x,tau) and D(x,tau)=int N^{-1/2}(tau-X) q dy"""
        y, w, cs = S.nodes(x, tau); p, q, X = S.pqX(y); R = np.sqrt((x*(1 - y*y)*p*p - (1 - x)*(tau - X)**2)/cs**2)
        return 2/x*np.sum(w*R*cs*cs*q), np.sum(w*(tau - X)*q/R)
    def tau(S, x, t0=None):
        a = LD(0) if t0 is None else t0; b = a + LD('1e-3'); fa, fb = S.AD(x, a)[1], S.AD(x, b)[1]
        for _ in range(30):
            c = b - fb*(b - a)/(fb - fa); a, fa = b, fb; b = c; fb = S.AD(x, b)[1]
            if abs(b - a) < LD('1e-13') or fb == fa: break
        return b
    def M(S, x, t0=None):
        if x == 1: return S.AD(x, LD(0))[0], LD(0)
        t = S.tau(x, t0); return S.AD(x, t)[0], t
    def lin(S, x, tau, n):
        """derivative of M at this body in the directions zeta -> W T_j (Lemma 1.5): 2 int N^{-1/2} p q G_j dy, separately for y>0 and y<0"""
        y, w, cs = S.nodes(x, tau); p, q, X = S.pqX(y); R = np.sqrt((x*(1 - y*y)*p*p - (1 - x)*(tau - X)**2)/cs**2); g = 2*w*p*q/R
        out = np.zeros((2, n), LD); gr = S.gr
        for i, sg in enumerate((1, -1)):
            if (sg, n) not in S.__dict__.setdefault('_G', {}):
                Zn = gr.zeta_nodes(n); pp = S.pqX(sg*gr.T.ravel())[0].reshape(gr.T.shape); f = Zn/(2*pp*gr.T**2)
                co = cheb_int(np.einsum('jk,nkp->jnp', _C, f))*gr.hl[None, None, :]; tot = co.sum(axis=0)
                co[0] += np.concatenate([np.zeros((n, 1), LD), np.cumsum(tot, axis=1)[:, :-1]], axis=1); S._G[(sg, n)] = co
            co = S._G[(sg, n)]; j = sg*y > S.y0
            if not j.any(): continue
            a = np.minimum(sg*y[j], LD(1)); k, t = S.loc(a); b1 = np.zeros((n, len(a)), LD); b2 = np.zeros((n, len(a)), LD)
            for m in range(co.shape[0] - 1, 0, -1): b1, b2 = 2*t*b1 - b2 + co[m][:, k], b1
            I = t*b1 - b2 + co[0][:, k]; out[i] = -sg*(I*a)@g[j]
        return out
