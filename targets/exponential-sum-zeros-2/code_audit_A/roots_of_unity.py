# Curated by Paata Ivanisvili
# Audit: the sum p(z) = sum_k omega^k exp(omega^k z), omega = exp(2 pi i/n), = n * sum_{m = n-1 mod n} z^m/m! has a zero of order n-1 at 0 and n zeros on each of infinitely many circles.
# Printed: radii of the first circles, N(R)/R against the limit (n/pi) sin(pi/n) (perimeter of the convex hull of the frequencies / 2 pi), largest excess/r. The limit tends to 1 as n grows, so C >= 1.
import math
from flint import acb, acb_poly, ctx
for n in (3,5,8,12):
    R=60*n/ (2 if n>5 else 1); ctx.prec=int(8*R+300); M=int(3.2*R*1.35+80)
    # p = n * sum_{m = n-1 mod n} z^m/m!  = n z^{n-1} g(z^n)
    
    g=[]
    m=n-1; lf=acb(1)
    for j in range(1,n): lf=lf/j          # 1/(n-1)!
    RR=acb(R)
    while m<=M:
        g.append(lf); 
        for j in range(m+1,m+n+1): lf=lf*RR/j
        m+=n
    P=acb_poly(g); rt=sorted(abs(complex(x))**(1/n)*R for x in P.roots(maxprec=6*ctx.prec)); rt=[x for x in rt if x<=R]
    N=lambda r: n-1+n*sum(1 for x in rt if x<=r)
    best=max((n*(i+1)/x,x) for i,x in enumerate(rt))
    print('n=%d: first zeros at %s; N(R)/R=%.4f (R=%.0f), limit %.4f; max (N-(n-1))/r=%.4f at r=%.2f'%(n,[round(x,3) for x in rt[:3]],N(R)/R,R,n/math.pi*math.sin(math.pi/n),best[0],best[1]))
