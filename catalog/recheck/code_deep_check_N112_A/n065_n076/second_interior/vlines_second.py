# Curated by Paata Ivanisvili
"""own proof of (3.4) for the four lines of data/vlines.json: alpha(x-1-log x)+beta+gamma(x-1)+sum b_jQ_j(x)-(x-1)^2>0 for all x>0,
Q=2(H^2-(H-kt)^2/(1+ct))-F/x, t=x-1, H=int_1^x w du/u, F=int_0^x w^2, w piecewise linear (nodes, slopes), w(0)=0.
Method: on a cell every term is bounded with monotone functions (w, H, F increase) and Taylor of order one around the midpoint with an interval derivative."""
import json, sys
from consts import *
class WF:
    def __init__(s, z):
        s.x = [q(a) for a in z['x']]; s.m = [q(a) for a in z['m']]; s.w = [fmpq(0)]
        for i, m in enumerate(s.m): s.w.append(s.w[-1]+m*(s.x[i+1]-s.x[i]))
        assert s.x[0] == 0 and all(m >= 0 for m in s.m) and all(a < b for a, b in zip(s.x, s.x[1:])); s.k, s.c, s.b = q(repr(z['k'])), q(repr(z['c'])), q(repr(z['b'])); assert s.b >= 0 and 0 <= s.c < 1
        s.c0 = [s.w[i]-s.m[i]*s.x[i] for i in range(len(s.m))]; assert s.c0[0] == 0          # w=c0+m x on piece i
        pr = lambda i, x: s.c0[i]**2*x+s.c0[i]*s.m[i]*x*x+s.m[i]**2*x**3/3; s.pr = pr; s.F = [fmpq(0)]
        for i in range(len(s.m)): s.F.append(s.F[-1]+pr(i, s.x[i+1])-pr(i, s.x[i]))
        s.h = [None]*len(s.m); one = s.at(fmpq(1)); acc = arb(0); G = [arb(0)]
        for i in range(len(s.m)): a = arb(0) if i == 0 else arb(s.c0[i])*(arb(s.x[i+1])/arb(s.x[i])).log(); G.append(G[-1]+arb(s.m[i])*(arb(s.x[i+1])-arb(s.x[i]))+a)
        s.G = G; s.sh = arb(0); s.sh = s.H(arb(1), one)
    def at(s, x): return max(i for i in range(len(s.m)) if s.x[i] <= x)
    def H(s, x, i): return s.G[i]+arb(s.m[i])*(x-arb(s.x[i]))+(arb(s.c0[i])*(x/arb(s.x[i])).log() if s.c0[i] != 0 else 0)-s.sh
    def W(s, x, i): return arb(s.c0[i])+arb(s.m[i])*x
    def Fx(s, x, i): a, m = arb(s.c0[i]), arb(s.m[i]); return arb(s.F[i]-s.pr(i, s.x[i]))+a*a*x+a*m*x*x+m*m*x**3/3
def total(L, T, x, ii, der=False):
    al, be, ga = [arb(q(repr(L[k]))) for k in ('alpha', 'beta', 'gamma')]; t = x-1; v = al*(t-x.log())+be+ga*t-t*t; d = al*(1-1/x)+ga-2*t
    for s, i in zip(T, ii):
        w, H, F = s.W(x, i), s.H(x, i), s.Fx(x, i); k, c, b = arb(s.k), arb(s.c), arb(s.b); u = H-k*t; r1 = 1+c*t; v += b*(2*(H*H-u*u/r1)-F/x)
        if der: Hp = w/x; d += b*(4*H*Hp-4*u*(Hp-k)/r1+2*c*u*u/r1**2-w*w/x+F/x**2)
    return (v, d) if der else v
def line(L):
    T = [WF(z) for z in L['tests']]; nodes = sorted({x for s in T for x in s.x if x > 0}|{fmpq(1)}); a, b = fmpq(1, 500), fmpq(5000); assert nodes[0] > a and nodes[-1] < b; cnt = 0; al, be, ga = [arb(q(repr(L[k]))) for k in ('alpha', 'beta', 'gamma')]
    # (0,a]: all w=m_0x; H(x)=G-s.sh+m0 x, F/x=m0^2x^2/3; -log x>=-log a; |H|,|H-kt| in balls
    x = cell(0, a); t = x-1; v = al*(t-arb(a).log())+be+ga*t-t*t
    for s in T: m = arb(s.m[0]); H = m*x-s.sh; u = H-arb(s.k)*t; v += arb(s.b)*(2*(H*H-u*u/(1+arb(s.c)*t))-m*m*x*x/3)
    if not bool(v > 0): return False, 'left'
    pts = [a]+[x for x in nodes if x > a]+[b]
    for p, r_ in zip(pts, pts[1:]):
        ii = [s.at(p) for s in T]; st = [(p, r_)]
        while st:
            y, z = st.pop(); cnt += 1; X = cell(y, z); m = (y+z)/2; g, d = total(L, T, X, ii, True)
            if bool(g > 0) or bool(total(L, T, arb(m), ii)+d*(X-arb(m)) > 0): continue
            if z-y < fmpq(1, 10**12)*z: return False, float(arb(m))
            st += [(y, m), (m, z)]
    # [b,infinity): divide by x^2; y=1/x in (0,1/b], x log-terms: log(x)/x<=log(b)/b
    y = cell(0, 1/arb(b)); lg = cell(0, arb(b).log()/arb(b)); s1 = 1-y; v = be*y*y+ga*s1*y-s1*s1+al*(s1*y-lg*y)
    for s in T:
        i = len(s.m)-1; c0, m, x0 = arb(s.c0[i]), arb(s.m[i]), arb(s.x[i]); h = m+c0*lg+(s.G[i]-m*x0-c0*x0.log()-s.sh)*y; u = h-arb(s.k)*s1; c = arb(s.c); f = m*m/3+c0*m*y+c0*c0*y*y+arb(s.F[i]-s.pr(i, s.x[i]))*y**3; v += arb(s.b)*(2*(h*h-(u*u/(y+c*s1)*y if s.c > 0 else u*u))-f)
    return bool(v > 0), cnt
if __name__ == '__main__':
    for L in json.load(open('/tmp/w65/rel/interior/data/vlines.json'))['lines']: print('V<=%r Delta+%r n:' % (L['alpha'], L['beta']), *line(L), flush=True)
