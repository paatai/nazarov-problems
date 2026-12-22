# Second, structurally different verification: ball arithmetic + centred (mean value) form,
# F(box) in F(mid) + F_x(box)*[-rx,rx] + F_y(box)*[-ry,ry]; no monotone tables, no use of the C++ program.
from flint import arb, ctx
from fractions import Fraction as Fr
import sys
ctx.prec = 80
S2 = arb(2).sqrt(); LN2 = arb(2).log(); H = arb(1)/2
A = 4*S2-3; Bq = 12-8*S2; a0 = 4*S2-5; a1 = 3-2*S2
W = arb(29)/32
t0 = S2*(2*(arb(16)/29)-1).erfinv()
kap = 1/(2*W*((-t0*t0/2).exp()/(2*arb.pi()).sqrt()))
def L(x): return x*((-x.log())/LN2).sqrt()
def dL(x): l = -x.log(); return (l-H)/(l*LN2).sqrt()
def Q(x): return arb(2)/3*x*(1-x)*(A+Bq*x)
def dQ(x): return arb(2)/3*A-4*a0*x-8*a1*x*x
def ddQ(x): return -4*a0-16*a1*x
def T(x): return S2*(2*(1-x)/W-1).erfinv()
def Jt(t): return ((t0*t0-t*t)/2).exp()/2
def J(x): return Jt(T(x))
def dJ(x): return kap*T(x)
def ball(a, b): return arb(arb(a.numerator)/a.denominator, 0).union(arb(b.numerator)/b.denominator) if a != b else arb(a.numerator)/a.denominator
def F_(a): return arb(a.numerator)/a.denominator

class Two:
    """value and gradient of an expression on a box, centred form"""
    def __init__(s, x1, x2, y1, y2):
        s.X, s.Y = ball(x1, x2), ball(y1, y2)
        s.C = ball((x1+y1)/2, (x2+y2)/2)
        mx, my = (x1+x2)/2, (y1+y2)/2
        s.x, s.y, s.c = F_(mx), F_(my), F_((mx+my)/2)
        s.dx = arb(0, 1)*F_((x2-x1)/2); s.dy = arb(0, 1)*F_((y2-y1)/2)

def enclose(b, val, gx, gy): return val + gx*b.dx + gy*b.dy

def G1(b, Bx, dBx, Bc, dBc):   # sqrt((y-x)^2+J(y)^2)+B(x)-2B(c)
    v = ((b.y-b.x)**2+J(b.y)**2).sqrt()+Bx(b.x)-2*Bc(b.c)
    j = J(b.Y); h = b.Y-b.X; S = (h*h+j*j).sqrt()
    return enclose(b, v, -h/S+dBx(b.X)-dBc(b.C), (h+j*dJ(b.Y))/S-dBc(b.C))
def G2(b, Bx, dBx, Bc, dBc):
    v = b.y-b.x+(S2-1)*J(b.y)+Bx(b.x)-2*Bc(b.c)
    return enclose(b, v, -1+dBx(b.X)-dBc(b.C), 1+(S2-1)*dJ(b.Y)-dBc(b.C))

def prove(name, tests, skip, box, thr=0, minsize=Fr(1, 4096)):
    st = [box]; n = 0; worst = None
    while st:
        x1, x2, y1, y2 = st.pop()
        if skip(x1, x2, y1, y2): continue
        ok = False
        for f in tests:
            v = f(x1, x2, y1, y2)
            if v is not None and v > thr:
                ok = True; lo = float(v.lower()); worst = lo if worst is None else min(worst, lo); break
        n += ok
        if ok: continue
        if max(x2-x1, y2-y1) < minsize: print(name, "NOT DECIDED", float(x1), float(x2), float(y1), float(y2)); return False
        if x2-x1 >= y2-y1: m = (x1+x2)/2; st += [(x1, m, y1, y2), (m, x2, y1, y2)]
        else: m = (y1+y2)/2; st += [(x1, x2, y1, m), (x1, x2, m, y2)]
    print(f"{name}: PROVED > {thr}, boxes {n}, smallest lower bound {worst:.3e}"); sys.stdout.flush(); return True

def lift(f, *a):
    def g(x1, x2, y1, y2):
        if y2 == 1: return None
        v = f(Two(x1, x2, y1, y2), *a); return v if v.is_finite() else None
    return g
def top(Bx, Bc):      # boxes touching y=1: J(y)>=0, plain enclosure
    def g(x1, x2, y1, y2):
        if y2 != 1: return None
        X, Y, C = ball(x1, x2), ball(y1, y2), ball((x1+y1)/2, (x2+y2)/2)
        return Y-X+Bx(X)-2*Bc(C)
    return g
half = Fr(1, 2)
above = lambda x1, x2, y1, y2: x1+y1 >= 1
below = lambda x1, x2, y1, y2: x2+y2 <= 1
none = lambda *a: False
f = Fr
R = []
R.append(prove("LJQ, max(G1,G2), x>=1/64, c<=1/2", [lift(G2, L, dL, Q, dQ), lift(G1, L, dL, Q, dQ), top(L, Q)], above, (f(1, 64), f(1, 4), half, f(1))))
R.append(prove("(3.3) max(G1,G2) on the rectangle", [lift(G2, L, dL, Q, dQ), lift(G1, L, dL, Q, dQ)], none, (f(1, 16), f(1, 4), half, f(3, 4)), 1e-3))
R.append(prove("LJ, G2, x>=9/64, c>=1/2", [lift(G2, L, dL, J, dJ), top(L, J)], below, (f(9, 64), f(1, 4), half, f(1))))
R.append(prove("QJ, G1, y>=5/8, whole rectangle (3.14)", [lift(G1, Q, dQ, J, dJ), top(Q, J)], none, (f(1, 4), half, f(5, 8), f(1)), 1e-5))
def hQJQ1(b):
    g = lambda x, y, c: y-x+J(y)*dJ(y)-(2*Q(c)-Q(x))*dQ(c)
    gam = kap*kap
    P = 2*Q(b.C)-Q(b.X); q = dQ(b.C)
    gx = -1-(q-dQ(b.X))*q-P*ddQ(b.C)/2
    gy = 1+dJ(b.Y)**2-gam-q*q-P*ddQ(b.C)/2
    return enclose(b, g(b.x, b.y, b.c), gx, gy)
R.append(prove("(3.11) h_QJQ,1", [lift(hQJQ1)], none, (f(1, 4), half, half, f(33, 64)), 1e-3))
def lhs39(b):
    v = (b.y-b.x)**2+J(b.y)**2-(2*Q(b.c)-Q(b.x))**2
    P = 2*Q(b.C)-Q(b.X); h = b.Y-b.X
    return enclose(b, v, -2*h-2*P*(dQ(b.C)-dQ(b.X)), 2*h+2*J(b.Y)*dJ(b.Y)-2*P*dQ(b.C))
R.append(prove("(3.12) LHS of (3.9) on the whole rectangle", [lift(lhs39)], none, (f(1, 4), half, f(33, 64), f(3, 4)), 1e-4))
def hQJ1(b):
    g = lambda x, y, c: y-x+(2*J(c)-Q(x))*(dJ(c)-dQ(x))
    gam = kap*kap
    P = 2*J(b.C)-Q(b.X); D = dJ(b.C)-dQ(b.X); jj = -gam/J(b.C)
    return enclose(b, g(b.x, b.y, b.c), -1+D*D+P*(jj/2-ddQ(b.X)), 1+dJ(b.C)*D+P*jj/2)
R.append(prove("(3.13) -1/2 d/dx g_QJ", [lift(hQJ1)], none, (f(1, 4), half, half, f(5, 8)), 1e-3))
# one-dimensional claims: treated as functions of y alone, x-range degenerate
def one(fun, dfun):
    def g(x1, x2, y1, y2):
        Y = ball(y1, y2); m = F_((y1+y2)/2); v = fun(m)+dfun(Y)*arb(0, 1)*F_((y2-y1)/2)
        return v if v.is_finite() else None
    return g
u = f(0)
q16 = arb(1)/16
R.append(prove("(3.7) G_LJQ(1/16,y)", [one(lambda y: y-q16+(S2-1)*J(y)+L(q16)-2*Q((q16+y)/2), lambda y: 1+(S2-1)*dJ(y)-dQ((q16+y)/2))], none, (u, u, half, f(3, 4)), 1e-3))
q4 = arb(1)/4
R.append(prove("(3.8) h_LJ,1", [one(lambda c: 2*c-H+(S2-1)*J(2*c-q4)+L(q4)-2*J(c), lambda c: 2+2*(S2-1)*dJ(2*c-q4)-2*dJ(c)),
    lambda x1, x2, y1, y2: 2*ball(y1, y2)-H+L(q4)-2*J(ball(y1, y2))], none, (u, u, half, f(5, 8)), 1e-2))
R.append(prove("(4.2) G_P", [one(lambda x: (L(x)+J(1-x))/2-2*x*(1-x), lambda x: (dL(x)-dJ(1-x))/2-2+4*x)], none, (u, u, f(1, 64), f(1, 4)), 1e-2))
gam = kap*kap
R.append(prove("(4.3) h_P,2", [one(lambda x: -dQ(x)/2+dJ(1-x)/2-4*x+2, lambda x: -ddQ(x)/2+gam/J(1-x)/2-4)], none, (u, u, f(1, 4), half), 1e-2))
R.append(prove("f = G_2(0,y), middle part", [one(lambda y: y+(S2-1)*J(y)-2*Q(y/2), lambda y: 1+(S2-1)*dJ(y)-dQ(y/2))], none, (u, u, f(9, 16), f(63, 64)), 0))
# own form, QJQ corner: d/dy at fixed h of h^2+J(y)^2-(Q(y)+h^2E)^2, E=a0+4a1(y-h/2); box = (h, y)
def psi(b):
    def g(h, y): E = a0+4*a1*(y-h/2); return 2*J(y)*dJ(y)-2*(Q(y)+h*h*E)*(dQ(y)+4*a1*h*h)
    h, y = b.X, b.Y; E = a0+4*a1*(y-h/2); F1 = Q(y)+h*h*E; F2 = dQ(y)+4*a1*h*h
    gh = -2*((2*h*E-2*a1*h*h)*F2+F1*8*a1*h)
    gy = 2*(dJ(y)**2-gam)-2*((dQ(y)+4*a1*h*h)*F2+F1*ddQ(y))
    return enclose(b, g(b.x, b.y), gh, gy)
R.append(prove("own: d/dy Psi at fixed h, (h,y) in [0,33/128]x[1/2,65/128]", [lift(psi)], none, (f(0), f(33, 128), half, f(65, 128)), 0))
R.append(prove("own: G1 on QJQ, y>=65/128, c<=1/2", [lift(G1, Q, dQ, Q, dQ)], above, (f(1, 4), half, f(65, 128), f(3, 4)), 1e-4))
def mdG1(b):   # (y-x)/S - Q'(x) + J'(c), S=sqrt((y-x)^2+J(y)^2), plain ball enclosure of the box
    h = b.Y-b.X; return h/((h*h+J(b.Y)**2).sqrt())-dQ(b.X)+dJ(b.C)
R.append(prove("own: -d/dx G_1 on the QJ corner, c>=1/2", [lift(mdG1)], below, (f(3, 8), half, half, f(5, 8)), 1e-3))
R.append(prove("own: G_2(x,1-x) on [1/64,9/64]", [one(lambda x: 1-2*x+(S2-1)*J(1-x)+L(x)-1, lambda x: -2-(S2-1)*dJ(1-x)+dL(x))], none, (u, u, f(1, 64), f(9, 64)), 0))
R.append(prove("f' > 0 on [1/2,9/16]", [one(lambda y: 1+(S2-1)*dJ(y)-dQ(y/2), lambda y: -(S2-1)*gam/J(y)-ddQ(y/2)/2)], none, (u, u, half, f(9, 16)), 0))
print("ALL", all(R))
