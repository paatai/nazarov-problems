# Curated by Paata Ivanisvili
# SU(4) on R^15 (constructor_A14.md): interval verification of (i) Hess f >= c_f (tangential form) on the Weyl chamber, (ii) upper bounds of E|grad G1|^2 and E|grad G_B|^2.
# Gap coordinates a = x1-x2, b = x2-x3, c = x3-x4 >= 0, normalized a+b+c = 1; |x|^2 = Q = (3a^2+4b^2+3c^2+4ab+2ac+4bc)/4.
# 60 sqrt2 f = (P2-2 b^2 u v)/s, u = b/(a+b), v = b/(b+c), P2 = 15a^2+25ab+20ac+20b^2+25bc+15c^2, s = a+b+c.
# G1/sqrt2 = -(a-c)(ab+ac+bc)/((a+b)(b+c)s),  (51 G1-6 G3+6 G2)/sqrt2 = -3(a-c)(15ab-ac+32b^2+15bc)/((a+b)(b+c)s).
import numpy as np, sympy as sp, sys
E = 1e-14
class I:
    # vectorized intervals; every operation is widened by a relative error 1e-14 of the magnitudes involved (double precision has 1.1e-16)
    def __init__(s, l, h=None): s.l = np.asarray(l, float); s.h = s.l if h is None else np.asarray(h, float)
    def w(l, h, m): return I(l-E*m-1e-300, h+E*m+1e-300)
    def m(s): return np.maximum(np.abs(s.l), np.abs(s.h))
    def __add__(s, o): o = o if isinstance(o, I) else I(o); return I.w(s.l+o.l, s.h+o.h, s.m()+o.m())
    __radd__ = __add__
    def __neg__(s): return I(-s.h, -s.l)
    def __sub__(s, o): return s+(-(o if isinstance(o, I) else I(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o); p = [s.l*o.l, s.l*o.h, s.h*o.l, s.h*o.h]; return I.w(np.minimum.reduce(p), np.maximum.reduce(p), s.m()*o.m())
    __rmul__ = __mul__
    def sq(s): lo = np.where((s.l <= 0) & (s.h >= 0), 0, np.minimum(s.l**2, s.h**2)); return I.w(lo, s.m()**2, s.m()**2)
    def pw(s, k):           # for positive intervals, real k
        a, b = s.l**k, s.h**k; return I.w(np.minimum(a, b), np.maximum(a, b), np.maximum(a, b)*10)
def poly(p, vs, V):
    # interval of a polynomial in nonnegative variables: positive and negative monomials separately (monotone)
    lo = hi = mg = 0
    for mon, co in sp.Poly(sp.expand(p), *vs).terms():
        L = H = abs(float(co))
        for k, v in zip(mon, V): L = L*v.l**k; H = H*v.h**k
        mg = mg+H
        if co > 0: lo = lo+L; hi = hi+H
        else: lo = lo-H; hi = hi-L
    return I.w(lo, hi, 20*mg)
a, b, c, u, v = sp.symbols('a b c u v')
def boxes(n):
    k = np.arange(n); A, B = np.meshgrid(k, k, indexing='ij'); ok = A+B < n; A, B = A[ok]/n, B[ok]/n; h = 1/n; av, bv = I(A, A+h), I(B, B+h)
    cv = I(np.maximum(0, 1-A-B-2*h)-1e-15, 1-A-B+1e-15); cv = I(np.maximum(cv.l, 0), cv.h); return av, bv, cv, h
def frac(x, y):            # x/(x+y), x,y >= 0, increasing in x, decreasing in y, value in [0,1]
    with np.errstate(all='ignore'): lo = np.where(x.l+y.h > 0, x.l/(x.l+y.h), 0); hi = np.where(x.h+y.l > 0, x.h/(x.h+y.l), 1)
    return I(np.maximum(0, lo*(1-1e-14)), np.minimum(1, hi*(1+1e-14)))
def par(x, y):             # xy/(x+y), increasing in both
    f = lambda p, q: np.where(p+q > 0, p*q/np.where(p+q > 0, p+q, 1), 0); return I(f(x.l, y.l)*(1-1e-14), f(x.h, y.h)*(1+1e-14))
Qp = (3*a**2+4*b**2+3*c**2+4*a*b+2*a*c+4*b*c)/4
def part2(n):
    av, bv, cv, h = boxes(n); vs, V = (a, b, c), (av, bv, cv); Q = poly(Qp, vs, V); s = a+b+c; ab, bc = par(av, bv), par(bv, cv); pi2 = poly(a**2*b**2*c**2*(a+b)**2*(b+c)**2, vs, V)
    # the triangle: boxes with A+B = 1-h are cut in half; upper bound of the area h^2 (numerator), lower bound h^2/2 (denominator)
    full = av.l+bv.l+2*h <= 1+1e-12; den = np.sum((pi2*Q.pw(-7.5)).l*np.where(full, h*h, h*h/2))*(1-1e-12)
    out = []
    for N in (-(a-c)*(a*b+a*c+b*c), -3*(a-c)*(15*a*b-a*c+32*b**2+15*b*c)):
        # h_i pi = abc (N_i - N - [i in {a,b}] N/(a+b) - [i in {b,c}] N/(b+c)) on s = 1
        n0 = poly(N, vs, V); abc = av*bv*cv; Np = n0*ab*cv; Nr = n0*bc*av
        Hs = [abc*(poly(sp.diff(N, a), vs, V)-n0)-Np, abc*(poly(sp.diff(N, b), vs, V)-n0)-Np-Nr, abc*(poly(sp.diff(N, c), vs, V)-n0)-Nr]
        q = (Hs[0]-Hs[1]).sq()+(Hs[1]-Hs[2]).sq()+Hs[0].sq()+Hs[2].sq()       # = 2(Ha^2+Hb^2+Hc^2-Ha Hb-Hb Hc)
        out.append(2*np.sum((q*Q.pw(-6.5)).h)*h*h*(1+1e-12)/den)              # factor 2: G = sqrt2 * (N/...)
    return out
def part1(n, cf):
    # 60 sqrt2 f = F = (P2-2 b^4/((a+b)(b+c)))/s. Second derivatives through u, v; test the 2x2 form in two gap directions, the omitted gap being the largest one.
    P2 = 15*a**2+25*a*b+20*a*c+20*b**2+25*b*c+15*c**2; W = b**4/((a+b)*(b+c)); F = (P2-2*W)/(a+b+c); av, bv, cv, h = boxes(n); vs5 = (a, b, c, u, v); V5 = (av, bv, cv, frac(bv, av), frac(bv, cv)); Q = poly(Qp, (a, b, c), (av, bv, cv))
    p, r = sp.symbols('p r')
    def conv(e):           # replace 1/(a+b) = p, 1/(b+c) = r, and b^i p^j r^k (i >= j+k) by b^(i-j-k) u^j v^k; s = 1
        e = sp.expand(e); o = 0
        for t in sp.Add.make_args(e):
            d = sp.Poly(t, a, b, c, p, r); (ma, mb, mc, mp, mr), co = d.terms()[0]; assert mb >= mp+mr; o += co*a**ma*b**(mb-mp-mr)*c**mc*u**mp*v**mr
        return o
    S = sp.symbols('S'); Fs = (P2-2*b**4*p*r)*S
    def D(e, z):           # derivative with p, r, S functions of a, b, c
        o = sp.diff(e, z)-S**2*sp.diff(e, S)
        if z in (a, b): o -= p**2*sp.diff(e, p)
        if z in (b, c): o -= r**2*sp.diff(e, r)
        return sp.expand(o)
    Hs = {}
    for i, z in enumerate((a, b, c)):
        for j, y in enumerate((a, b, c)):
            if i <= j: Hs[(i, j)] = Hs[(j, i)] = poly(conv(D(D(Fs, z), y).subs(S, 1)), vs5, V5)
    # tangential form T(p) = |p|^2 |x|^2 - <p,x>^2; claim: |x|^3 Hess f >= cf T, i.e. H/(60 sqrt2) >= cf T/|x|^3
    M = sp.Matrix([[3, 2, 1], [2, 4, 2], [1, 2, 3]])/4; X = sp.Matrix([a, b, c]); Mx = M*X; Tm = M*(X.T*Mx)[0]-Mx*Mx.T; Qi = Q.pw(-1.5); K = 60*np.sqrt(2)*cf*(1+1e-14)
    R = {(i, j): Hs[(i, j)]-K*(poly(Tm[i, j], (a, b, c), (av, bv, cv))*Qi) for i in range(3) for j in range(i, 3)}
    okk = np.zeros(len(av.l), bool)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        k = 3-i-j; big = [av, bv, cv][k].l > 0.05; det = R[(i, i)]*R[(j, j)]-R[(i, j)]*R[(i, j)]; okk |= big & (R[(i, i)].l > 0) & (R[(j, j)].l > 0) & (det.l > 0)
    return okk, av, bv
def part1_adaptive(cf, n0=100, levels=6):
    # refine only the boxes that are not verified
    global boxes
    k = np.arange(n0); A, B = np.meshgrid(k, k, indexing='ij'); ok = A+B < n0; A, B = A[ok]/n0, B[ok]/n0; h = 1/n0; keep = boxes; tot = len(A)
    for lev in range(levels):
        def bx(n, A=A, B=B, h=h):
            av, bv = I(A, A+h), I(B, B+h); cv = I(np.maximum(0, 1-A-B-2*h-1e-15), np.maximum(0, 1-A-B)+1e-15); return av, bv, cv, h
        boxes = bx; okk, _, _ = part1(0, cf); bad = ~okk; print("   level %d, h = %.5f: boxes %d, not verified %d" % (lev, h, len(A), bad.sum()), flush=True)
        if not bad.any(): boxes = keep; return True
        A, B = A[bad], B[bad]; h /= 2; A, B = np.concatenate([A, A+h, A, A+h]), np.concatenate([B, B, B+h, B+h]); o = A+B < 1-1e-13; A, B = A[o], B[o]
    boxes = keep; print("   first remaining:", list(zip(A[:4].round(4), B[:4].round(4)))); return False
if __name__ == '__main__':
    cf = 0.15; print("Hess f >= %.2f T/|x|^3 on the chamber:" % cf); assert part1_adaptive(cf, 200, 7); print("verified")
    r = part2(2000); print("n 2000: E|grad G1|^2 <= %.4f   E|grad G_B|^2 <= %.1f" % r_ if (r_ := tuple(r)) else "", flush=True)
    import math
    d = 15; ratio = math.sqrt(math.pi)*math.gamma((d-1)/2)/math.gamma(d/2); th = ratio/(2*712.5)*math.sqrt(r[0]*r[1])/cf*(1+1e-9)
    print("Theta <= |S^14|/(2 |S^13| 712.5 cf) * sqrt(product) = %.4f" % th); assert th < 1
