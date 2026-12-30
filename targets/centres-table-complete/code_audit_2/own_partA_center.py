# Curated by Paata Ivanisvili
# N121, audit 2: own check of the last step of Lemma A13 (W(S,G,1)<=0 for 0<=S<=.3, 4m<=G<=.42788; equality only at S=0, G=G_*).  Balls (python-flint), own formulas: nested jets
# (order 2 in the parameter, order 2 in the variable of integration), midpoint rule with the remainder h^3/24 F''.  W is even in S, so W_S(0,G)=0; the program shows W_GG<0 (S=0) and W_SS<0 or W_S<0.
from flint import arb, ctx
ctx.prec = 64
class T:
    __slots__ = "v",
    def __init__(s, a, b=0, c=0): s.v = (a, b, c)
    def __add__(s, o): return T(s.v[0]+o.v[0], s.v[1]+o.v[1], s.v[2]+o.v[2]) if lvl(o) == lvl(s) else (T(s.v[0]+o, s.v[1], s.v[2]) if lvl(o) < lvl(s) else o+s)
    __radd__ = __add__
    def __neg__(s): return T(-s.v[0], -s.v[1], -s.v[2])
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if lvl(o) < lvl(s): return T(s.v[0]*o, s.v[1]*o, s.v[2]*o)
        if lvl(o) > lvl(s): return o*s
        a, b = s.v, o.v; return T(a[0]*b[0], a[0]*b[1]+a[1]*b[0], a[0]*b[2]+2*(a[1]*b[1])+a[2]*b[0])
    __rmul__ = __mul__
lvl = lambda x: 1+lvl(x.v[0]) if isinstance(x, T) else 0
def ch(x, f0, f1, f2): return T(f0, f1*x.v[1], f2*(x.v[1]*x.v[1])+f1*x.v[2])
def inv(x): return 1/x if not isinstance(x, T) else (lambda w: ch(x, w, -(w*w), 2*(w*w*w)))(inv(x.v[0]))
def sqrt(x): return x.sqrt() if not isinstance(x, T) else (lambda w: (lambda i: ch(x, w, i*arb("0.5"), (i*i*i)*arb("-0.25")))(inv(w)))(sqrt(x.v[0]))
def mom(y): t = y.v[0]; w = sqrt(1-t*t); return ch(y, w*w*w/3, -(t*w), -w+t*t/w)                 # int_y^1 t sqrt(1-t^2)
def seg(y): t = y.v[0]; w = sqrt(1-t*t); return ch(y, (t.acos()-t*w)/2, -w, t/w)                  # int_y^1 sqrt(1-t^2)
e12 = arb(0, 1.2e-12); Gs, ts, gs = arb("0.42665687144033")+e12, arb("0.12385920269788")+e12, arb("-0.04999619108")+3*e12
m = arb("0.26349020013")+arb(0, 1.0e-11); m = m/arb.pi(); N = 14
def side(s, G, tau, g0):                                                                            # s<G, jets in the parameter; mode (C), Y=1
    x0 = sqrt(1-s*s); a = G-s; q = a*arb("0.5"); b = g0+q*q*arb("0.5"); z2 = tau+sqrt(tau*(2*G+tau)+q*q+2*g0); y2 = G+z2; w = z2-q
    v = g0*x0-a*a*x0*arb("0.375")-a*sqrt(tau*tau-g0*g0)*arb("1.5")+mom(y2)-(G+2*tau)*seg(y2); I = None
    lift = lambda p: T(p.v[0], p.v[1], p.v[2]); h = arb(1)/N
    for i in range(N):                                                                              # z=q+w*u : outer jet in the parameter, coefficients are jets in u
        def f(u): U = T(u, arb(1), arb(0)); con = lambda c: T(c, arb(0), arb(0)); P = lambda p: T(con(p.v[0]), con(p.v[1]), con(p.v[2])); z = P(q)+P(w)*U; g = P(b)-z*z*arb("0.5"); t = P(tau); return sqrt(t*t-g*g)
        M, R = f((2*i+arb(1))*h/2), f((i+arb(1)/2)*h+arb(0, 1)*h/2); c = T(*[h*M.v[j].v[0]+h**3/24*R.v[j].v[2] for j in range(3)]); I = c if I is None else I+c
    return v-w*I
def W(S, G): tau = (G-Gs)*arb("-0.3")+ts; return side(-S, G, tau, S*arb("0.02")+gs)+side(S, G, tau, S*arb("-0.02")+gs)+(S*S*sqrt(1-S*S))*(arb(2)/3)-2*tau+tau*G*(1/m)
ball = lambda a, b: arb((a+b)/2, (b-a)/2*1.0000001+1e-15); O, one = arb(0), arb(1)
w = W(T(O, O, O), T(Gs, one, O)); print("W(0,G_*) =", w.v[0].str(5), "  W_G(0,G_*) =", w.v[1].str(5))
def cover(ok, st, name):
    n = 0; st = [st]
    while st:
        B = st.pop(); n += 1
        if ok(*B): continue
        k = max(range(0, len(B), 2), key=lambda k: B[k+1]-B[k]); assert B[k+1]-B[k] > 1e-5 and n < 60000, (name, "FAILED", B); c = (B[k]+B[k+1])/2; X, Y = list(B), list(B); X[k+1] = Y[k] = c; st += [X, Y]
    print(name, "proved,", n, "boxes", flush=True)
g1, g2 = float((4*m).lower())-1e-9, .4278800001
cover(lambda a, b: bool(W(T(O, O, O), T(ball(a, b), one, O)).v[2] < arb("-4.5")), [g1, g2], "W_GG(0,G)<-4.5 on [4m,.42788]:")
cover(lambda a, b, c, d: bool(W(T(ball(c, d), one, O), T(ball(a, b), O, O)).v[2] < 0), [g1, g2, 0., .15], "W_SS<0 for 0<=S<=.15:")
cover(lambda a, b, c, d: bool(W(T(ball(c, d), one, O), T(ball(a, b), O, O)).v[1] < 0), [g1, g2, .15, .3000001], "W_S<0 for .15<=S<=.3:")
def adm(a, b, c, d):                                                                                 # y2^+ > G+2tau, y2^+- < 1, y2^- <= y2^+
    G, S = ball(a, b), ball(c, d); tau = ts-arb("0.3")*(G-Gs); y = [G+tau+(tau*(2*G+tau)+((G+z*S)/2)**2+2*(gs+z*S*arb("0.02"))).sqrt() for z in (1, -1)]; return bool(y[0] > G+2*tau and y[0] < 1 and y[1] < 1)
cover(adm, [g1, g2, 0., .3000001], "y2^+>G+2tau, y2^+-<1:")
