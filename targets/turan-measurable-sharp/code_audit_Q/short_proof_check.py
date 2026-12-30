# Curated by Paata Ivanisvili
# Check of the shorter proof of (star) for m>=2 (audit report, last section):
# LHS = int log(1/rho) d mu_F - log(1/|F|)  <=  int X(K) d lambda(K)  <=  (64 z/(pi e (1+z)))^{1/2} (1-pi^2 z^2/15)  <  4/(pi e)^{1/2} < log 4
import numpy as np
from math import *
rng=np.random.default_rng(11); M=3000; V=np.sin((np.arange(M)+.5)*pi/(2*M))**2
def X(vj,Kj):
    A=np.log(np.maximum(Kj[:,None],1e-300)/np.maximum(np.abs(V[None,:]-vj[:,None]),1e-300)); return np.maximum(A.max(0),0).mean()
bad=0; g1=g2=-9; top=-9; n=0
for tr in range(4000):
    m=int(rng.choice([2,2,2,3,3,4,6,12])); z=.5*sqrt(rng.random()) if rng.random()<.8 else .5
    # admissible geometry: x_m in ((m-1)d-r0, min(1-r0, m d - r0)]
    d=1.5*rng.random()/(m-1+z); r0=z*d; lo=(m-1)*d-r0; hi=min(1-r0,m*d-r0)
    if hi<=lo: continue
    x=lo+(hi-lo)*rng.random()-d*np.arange(m)[::-1]; p=max(0,-x[0]); r=1. if rng.random()<.7 else exp(rng.normal(0,.6))
    # x_m must be the last zero below t0=1 with delta(1)=r0: 1-x_m=r0 or next zero at 1+r0
    if rng.random()<.5: x=x-x[-1]+1-r0
    else: x=x-x[-1]+1+r0-d
    if x[0]<=-r0 or x[0]-d>-r0: continue
    p=max(0,-x[0]); n+=1
    w=np.exp(rng.uniform(-6,0,(m,2)))*d; iv=np.stack([np.clip(x-w[:,0],0,1),np.clip(x+w[:,1],0,1)],1)
    if rng.random()<.15: iv=np.array([[0,1.]])
    if rng.random()<.15: a=np.sort(rng.random(2)); iv=np.array([a])
    iv=iv[iv[:,1]-iv[:,0]>1e-8]
    if len(iv)==0: continue
    out=[list(iv[0])]
    for q in iv[1:]:
        if q[0]<=out[-1][1]: out[-1][1]=max(out[-1][1],q[1])
        else: out.append(list(q))
    iv=np.array(out); l=iv[:,1]-iv[:,0]; c=np.concatenate([[0],np.cumsum(l)]); be=c[-1]
    y=be*V; k=np.minimum(np.searchsorted(c,y,side='right')-1,len(l)-1); t=iv[k,0]+y-c[k]
    den=(1-r)**2+4*r*sin(pi*(1-x[-1])/d)**2; L=-.5*np.mean(np.log(((1-r)**2+4*r*np.sin(pi*(t-x[-1])/d)**2)/den))-log(1/be)
    Vf=lambda s: np.sum(np.clip(s-iv[:,0],0,l))/be
    vj=np.array([Vf(max(q,0)) for q in x])
    # lambda: atom q(r0) at r0, density 2 pi^2 y/(3 d^2)
    q0=1-pi**2*z*z/3; ks=r0*np.sqrt((np.arange(24)+.5)/24); mid=0
    for K,wt in [(r0,q0)]+[(K,(1-q0)/24) for K in ks]:
        Kj=np.full(m,K); 
        if x[0]<0: Kj[0]=max(K-p,0)
        mid+=wt*X(vj,Kj)
        if Kj.sum()>m*K/(1+p)+1e-12: bad+=1
    b1=sqrt(64*z/(pi*e*(1+z)))*(1-pi**2*z*z/15)
    g1=max(g1,L-mid); g2=max(g2,mid-b1); top=max(top,b1); bad+= (L>mid+2e-3)+(mid>b1+2e-3)
print('%d configurations: max(LHS-int X dlambda)=%.4f, max(int X dlambda - bound)=%.4f, max bound=%.5f, violations=%d'%(n,g1,g2,top,bad))
from mpmath import iv as I, mpf
I.dps=30; ok=True
Q=lambda z:(1+z)*(1+I.mpf('0.65')*z*z)**2-4*z
print('Q(1/2)=',Q(I.mpf('0.5')),' Q\'(1/2)=',(1+I.mpf('0.1625'))**2+I.mpf(3)*(1+I.mpf('0.1625'))*I.mpf('0.65')-4,' pi^2/15>0.65:',(I.pi**2/15).a>mpf('0.65'))
for k in range(5000):
    z=I.mpf([mpf(k)/10000,mpf(k+1)/10000]); ok&=(z*(1-I.pi**2*z*z/15)**2/(1+z)).b<mpf('0.25'); ok&=Q(z).a>0
print('interval check of (9) on [0,1/2]:',ok,'  4/(pi e)^(1/2) =',4/I.sqrt(I.pi*I.e),' < log 4 =',I.log(4),':',(4/I.sqrt(I.pi*I.e)).b<I.log(4).a)
