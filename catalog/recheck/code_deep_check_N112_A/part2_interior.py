# Curated by Paata Ivanisvili
# Deep check N112 (reader A), arXiv:2612.41854, Section "An interior maximizing position": the two rows (n,h)=(90,1.81),(130,1.74), l=.45, seven rounds.
# Everything in ball arithmetic. The derivation shows that the bounds hold for every actual dimension N>=n.  Usage: python3 part2_interior.py
from flint import arb, fmpq, ctx
ctx.prec = 224
Q = fmpq; A = arb
l = A(Q(45,100))
for n, hq in [(90, Q(181,100)), (130, Q(174,100))]:
    h = A(hq)
    # auxiliary: x-1-log x >= .32 (x-1)^2 on [.45,h]: ratio decreasing in x, check at h ; (1+2/N)^(-N/2)<.38 for N>=n (decreasing to 1/e); N xi>=3.8
    assert (h-1-h.log())/(h-1)**2 > A(Q(32,100))
    assert (1+A(Q(2,n)))**(-A(Q(n,2))) < A(Q(38,100))
    assert Q(n*(4*n+10), (n+1)*(n+2)) > Q(38,10)
    D = -((1-l)*h.log() + (h-1)*l.log())/(2*(h-l)); d = (h-1)*(1-l)
    up = lambda z: A(z.upper())
    D, d = up(D), up(d)
    for it in range(7):
        L = A((-(A(Q(19,100))+D)).exp().lower()); u = L*(-A(Q(4,n))).exp(); v = (4+8*d)/n
        c = (2+u)/(2*u*(1+u)**2)
        b = 1 + c*v + A(Q(38,100))*(-A(4)).exp()/((n-1)*u)
        alpha = b*(1+(2*v).sqrt()+(4*h-A(Q(19,10)))/n)**A(Q(3,2))
        low = L**A(Q(3*n, n-1))
        if it < 6:
            if b-1 < D: D = up(b-1)
            if A(Q(625,100))*D < d: d = up(A(Q(625,100))*D)
    print('n=%d h=%s: alpha=%s  L^(3n/(n-1))=%s  delta<=n(b-1)=%s   alpha<h: %s, lower>.45: %s' % (n, float(hq.p)/float(hq.q), alpha.str(8), low.str(8), (n*(b-1)).str(8), alpha < h, low > l))
    assert alpha < h and low > l
print('printed: 1.763/.499/3.486 and 1.548/.526/2.850')
