# Curated by Paata Ivanisvili
# N121, audit 2: Propositions A9 (Theta<0) and A10 (Omega<0), own check with intervals (mpmath iv, own closed forms, plain bisection).
from mpmath import iv, mp, mpf
iv.prec = 60; mp.prec = 60
I = lambda a, b=None: iv.mpf([a, a if b is None else b]); sin, cos, sqrt = iv.sin, iv.cos, iv.sqrt
def r(y): z = 1-y*y; return sqrt(I(max(z.a, 0), max(z.b, 0)))
def acos1(t, up):                                   # guess by floating point, verified with the interval cosine
    if t >= 1: return mpf(0)
    if t <= -1: return iv.pi.b if up else iv.pi.a
    e = mpf("1e-13") if up else mpf("-1e-13"); z = max(mp.acos(t)+e, mpf(0)); c = cos(I(z)); assert z == 0 or (c.b <= t if up else c.a >= t); return z
def acos(y): return I(acos1(min(y.b, mpf(1)), False), acos1(max(y.a, mpf(-1)), True))          # decreasing
cap = lambda y, G: r(y)**3/3-G*(acos(y)-y*r(y))/2  # int_y^1 (t-G) sqrt(1-t^2) dt
def vrho(s, x0, G): 
    out = []
    if s.a < G.b: out.append(-(G-s)**2*x0*3/8+cap((3*G-s)/2, G))
    if s.b >= G.a: out.append(cap(s, G))
    return max(o.b for o in out)
m4 = 4*I("0.26349020012", "0.26349020014")/iv.pi; pi2 = mpf("1.5707964"); cnt = 0; st = [(mpf(".2"), pi2, mpf(".2"), pi2)]
while st:
    a, b, u, v = st.pop()
    if u >= b: continue                            # n>=psi on the box: only n<=psi is needed (n=psi is contained in neighbouring boxes)
    p = I(a, b); S = I(sin(I(a)).a, sin(I(min(b, mpf("1.5707963")))).b if b < 1.57 else 1); g = 2-3*m4
    if S.a > g.b: continue
    cnt += 1; n = I(u, v); ch = p-2*n; c, cp, cc = sin(ch), cos(p), cos(ch)
    P = -(c+S)*(((-S-m4)*cp+(c-m4)*(-cc))/3+((-S-m4)*(-cc)+(c-m4)*cp)/6)
    if vrho(-S, cp, m4)+vrho(c, cc, m4)+P.b < 0: continue
    assert b-a > 1e-6, ("Theta: FAILED", a, b, u, v)
    if b-a > v-u: m = (a+b)/2; st += [(a, m, u, v), (m, b, u, v)]
    else: m = (u+v)/2; st += [(a, b, u, m), (a, b, m, v)]
print("Theta<0 for psi,n>=.2, n<=psi, sin psi<=2-12m: proved,", cnt, "boxes")
# Omega: second derivative by finite formulas is avoided: for S<=G_0  Omega(S)=Omega(0)+S^2*q(S), with q bounded above through a Taylor form of order 2 in intervals (automatic jets).
class T:                                           # jets of order 2 in intervals
    def __init__(s, a, b=0, c=0): s.v = [iv.mpf(a) if not hasattr(a, "a") else a, iv.mpf(b) if not hasattr(b, "a") else b, iv.mpf(c) if not hasattr(c, "a") else c]
    def __add__(s, o): o = o if isinstance(o, T) else T(o); return T(*[x+y for x, y in zip(s.v, o.v)])
    __radd__ = __add__
    def __neg__(s): return T(*[-x for x in s.v])
    def __sub__(s, o): return s+(-(o if isinstance(o, T) else T(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o): o = o if isinstance(o, T) else T(o); a, b = s.v, o.v; return T(a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+2*a[1]*b[1]+a[2]*b[0])
    __rmul__ = __mul__
def F(x, f0, f1, f2): return T(f0, f1*x.v[1], f2*x.v[1]**2+f1*x.v[2])
def rj(y): w = r(y.v[0]); return F(y, w, -y.v[0]/w, -1/w**3)
def capj(y, G): w = r(y.v[0]); t = y.v[0]; return F(y, cap(t, G), -(t-G)*w, -w+(t-G)*t/w)
G = I("0.42788")
def Omega(S, below):
    x0 = rj(S); tot = S*S*x0*(I(2)/3); d = S+G; tot = tot-d*d*x0*(I(3)/8)+capj((S+3*G)*I("0.5"), G)
    if below: e = -S+G; return tot-e*e*x0*(I(3)/8)+capj((-S+3*G)*I("0.5"), G)
    return tot+capj(S, G)
o0 = Omega(T(0, 1), True).v[0]; print("Omega(0) in", mp.nstr(o0.a, 8), mp.nstr(o0.b, 8)); assert o0.b < 0
k = 0; st = [(mpf(0), mpf("0.1"))]
while st:
    a, b = st.pop(); k += 1
    if Omega(T(I(a, b), 1), True).v[2].b < 0: continue
    assert b-a > 1e-7; m = (a+b)/2; st += [(a, m), (m, b)]
st = [(mpf("0.1"), mpf("0.7163"))]; k2 = 0
while st:
    a, b = st.pop(); k2 += 1; c = (a+b)/2; ok = True
    for bl in ([True] if b < mpf("0.42788") else [False] if a > mpf("0.42788") else [True, False]):
        J, C = Omega(T(I(a, b), 1), bl), Omega(T(I(c), 1), bl); ok &= min(J.v[0].b, (C.v[0]+J.v[1]*I(a-c, b-c)).b) < 0
    if ok: continue
    assert b-a > 1e-7, ("Omega: FAILED", a, b); st += [(a, c), (c, b)]
y = (3*G+I("0.7163"))/2; S = I("0.7163", "0.71637"); up = r(y)**3/3-(G+S)**2*r(S)*3/8+cap(S, G)+S*S*r(S)*2/3; assert up.b < 0
print("Omega''<0 on [0,.1] (%d intervals), Omega<0 on [.1,.7163] (%d intervals), last piece <= %s: Proposition A10 proved again" % (k, k2, mp.nstr(up.b, 4)))
