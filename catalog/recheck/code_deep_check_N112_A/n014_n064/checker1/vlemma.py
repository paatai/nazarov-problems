# Curated by Paata Ivanisvili
"""Lemma L6 (SYSTEM.md 3.4): V<=alpha Delta+beta n in the mean position.  Data: data/vlines.json, lines with alpha,beta,gamma and tests (w,k,c,b).
w is piecewise linear, nonnegative, nondecreasing, w(0)=0, given by its nodes x_i and slopes m_i (exact decimals), last piece continued; H=int_1^x w du/u, F=int_0^x w^2, t=x-1,
Q(x)=2(H^2-(H-kt)^2/(1+ct))-F/x.  Proved for all x>0:   alpha(t-log x)+beta+gamma t+sum b_j Q_j(x)-t^2>0   (b_j>=0, 0<=c_j<1).
usage: python3 vlemma.py"""
import json, os, math
from fractions import Fraction as Fr
from flint import arb, fmpq
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = lambda f: arb(fmpq(f.numerator, f.denominator))
class W:
    def __init__(self, xs, ms):
        self.X = X = [Fr(str(x)) for x in xs]; self.M = M = [Fr(str(m)) for m in ms]; n = len(X); assert X[0] == 0 and len(M) == n-1 and all(m >= 0 for m in M) and all(a < b for a, b in zip(X, X[1:]))
        w = [Fr(0)]
        for i in range(n-1): w.append(w[-1]+M[i]*(X[i+1]-X[i]))
        self.a = [w[i]-M[i]*X[i] for i in range(n-1)]; assert self.a[0] == 0
        F = [Fr(0)]
        for i in range(n-1): F.append(F[-1]+self.pF(i, X[i+1])-self.pF(i, X[i]))
        self.Xa, self.Ma, self.aa, self.Fa = [A(z) for z in X], [A(z) for z in M], [A(z) for z in self.a], [A(z) for z in F]
        H = [arb(0)]
        for i in range(n-1): H.append(H[-1]+self.Ma[i]*(self.Xa[i+1]-self.Xa[i])+(self.aa[i]*(self.Xa[i+1]/self.Xa[i]).log() if self.a[i] != 0 else 0))
        k = max(i for i in range(n-1) if X[i] <= 1); h1 = H[k]+self.Ma[k]*(1-self.Xa[k])+(-self.aa[k]*self.Xa[k].log() if self.a[k] != 0 else 0); self.H = [h-h1 for h in H]
    def pF(self, i, x): a, m = self.a[i], self.M[i]; return a*a*x+a*m*x*x+m*m*x**3/3
    def piece(self, x): return max(i for i in range(len(self.M)) if float(self.X[i]) <= x)
    def ball(self, x, i):
        """w,H,F on a ball x inside the piece i"""
        a, m, x0 = self.aa[i], self.Ma[i], self.Xa[i]; H = self.H[i]+m*(x-x0)
        if self.a[i] != 0: H += a*(x/x0).log()
        p = lambda y: a*a*y+a*m*y*y+m*m*y**3/3
        return a+m*x, H, self.Fa[i]+p(x)-p(x0)
def prove_line(L, depth=60):
    al, be, ga = A(Fr(repr(L['alpha']))), A(Fr(repr(L['beta']))), A(Fr(repr(L['gamma']))); T = [(W(z['x'], z['m']), A(Fr(repr(z['k']))), A(Fr(repr(z['c']))), A(Fr(repr(z['b'])))) for z in L['tests']]
    assert L['alpha'] >= 0 and L['beta'] >= 0 and all(z['b'] >= 0 and 0 <= z['c'] < 1 and z['k'] >= 0 for z in L['tests'])
    nodes = sorted(set([z for w, _, _, _ in T for z in w.X if z > 0]+[Fr(1)])); cnt = 0
    def val(x, idx, der):
        t = x-1; g = al*(t-x.log())+be+ga*t-t*t; d = al*(1-1/x)+ga-2*t if der else None
        for (w, k, c, b), i in zip(T, idx):
            wx, H, F = w.ball(x, i); r = H-k*t; q = 1+c*t; g += b*(2*(H*H-r*r/q)-F/x)
            if der: d += b*(2*(2*H*wx/x-2*r*(wx/x-k)/q+c*r*r/(q*q))-wx*wx/x+F/(x*x))
        return g, d
    # (i) 0<x<=x0: -log x>=-log x0 ; all w are linear through 0 there
    x0 = Fr(1, 1000); assert nodes[0] > x0; x = arb(0).union(A(x0)); t = x-1; g = be+ga*t-t*t+al*(t-A(x0).log())
    for w, k, c, b in T: H = w.H[0]+w.Ma[0]*x; g += b*(2*(H*H-(H-k*t)**2/(1+c*t))-w.Ma[0]**2*x*x/3)
    if not bool(g > 0): return False, 'near 0'
    # (ii) x0<=x<=2000, piece by piece; mean value form
    pts = [x0]+[z for z in nodes if z > x0]+[Fr(2000)]
    for a, b_ in zip(pts, pts[1:]):
        idx = [w.piece(float(a+b_)/2) for w, _, _, _ in T]; st = [(A(a), A(b_), 0)]
        while st:
            p, q, dp = st.pop(); cnt += 1; x = p.union(q); g, d = val(x, idx, True)
            if bool(g > 0): continue
            m = arb(((p+q)/2).mid()); gm, _ = val(m, idx, False)
            if bool(gm+d*(x-m) > 0): continue
            if dp > depth: return False, float(m.mid())
            st += [(p, m, dp+1), (m, q, dp+1)]
    # (iii) x>=2000: divide by x^2, y=1/x, 0<=-y log y<=log(2000)/2000; t-log x>=0 is dropped
    y = arb(0).union(arb(1)/2000); yl = arb(0).union(arb(2000).log()/2000); s = 1-y; g = be*y*y+ga*s*y-s*s
    for w, k, c, b in T:
        i = len(w.M)-1; a, m, x_ = w.aa[i], w.Ma[i], w.Xa[i]; h = (w.H[i]-m*x_-a*x_.log())*y+m+a*yl; p0 = a*a*x_+a*m*x_**2+m*m*x_**3/3
        r = h-k*s; g += b*(2*(h*h-(r*r*y/(y+c*s) if bool(c > 0) else r*r))-((w.Fa[i]-p0)*y**3+a*a*y*y+a*m*y+m*m/3))
    return bool(g > 0), cnt
def lines():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vlines.json')
    return json.load(open(p if os.path.exists(p) else os.path.join(HERE, 'data', 'vlines.json')))['lines']
if __name__ == '__main__':
    for L in lines(): print('V<=%r Delta+%r n:' % (L['alpha'], L['beta']), *prove_line(L), flush=True)
