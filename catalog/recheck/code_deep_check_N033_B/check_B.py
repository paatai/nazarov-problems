# Curated by Paata Ivanisvili
# N033, second reader: independent numerical checks of the text ARR-2026-2M2WDV9TGY8A4SVH v1 (ordinary, not interval arithmetic).
# (1) value iteration F -> min_b {2F(M(a,b))-Q(b)}, F = Q - t^5 D(t), D = Chebyshev interpolant on [0, s-1]; no control is taken from the text;
# (2) the inequalities of Lemma 3 on a grid; (3) the majorant property of Lemma 5 on random triples; (4) the inequality (16).
from mpmath import mp, mpf, sqrt, log, exp, pi, erfc, cos
import random, sys
mp.dps = 45
s = sqrt(mpf(3)); T0 = s-1
phi = lambda x: exp(-x*x/2)/sqrt(2*pi)
Q = lambda x: erfc(x/sqrt(mpf(2)))/2
N = int(sys.argv[1]) if len(sys.argv) > 1 else 48
xs = [cos(pi*(2*k+1)/(2*N)) for k in range(N)]
ts = [T0*(1+x)/2 for x in xs]
def coeffs(v):
    return [ (2 if j else 1)*sum(v[k]*cos(pi*j*(2*k+1)/(2*N)) for k in range(N))/N for j in range(N)]
def ev(c, t):                      # value and derivative of the interpolant at t
    x = 2*t/T0-1; b1 = b2 = d1 = d2 = mpf(0)
    for a in reversed(c[1:]):
        b1, b2, d1, d2 = 2*x*b1-b2+a, b1, 2*b1+2*x*d1-d2, d1
    return x*b1-b2+c[0], (b1+x*d1-d2)*2/T0
class F:
    def __init__(self, c): self.c = c
    def __call__(self, x):
        if x >= s or self.c is None: return Q(x), -phi(x)
        t = s-x; D, dD = ev(self.c, t)
        return Q(x)-t**5*D, -phi(x)+5*t**4*D+t**5*dD
def step(f):
    v = []; zz = []
    for t in ts:
        a = s-t; u = t/s; z = mpf(80)/100+mpf(42)/100*u+mpf(4)/5*u*u
        def G(z):
            h = t*z; b = a+2*h; d = 1+h*h; m = (a+h)/sqrt(d); fm, dm = f(m)
            return 2*fm-Q(b), log(-dm/phi(m)) + log(1-a*h)-mpf(3)/2*log(d)+(b*b-m*m)/2
        z0, z1 = z-mpf(1)/100, z+mpf(1)/100; g0, g1 = G(z0)[1], G(z1)[1]
        for _ in range(60):
            if g1 == g0 or abs(z1-z0) < mpf(10)**(-32): break
            z0, z1, g0 = z1, z1-g1*(z1-z0)/(g1-g0), g1; g1 = G(z1)[1]
        v.append((Q(a)-G(z1)[0])/t**5); zz.append(z1)
    return F(coeffs(v)), zz
f = F(None)
for it in range(22):
    f, zz = step(f)
    if it in (0, 1, 2, 5, 10, 15, 21): print(it+1, mp.nstr(1/(2*f(mpf(1))[0]), 26), mp.nstr(1/(2*f(mpf(1))[0])/sqrt(2*pi), 26))
print("text                ", "3.2238059003041692198040676", "1.2861124774389389977721573")
C = 1/(2*f(mpf(1))[0])
# (2) Lemma 3 on a grid
worst = {}
def upd(k, val):
    worst[k] = min(worst.get(k, mpf(10)), val)
K = 60
for i in range(1, K+1):
    t = T0*mpf(i)/K; a = s-t; u = t/s; zm = mpf(78)/100+mpf(42)/100*u+mpf(4)/5*u*u; zp = zm+mpf(1)/25
    def quant(z):
        h = t*z; b = a+2*h; d = 1+h*h; m = (a+h)/sqrt(d); U = 1+b*h; V = 1-a*h
        P = log(U)-mpf(3)/2*log(d)+(a*a-m*m)/2; R = log(V)-mpf(3)/2*log(d)+(b*b-m*m)/2 if V > 0 else None
        al = U/(2*d**mpf(1.5)); be = V/(2*d**mpf(1.5))
        # partial derivatives of P, R (h_a=-1/2, h_b=1/2)
        Pa = (-b/2)/U + mpf(3)/2*h/d + a - m*al; Pb = (h+b/2)/U - mpf(3)/2*h/d - m*be
        Rb = (-a/2)/V - mpf(3)/2*h/d + b - m*be
        return P, R, m, U, V, al, be, Pa/t**3, Pb/t**3, Rb/t**3, (s-m)/t
    for j in range(K+1):
        P, R, m, U, V, al, be, A, J, W, k = quant(zm+(zp-zm)*mpf(j)/K)
        for nm, val in (("V", V), ("k", mpf(1)/2-k), ("al", 1-al), ("be", mpf(1)/2-be), ("A", A-mpf(17)/25), ("J+1/2", J+mpf(1)/2), ("-1/5-J", -mpf(1)/5-J),
                        ("W", -W-mpf(3)/10-mpf(5)/32), ("(8)", (mpf(35)/16-A)*(-W-mpf(5)/32)-U/V*J*J)): upd(nm, val)
        P, R, m, U, V, al, be, A, J, W, k = quant(mpf(j)/K/2)
        if j: upd("part2/t^4", (P+mpf(17)/100*t**4*(1-k**4))/t**4)
        P, R, m, U, V, al, be, A, J, W, k = quant(mpf(1)/2+(zm-mpf(1)/2)*mpf(j)/K); upd("part3a/t^4", (R-mpf(5)/8*t**4*k**4)/t**4)
    P, R, m, U, V, al, be, A, J, W, k = quant(zp); upd("part3b/t^4", -R/t**4)
for k, v in worst.items(): print("%-12s %s" % (k, mp.nstr(v, 8)))
# (3) majorant property of H and (4)
def H(x): return 1/(1+max(x, mpf(0))**2) if x <= 1 else C*f(x)[0]
random.seed(1); mn = mpf(1); mn2 = mpf(1)
for _ in range(20000):
    x = mpf(random.uniform(-1, 3)); tau = mpf(random.random())**mpf(random.choice([0.5, 1, 2])); r = sqrt(1-tau*tau)
    if r < mpf(10)**(-6): continue
    val = 2*H(x)-H((x-tau)/r)-H((x+tau)/r); mn = min(mn, val)
    a = 1+T0*mpf(random.random()); b = a+(s-a)*mpf(random.random()); m = (a+b)/sqrt(4+(b-a)**2)
    mn2 = min(mn2, 2*f(m)[0]-f(a)[0]-f(b)[0])
print("min of 2H(x)-H(a)-H(b) on 20000 random triples:", mp.nstr(mn, 5), "; min for (16):", mp.nstr(mn2, 5))
