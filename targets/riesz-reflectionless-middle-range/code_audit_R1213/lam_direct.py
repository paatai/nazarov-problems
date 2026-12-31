# Curated by Paata Ivanisvili
# (A) lam, G, H directly from the definitions: the quadratic form (4.3) of NR1 (F_c=0) in the variables (grad W in R^4, W, c), first order jets in (y1,y2,y3,t), high precision;
#     for certificates with a mode: plus c times the multiplier identity (2.2) and the null Lagrangian of F-(1/2)grad g, with Delta_a g from second differences.
#     lam = Schur complement of the full 5x5 block; no formula of NR3/NR4 for a, b, t, lam is used.
# (B) vectorized evaluation with own reduced formulas in bipolar coordinates and the integral E(s).
import sys, random
from mpmath import mp, mpf, sqrt, exp, log, cos, sin, matrix, lu_solve
from fractions import Fraction as Fr
mp.dps = 90
class Cert:
    def __init__(C, fn):
        L = open(fn).read().strip().split('\n'); w = [int(x) for x in L[1].split()]; DU = 10**5 if w[0] > 10**5 else 10**4; C.sref, C.s1, C.e = [Fr(x, DU) for x in w]; a = [int(x) for x in L[2].split()]; C.sm, C.hm = Fr(a[0], 10**6), Fr(a[1], 10**6)
        C.T = [(q[0], int(q[1]), Fr(int(q[2]), DU), Fr(int(q[3]), DU), Fr(int(q[4]), DU), int(q[5]), Fr(int(q[6]), 10**9), Fr(int(q[7]), 10**9)) for q in (l.split() for l in L[3:])]; C.mode = any(t[0] in 'GF' for t in C.T); assert len(C.T) == a[2]
    def at(C, s):                                  # exponents and coefficients at the exact number s
        d = s-C.sref; tau = (s-C.sm)/C.hm; return [(t[0], t[1], t[2]-d, t[3]-d, t[4]+2*d, t[5], t[6]+t[7]*tau) for t in C.T]
Q = lambda x: mpf(x.numerator)/x.denominator
class J:
    __slots__ = ('v', 'g')
    def __init__(self, v, g=None): self.v = mpf(v); self.g = g if g is not None else [mpf(0)]*4
    def __add__(a, b): b = b if isinstance(b, J) else J(b); return J(a.v+b.v, [x+y for x, y in zip(a.g, b.g)])
    __radd__ = __add__
    def __neg__(a): return J(-a.v, [-x for x in a.g])
    def __sub__(a, b): return a+(-b if isinstance(b, J) else J(-b))
    def __rsub__(a, b): return (-a)+b
    def __mul__(a, b): b = b if isinstance(b, J) else J(b); return J(a.v*b.v, [a.v*y+b.v*x for x, y in zip(a.g, b.g)])
    __rmul__ = __mul__
    def pw(a, q): c = a.v**(q-1); return J(c*a.v, [q*c*x for x in a.g])
dot = lambda x, y: sum(p*q for p, q in zip(x, y))
sq = lambda X: X[0]*X[0]+X[1]*X[1]+X[2]*X[2]+X[3]*X[3]
def direct(C, s, p):                               # returns H, G, lam at the point p of R^3 x (0,oo)
    s = Fr(s); T = [(t[0], t[1], Q(t[2]), Q(t[3]), Q(t[4]), t[5], Q(t[6])) for t in C.at(s)]; s, s1, e = Q(s), Q(C.s1), Q(C.e); N = s1+1; n0 = 1-(s1-s)/2; a0 = s1-3
    y = [J(p[i], [mpf(int(i == n)) for n in range(4)]) for i in range(4)]; P = [y[0]-1, y[1], y[2], y[3]]; rho2, R2 = sq(P), sq(y)
    fun = lambda t, r2, q2: t[6]*r2.pw(t[2]/2)*q2.pw(t[3]/2)*((1+q2)*mpf(.5)).pw(t[4]/2)*(((q2-1).pw(t[5]) if t[5] > 1 else (q2-1)) if t[5] else 1)
    tot = lambda ty, r2, q2: sum((fun(t, r2, q2) for t in T if t[0] == ty), J(0))
    H = tot('H', rho2, R2); inv = [q*R2.pw(-1) for q in y]; iP = [inv[0]-1, inv[1], inv[2], inv[3]]; ir2, iR2 = sq(iP), sq(inv)
    h0 = R2.pw((e-s-1)/2)*(n0*ir2.pw(-(s+1)/2)+tot('H', ir2, iR2)); q = h0-n0*rho2.pw(-(s+1)/2); rho = sqrt(rho2.v)
    chi = (1+rho2).pw(mpf(-.5)); Ph = [u.v/rho for u in P]; kchi = dot(Ph, chi.g)+n0*(1-chi.v)/rho
    def field(ty):
        X = [J(0)]*4
        for t in T:
            if t[0] == ty: f = fun(t, rho2, R2); X = [u+v*f for u, v in zip(X, P if t[1] == 1 else y)]
        return [u.v for u in X], sum(X[i].g[i] for i in range(4))+a0*X[3].v/p[3]
    FA, dA = field('A'); FB, dB = field('B')
    def form(gW, W, c):
        gU = [gW[i]+c*chi.g[i] for i in range(4)]; DW = dot(gW, Ph)-n0*W/rho
        return ((s+1)*rho**(-s-1)*(DW+c*kchi)**2+H.v*dot(gU, gU)+(W+c*chi.v)*dot(H.g, gU)-c*dot(q.g, gU)+2*W*dot(FA, gW)+dA*W*W+2*c*dot(FB, gW)+2*dB*W*c)
    if C.mode:
        j1 = (s1-2)/2; n1 = (s1-2)/(s1+2)
        def g_at(pt):                              # g = r^2 ghat, r^2 = y2^2+y3^2+t^2
            yy = [J(pt[i], [mpf(int(i == n)) for n in range(4)]) for i in range(4)]; PP = [yy[0]-1, yy[1], yy[2], yy[3]]; return (yy[1]*yy[1]+yy[2]*yy[2]+yy[3]*yy[3])*tot('G', sq(PP), sq(yy))
        g = g_at(p); h = mpf(10)**-25*min(rho, sqrt(R2.v), p[3]); lap = a0/p[3]*g.g[3]
        for i in range(4):
            a, b = list(p), list(p); a[i] = p[i]+h; b[i] = p[i]-h; lap += (g_at(a).g[i]-g_at(b).g[i])/(2*h)
        FF, dF = field('F'); rr = p[1]**2+p[2]**2+p[3]**2; f0 = form; form = lambda gW, W, c: f0(gW, W, c)+c*j1*(dot(g.g, gW)+c*dot(g.g, chi.g))
        def form1(gW, W, c):                       # mode 1: A grad.grad + 2W a.grad+alpha W^2 + lam_1 H/r^2 W^2 + c[grad g.grad W+2s' g W/r^2] + 2c div_a((F-grad g/2) W)
            return f0(gW, W, 0)+2*s1*H.v/rr*W*W+c*(dot(g.g, gW)+2*s1*g.v/rr*W)+2*c*(dot(FF, gW)-dot(g.g, gW)/2+(dF-lap/2)*W)
    def schur(fm):
        E = [[mpf(int(i == n)) for n in range(6)] for i in range(6)]; ev = lambda v: fm(v[:4], v[4], v[5]); d = [ev(E[i]) for i in range(6)]; M = matrix(6, 6)
        for i in range(6):
            for n in range(i, 6): M[i, n] = M[n, i] = d[i] if i == n else (ev([u+v for u, v in zip(E[i], E[n])])-d[i]-d[n])/2
        A = M[:4, :4]; aa = M[:4, 4]; x = lu_solve(A, aa); G = M[4, 4]-(aa.T*x)[0]; K = M[:5, :5]; bb = M[:5, 5]; return G, M[5, 5]-(bb.T*lu_solve(K, bb))[0]
    G, lam = schur(form)
    if C.mode: G1, l1 = schur(form1); lam += n1*l1
    return H.v, G, lam
# ---------------------------------------------------------------- (B)
import numpy as np
LD = np.longdouble
class Vec:
    def __init__(V, C, s):
        V.s, V.s1, V.e = [LD(Q(Fr(x)).__str__()) if False else LD(mp.nstr(Q(Fr(x)), 25)) for x in (s, C.s1, C.e)]; V.T = [(t[0], t[1])+tuple(LD(mp.nstr(Q(u), 25)) for u in t[2:5])+(t[5], LD(mp.nstr(Q(t[6]), 25))) for t in C.at(Fr(s))]; V.mode = C.mode
    def lam(V, lr, lR, W, cV, sV, lb):             # log rho, log |p|, |p|^2-1, cos and sin of the angle between P and p, log b ; returns H, G, lam
        s, s1, e = V.s, V.s1, V.e; N = s1+1; n0 = 1-(s1-s)/2; nu = s+1; r, R = np.exp(lr), np.exp(lR); R2 = R*R; lG = np.log((1+R2)/2); O = np.zeros_like(lr); q = R2/(1+R2)
        def ev(l, j, g, k, c): f0 = c*np.exp(l*lr+j*lR+g/2*lG); f = f0*W**k; return f, l*f, (j+g*q)*f+(2*k*R2*f0*W**(k-1) if k else 0)
        def grad(L, Jt): return L/r+cV*Jt/R, sV*Jt/R
        H = [O, O, O]; H0 = [O, O, O]; X = {k: [O, O, O] for k in 'ABF'}
        for ty, c, l, j, g, k, co in V.T:
            if ty == 'G': continue
            f, L, Jt = ev(l, j, g, k, co)
            if ty == 'H': H = [a+b for a, b in zip(H, (f, L, Jt))]; H0 = [a+b for a, b in zip(H0, ev(l, e-s-1-l-j-g, g, 0, co))]; continue
            v = (r*f, O, N*f+L+cV*r/R*Jt) if c == 1 else (R*cV*f, R*sV*f, N*f+Jt+cV*R/r*L); X[ty] = [a+b for a, b in zip(X[ty], v)]
        E = nu*np.exp(-nu*lr); Hv = H[0]; H1, H2 = grad(H[1], H[2]); q1, q2 = grad(H0[1], H0[2]); em = np.expm1(e*lR); re = np.exp(-nu*lr); a1, a2 = grad(-nu*em*re, e*np.exp(e*lR)*re); q1 = q1+n0*a1; q2 = q2+n0*a2
        w = np.sqrt(1+r*r); chi = 1/w; cr = -r*chi**3; k = r*(n0/(w*(1+w))-chi**3); A1, A2, dA = X['A']; B1, B2, dB = X['B']; m = n0/r
        M11 = E+Hv; M22 = Hv; M13 = Hv*m+H1/2+A1; M23 = H2/2+A2; M33 = Hv*m*m+(H1+2*A1)*m+dA; b1 = Hv*cr+chi*H1/2-q1/2+B1; M24 = chi*H2/2-q2/2+B2; g0 = Hv*cr*cr+(chi*H1-q1)*cr
        if V.mode:
            j1 = (s1-2)/2; b = np.exp(lb); b_2 = b*b; g = O; gr = O; gR = O; ll = O; a = (R2-r*r+1)/2
            for ty, c, l, j, gg, kk, co in V.T:
                if ty != 'G': continue
                f = co*np.exp(l*lr+j*lR+gg/2*lG); u = j+gg*q; g = g+f; gr = gr+l*f; gR = gR+u*f; ll = ll+f*(l*(l+N-2)/(r*r)+(u*(u+N-2)+2*gg*q/(1+R2))/R2+2*cV*l*u/(r*R))
            x1, x2 = grad(gr, gR); e1, e2 = 2*((1-a)*R*cV+a*r)*g, 2*(1-a)*R*sV*g; g1, g2 = b_2*x1+e1, b_2*x2+e2; b1 = b1+j1*g1/2; M24 = M24+j1*g2/2; g0 = g0+j1*g1*cr
        M14 = E*k+b1; M34 = m*b1+H1*cr/2+dB; M44 = E*k*k+g0; G = M33-M23*M23/M22-M13*M13/M11
        lam = Hv/M11*E*k*k-2*E*k*b1/M11-b1*b1/M11+g0-M24*M24/M22; t = M34-M23*M24/M22-M13*M14/M11; lam = lam-t*t/G
        if V.mode:
            F1, F2, dF = X['F']; be = dF-b_2/2*(ll+4*(gr/(r*r)+gR/R2)); t1 = m*F1+be-M23*F2/M22-M13*F1/M11; n1 = (s1-2)/(s1+2); lam = lam-n1*(F2*F2/M22+F1*F1/M11+t1*t1*b_2/(b_2*G+2*s1*Hv))
        return Hv, G, lam
def chart(ch, u, y):                               # own bipolar charts. ch 0: X=-u>=0 (x-side), 1: 0-side, angle Y=y ; 2,3: the same with V=pi-Y=y ; 4,5: infinity, X=+-k, V=k y ; 6: V=k, X=k y ; k=exp(u). returns data and log of the density of b^{s'-1}da db (without the factor y^{s'-1} in 0..5) as a function of s'
    pi = LD(mp.nstr(mp.pi, 25))
    if ch < 4:
        z = np.exp(u); c = np.cos(y)*(1 if ch < 2 else -1); sn = np.sin(y); h = z*(2*c+z); lS = np.log1p(h); S = 1+h; near, far = u-lS/2, -lS/2; lb = u+np.log(sn)-lS
        lr, lR = (near, far) if ch in (0, 2) else (far, near); W = -h/S if ch in (0, 2) else z*z/S-1; return lr, lR, W, -c, sn, lb, lambda s1: (s1+1)*(u-lS)+(s1-1)*np.log(sn/y)
    k = np.exp(u); X, V = (k, k*y) if ch == 4 else (-k, k*y) if ch == 5 else (k*y, k); D = 4*(np.sinh(X/2)**2+np.sin(V/2)**2); lD = np.log(D); lr, lR = -X/2-lD/2, X/2-lD/2      # rho^2 = e^{-X}/D, |p|^2 = e^X/D
    return lr, lR, np.exp(2*lR)-1, np.cos(V), np.sin(V), np.log(np.sin(V))-lD, lambda s1: (s1-1)*np.log(np.sin(V)/(y if ch < 6 else 1))-(s1+1)*lD+2*u
def E(C, s, nx=12, h=0.5, UX=70, UI=230, parts=False, sign=False):
    V = Vec(C, s); s1 = V.s1; gx, gw = np.polynomial.legendre.leggauss(nx); gx, gw = gx.astype(LD), gw.astype(LD); from scipy.special import roots_jacobi; jx, jw = roots_jacobi(nx, 0, float(s1)-1); jx, jw = jx.astype(LD), jw.astype(LD); pi = LD(mp.nstr(mp.pi, 25)); X2 = pi*3/8; res = {}; mn = [LD(9e99)]*2; neg = LD(0)
    def add(ch, u0, u1, y0, y1):
        nonlocal neg
        if ch != 6 and y0 == 0: yy = y1/2*(1+jx); wy = jw*(y1/2)**s1
        else: yy = (y0+y1)/2+(y1-y0)/2*gx; wy = gw*(y1-y0)/2*(yy**(s1-1) if ch != 6 else 1)
        uu = (u0+u1)/2+(u1-u0)/2*gx; A, B = np.meshgrid(uu, yy, indexing='ij'); d = chart(ch, A, B); H, G, lam = V.lam(*d[:6]); I = lam*np.exp(d[6](s1)); w = np.outer(gw*(u1-u0)/2, wy); mn[0] = min(mn[0], H.min()*1); mn[1] = min(mn[1], G.min()); res[ch] = res.get(ch, 0)+(I*w).sum(); neg += (np.abs(I)*w).sum()
    def cells(ch, a, b, y0, y1, ny, first):       # u from b down to a with growing cells
        u = b; hh = first
        while u > a:
            v = max(a, u-hh); [add(ch, v, u, y0+(y1-y0)*i/ny, y0+(y1-y0)*(i+1)/ny) for i in range(ny)]; hh = hh if u > -8 else min(hh*1.3, 12); u = v
    for ch in (0, 1): cells(ch, -LD(UX), LD(0), LD(0), pi/2, 6, LD(h))
    for ch in (2, 3): cells(ch, -LD(UX), -X2, LD(0), pi/2, 6, LD(h)); cells(ch, -X2, LD(0), X2, pi/2, 2, LD(h))
    for ch, y0, ny in ((4, 0, 4), (5, 0, 4), (6, -1, 8)): cells(ch, -LD(UI), np.log(X2), LD(y0), LD(1), ny, LD(h))
    t = sum(res.values()); return (float(t), {k: float(v) for k, v in res.items()}, float(neg)) if parts else float(t)
if __name__ == '__main__':
    C = Cert(sys.argv[1]); random.seed(3); n = int(sys.argv[2]); worst = [0]*3
    for i in range(n):                             # comparison of (A) and (B)
        ch = i % 7; s = Fr([C.sm-C.hm, C.sm, C.sm+C.hm, C.sm+C.hm*Fr(random.uniform(-1, 1))][i % 4]); u = LD(random.choice([random.uniform(-3, 0), random.uniform(-25, -3)])); y = LD(random.uniform(.01, 1.55) if ch < 4 else random.uniform(.01, 1) if ch < 6 else random.uniform(-1, 1))
        if ch >= 2 and ch < 4 and u > -1.18: u = LD(-1.18)-abs(u)
        d = chart(ch, np.array([u]), np.array([y])); hb = Vec(C, s).lam(*d[:6]); 
        uu, yy = mpf(repr(float(u))) if False else mp.mpf(np.format_float_positional(u, 30, unique=False)), mp.mpf(np.format_float_positional(y, 30, unique=False))
        if ch < 4: XY = mp.mpc(-uu if ch in (0, 2) else uu, yy if ch < 2 else mp.pi-yy)
        else: k = exp(uu); XY = mp.mpc(k, mp.pi-k*yy) if ch == 4 else mp.mpc(-k, mp.pi-k*yy) if ch == 5 else mp.mpc(k*yy, mp.pi-k)
        zt = mp.exp(XY); pp = zt/(1+zt); th, ph = random.uniform(.3, 1.2), random.uniform(0, 6.28); w3 = [sin(mpf(th))*cos(mpf(ph)), sin(mpf(th))*sin(mpf(ph)), cos(mpf(th))]; ha = direct(C, s, [pp.real]+[pp.imag*q for q in w3])
        for q in range(3): worst[q] = max(worst[q], abs(mpf(np.format_float_scientific(hb[q][0], 25))/ha[q]-1))
    print(sys.argv[1], ': (A) against (B) at', n, 'points, largest relative difference of H, G, lam:', [mp.nstr(q, 3) for q in worst])
    for s in (C.sm-C.hm, C.sm, C.sm+C.hm):
        a = E(C, s, parts=True); b = E(C, s, nx=16, h=0.35); print('s=%.5f  E=%.8f (finer rule %.8f), int|lam| %.4f, parts by chart %s' % (float(s), a[0], b, a[2], ' '.join('%.5f' % v for v in a[1].values())), flush=True)
