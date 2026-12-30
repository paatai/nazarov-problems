# Curated by Paata Ivanisvili
# Rigorous verification (ball arithmetic) of the pointwise matrix inequality of n055_S3_blind_reconstruction.md, Part C.
# Taylor arithmetic in two variables with ball coefficients; on each box the matrix is affine + remainder, tested at the corners.
import sys, time, numpy as np
from math import comb
from flint import arb, ctx
ctx.prec = 64
import certificate as ce
A = arb
q, p, k = A(ce.q), A(ce.p), A(ce.k); pm = p-1; e1 = q-p; e2 = e1+1
G = [[A(x) for x in r] for r in ce.G]; R = [[A(x) for x in r] for r in ce.R]; C = [[A(x) for x in r] for r in ce.C]; S = [[A(x) for x in r] for r in ce.S]
zero = A(0)
def ball(lo, hi): return (A(lo)+A(hi))/2 + A(0, 1)*((A(hi)-A(lo))/2)
class IS:                                       # downward closed index set with multiplication table
    def __init__(s, L):
        s.L = sorted(L, key=lambda t: (t[0]+t[1], t)); s.n = len(s.L); pos = {t: i for i, t in enumerate(s.L)}; s.pos = pos; s.deg = max(a+b for a, b in s.L)
        s.tab = [[(pos[(i, j)], pos[(a-i, b-j)]) for i in range(a+1) for j in range(b+1)] for a, b in s.L]
class T:                                        # truncated Taylor polynomial
    __slots__ = ('I', 'a')
    def __init__(s, I, a): s.I = I; s.a = a
    def __add__(s, o):
        if isinstance(o, T): return T(s.I, [x+y for x, y in zip(s.a, o.a)])
        return T(s.I, [s.a[0]+o]+s.a[1:])
    __radd__ = __add__
    def __neg__(s): return T(s.I, [-x for x in s.a])
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if isinstance(o, T):
            a, b = s.a, o.a; out = []
            for l in s.I.tab:
                t = zero
                for i, j in l: t += a[i]*b[j]
                out.append(t)
            return T(s.I, out)
        return T(s.I, [x*o for x in s.a])
    __rmul__ = __mul__
    def pw(s, e):                                # s^e, s.a[0] > 0, real exponent e (ball)
        f0 = s.a[0]
        if not f0 > 0: raise ArithmeticError('ball contains 0')
        g = T(s.I, [zero]+s.a[1:]); res = T(s.I, [f0**e]+[zero]*(s.I.n-1)); gk = None; co = A(1)
        for m in range(1, s.I.deg+1):
            gk = g if gk is None else gk*g; co = co*(e-(m-1))/m; res = res+gk*(co*f0**(e-m))
        return res
def var(I, x, i): return T(I, [x]+[A(1) if t == ((1, 0), (0, 1))[i] else zero for t in I.L[1:]])
def trig(I, h):                                  # cos, sin of the second variable
    s, c = h.sin(), h.cos(); dc = [c, -s, -c/2, s/6]; ds = [s, c, -s/2, -c/6]
    return T(I, [dc[t[1]] if t[0] == 0 else zero for t in I.L]), T(I, [ds[t[1]] if t[0] == 0 else zero for t in I.L])
def horner(co, x, y):                            # sum co[i][j] x^i y^j
    r = None
    for row in reversed(co):
        t = None
        for a in reversed(row): t = a if t is None else t*y+a
        r = t if r is None else r*x+t
    return r
def scaled_entries(s, t, c, sn, W, U, V, N, M, snM):
    """tau*(uu, u omega, u e, omega omega, omega e, e e).  s=sigma, t=tau=1/(1+r), W=tau(r+c).
    U=(o,S1,S2,S1/N,S2/N); V=(o,S1,S2,W^2 S1/N,W^2 S2/N); N=(o sin, tau W sin S1/N, tau W sin S2/N); M=(o,S1,S2)."""
    o, S1, S2, N1, N2 = U; sW = s*W; ss = s*s; W2 = W*W; c2 = 1-c*c; com = t*t*c2-3*c*t*W
    f0 = horner(R, s, c); fD = horner([[a*(i+1) for a in r] for i, r in enumerate(R)], s, c); hh = horner(C, s, c); hc = horner([[a*j for j, a in enumerate(r)][1:] for r in C], s, c)
    P = -((t*(o+S1))*(p*(p-2)) - (t*(ss*N1))*(e1*(2-e1)) + (t*(sW*N1))*(2*p*e1) + (s*((o+S2)*(pm*(pm-2)) - (ss*N2)*(e2*(2-e2)) + (sW*N2)*(2*pm*e2)))*k)*(A(1)/4)
    D = t*((o+S1)*(2-p) - (sW*N1)*e1)*(p/2) + s*((o+S2)*(3-p) - (sW*N2)*e2)*(k*pm/2) + (o*t*s)*(f0*(2-p) + t*fD + c2*hc - 3*c*hh)
    sp = s; F = t*(V[0]+V[1])*(p/2) + s*(V[0]+V[2])*(k*pm/2) + V[0]*(t*s)*f0; H = (t*s)*hh*N[0]
    for i in range(len(S)):
        b1 = (i+1)*t+(2-p); b2 = b1+s; a0, a1, a2, a3 = S[i]
        D = D + sp*(t*((b1*S1-(sW*N1)*e1)*a0 + (b1*W2+sW*(-e1)+com)*N1*a1) + (b2*S2-(sW*N2)*e2)*a2 + (b2*W2+sW*(-e2)+com)*N2*a3)
        F = F + sp*(t*(V[1]*a0+V[3]*a1) + V[2]*a2 + V[4]*a3); H = H + sp*(t*N[1]*a1+N[2]*a3); sp = sp*s
    o, S1, S2 = M; g0 = horner(G, s, c); gD = horner([[a*(i+1) for a in r] for i, r in enumerate(G)], s, c); gc = horner([[a*j for j, a in enumerate(r)][1:] for r in G], s, c)
    g = t*(2/(p-2)) + s*(k/(p-3)) + t*s*g0; Dg = s*(k/(p-3)) + t*t*s*gD; h = t*(o+S1)*A(0.5) + s*(o+S2)*(k/2)
    return [P-D, -F, -H, (g*(1+p/2)-Dg*A(0.5))*o+h, (snM*t*s*gc*o)*A(-0.5), (g*(1-p/2)+Dg*A(0.5))*o+h]
IDX = ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
def posdef(m):                                   # m: 6 balls, positive definiteness of the symmetric 3x3 matrix
    a, b, c, d, e, f = m
    if not a > 0: return False
    d1 = d-b*b/a; e1_ = e-b*c/a; f1 = f-c*c/a
    if not d1 > 0: return False
    return bool(f1-e1_*e1_/d1 > 0)
def congr(m, t):                                 # t^T m t
    Q = [[None]*3 for _ in range(3)]
    for v, (i, j) in zip(m, IDX): Q[i][j] = Q[j][i] = v
    X = [[sum((Q[i][l]*t[l][j] for l in range(3)), zero) for j in range(3)] for i in range(3)]
    return [sum((t[l][i]*X[l][j] for l in range(3)), zero) for i, j in IDX]
I0 = IS([(0, 0)]); I1 = IS([(0, 0), (1, 0), (0, 1)]); I2 = IS([(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)])
def test(fun, b):                                # fun(I,x,y) -> 6 Taylor polynomials; b=(x0,x1,y0,y1) floats
    x0, x1, y0, y1 = b; xc, yc = (x0+x1)/2, (y0+y1)/2; wx = max((A(x1)-A(xc)).abs_upper(), (A(xc)-A(x0)).abs_upper()); wy = max((A(y1)-A(yc)).abs_upper(), (A(yc)-A(y0)).abs_upper())
    try: cen = fun(I1, A(xc), A(yc)); box = fun(I2, ball(x0, x1), ball(y0, y1))
    except ArithmeticError: return False         # box touches y=0: subdivide
    m = np.zeros((3, 3))
    for u, (i, j) in zip(cen, IDX): m[i, j] = m[j, i] = float(u.a[0].mid())
    w, v = np.linalg.eigh(m)
    if w[0] <= 0: return False
    tt = [[A(float(x)) for x in r] for r in v/np.sqrt(w)]
    px, py = I1.pos[(1, 0)], I1.pos[(0, 1)]; a, b_, d = I2.pos[(2, 0)], I2.pos[(1, 1)], I2.pos[(0, 2)]
    c0 = congr([u.a[0] for u in cen], tt); cx = congr([u.a[px]*wx for u in cen], tt); cy = congr([u.a[py]*wy for u in cen], tt)
    sq = ball(0, 1); sy = ball(-1, 1); re = congr([u.a[a]*wx*wx*sq+u.a[b_]*wx*wy*sy+u.a[d]*wy*wy*sq for u in box], tt)
    return all(posdef([c0[i]+sx*cx[i]+sg*cy[i]+re[i] for i in range(6)]) for sx in (1, -1) for sg in (1, -1))
def polar(I, sig, th):                           # variables sigma, theta
    s = var(I, sig, 0); t = 1-s; c, sn = trig(I, th); iN = (1-2*(s*t)*(1-c)); W = s+c*t; t2 = t*t; X = t2*iN.pw(A(-1)); S1 = X.pw(e1/2); S2 = X.pw(e2/2); Ni = iN.pw(A(-1)); N1, N2 = S1*Ni, S2*Ni
    o = T(I, [A(1)]+[zero]*(I.n-1)); W2 = W*W; y = t*W*sn
    return scaled_entries(s, t, c, sn, W, (o, S1, S2, N1, N2), (o, S1, S2, W2*N1, W2*N2), (sn, y*N1, y*N2), (o, S1, S2), sn)
def near0(I, s_, al):                            # variables s=|y|, alpha = angle of y with e_1
    s = var(I, s_, 0); ca, sa = trig(I, al); r = (1-2*(s*ca)+s*s).pw(A(0.5)); ir = r.pw(A(-1)); t = (1+r).pw(A(-1)); sg = r*t; c = (s*ca-1)*ir; sn = s*sa*ir; W = t*s*(s-ca)*ir
    S1 = s.pw(-e1); S2 = s.pw(-e2); Ni = (t*t*s*s).pw(A(-1)); N1, N2 = S1*Ni, S2*Ni; o = T(I, [A(1)]+[zero]*(I.n-1)); W2 = W*W; y = t*W*sn
    return scaled_entries(sg, t, c, sn, W, (o, S1, S2, N1, N2), (o, S1, S2, W2*N1, W2*N2), (sn, y*N1, y*N2), (o, S1, S2), sn)
def polar_inf(I, tau, th, E=None):               # variables tau=1/(1+r), theta; E (if given) replaces tau^e1 by a constant ball
    t = var(I, tau, 0); s = 1-t; c, sn = trig(I, th); iN = (1-2*(s*t)*(1-c)); W = s+c*t; Ni = iN.pw(A(-1)); W2 = W*W; y = t*W*sn
    if E is None: S1, S2 = t.pw(e1)*iN.pw(-e1/2), t.pw(e2)*iN.pw(-e2/2)
    else: S1, S2 = iN.pw(-e1/2)*E, t*iN.pw(-e2/2)*E
    N1, N2 = S1*Ni, S2*Ni; o = T(I, [A(1)]+[zero]*(I.n-1))
    return scaled_entries(s, t, c, sn, W, (o, S1, S2, N1, N2), (o, S1, S2, W2*N1, W2*N2), (sn, y*N1, y*N2), (o, S1, S2), sn)
S1MAX = 0.15
def indisc(b, inf=False):                        # True only if the box (sigma or tau, theta) lies in the disc |y| <= S1MAX
    s, th = ball(b[0], b[1]), ball(b[2], b[3]); t = s if inf else 1-s; N = 1-2*s*(1-s)*(1-th.cos()); return bool(N/t**2 < A(S1MAX)**2)
def geo(lo, hi, ratio): n = int(np.ceil(np.log(hi/lo)/np.log(ratio))); g = [float(x) for x in np.geomspace(lo, hi, n+1)]; g[0], g[-1] = lo, hi; return g
def grid(xs, n, top=3.1416): ys = [float(y) for y in np.linspace(0, top, n+1)]; return [(xs[i], xs[i+1], ys[j], ys[j+1]) for i in range(len(xs)-1) for j in range(n)]
def cover(fun, boxes, skip=None, name='', maxd=40):
    t0 = time.time(); st = [(b, 0) for b in boxes]; n = 0; sk = 0; sml = 1.
    while st:
        b, d = st.pop()
        if skip is not None and skip(b): sk += 1; continue
        n += 1
        if test(fun, b): sml = min(sml, b[3]-b[2]); continue
        if d > maxd: raise SystemExit('FAILED at %s %s' % (name, b))
        x0, x1, y0, y1 = b; rel = (x1-x0)/x1
        if rel > (y1-y0): m = (x0+x1)/2; st += [((x0, m, y0, y1), d+1), ((m, x1, y0, y1), d+1)]
        else: m = (y0+y1)/2; st += [((x0, x1, y0, m), d+1), ((x0, x1, m, y1), d+1)]
    print('%s: verified, %d boxes tested, %d skipped, smallest angular width %.4f, %.0f s' % (name, n, sk, sml, time.time()-t0), flush=True)

J1 = IS([(0, 0), (1, 0), (0, 1), (1, 1)]); J2 = IS([(i, j) for i in range(2) for j in range(3)]); J3 = IS([(0, 0), (1, 0), (2, 0)])
def end(fun, x0, gam, name, n=400):
    """0 < x <= x0 (x=sigma or tau). Q(0) has rank one with kernel spanned by v1=(1,gam,0), v2=(0,0,1).  In the basis v1/sqrt x, v2/sqrt x, (0,1,0):
    entries q11/x, q12/x, q22/x, sqrt x (q13/x), sqrt x (q23/x), q33; q_ij/x = first coefficient + x*(second coefficient at an intermediate point)."""
    t0 = time.time(); ys = [float(y) for y in np.linspace(0, 3.1416, n+1)]; X = ball(0, x0); rX = ball(0, 1)*A(x0).sqrt(); sq = ball(0, 1); mn = 1e9
    def comb_(m): uu, uw, ue, ww, we, ee = m; return [uu+uw*(2*gam)+ww*(gam*gam), uw+ww*gam, ue+we*gam, ww, we, ee]     # order (11,13,12,33,32,22)
    for j in range(n):
        y0, y1 = ys[j], ys[j+1]; yc = (y0+y1)/2; w = max((A(y1)-A(yc)).abs_upper(), (A(yc)-A(y0)).abs_upper())
        a = comb_(fun(J1, zero, A(yc))); b = comb_(fun(J2, zero, ball(y0, y1))); d = comb_(fun(J3, X, ball(y0, y1)))
        f = lambda i, sg: a[i].a[J1.pos[(1, 0)]]+sg*w*a[i].a[J1.pos[(1, 1)]]+w*w*sq*b[i].a[J2.pos[(1, 2)]]+X*d[i].a[J3.pos[(2, 0)]]
        for sg in (1, -1):
            m = [f(0, sg), f(2, sg), rX*f(1, sg), f(5, sg), rX*f(4, sg), d[3].a[0]]
            if not posdef(m): raise SystemExit('FAILED at end %s %s' % (name, (y0, y1, m)))
            mn = min(mn, float((m[3]-m[1]*m[1]/m[0]).abs_lower()), float((m[0]-m[1]*m[1]/m[3]).abs_lower()))
    print('%s: verified, %d intervals, lower bound of the two Schur complements %.4f, %.0f s' % (name, n, mn, time.time()-t0), flush=True)
def disc0(s0, n=2000):
    """0 < |y| <= s0: rows scaled by |y|^((e2+2)/2) (u) and |y|^(e2/2); s, E=s^e2 are treated as independent balls."""
    t0 = time.time(); ys = [float(y) for y in np.linspace(0, 3.1416, n+1)]; I = I0; s = T(I, [ball(0, s0)]); E = ball(0, 1)*A(s0)**e2; one = T(I, [A(1)]); mn = 1e9
    for j in range(n):
        ca, sa = trig(I, ball(ys[j], ys[j+1])); r = (1-2*(s*ca)+s*s).pw(A(0.5)); ir = r.pw(A(-1)); t = (1+r).pw(A(-1)); sg = r*t; c = (s*ca-1)*ir; eta = sa*ir; kap = (s-ca)*ir; W = t*kap*s; it2 = (t*t).pw(A(-1))
        m = scaled_entries(sg, t, c, eta*s, W, (s*s*E, s*s*s, s*s, s*it2, it2), (s*E, s*s, s, kap*kap*s*s, kap*kap*s), (eta*s*s*E, kap*eta*s*s, kap*eta*s), (one*E, s, one), eta*s)
        m = [x.a[0] for x in m]
        if not posdef(m): raise SystemExit('FAILED at disc0 %s %s' % ((ys[j], ys[j+1]), m))
        mn = min(mn, float(m[0].abs_lower()))
    print('disc |y|<=%g: verified, %d intervals, first entry >= %.5f, %.0f s' % (s0, n, mn, time.time()-t0), flush=True)
if __name__ == '__main__':
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'; X0, Y0 = 1e-5, 1e-4
    if part in ('all', 'ends'):
        assert 2+2*A('0.25') < pm and p < 4 and A(0) < e1 and e2 < 2 and q > A('4.75')
        end(polar, X0, (p-2)/2, 'r -> 0, sigma <= %g' % X0); end(lambda I, x, y: polar_inf(I, x, y, ball(0, 1)*A(X0)**e1), X0, (p-3)/2, 'r -> infinity, tau <= %g' % X0); disc0(Y0)
    if part in ('all', 'disc'): cover(near0, grid(geo(Y0, S1MAX, 1.2), 40), name='annulus %g <= |y| <= %g' % (Y0, S1MAX))
    if part in ('all', 'left'): cover(polar, grid(geo(X0, 0.5, 1.2), 40), skip=indisc, name='%g <= sigma <= 1/2' % X0)
    if part in ('all', 'right'): cover(polar_inf, grid(geo(X0, 0.5, 1.2), 40), skip=lambda b: indisc(b, True), name='%g <= tau <= 1/2' % X0)
