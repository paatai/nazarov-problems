"""Curated by Paata Ivanisvili.
Section 9.5 of constructor_A4.md: the exponent of R of every contribution, maximised over the scales lambda = R^a, n = R^b, rho = R^c (eps = 0), against the claimed
bounds and the range delta < min(alpha, 2-2 alpha); m = 2,...,5, alpha in steps of 1/12."""
from fractions import Fraction as Fr
import itertools
grid=[Fr(i,24) for i in range(25)]
def mx(f,cond): return max(f(*p) for p in itertools.product(grid,repeat=2) if cond(*p))
bad=0
for m in (2,3,4,5):
    for al in [Fr(i,12) for i in range(1,24)]:
        if al>=min(2,m): continue
        ka=1-al/2; T=2*m-2
        near=mx(lambda c,b:-al*b+(m-1)+c-m*b+(2*m-2*ka)*b,lambda c,b:b<=c); far=mx(lambda c,b:-al*b+(m-1)*(1-c)+(m-1)*(b-c)+(2*m-2*ka)*c,lambda c,b:b>=c)
        bdry=(m-1)+max(0,m-1-al)
        ii=max(near,far,bdry)
        # (iv) distant pairs (a=log lambda, b=log n, a<=b)
        if al<1:
            iv=max(mx(lambda a,b:m+m*b-al*b+al*a-al*b+(a-b)-2*ka*a,lambda a,b:a<=b),mx(lambda a,b:m+m*b-al*b+2*(al*a-al*b)-2*ka*a,lambda a,b:a<=b)); claim=max(2*m-2*al-1,2*m-3*al,T)
        else:
            iv=mx(lambda a,b:m+m*b-al*b+al*a-al*b-2*ka*a,lambda a,b:a<=b); claim=T
        v=[mx(lambda a,b:m-al*b-m*b+(2*m-2*ka)*b,lambda a,b:b<=a),max(m+(m-al)*a-2*ka*a for a in grid)]
        if al<1: v+=[max(m-2*(1-al)*a+(m-2*al)*a for a in grid),max(m-(1-al)*a-ka*a+(m-3*al/2)*a for a in grid)]; iii=max((m-2*al)+(m-1)+c-2*(1-al)*c for c in grid)
        else: iii=0
        ok=ii<=T and iv<=claim and max(v)<=T and iii<=max(2*m-2*al-1,T)
        main=2*m-2*al
        if al<1: ok=ok and claim<main and main-claim>=min(al,2-2*al)
        bad+=not ok
print("violations:",bad)
