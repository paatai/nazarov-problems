# Curated by Paata Ivanisvili
"""External input (P): ||<P_j(X),D>||_2 <= L_j = 5.5 j! 22.3^{(j-3)/2}, j = 3,4,5 (isotropic log-concave X),
from arXiv:2610.07728v3, Theorem 3.2.  Only the induction steps k = 2,3,4 of its Proposition 3.1 are needed.
We re-derived Proposition 3.1 by hand; here its scalar criterion is certified for these three steps:
 q(u)[ alpha h_j/h_k phi(u) - (A k^2+(A-3)k+2) u - 2 d_k sqrt(u)/sqrt(h_k) ] > 2j^2-j+2 + 2 d_j/sqrt(h_j phi(u)),  0<=u<=1,
 j = k+1, A = 4/(1-alpha)-2, q = -phi'/phi, d_l = sum_{m=2}^{l-1} C(l,m) sqrt(h_m h_{l-m+1}), h_1=1, h_2=8, h_d = 30.25*22.3^{d-3} (d!)^2."""
from math import comb, factorial
from base import *
ctx.prec = 128
h = {1: Fr(1), 2: Fr(8)}
for d in (3, 4, 5): h[d] = Fr(121, 4)*Fr(223, 10)**(d-3)*factorial(d)**2
def dl(l): return sum((comb(l, m)*A(h[m]*h[l-m+1]).sqrt() for m in range(2, l)), A(0))
def step(k, alpha, U, dU, ddU, vmin):
    """phi = inverse of U on [vmin,1]; U(1)=0, U(vmin)>=1, U' < 0, U'' < 0 there (so phi decreasing, concave)"""
    j = k+1; a = A(alpha); AA = 4/(1-a)-2; dk, dj = dl(k), dl(j)
    assert U(Fr(1)) == 0 and U(vmin) >= 1
    st = [(vmin, Fr(1))]; cnt = 0; worst = None
    while st:
        lo_, hi_ = st.pop(); X = A(lo_).union(A(hi_))
        ok = lt(dU(X), 0) and lt(ddU(X), 0)
        if ok:
            # u = U(v): decreasing in v, so enclose by endpoint values; only u in [0,1] matters
            ulo, uhi = U(hi_), min(U(lo_), Fr(1))
            if ulo > 1: continue
            u0 = A(max(ulo, Fr(0))); u = u0.union(A(uhi)); su = u0.sqrt().union(A(uhi).sqrt()); q = -1/(X*dU(X))
            left = q*(a*A(h[j]/h[k])*X - (AA*k*k+(AA-3)*k+2)*u - 2*dk/A(h[k]).sqrt()*su)
            d = left - (2*j*j-j+2) - 2*dj/(A(h[j])*X).sqrt()
            if gt(d, 0): cnt += 1; worst = float(d.lower()) if worst is None else min(worst, float(d.lower())); continue
        assert hi_-lo_ > Fr(1, 2**24), (k, float(lo_), 'not certified'); m = (lo_+hi_)/2; st += [(lo_, m), (m, hi_)]
    print("step k=%d -> h_%d = %s : criterion PROVED (%d pieces, least certified margin %.4g)" % (k, j, float(h[j]), cnt, worst))
R = lambda f: (A(f) if not isinstance(f, arb) else f)
def poly(c):                       # exact on Fractions, enclosure on balls
    def f(v):
        r = 0 if isinstance(v, Fr) else A(0)
        for x in reversed(c): r = r*v + (x if isinstance(v, Fr) else A(x))
        return r
    return f
def der(c): return [i*x for i, x in enumerate(c)][1:]
c3 = [Fr(7, 117)*x for x in (1, 64, -65)]
step(2, Fr(7, 13), poly(c3), poly(der(c3)), poly(der(der(c3))), Fr(1, 2))
P, Q = Fr(446, 165), Fr(281, 8415)
c = [Q-(P+Q)*Fr(1, 18**3), P-(P+Q)*Fr(3*17, 18**3), -(P+Q)*Fr(3*17**2, 18**3), -(P+Q)*Fr(17**3, 18**3)]
for k in (3, 4): step(k, Fr(17, 33), poly(c), poly(der(c)), poly(der(der(c))), Fr(4, 7))
for j in (3, 4, 5): print("L_%d = %s" % (j, (A(h[j]).sqrt()).str(8, radius=False)))
