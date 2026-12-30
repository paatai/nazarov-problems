# Curated by Paata Ivanisvili
# J(q)=int log|q| dw - log|q(0)|, w = density on a union of intervals. compare min over n-term sums /(n-1) with min over 2-term sums
import numpy as np, sys
from multiprocessing import Pool
from scipy.optimize import minimize
def quad(E,law):
    tot=sum(b-a for a,b in E); X=[];W=[]
    # pull back of the arcsine law or uniform law under the monotone map E->[0,tot]
    N=900; s=(np.arange(N)+.5)/N; 
    if law=='arc': u=tot*(1-np.cos(np.pi*s))/2
    else: u=tot*s
    x=[];acc=0
    for ui in u:
        acc=0
        for a,b in E:
            if ui<=acc+(b-a): x.append(a+ui-acc); break
            acc+=b-a
    return np.array(x[:N]),np.ones(len(x))/len(x)
def J2(p,X,W):
    D,tr,ti=p; t=tr+1j*ti; f=lambda x: np.abs(np.sin(D*(x-t)/2)) if abs(D)>1e-6 else np.abs(x-t)
    return float((W*np.log(f(X)+1e-300)).sum()-np.log(f(0.0)+1e-300))
def Jn(lam,T,X,W):
    n=len(lam); pts=np.concatenate([[0.0],X]); 
    A=np.exp(1j*np.outer(T,lam)); # n-1 x n ; null vector by SVD
    u,s,vh=np.linalg.svd(A); c=vh[-1].conj(); v=np.exp(1j*np.outer(pts,lam)) @ c
    return float((W*np.log(np.abs(v[1:])+1e-300)).sum()-np.log(np.abs(v[0])+1e-300))
def job(q):
    E,law,n,seed=q; rng=np.random.default_rng(seed); X,W=quad(E,law); best2=9e9
    for D in np.concatenate([[1e-3],np.linspace(.3,40,130)]):
        for tr in np.linspace(.02,1.3,65):
            v=J2((D,tr,0.),X,W)
            if v<best2: best2=v; a2=(D,tr,0.)
    r=minimize(lambda p:J2(p,X,W),a2,method='Nelder-Mead',options=dict(maxiter=600)); best2=min(best2,r.fun); a2=r.x
    bn=9e9; an=None
    for tr in range(40):
        lam=np.concatenate([[0],np.cumsum(rng.random(n-1)*rng.choice([1.,4,10,20]))]); 
        if tr<8: lam=a2[0]*np.arange(n)*(1+.02*rng.random(n)); T=a2[1]+.02*rng.standard_normal(n-1)
        else: T=rng.random(n-1)*1.1
        f=lambda p:Jn(np.concatenate([[0],p[:n-1]]),p[n-1:2*(n-1)]+1j*p[2*(n-1):],X,W)
        r=minimize(f,np.concatenate([lam[1:]-lam[0],T,0.0*T]),method='Nelder-Mead',options=dict(maxiter=2500,maxfev=2500,xatol=1e-7,fatol=1e-10))
        if r.fun<bn: bn=r.fun; an=r.x
    return E,law,n,best2,a2,bn/(n-1),an
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); jobs=[]
    for i in range(int(sys.argv[2])):
        k=rng.integers(1,4); e=np.sort(rng.random(2*k)); E=[(float(e[2*j]),float(e[2*j+1])) for j in range(k)]
        for n in (3,4): jobs.append((E,['arc','uni'][i%2],n,i))
    with Pool(8) as P:
        for E,law,n,b2,a2,bn,an in P.imap(job,jobs): print("%s %s n=%d: J2=%.4f (D=%.2f t=%.2f) Jn/(n-1)=%.4f diff %.4f lam=%s t=%s"%([(round(a,2),round(b,2)) for a,b in E],law,n,b2,a2[0],a2[1],bn,bn-b2,np.round(an[:n-1],2),np.round(an[n-1:2*n-2],2)),flush=True)
