# Curated by Paata Ivanisvili
"""Second proof of the lines V<=alpha Delta+beta n (E tau=Id), written from the statement in LEMMA_29_30.md: for all x>0, t=x-1,
Phi=alpha(t-log x)+beta+gamma t+sum b[2H^2-2(H-kt)^2/(1+ct)-F/x]-t^2>0;  w piecewise linear, >=0, nondecreasing, w(0)=0; H=int_1^x w/u du, F=int_0^x w^2.
Exact nodes; derivatives by power series arithmetic of order one.   usage: python3 vlines2.py"""
import json, os
from flint import arb, arb_series, fmpq, ctx
ctx.prec = 100; HERE = os.path.dirname(os.path.abspath(__file__))
def q(s):
    s = s if isinstance(s, str) else repr(s); a, _, b = s.partition('.'); return fmpq(int(a+b), 10**len(b))
class Test:
    def __init__(s, z):
        s.x = [q(v) for v in z['x']]; s.m = [q(v) for v in z['m']]; s.k, s.c, s.b = q(z['k']), q(z['c']), q(z['b']); n = len(s.m)
        assert s.x[0] == 0 and len(s.x) == n+1 and all(s.x[i] < s.x[i+1] for i in range(n)) and min(s.m) >= 0 and s.b >= 0 and 0 <= s.c < 1
        s.a = []; w = fmpq(0); s.F = [fmpq(0)]                      # w=a+m x on piece i; F at the nodes
        for i in range(n):
            a = w-s.m[i]*s.x[i]; s.a.append(a); G = lambda y: a*a*y+a*s.m[i]*y*y+s.m[i]**2*y**3/3; s.F.append(s.F[-1]+G(s.x[i+1])-G(s.x[i])); w = a+s.m[i]*s.x[i+1]
        assert s.a[0] == 0
        P = lambda i, y: arb(s.m[i]*y)+(arb(s.a[i])*arb(y).log() if s.a[i] != 0 else 0); K = [arb(0)]      # H=K_i+m x+a log x on piece i, continuous, H(1)=0
        for i in range(1, n): K.append(K[-1]+P(i-1, s.x[i])-P(i, s.x[i]))
        j = max(i for i in range(n) if s.x[i] <= 1); h = K[j]+P(j, fmpq(1)); s.K = [v-h for v in K]
    def piece(s, y): return max(i for i in range(len(s.m)) if s.x[i] <= y)
def series(L, T, idx, x):
    X = arb_series([x, 1], 2); lx = X.log(); t = X-1; f = arb(q(L['alpha']))*(t-lx)+arb(q(L['beta']))+arb(q(L['gamma']))*t-t*t
    for s, i in zip(T, idx):
        a, m = arb(s.a[i]), arb(s.m[i]); H = m*X+a*lx+s.K[i]; r = H-arb(s.k)*t; y = arb(s.x[i]); F = arb(s.F[i])-(a*a*y+a*m*y*y+m*m*y**3/3)+a*a*X+a*m*X*X+m*m*X*X*X*arb(fmpq(1, 3))
        f = f+arb(s.b)*(2*H*H-2*r*r/(1+arb(s.c)*t)-F/X)
    return f[0], f[1]
def prove(L):
    T = [Test(z) for z in L['tests']]; al, be, ga = [arb(q(L[k])) for k in ('alpha', 'beta', 'gamma')]; assert al >= 0 and be >= 0 and ga >= 0
    e = fmpq(1, 1000); assert all(s.x[1] > e for s in T)
    x = arb(0).union(arb(e)); t = x-1; f = al*(t-arb(e).log())+be+ga*t-t*t                                   # 0<x<=.001
    for s in T: H = s.K[0]+arb(s.m[0])*x; f += arb(s.b)*(2*H*H-2*(H-arb(s.k)*t)**2/(1+arb(s.c)*t)-arb(s.m[0])**2*x*x/3)
    if not f > 0: return None
    u = arb(0).union(arb(fmpq(1, 2000))); l = arb(0).union(arb(2000).log()/2000); f = ga*u*(1-u)-(1-u)**2       # x>=2000, divided by x^2; u=1/x, l=log(x)/x
    for s in T:
        a, m, y = arb(s.a[-1]), arb(s.m[-1]), arb(s.x[-2]); h = m+a*l+s.K[-1]*u; r = h-arb(s.k)*(1-u); c = arb(s.c); d = u/(u+c*(1-u)) if s.c > 0 else arb(1)
        f += arb(s.b)*(2*h*h-2*r*r*d-(m*m/3+a*m*u+a*a*u*u+(arb(s.F[-2])-(a*a*y+a*m*y*y+m*m*y**3/3))*u**3))
    if not f > 0: return None
    P = sorted(set([e, fmpq(1), fmpq(2000)]+[v for s in T for v in s.x[:-1] if v > e])); cnt = 0
    for p0, p1 in zip(P, P[1:]):
        idx = [s.piece((p0+p1)/2) for s in T]; st = [(p0, p1)]
        while st:
            a, b = st.pop(); cnt += 1; m = (a+b)/2; r = (b-a)/2; d = series(L, T, idx, arb(a).union(arb(b)))[1]; v = series(L, T, idx, arb(m))[0]
            if v-abs(d)*arb(r) > 0: continue
            if r < fmpq(1, 10**9): return None
            st += [(a, m), (m, b)]
    return cnt
if __name__ == '__main__':
    for L in json.load(open(os.path.join(HERE, 'vlines.json')))['lines']: c = prove(L); print('V <= %s Delta + %s n: %s' % (L['alpha'], L['beta'], 'PROVED (%d intervals)' % c if c else 'FAILED'), flush=True)
