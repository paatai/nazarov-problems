# Curated by Paata Ivanisvili
# Theorem 1.8(a), d = 3, small L (paper audit 2, N110): smallest value found of osc V_p / (sup|p|)^2 for real p in O_L.
import numpy as np
from scipy.special import eval_legendre
from scipy.optimize import minimize
rng=np.random.default_rng(11)
def fib(n):
    i=np.arange(n)+.5; z=1-2*i/n; ph=np.pi*(1+5**.5)*i; r=np.sqrt(1-z*z); return np.stack([r*np.cos(ph),r*np.sin(ph),z],1)
def dleg(l,t): return l*(eval_legendre(l-1,t)-t*eval_legendre(l,t))/np.maximum(1-t*t,1e-12)
def setup(L,nu,nx):
    ls=[l for l in range(3,L+1,2)]; Y=[rng.normal(size=(2*l+1,3)) for l in ls]; Y=[y/np.linalg.norm(y,axis=1)[:,None] for y in Y]
    U=fib(nu); U=U[U[:,2]>=0]; X=fib(nx); M=4*L+4; t=2*np.pi*np.arange(M)/M; A=[]
    for u in U:
        a=np.cross(u,[1,0,0]) if abs(u[0])<.9 else np.cross(u,[0,1,0]); a/=np.linalg.norm(a); b=np.cross(u,a); T=np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
        D=np.concatenate([dleg(l,np.clip(T @ y.T,-1,1))*(y @ u) for l,y in zip(ls,Y)],1); D-=D.mean(0); A.append(2*np.pi*(D.T @ D)/M)
    P=np.concatenate([eval_legendre(l,np.clip(X @ y.T,-1,1)) for l,y in zip(ls,Y)],1)
    Q,R=np.linalg.qr(P); Ri=np.linalg.inv(R)*np.sqrt(len(X))
    return np.array([Ri.T @ a @ Ri for a in A]),P @ Ri
for L,nu,nx,tr in ((3,400,600,12),(5,600,900,8),(7,700,1200,5)):
    A,P=setup(L,nu,nx); n=P.shape[1]
    def val(c):
        v=np.einsum('i,kij,j->k',c,A,c); return (v.max()-v.min())/np.max(np.abs(P @ c))**2, v.mean()/np.max(np.abs(P @ c))**2
    def soft(c,q):
        v=np.einsum('kij,j->ki',A,c); w=v @ c; m=w.mean(); N=c @ c; f=np.sum(((w-m)/N)**q)**(1/q) if q>2 else np.sqrt(np.mean(((w-m)/N)**2)); return f
    best=(9e9,None)
    for k in range(tr):
        c=rng.normal(size=n)
        for q in (2,8,20): c=minimize(soft,c,args=(q,),method='BFGS',options={'maxiter':150}).x; c/=np.linalg.norm(c)
        r=val(c)
        if r[0]<best[0]: best=r
    print('L=%d: smallest osc V_p/(sup|p|)^2 found %.4f, mean of V_p/(sup|p|)^2 there %.3f'%(L,*best),flush=True)
