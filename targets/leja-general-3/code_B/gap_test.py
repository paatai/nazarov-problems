# Curated by Paata Ivanisvili
# K_delta = closed square [-1,1]^2 boundary (or unit circle) minus a gap of length delta, plus a segment (or linear Cantor set) inside. (tau-)Leja sequences: max over j of D(j,N) = M_N - M_j - sum_{j<i<N} log|x_j-x_i|, compared with log N.
import numpy as np, sys
from qstar import Dval
def grid(a,b,n):
    t=(1-np.cos(np.pi*np.arange(n+1)/n))/2; return a+(b-a)*t
def Kset(shape,delta,inner,n=1500):
    P=[]
    if shape=='square':
        P+=[grid(1+1j*delta/2,1+1j,n),grid(1+1j,-1+1j,2*n),grid(-1+1j,-1-1j,2*n),grid(-1-1j,1-1j,2*n),grid(1-1j,1-1j*delta/2,n)]
    else:
        th=grid(delta/2,2*np.pi-delta/2,8*n).real; P+=[np.exp(1j*th)]
    if inner=='segment': P+=[grid(-0.4+0.1j,0.3+0.25j,n)]
    if inner=='cantor':
        x=np.array([0.0]); l=1.0
        for g in range(11): l/=3; x=np.concatenate([x,x+2*l])
        P+=[(-0.4+0.1j)+(0.7+0.15j)*np.sort(np.concatenate([x,x+l]))]
    return np.unique(np.concatenate(P)/3.0)
def leja(z,N,tau,rng,start):
    L=np.zeros(len(z)); X=[]; M=[0.0]; i=start
    for m in range(N+1):
        if m>0:
            mx=L.max(); M.append(mx); c=np.where(L>=mx+np.log(tau))[0] if tau<1 else [int(np.argmax(L))]; i=int(rng.choice(c))
        X.append(z[i]); d=np.abs(z-z[i]); L=L+np.log(np.maximum(d,1e-300)); L[i]=-np.inf
    return np.array(X),np.array(M)
def maxD(X,M,N):
    A=np.log(np.abs(X[:N,None]-X[None,:N])+np.eye(N)); T=np.triu(A,1).sum(1); return M[N]-M[:N]-T
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for shape in ('circle','square'):
        for inner in ('segment','cantor'):
            for tau in (1.0,0.3):
                out=[]
                for delta in (0.3,0.03,0.003,0.0003):
                    z=Kset(shape,delta,inner); st=int(np.argmin(np.abs(z-(-0.05+0.17j)/3))); r=[]
                    for N in (100,400):
                        X,M=leja(z,N,tau,rng,st); d=maxD(X,M,N); inn=np.abs(X[:N])<0.6/3; r.append('%.2f (x0: %.2f, inner nodes %d)'%(d.max()/np.log(N),d[0]/np.log(N),inn.sum()))
                    out.append('delta=%g: %s'%(delta,' | '.join(r)))
                print('%s + %s, tau=%.1f; max_j D(j,N)/log N for N=100 | 400: '%(shape,inner,tau),'; '.join(out),flush=True)
