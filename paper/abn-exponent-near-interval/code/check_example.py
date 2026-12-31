# Curated by Paata Ivanisvili
"""Tests (not proofs) of the whole inequality. For symmetric finite unions S, T the number delta(S,tT) is computed as
1 - (largest eigenvalue) of the time and band limiting operator on even functions (Gauss-Legendre nodes, python-flint).
D(t)/t with D(t) = (1/pi) log(delta(K,tK)/delta(S,tT)) approximates 2A(S,T)-1."""
import sys, math
from flint import arb, arb_mat, ctx
from martin import Martin

def nodes(a, b, n):
    out = []
    for k in range(n):
        x, w = arb.legendre_p_root(n, k, weight=True)
        out.append(((a+b)/2+(b-a)/2*x, (b-a)/2*w))
    return out

def delta(S, T, t, prec, n0, n1):
    """S, T: lists of (a,b) with 0 <= a: right halves of symmetric sets"""
    ctx.prec = prec; t = arb(t); pts = []
    for a, b in S:
        a = arb(a) if not isinstance(a, str) else arb(a); b = arb(b)
        pts += nodes(a, b, n0 if float(b)-float(a) > .3 else n1)
    n = len(pts); pi = arb.pi()
    def F(d):   # int_{tT} cos(2 pi d xi) dxi
        s = arb(0)
        for a, b in T:
            a = arb(a); b = arb(b)
            if d == 0: s += 2*t*(b-a)
            else: s += ((2*pi*t*b*d).sin()-(2*pi*t*a*d).sin())/(pi*d)
        return s
    sq = [w.sqrt() for _, w in pts]; M = arb_mat(n, n)
    for i in range(n):
        for j in range(i, n):
            d = pts[i][0]-pts[j][0] if i != j else arb(0)
            v = (F(d)+F(pts[i][0]+pts[j][0]))*sq[i]*sq[j]
            M[i, j] = (arb(1) if i == j else arb(0))-v.mid(); M[j, i] = M[i, j]
    M = M.mid() if hasattr(M, 'mid') else M
    x = arb_mat(n, 1, [sq[i]*(-4*pts[i][0]**2).exp() for i in range(n)]).mid()
    lam = None
    for it in range(6):
        y = M.solve(x, algorithm='approx') if True else None
        num = sum((y[i, 0]*x[i, 0] for i in range(n)), arb(0)); den = sum((y[i, 0]**2 for i in range(n)), arb(0))
        lam = (num/den).mid(); c = (1/den.sqrt()).mid()
        x = arb_mat(n, 1, [(y[i, 0]*c).mid() for i in range(n)])
    return lam

def full(H): return [(-b, -a) for a, b in H if a > 0]+[((-b if a == 0 else a), b) for a, b in H]

def run(name, S, T, ts):
    s = 2*Martin(full(S)).m(); u = 2*Martin(full(T)).m(); mS = 2*sum(b-a for a, b in S); mT = 2*sum(b-a for a, b in T)
    vals = []
    for t in ts:
        prec = int(16*t)+200; X = max(b for a, b in T); L1 = max([b-a for a, b in S if a > 0]+[0.])
        n0 = int(1.25*math.pi*t*X*.5)+60; n1 = 24+int(1.25*math.pi*t*X*L1)
        d = delta(S, T, t, prec, n0, n1); d0 = delta([(0, .5)], [(0, .5)], t, prec, int(t)+60, n1)
        vals.append(float((d0/d).log()/arb.pi()))
    sl = (vals[-1]-vals[0])/(ts[-1]-ts[0])
    print('%-34s D(t)/t at t=%d: %.4f  slope %.4f | 4m(S)m(T)-1 = %.4f | |S||T|-1 = %.4f' % (name, ts[-1], vals[-1]/ts[-1], sl, s*u-1, mS*mT-1), flush=True)

if __name__ == '__main__':
    K = (0, .5); ts = (20, 40, 60)
    def P(p, m): return [K, (.5+p, .5+p+m)]
    run('interval, interval', [K], [K], ts)
    run('S: K, T: p=.3, m=.1', [K], P(.3, .1), ts)
    run('S: p=.3,m=.1; T: the same', P(.3, .1), P(.3, .1), ts)
    run('S: p=.02,m=.05; T: the same', P(.02, .05), P(.02, .05), ts)
    run('S: p=.001,m=.05; T: the same', P(.001, .05), P(.001, .05), ts)
    run('S: p=.05,m=.05; T: p=1.5,m=.1', P(.05, .05), P(1.5, .1), ts)
    run('S: p=1,m=.1; T: p=2.3,m=.1', P(1, .1), P(2.3, .1), ts)
