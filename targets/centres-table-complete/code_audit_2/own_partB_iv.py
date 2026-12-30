# Curated by Paata Ivanisvili
# N121, audit 2, Part B: independent interval check (package mpmath, context iv, 80 bits; own formulas, own subdivision).
# Checked: along the whole path of B.6(b) the right side of (B.6), with my own choice of beta, is < 0 or <= V-Gamma*t; signs of D and t'; one-point values.
import math
from mpmath import iv, mp, mpf
iv.prec = 80; mp.prec = 80; PI = iv.pi
J = lambda a, b=None: iv.mpf([a, a if b is None else b])
lo = lambda x: x.a; hi = lambda x: x.b
def split(ok, a, b, name, depth=0, cnt=None):
    top = cnt is None; cnt = cnt or [0]; stack = [(mpf(a), mpf(b))]
    while stack:
        u, v = stack.pop(); cnt[0] += 1
        if ok(J(u, v)): continue
        if v-u < 1e-9: raise SystemExit("FAILED %s near %s" % (name, mp.nstr(u, 12)))
        m = (u+v)/2; stack += [(u, m), (m, v)]
    print("%-58s proved, %d intervals" % (name, cnt[0]), flush=True)
sin, cos, tan = iv.sin, iv.cos, iv.tan
At = lambda s: iv.log((1+s)/(1-s))/2
def mono(f, X): return J(min(lo(f(J(lo(X)))), lo(f(J(hi(X))))), max(hi(f(J(lo(X)))), hi(f(J(hi(X))))))   # monotone function on an interval
Sin = lambda X: mono(sin, X); Cos = lambda X: mono(cos, X); Tan = lambda X: mono(tan, X)               # arguments in [0,pi/2)
Art = lambda X: mono(lambda c: At(sin(c)), X)                                                           # A(chi), increasing
def kap(X): c1, c2 = J(lo(X)), J(hi(X)); g = lambda c: (PI-c-sin(c))/(At(sin(c))+tan(c)); return J(lo(g(c2)), hi(g(c1)))   # k(chi) decreasing (B.0)
def tt(X): g = lambda c: 1-(c+kap(c)*tan(c))/PI; return mono(g, X)                                      # used only after t'<0 is proved
def H(k, X): S, C = Sin(X), Cos(X); return k*k/2*(S/(C*C)+Art(X))-S
def Hp(k, X): f = lambda K, c: K*K/2*(sin(c)/cos(c)**2+At(sin(c)))-sin(c); return H(k, X)
def root(k, X):                                                                                          # chi+k tan chi = X; enclosure by signs
    g = lambda K, x: (lambda K, x: _bis(float(K), float(x)))(K, x); a = max(g(hi(k), lo(X))-1e-9, 0.); b = min(g(max(lo(k), 0), hi(X))+1e-9, 1.570796)
    A1, B1 = J(a), J(b); ok = (a == 0 or hi(A1+J(hi(k))*tan(A1)-J(lo(X))) < 0) and lo(B1+J(max(lo(k), 0))*tan(B1)-J(hi(X))) > 0
    return J(a, b) if ok else None
def _bis(K, x):
    a, b = 0., math.pi/2-1e-12
    for _ in range(60): m = (a+b)/2; a, b = (a, m) if m+K*math.tan(m) > x else (m, b)
    return b
ell = lambda q, k: J(lo(J(lo(q))/sin(J(lo(q)))), hi(J(hi(q))/sin(J(hi(q)))))-(1-k)/(1+Cos(q))
G1, G2 = J("0.254958347"), J("0.2549583472")
def rhs(t, q, k, c):                                                                                     # upper bound of the right side of (B.6); needs sin q<=S
    if c is None or not hi(q) < lo(c): return None
    S, s = Sin(c), Sin(q); P = PI*t/(2*S); be = P*(S/s-1)/G2; b = J(min(max(lo(be), 0), 1)); e = hi(ell(q, k)-P)
    return hi(H(k, c)/PI+(1-k)*t+(t*s*s*J(max(e, 0)) if e > 0 else 0)-G1*((1-b)/PI+b*t))
# signs of t' : t=1-(c+k tan c)/pi, k'=-[(1+cos c)+k(1/cos c+1/cos^2 c)]/(A+tan c)
def tp(X): k, C, T = kap(X), Cos(X), Tan(X); kp = -((1+C)+k*(1/C+1/C**2))/(Art(X)+T); return -(1+kp*T+k/C**2)/PI
split(lambda X: hi(tp(X)) < 0, .7, 1.2, "t'(chi)<0 on [.7,1.2]")
DD = lambda X: -(tt(X)*(kap(X)/Cos(X)-Cos(X))+H(kap(X), X)/PI)
split(lambda X: hi(DD(X)) < 0, .7, 1.02531, "D<0 on [.7,1.02531]"); split(lambda X: lo(DD(X)) > 0, 1.025314, 1.2, "D>0 on [1.025314,1.2]")
VV = lambda c: (H(kap(c), c)/PI+(1-kap(c))*tt(c))/tt(c); v0 = VV(J("1.02531212")); print("V/t at 1.02531212:", mp.nstr(lo(v0), 14), mp.nstr(hi(v0), 14)); assert lo(v0) > hi(G1)
X = J(1.02531, 1.025314); d = DD(X)*tp(X)/tt(X)**2; assert hi(v0+abs(d)*J("4e-6")) < lo(G2); print("Gamma<0.2549583472 proved")
f = lambda q: (PI/2-q)*tan(q); k2, t2 = kap(J("1.2")), tt(J("1.2")); q2 = J("0.746"); assert lo(f(q2)-(1-k2)) >= 0; assert hi(tt(J("0.7"))) < 0.48 and lo(kap(J("0.7"))) > 1
def b8(q, k, c, t): S, s = Sin(c), Sin(q); P = PI*t/(2*S); return hi(q) < lo(c) and hi(ell(q, k)-P) < 0 and hi(G2*s-P*(S-s)) < 0
def p1(X):
    k, t = kap(X), tt(X)
    if lo(k) >= 1: q = mpf("1e-6")                                         # here every q>0 satisfies (*)
    else:
        a, b = 0., 1.5
        for _ in range(50): m = (a+b)/2; a, b = (a, m) if (math.pi/2-m)*math.tan(m) > 1-float(lo(k)) else (m, b)
        q = mpf(b+1e-9)
        if not lo(f(J(q))-(1-k)) >= 0: return False
    return b8(J(q), k, X, t)
split(p1, .7, 1.2, "(P1): (*) and (B.8) for one q, chi in [.7,1.2]"); assert b8(q2, k2, J("1.2"), t2); print("(B.8) for chi=1.2, q=q2")
kq = lambda q: J(lo(1-f(J(hi(q)))), hi(1-f(J(lo(q)))))
def p3(q): t = J("0.372"); k = kq(q); r = rhs(t, q, k, root(k, PI*(1-t))) if lo(k) > 0 else None; return r is not None and r < 0
split(p3, .7459999, 1.5607, "(P3): right side of (B.6)<0, t=.372, q in [q2,1.5607]")
def p4(t): r = rhs(t, q2, k2, root(k2, PI*(1-t))); return r is not None and r < 0
split(p4, .372, hi(t2), "(P4): right side of (B.6)<0, q=q2, t in [.372,t2]")
e = J("0.00005"); U0 = lambda t: -1/PI+PI/2*(J("0.5")-t)**2; assert hi(kq(J(1.5607))) < lo(e) and hi(PI/2-1+e-J("0.186")*PI) < 0 and hi(U0(J("0.372"))+J("0.372")+2*e-G1/PI) < 0 and hi(PI/8-1/PI-G1/PI) < 0
c = root(J(1), PI*J("0.525")); print("U_1(.475) <=", mp.nstr(hi(H(J(1), c)/PI), 8), " .475*Gamma >=", mp.nstr(lo(J("0.475")*G1), 8)); assert hi(H(J(1), c)/PI) < lo(J("0.475")*G1) and lo(tt(J("0.7"))) > 0.475
print("ALL STATEMENTS (P1)-(P5) PROVED AGAIN")
