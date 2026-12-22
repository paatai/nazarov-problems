# Curated by Paata Ivanisvili
# Test of (3.4), (4.2) and Proposition A of constructor_A_part2.md (N121) for polytopes in R^3 and R^4.  No proof uses this file.
# Quadrature on the sphere in the coordinates (Y,n), Y=<theta,v>; the body integral int_K (<x,v>-c) dx is known exactly (simplices with apex 0).
# A body counts only if the quadrature reproduces this integral; otherwise the grid is refined.  (On the coarse grid one thin body gave a positive value.)
import numpy as np, sys, time
from math import factorial
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.spatial import ConvexHull
def const(d):
    f=lambda t: quad(lambda p:(np.cos(p)-np.cos(t))*np.cos(p)**(d-2),0,t,epsabs=1e-14)[0]-np.cos(t)**d/(d*(d-1)); t=brentq(f,.05,1.4,xtol=1e-15); e,k=np.cos(t),np.sin(t); return e,((d-1)*k+1)/e,d*e/(d+1)
def frame(v):
    Q=np.linalg.qr(np.c_[v,np.eye(len(v))])[0]; Q[:,0]*=np.sign(Q[:,0]@v); return Q
def sphere(d,v,nY,nn,eta,rng):
    # panels in the polar angle with a break at Y=eta; Gauss nodes
    g,w=np.polynomial.legendre.leggauss(nY); br=[0,np.arccos(eta),np.pi/2,np.pi]; T=[];WT=[]
    for a,b in zip(br[:-1],br[1:]): T.append((a+b)/2+(b-a)/2*g); WT.append((b-a)/2*w)
    T=np.concatenate(T);WT=np.concatenate(WT)*np.sin(T)**(d-2); Q=frame(v)[:,1:]
    if d==3: ph=2*np.pi*(np.arange(nn)+rng.random())/nn; N=np.c_[np.cos(ph),np.sin(ph)]@Q.T; WN=np.full(nn,2*np.pi/nn)
    else:
        k=int(np.sqrt(nn/2)); z,wz=np.polynomial.legendre.leggauss(k); ph=2*np.pi*(np.arange(2*k)+rng.random())/(2*k); Z,P=np.meshgrid(z,ph,indexing='ij'); s=np.sqrt(1-Z**2); N=np.stack([s*np.cos(P),s*np.sin(P),Z],-1).reshape(-1,3)@Q.T; WN=np.outer(wz,np.full(2*k,np.pi/k)).ravel()
    U=np.cos(T)[:,None,None]*v+np.sin(T)[:,None,None]*N[None]; return U.reshape(-1,d),np.repeat(np.cos(T),len(N)),np.tile(N,(len(T),1)),np.outer(WT,WN).ravel()
def F(e,v,Y,n,r,d,eta,k,c):
    h=r**d*(r*Y-eta); ch=n@e; s=e@v; out=(1+ch)*h; q=(Y>eta)&(r*Y>c); hm=(c/Y[q])**d*(c-eta); out[q]-=(ch[q]+k*s)*(Y[q]-eta)*(h[q]-hm)/(Y[q]-eta-hm); return out,h
def evaluate(P,lam,v,H,ex,d,nY,nn,eta,k,c,rng):
    U,Y,n,w=sphere(d,v,nY,nn,eta,rng); r=np.zeros(len(U)); off=np.maximum(-H.equations[:,-1],0)
    for s in range(0,len(U),200000):
        den=U[s:s+200000]@H.equations[:,:-1].T
        with np.errstate(divide='ignore',invalid='ignore'): r[s:s+200000]=np.where(den>1e-14,off/den,np.inf).min(1)
    r=np.clip(r,0,1); V=(r**d*w).sum(); I=[]
    for p in P: f,h=F(p,v,Y,n,r,d,eta,k,c); I.append((f*w).sum()/V)
    hI=(h*w).sum()/V; return np.array(I),hI,abs(hI-ex/V)
def run2(d,trials,nY,nn,seed,tol,maxn):
    rng=np.random.default_rng(seed); rng2=np.random.default_rng(1000+seed); eta,k,c=const(d); s1=.36 if d<9 else .27; done=0; t0=time.time(); w1=w2=-9; bad=0; pos=[]; ref=0
    while done<trials:
        v=rng.normal(size=d); v/=np.linalg.norm(v); m=rng.integers(2,d+2); P=rng.normal(size=(m,d)); P-=np.outer(P@v,v)*rng.choice([0,.6,1,1]); P/=np.linalg.norm(P,axis=1)[:,None]; lam=rng.dirichlet(np.ones(m-1)) if m>2 else np.ones(1); q=-(lam@P[:-1]); r0=np.linalg.norm(q)
        if r0<1e-6: continue
        P[-1]=q/r0; lam=np.r_[lam,r0]; lam/=lam.sum(); kk=rng.integers(1,30)
        if done%2: C=v+rng.uniform(.02,1)*rng.normal(size=(kk,d))
        else: p=P[rng.integers(m)]; a=rng.uniform(-1,1,kk); u=v-(v@p)*p; u/=np.linalg.norm(u); C=np.outer(np.cos(a),u)+np.outer(np.sin(a),p)+rng.uniform(0,.15)*rng.normal(size=(kk,d))
        C/=np.linalg.norm(C,axis=1)[:,None]; X=np.vstack([P,C])
        try: H=ConvexHull(X)
        except Exception: continue
        if H.volume<1e-3: continue
        S=X[H.simplices]; det=np.abs(np.linalg.det(S))/factorial(d); ex=(det*((S@v).sum(1)/(d+1)-c)).sum()*(d+1)
        a,b=nY,nn; I,hI,err=evaluate(P,lam,v,H,ex,d,a,b,eta,k,c,rng); first=I.copy()
        while err>tol and b<maxn: b*=4; a=min(2*a,160 if d==3 else 80); I,hI,err=evaluate(P,lam,v,H,ex,d,a,b,eta,k,c,rng2); ref+=1
        done+=1; sg=P@v; sel=sg>=-s1
        if (first[sel]>0).any(): pos.append((first[sel].max(),I[sel].max(),err,H.volume))
        if err>tol: bad+=1; continue
        if sel.any(): w1=max(w1,I[sel].max())
        if (~sel).any(): w2=max(w2,hI)
    print('d=%d: %d bodies, refinements %d, not resolved to %.0e: %d; largest int F_e/V (sigma>=-sigma_1): %.5f; largest int h/V if some sigma_j<=-sigma_1: %.5f; %.0f s'%(d,done,ref,tol,bad,w1,w2,time.time()-t0))
    for q in pos: print('   positive on the coarse grid: %.4f -> fine grid %.5f (error of the exactly known integral %.1e, volume %.1e)'%q)
if __name__=='__main__':
    run2(3,400,60,360,1,2e-3,100000)
    run2(4,120,30,1800,2,5e-3,110000)
