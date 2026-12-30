# Curated by Paata Ivanisvili
# Lemma 5.2 on the whole space (m_0 = 0): min_H int |r/2 H - phi'/2 K0|^2 |K0|^(r-2) w  <=  1/4 int phi'' |K0|^r w ?
import numpy as np, itertools, sys
from numpy.polynomial.hermite_e import hermegauss
rng=np.random.default_rng(int(sys.argv[1]))
def gh(m):
    x,w=hermegauss(m); return x,w/np.sqrt(2*np.pi)
def caseG(n,p,tau,degK,degH,m):
    r=p/(p-1); L=np.exp(2*tau); A=(L+1)/2; B=(L-1)/2
    x,w=gh(m); ax=[np.sqrt(A)*x]*n+[np.sqrt(B)*x]*n
    g=np.meshgrid(*ax,indexing='ij'); W=np.ones(1)
    for _ in range(2*n): W=np.multiply.outer(W,w)
    W=W.ravel(); y=[g[j].ravel() for j in range(n)]; e=[g[n+j].ravel() for j in range(n)]
    z=[y[j]+1j*e[j] for j in range(n)]
    ph1=-L/2*sum(y[j]**2/A**2+e[j]**2/B**2 for j in range(n))+n/2*(L/A+L/B)
    ph2=sum(L*B/A**3*y[j]**2+L*A/B**3*e[j]**2 for j in range(n))-n/2*L*L/(A*B)**2
    def mon(D):
        out=[]
        for a in itertools.product(range(D+1),repeat=n):
            if sum(a)<=D:
                v=np.ones_like(z[0])
                for j in range(n): v=v*z[j]**a[j]
                out.append(v)
        return out
    return r,W,ph1,ph2,mon(degK),mon(degH)
def caseT(n,p,tau,degK,degH,m):
    r=p/(p-1); x,w=gh(m); t=np.arange(m)*2*np.pi/m+0.013
    ax=[t]*n+[np.sqrt(tau)*x]*n; g=np.meshgrid(*ax,indexing='ij'); W=np.ones(1)
    for _ in range(n): W=np.multiply.outer(W,np.full(m,1/m))
    for _ in range(n): W=np.multiply.outer(W,w)
    W=W.ravel(); y=[g[j].ravel() for j in range(n)]; e=[g[n+j].ravel() for j in range(n)]
    z=[y[j]+1j*e[j] for j in range(n)]
    ph1=-sum(e[j]**2 for j in range(n))/(2*tau**2)+n/(2*tau); ph2=sum(e[j]**2 for j in range(n))/tau**3-n/(2*tau**2)
    def mon(D):
        return [np.exp(1j*sum(a[j]*z[j] for j in range(n))) for a in itertools.product(range(-D,D+1),repeat=n) if sum(abs(q) for q in a)<=D]
    return r,W,ph1,ph2,mon(degK),mon(degH)
def ratio(data):
    r,W,ph1,ph2,MK,MH=data
    c=(rng.normal(size=len(MK))+1j*rng.normal(size=len(MK)))
    nk=np.array([np.sqrt(np.sum(W*np.abs(v)**2)) for v in MK]); K=sum(ci/s*v for ci,s,v in zip(c,nk,MK))
    a=np.abs(K); S=np.sqrt(W*a**(r-2)); M=np.array([v*S for v in MH]).T; M=M/np.linalg.norm(M,axis=0)
    b=ph1*K*S/2; sol=np.linalg.lstsq(M,b,rcond=1e-11)[0]; res=np.sum(np.abs(M @ sol-b)**2)
    return res/(np.sum(W*ph2*a**r)/4)
jobs=[('G',1,14,60 if False else 200),('T',1,14,200),('G',2,8,26),('T',2,6,26)]
for case,n,dH,m in jobs:
    f=caseG if case=='G' else caseT
    for p in (2.0,2.5,4.0,12.0):
        for tau in (0.15,0.6):
            dK=3 if n==1 else 2
            D=f(n,p,tau,dK,dH,m)
            rr=[ratio(D) for _ in range(6 if n==1 else 3)]
            print('case',case,'n=%d p=%g tau=%.2f ratios:'%(n,p,tau),' '.join('%.4f'%q for q in rr),flush=True)
# control: p < 2 must be able to exceed 1
for p in (1.3,1.6):
    D=caseG(1,p,0.6,3,14,200); print('control G n=1 p=%g:'%p,' '.join('%.4f'%ratio(D) for _ in range(8)))
