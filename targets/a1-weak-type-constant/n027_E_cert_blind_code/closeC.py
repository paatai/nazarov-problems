# Curated by Paata Ivanisvili : UNFINISHED (see solveH.c), not used in any proof: floating point preview of the closing step (E2 on the cross region)
import numpy as np, sys
def load(fn,n,K,S): return np.fromfile(fn,dtype=np.int64).reshape(K+1,n+1,n+1)/S
def best(W,p,Q,h,i1,gs):
    n=W.shape[1]-1; I=np.arange(0,i1+1); J=np.arange(i1,n+1)
    X=(J[None,:]-I[:,None])*h/2; Wc=W[:,:i1+1,i1:]; res=None
    Phi=Wc+(p*Q)[:,None,None]; G=Q*(Wc+p[:,None,None])
    for g in gs:
        V=np.maximum(Phi-g*X,G-Q*g*X)
        C=np.maximum(np.maximum(V[:,:-1,:-1],V[:,1:,:-1]),np.maximum(V[:,:-1,1:],V[:,1:,1:]))
        eta=max(C.min(axis=0).max(), Q-(1+g)*i1*h/2, 1e-12)
        for t in np.linspace(0,0.12,61):
            kap=1-t; th=t-kap*g
            if th<=0 or th>1: continue
            rho=eta/(Q*th)
            if rho>=1: continue
            c=i1*h/(kap*(1-rho))
            if res is None or c<res[0]: res=(c,g,t,eta)
    return res
if __name__=='__main__':
    fn,Qp,Qq,B,n,K,S,PW,c0,c1=sys.argv[1:]; Q=float(Qp)/float(Qq); n=int(n);K=int(K); h=float(B)/n
    p=np.floor(1e7*(np.arange(K+1)/K)**float(PW)+.5)/1e7; p[1]=max(p[1],1e-7)
    for k in range(2,K+1): p[k]=max(p[k],p[k-1]+1e-7) if p[k]<=p[k-1] else p[k]; W=load(fn,n,K,float(S))
    for i1 in range(int(float(c0)/h),int(float(c1)/h)+1):
        r=best(W,p,Q,h,i1,np.linspace(-0.2,0.08,57)); print('c1=%.4f'%(i1*h),'C<=%.4f g=%.4f t=%.4f eta=%.2e'%r if r else None)
