# Curated by Paata Ivanisvili
# (1) algebraic identity behind Lemma 1 for random point masses (distinct triples)
# (2) multipliers beta_l: positivity and the uniform lower bound at l=0 for s slightly above n, kappa close to 2
import numpy as np
from scipy.special import loggamma
rng=np.random.default_rng(1)
def test_identity(d,s,kap,N=9):
    sp=s+kap; a=1-kap/2
    X=rng.normal(size=(N,d)); m=rng.uniform(0.2,1,N); W=rng.uniform(0,1,N)
    K=lambda v:v/np.linalg.norm(v)**(s+1); Kp=lambda v:v/np.linalg.norm(v)**(sp+1)
    n=lambda v:np.linalg.norm(v)
    L=0; T1=0; T2=0
    for x in range(N):
        for y in range(N):
            for z in range(N):
                if len({x,y,z})<3: continue
                X_,Y,Z=X[x],X[y],X[z]; w=m[x]*W[y]*m[y]*W[z]*m[z]
                B=.5*(K(Y-X_) @ Kp(Y-Z)+K(Z-X_) @ Kp(Z-Y))+a/(2*(sp-1))*((n(Y-Z)**(1-sp)-n(X_-Z)**(1-sp))*n(Y-X_)**(-s-1)+(n(Y-Z)**(1-sp)-n(X_-Y)**(1-sp))*n(Z-X_)**(-s-1))
                L+=B*w
                T1+=(K(Y-X_) @ Kp(Y-Z))*w
                T2+=a/(2*(sp-1))*(n(Y-Z)**(1-sp)-n(X_-Z)**(1-sp))*(W[y]-W[x])*n(Y-X_)**(-s-1)*m[x]*m[y]*W[z]*m[z]
    return L,T1+T2
for p in [(4,2.1,1.7),(5,2.05,1.8),(6,3.1,1.5)]:
    print('identity',p,test_identity(*p))
def k(l,xi,d,s,kap):
    sg=s+kap/2
    return np.exp(loggamma((l+sg+1j*xi)/2)+loggamma((l-1+kap/2-1j*xi)/2)-loggamma((l+d-sg-1j*xi)/2)-loggamma((l+d+1-kap/2+1j*xi)/2))
xi=np.geomspace(1e-5,300,4000)
for (n_,d) in [(2,4),(2,5),(2,8),(2,30),(3,5),(3,6),(3,12),(4,7),(4,11),(5,11),(6,8),(6,11),(4,15)]:
    out=[]
    for a0 in [0.0,0.02,0.1,0.25]:
        s=n_+a0; mn=[];m0=9
        for kap in [1.0,1.5,2-2*a0-1e-9 if a0>0 else 1.999999]:
            if kap<1: continue
            a=1-kap/2
            for l in list(range(0,40))+[60,100,200]:
                b=xi*k(l,xi,d,s,kap).imag
                ref=np.minimum(xi**2,xi**(-1.0*d)) if l>0 else np.minimum(xi**2/(a*a+xi**2),xi**(-1.0*d))
                r=(b/ref).min()
                if l==0: m0=min(m0,r)
                mn.append(b.min()/np.abs(b).max())
        out.append('%.2f: min(b)/max %.1e, l=0 ratio %.2e'%(a0,min(mn),m0))
    print((n_,d),' | '.join(out))
