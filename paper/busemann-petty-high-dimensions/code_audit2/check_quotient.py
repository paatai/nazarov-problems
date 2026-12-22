# Curated by Paata Ivanisvili
# Remark 7.3(c) for several n: log rho_K = eps*Q, Q zonal of degree 4; quotient D(IK)/D(K,(IK)^o) against 6/((n+3)(n+4)).
import numpy as np
from mpmath import mp,mpf
import mpmath as m
mp.dps=30
def run(n,eps):
    lam=mpf(n-2)/2
    p4=lambda t:m.gegenbauer(4,lam,t)/m.gegenbauer(4,lam,1)
    # polynomial coefficients of p_k through three-term recursion
    P=[[mpf(1)],[mpf(0),mpf(1)]]
    for k in range(1,24):
        a=[mpf(0)]+[(2*k+n-2)*c for c in P[k]]; b=[k*c for c in P[k-1]]+[mpf(0)]*2
        P.append([(x-y)/(k+n-2) for x,y in zip(a,b)])
    pol=lambda c,t:m.polyval(c[::-1],t)
    dpol=lambda c:[i*c[i] for i in range(1,len(c))]
    # Gauss-Legendre nodes, weight (1-t^2)^((n-3)/2)
    import numpy.polynomial.legendre as L
    x,w=L.leggauss(120); xs=[mpf(float(z)) for z in x]; ws=[mpf(float(z)) for z in w]
    wt=[a*(1-t*t)**(mpf(n-3)/2) for a,t in zip(ws,xs)]; s=sum(wt); wt=[a/s for a in wt]
    c4=P[4]; dc4=dpol(c4)
    rho=[m.exp(eps*pol(c4,t)) for t in xs]
    drho=[r*eps*pol(dc4,t)*(-m.sqrt(1-t*t)) for r,t in zip(rho,xs)]
    # expansion of rho^{n-1}
    g=[mpf(0)]*25
    dim=lambda k:(2*k+n-2)*m.gamma(k+n-2)/(m.gamma(k+1)*m.gamma(n-1)) if k>0 else mpf(1)
    for k in range(0,25,2):
        mu=mpf(-1)**(k//2)
        for i in range(k//2): mu*=mpf(2*i+1)/(n-1+2*i)
        ck=dim(k)*sum(a*r**(n-1)*pol(P[k],t) for a,r,t in zip(wt,rho,xs))*mu
        for i,c in enumerate(P[k]): g[i]+=ck*c
    g1=dpol(g); g2=dpol(g1)
    volM=volI=V1=vK=mpf(0)
    for a,t,r,dr in zip(wt,xs,rho,drho):
        G=pol(g,t); G1=pol(g1,t); G2=pol(g2,t); s2=1-t*t
        h=1/G; ht=-G1/G**2; htt=2*G1**2/G**3-G2/G**2; hpp=s2*htt-t*ht
        volM+=a*h*(hpp+h)*(h-t*ht)**(n-2); volI+=a*G**n; vK+=a*r**n
        R=m.sqrt(r*r+dr*dr); ph=m.acos(t)+m.atan2(-dr,r); V1+=a*R/pol(g,m.cos(ph))*r**(n-2)
    return -m.log(volM*volI), n*m.log(V1)-(n-1)*m.log(vK)-m.log(volM)
for n in (3,4,5,8):
    e=mpf(1)/200; A,B=run(n,e); print(n,m.nstr(A/B,8),m.nstr(mpf(6)/((n+3)*(n+4)),8))
