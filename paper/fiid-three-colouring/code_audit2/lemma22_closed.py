# Lemma 2.2 on the closed interval [0,1]: x_n(t) -> x(t) uniformly, sup (1-t)g'(x_n(t)) -> max x g'/g < 1, Lipschitz constants bounded
from fractions import Fraction as F
from math import comb
def gpoly(d,k):
    # coefficients of g in x from (3.1)
    c=[F(0)]*d
    for j in range(2,k+1):
        for i in range(d):
            c[i]+=(-1)**j*(j-1)*comb(k,j)*comb(d-1,i)*F(j,k)**i*F(k-j,k)**(d-1-i)
    return [float(v) for v in c]
def ev(c,x):
    s=0.0
    for a in reversed(c): s=s*x+a
    return s
for d,k in ((3,3),(4,3),(6,4),(9,5),(12,6)):
    c=gpoly(d,k); dc=[i*c[i] for i in range(1,d)]
    m=max((lambda x:x*ev(dc,x)/ev(c,x))(i/20000) for i in range(20001))
    N=4000; T=[i/N for i in range(N+1)]; X=[1.0]*(N+1); DX=[0.0]*(N+1); out=[]
    for n in range(1,1201):
        DX=[-ev(c,X[i])+(1-T[i])*ev(dc,X[i])*DX[i] for i in range(N+1)]
        X=[(1-T[i])*ev(c,X[i]) for i in range(N+1)]
        if n in (10,50,200,600,1200): out.append((n,round(max((1-T[i])*ev(dc,X[i]) for i in range(N+1)),5),round(max(map(abs,DX)),3)))
    print((d,k),'max over (0,1] of x g\'/g =',round(m,5),' (n, sup_t (1-t)g\'(x_n(t)), sup_t |x_n\'(t)|):',out, ' x_n(1)=',X[N])
