# Curated by Paata Ivanisvili
# S(K) = E_{V_K} log(f h^{d+1}) - 2 log|K| along K -> Pi K -> Pi^2 K for bodies of revolution in R^d, and R(f) >= 0 for zonal densities
import numpy as np, sys
from scipy.special import eval_gegenbauer, gammaln
rng=np.random.default_rng(int(sys.argv[1])); T=int(sys.argv[2])
def setup(d,L=120,N=400):
    from scipy.special import roots_jacobi
    a=(d-3)/2; t,w=roots_jacobi(N,a,a); w=w/w.sum(); nu=(d-2)/2
    ls=np.arange(0,L+1,2); P=[];dP=[];d2P=[]
    for l in ls:
        C1=eval_gegenbauer(l,nu,1.0); P.append(eval_gegenbauer(l,nu,t)/C1)
        dP.append((2*nu*eval_gegenbauer(l-1,nu+1,t) if l>0 else 0*t)/C1); d2P.append((4*nu*(nu+1)*eval_gegenbauer(l-2,nu+2,t) if l>1 else 0*t)/C1)
    P,dP,d2P=map(np.array,(P,dP,d2P)); nrm=(P*P) @ w
    r=np.ones(len(ls)); 
    for i in range(1,len(ls)): l=ls[i]; r[i]=-r[i-1]*(l-1)/(d+l-3)
    C=np.where(ls==0,1.0,-(d-1)*r/np.where(ls==0,1,(ls-1.0)*(ls+d-1)))
    return t,w,P,dP,d2P,nrm,C
def ops(d,S):
    t,w,P,dP,d2P,nrm,C=S
    def sup(f): return C*((P*f) @ w)/nrm
    def curv(a):
        h=a @ P; h1=a @ dP; h2=a @ d2P; e=h-t*h1; return h,(e**(d-2))*(e+(1-t*t)*h2)
    return sup,curv
lg=lambda x: np.log(np.maximum(x,1e-300))
for d in (3,4,5,6,8):
    S=setup(d); t,w=S[0],S[1]; sup,curv=ops(d,S); bad=np.zeros(3); mn=9; ex=[]
    for q in range(T):
        kind=q%3
        if kind==0: f=np.exp(sum(rng.normal()*2/(1+j)*eval_gegenbauer(2*j,(d-2)/2,t)/eval_gegenbauer(2*j,(d-2)/2,1.) for j in range(1,7)))
        elif kind==1: f=10**rng.uniform(-3,0)+rng.uniform(.1,5)*np.exp(-rng.uniform(5,80)*(1-t*t))*20+rng.uniform(.1,5)*np.exp(-rng.uniform(5,60)*t*t)*3
        else: f=10**rng.uniform(-3,0)+sum(rng.uniform(.1,2)*np.exp(-rng.uniform(20,150)*(np.abs(t)-rng.uniform(0,1))**2) for _ in range(rng.integers(1,4)))
        f=f/(f @ w); k,g=curv(sup(f)); h,f2=curv(sup(g)); k2,g2=curv(sup(f2))
        if min(g.min(),f2.min(),g2.min())<=0: continue
        Sf=lambda h,f: ((f*h*lg(f*h**(d+1))) @ w)/((f*h) @ w)-2*np.log((f*h) @ w)
        s=[Sf(k,g),Sf(h,f2),Sf(k2,g2)]; Z=(f*h) @ w; Z2=(h*f2) @ w
        R=((f*h*lg(f*h**(d+1))) @ w)/Z-((g*k*lg(g*k**(d+1))) @ w)/Z-np.log(Z2/Z)
        bad+=np.array([s[1]>s[0]+1e-9,s[2]>s[1]+1e-9,R<-1e-9]); ex.append((s[0],s[1],s[2],R))
    ex=np.array(ex); print('d=%d  tests %d  violations [S(PiL)>S(L), S(Pi2L)>S(PiL), R<0] ='%(d,len(ex)),bad.astype(int),' max S(PiL)/S(L)=%.3f  max S=%.2f min R=%.2e'%(np.max(ex[:,1]/ex[:,0]),ex[:,0].max(),ex[:,3].min()),flush=True)
