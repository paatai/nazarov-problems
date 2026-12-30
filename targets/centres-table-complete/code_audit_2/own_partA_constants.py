# Curated by Paata Ivanisvili
# N121, audit 2: own existence and enclosure proof for the constants G_*, tau_*, g_*, m of Theorem A (A.3(d)), directly from (E1),(E2),(E3) (not from F as in the text).
# Balls (python-flint); gradients in the three parameters; composite midpoint rule, remainder h^3/24 F''; Krawczyk test.
from flint import arb, ctx, arb_mat
import mpmath as mp
ctx.prec = 120; mp.mp.dps = 40
class D:                                           # value and gradient
    __slots__ = "v", "d"
    def __init__(s, v, d=None): s.v = arb(v); s.d = d or [arb(0)]*3
    def __add__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v+o.v, [a+b for a, b in zip(s.d, o.d)])
    __radd__ = __add__
    def __neg__(s): return D(-s.v, [-a for a in s.d])
    def __sub__(s, o): return s+(-(o if isinstance(o, D) else D(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o): o = o if isinstance(o, D) else D(o); return D(s.v*o.v, [a*o.v+s.v*b for a, b in zip(s.d, o.d)])
    __rmul__ = __mul__
    def f(s, v, dv): return D(v, [dv*a for a in s.d])
    def sqrt(s): w = s.v.sqrt(); return s.f(w, 1/(2*w))
    def inv(s): w = 1/s.v; return s.f(w, -w*w)
import sys
NN = int(sys.argv[1]) if len(sys.argv) > 1 else 260
def F(G, t, g0, N=None):
    N = N or NN
    y1 = G*arb("1.5"); y2 = G+t+((G+t)*(G+t)-G*G*arb("0.75")+2*g0).sqrt(); r0 = (t*t-g0*g0).sqrt(); s0 = g0*r0.inv()
    I = [s0*y1, s0*y1*y1*arb("0.5"), s0*y1*y1*y1*(1/arb(3)), t*r0.inv()*y1]                      # int y^j xi' (j=0,1,2) and int sqrt(1+xi'^2) on [0,y1]
    w = y2-y1; h = arb(1)/N
    def jets(u, deriv):                            # integrands as function of u, y=y1+w*u ; value or second derivative in u
        y = y1+w*u; z = y-G; g = g0-(z*z-G*G*arb("0.25"))*arb("0.5"); R2 = t*t-g*g; r = R2.sqrt().inv(); e = g*r
        if not deriv: return [e, e*y, e*y*y, t*r]
        r3 = r*r*r; r5 = r3*r*r; e1 = t*t*r3; e2 = 3*(t*t*g)*r5; g1 = -(z*w); g2 = -(w*w)            # e'(g)=t^2/r^3.., e''(g)=3 t^2 g/r^5
        a1, a2 = e1*g1, e2*g1*g1+e1*g2; l1 = t*g*r3; l2 = t*(t*t+2*g*g)*r5                        # (t/sqrt)'=t g r3 , ''=t(t^2+2g^2) r5
        return [a2, a2*y+2*a1*w, a2*y*y+4*a1*w*y+2*e*w*w, l2*g1*g1+l1*g2]
    S = [D(0)]*4
    for i in range(N):
        M = jets((2*i+arb(1))*h/2, False); X = jets((i+arb(1)/2)*h+arb(0, 1)*h/2, True); S = [s+m*h+x*(h**3/24) for s, m, x in zip(S, M, X)]
    I = [a+b*w for a, b in zip(I, S)]; q = (1-y2*y2).sqrt(); x2 = 1+I[0]
    A = x2*y2-I[1]; B = (x2*y2*y2-I[2])*arb("0.5"); ac = y2.f(y2.v.acos(), -1/(1-y2.v*y2.v).sqrt())     # int xi, int y xi on [0,y2]
    A = A+(ac-y2*q)*arb("0.5"); B = B+q*q*q*(1/arb(3)); L = 2*(1+I[3]+ac)                          # adding the circular part
    return [x2-q, B-G*A, t*L-2*(G*A)], L, A
def at(p, r=0): return [D(arb(p[i], r) if r else arb(p[i]), [arb(1 if j == i else 0) for j in range(3)]) for i in range(3)]
p = [arb("0.42665687144033"), arb("0.12385920269788"), arb("-0.04999619108")]
for _ in range(3):
    f, L, A = F(*at(p)); J = arb_mat([[x.d[j] for j in range(3)] for x in f]); M = J.inv(); s = M*arb_mat([[x.v] for x in f]); p = [arb((p[i]-s[i, 0]).mid()) for i in range(3)]
rad = 3e-7*(260./NN)**2*1.5
f0, _, _ = F(*at(p)); X = [D(p[i]+arb(0, rad), [arb(1 if j == i else 0) for j in range(3)]) for i in range(3)]; fX, LX, AX = F(*X)
J = arb_mat([[x.d[j].mid() for j in range(3)] for x in F(*at(p))[0]]); M = J.inv(); M = arb_mat([[M[i, j].mid() for j in range(3)] for i in range(3)])
JX = arb_mat([[x.d[j] for j in range(3)] for x in fX]); E = arb_mat([[arb(1 if i == j else 0) for j in range(3)] for i in range(3)])-M*JX; z = M*arb_mat([[x.v] for x in f0])
k = [-z[i, 0]+sum((E[i, j]*arb(0, rad) for j in range(3)), arb(0)) for i in range(3)]; ok = all(abs(x) < arb(rad) for x in k); print("Krawczyk test with radius %g:" % rad, ok); assert ok
q = [p[i]+k[i] for i in range(3)]; print("G_*, tau_*, g_* :", *[x.str(12) for x in q])
Y = [D(q[i], [arb(1 if j == i else 0) for j in range(3)]) for i in range(3)]; f, L, A = F(*Y); m = q[0]/L.v; print("L_* =", L.v.str(10), " |K_*| =", (2*A.v).str(10), " C_* = pi*m =", (arb.pi()*m).str(12))
