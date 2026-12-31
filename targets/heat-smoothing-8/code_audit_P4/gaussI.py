# Curated by Paata Ivanisvili
# exact test of (I) in Gauss space on Gaussian M = exp(-al x^2/2 + b x): M_s = P_s exp(m + s eta), eta quadratic, two averages: J = E (P_{rho+c s} M_s^r)^q. c* = largest root of min_eta (log J)''.
from mpmath import mp, mpf, exp, log, matrix, sqrt
import itertools
mp.dps=70; h=mpf(10)**(-14)
def P(A,B,C,s): s2=1-exp(-2*s); D=1+A*s2; return A*exp(-2*s)/D,B*exp(-s)/D,C+B*B*s2/(2*D)-log(D)/2
def F(s,al,b,rho,c,r,q):
    A,B,C=P(al,b,mpf(0),s); A,B,C=P(r*A,r*B,r*C,rho+c*s); A,B,C=q*A,q*B,q*C; return C+B*B/(2*(1+A))-log(1+A)/2
def S(al,b,rho,c,r,q):
    f=lambda x,y,z: F(x,al+y,b+z,rho,c,r,q); hs=[h,h*max(1,abs(al)),h*max(1,abs(b))]; H=matrix(3,3)
    for i in range(3):
        for j in range(3):
            def g(u,v): d=[0,0,0]; d[i]+=u*hs[i]; d[j]+=v*hs[j]; return f(*d)
            H[i,j]=(g(1,1)-g(1,-1)-g(-1,1)+g(-1,-1))/4 if i!=j else (g(1,0)-2*g(0,0)+g(-1,0)) if False else (f(*[hs[k]*(k==i) for k in range(3)])-2*f(0,0,0)+f(*[-hs[k]*(k==i) for k in range(3)]))
    a,b1,c1=H[1,1],H[1,2],H[2,2]; det=a*c1-b1*b1; u,v=H[0,1],H[0,2]
    return (H[0,0]-(u*u*c1-2*u*v*b1+v*v*a)/det)/hs[0]**2, det>0 and a>0
def cstar(al,b,rho,r,q):
    y=[S(al,b,rho,mpf(c),r,q) for c in (0,1,2)]; assert all(t[1] for t in y); y=[t[0] for t in y]; C=y[0]; A=(y[2]-2*y[1]+y[0])/2; B=(y[1]-y[0]-A)/2
    d=B*B-A*C; return (-B+sqrt(d))/A if d>0 and A>0 else (mpf(0) if A>0 else mpf('inf')),A,B,C
for r,q in ((1.5,1.5),(1.2,1.2),(1.8,1.8),(2,1.5)):
    best=(mpf(-1),None)
    for al in [mpf(-1)/10]+[mpf(10)**k for k in (-2,-1,0,1,2,3,4,6)]:
        for rho in [mpf(10)**(-k) for k in (0,1,2,3,4,6,8)]+[mpf(3)/10,mpf(3)]:
            for b in (0,1,100,10**8):
                c=cstar(al,mpf(b),rho,mpf(r),mpf(q))
                if c[0]>best[0]: best=(c[0],(al,b,rho))
    print("r=%.1f q=%.1f: largest c* over the grid = %s at (alpha,b,rho) = %s"%(r,q,mp.nstr(best[0],6),[mp.nstr(mpf(x),3) for x in best[1]]))
