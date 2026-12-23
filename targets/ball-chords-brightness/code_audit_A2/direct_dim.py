# Curated by Paata Ivanisvili
# Hostile audit A2: the contradiction behind Theorem 2' for d = n+1 = 3,...,6, rigorously on boxes and WITHOUT Lemmas 3, 4 and (5.1).  For every admissible point (Q,a,x) the proof gives
#   2 varrho >= Phi = Q A + b^{n+1} t^{(n+2)/2}/(2W)^n,  t = 1+kappa^2 x,  A = 2-b t^{-n/2} in [a,1),  W > 0,  and the new condition  a (1+x)^{-n/2} >= D.
# Verified: Phi > upper bound of 2 varrho.  Range (a): eta in [0.05, n/(n+1)], D >= exp(-n c_n eta), 2 varrho <= 2+eta log(2-exp(-n eta)).
# Range (b): Q >= (n+1)^n, D >= max(exp(-c_n(n-1+Q/(n+1)^{n+1})), dst^n), 2 varrho <= 4 (n>=3), 2.62 (n=2).  Control: without the new condition (only a >= D) the check must fail for n = 5.
import sys, time
from flint import arb, fmpq, ctx
ctx.prec = 64; R = lambda x, y=1: arb(fmpq(x, y)); L2 = arb(2).log(); cn = {2: 2*L2, 3: R(3, 2), 4: R(2, 3)*(1+2*L2), 5: R(5, 3)}; dst = {2: R(1, 5), 3: R(1, 5), 4: R(1, 5), 5: R(1, 6)}
def pw(x, k2): return x**(k2//2) if k2 % 2 == 0 else x**(k2//2)*x.sqrt()                  # x^{k2/2}
def low(n, Q0, q1, D, a0, a1, x0, x1, new=True):                                             # None: no admissible point; otherwise a lower bound of Phi for Q >= Q0, q >= q1
    if new and a1/pw(1+x0, n) < D: return None
    ka0 = a0/(2-a0); t0 = 1+ka0*ka0*x0; A = 2-(2-a0)/pw(t0, n)
    if A >= 1: return None
    W = 1-q1*a0/2+R(n+1, n)*x1*(a1/(2-a1)-q1*a1/2); return Q0*A+(2-a1)**(n+1)*pw(t0, n+2)/(2*W)**n   # a/(2-a)-q1 a/2 increases in a and is >= 0
def slab(n, Q0, q1, D, G, st, lim, new=True):
    D = D.lower(); xm = pw(1/D, 4)**1 if False else (1/D)**R(2, n)-1; xm = arb(int(float(xm.upper()))+1) if new else arb(4000); S = [(D, arb(1), arb(0), xm)]
    while S:
        a0, a1, x0, x1 = S.pop(); st[0] += 1; v = low(n, Q0, q1, D, a0, a1, x0, x1, new)
        if v is None or v > G: continue
        da, dx = float(a1-a0)/float(a0), float(x1-x0)/(.3+float(x0))
        if max(da, dx) < lim: return (float(a0), float(x0))
        if da > dx: c = ((a0+a1)/2).mid(); S += [(a0, c, x0, x1), (c, a1, x0, x1)]
        else: c = ((x0+x1)/2).mid(); S += [(a0, a1, x0, c), (a0, a1, c, x1)]
    return None
def rangea(n, e0, new=True):
    e1, st, h, k, t = R(n, n+1).upper(), [0], 2.0**-9, 0, time.time(); e = arb(e0)
    while e < e1:
        while True:
            f = (e+arb(h)).mid(); f = e1 if f > e1 else f; bad = slab(n, (1-e)**(-n), 1-f, (-n*cn[n]*f).exp(), (2+f*(2-(-n*f).exp()).log()).upper(), st, 2e-5, new)
            if bad is None: break
            h /= 2
            if h < 1e-5: return 'n=%d (a): not verified at eta=%.4f, a=%.3f, x=%.3f' % (n, float(e), *bad)
        k += 1; h = min(1.5*h, .02); e = f
    return 'n=%d (a): verified for %.2f <= eta <= n/(n+1), %d slabs, %d boxes, %.0f s' % (n, e0, k, st[0], time.time()-t)
def rangeb(n):
    Q, st, k, t = R((n+1)**n), [0], 0, time.time(); G = R(262, 100) if n == 2 else R(4); Qe = {2: 60, 3: 380, 4: 6000, 5: 10**5}[n]
    while Q < Qe:
        Q1 = (Q*R(101, 100)).mid(); Dm = (-cn[n]*(n-1+Q1/(n+1)**(n+1))).exp(); D = Dm if Dm > dst[n]**n else dst[n]**n; bad = slab(n, Q, (-(Q1.log())/n).exp().lower(), D, G, st, 1e-4)
        if bad: return 'n=%d (b): not verified at Q=%.1f' % (n, float(Q))
        k += 1; Q = Q1
    bad = slab(n, R(Qe), arb(0), dst[n]**n, G, st, 1e-4); return 'n=%d (b): %s for all Q >= %d, %d slabs, %d boxes, %.0f s' % (n, 'verified' if bad is None else 'NOT verified', (n+1)**n, k+1, st[0], time.time()-t)
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili\n'); sys.stdout.flush()
    for n in (2, 3, 4, 5): print(rangea(n, .05)); sys.stdout.flush(); print(rangeb(n)); sys.stdout.flush()
    print('control without the new condition:', rangea(5, .05, False))
