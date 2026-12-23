# Curated by Paata Ivanisvili
# Tests in floating point (evidence only): (2.1) of the report for random measures with up to four values, and Lemma 2 for random zonal functions.
import sys, random
import numpy as np
from bands import wmax_num, wmax_up, Fr
random.seed(1); n=13; bad=near=0; ex=0.
for _ in range(6000):
    k=random.randint(2,4); z=sorted(random.uniform(.5,1.9) for _ in range(k)); p=[random.random()**random.choice([1,4,10]) for _ in range(k)]; s=sum(p); p=[q/s for q in p]
    s=sum(q*t**(n-1) for t,q in zip(z,p))**(1/(n-1)); z=[t/s for t in z]; R=max(z)*random.choice([1.,1.,1.05,1.2]); v=sum(q*t**n for t,q in zip(z,p)); w=sum(q*t**(n+2) for t,q in zip(z,p))
    if v<=1+1e-9: continue
    x=wmax_num(n,v,R)[1]; U=float(wmax_up(n,Fr(v),R,min(max(x,1e-3),.999999))); bad+=w>U*(1+1e-9); near+=w>.98*U; ex=max(ex,w/U)
print('(2.1): violations %d, largest quotient w0/bound %.9f, cases above 0.98: %d'%(bad,ex,near))
rng=np.random.default_rng(3)
def leg(n,K,x):
    V=[np.ones_like(x),np.array(x,float)]
    for k in range(1,K): V.append(((2*k+n-2)*x*V[k]-k*V[k-1])/(k+n-2))
    return V
mn=9e9; N=0
for n in (3,4,5,8,13):
    th,w=np.polynomial.legendre.leggauss(500); th=(th+1)*np.pi/2; x=np.cos(th); w=w*np.sin(th)**(n-2); w/=w.sum(); K=80; V=leg(n,K,x); nr=[(w*v*v).sum() for v in V]
    for _ in range(60):
        co=rng.normal(size=4)*rng.uniform(.02,.35); rho=np.exp(sum(c*V[2*k] for k,c in enumerate(co,1))); rho/=((w*rho**(n-1)).sum())**(1/(n-1)); r=rho.min(); a=rng.choice([1,2,n,n+2,.5]); fa=[(w*rho**a*v).sum() for v in V]; g=[(w*rho**(n-1)*v).sum() for v in V]
        for t in np.linspace(.02,np.pi-.02,60):
            P=leg(n,K,np.array([np.cos(t)])); s=(1-r**(n-1))*(w*(rho**a-r**a)).sum()+sum(P[l][0]*fa[l]*g[l]/nr[l] for l in range(2,K+1)); mn=min(mn,s); N+=1
print('Lemma 2: %d cases, smallest value of the left side %.3e'%(N,mn))
