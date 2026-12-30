# Curated by Paata Ivanisvili
import warnings; warnings.filterwarnings('ignore')
# CORRECTED one-sided version: costs of gap points only from windows on ONE side (recursion), final bound for base point x0 (0 or -infinity)
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
KK=10
uc=np.cos((np.arange(KK)+.5)*np.pi/KK)
def pot(iv,z): # potentials at real points z of basis T_k(u)/(pi sqrt(1-u^2)) on each interval ; columns N*KK
    out=[]
    for (p,q) in iv:
        c=(p+q)/2; h=(q-p)/2; u=(z-c)/h; B=np.empty((len(z),KK)); ins=np.abs(u)<=1
        th=np.arccos(np.clip(u,-1,1)); w=np.where(ins,1.,np.abs(u)+np.sqrt(np.maximum(u*u-1,0))); sg=np.where(u<0,-1.,1.)
        B[:,0]=np.where(ins,np.log(h/2),np.log(h/2)+np.log(w))
        for k in range(1,KK): B[:,k]=np.where(ins,-np.cos(k*th)/k,-(sg**k)*w**(-k)/k)
        out.append(B)
    return np.hstack(out)
def harm(iv,x): # returns g_E(x), masses omega_x(E_j) for all base points x (array) ; x=-inf allowed -> base infinity: equilibrium measure, g replaced by -log cap
    N=len(iv); z=np.concatenate([(p+q)/2+(q-p)/2*uc for p,q in iv]); P=pot(iv,z); n=N*KK; M=np.zeros((n+1,n+1)); M[:n,:n]=P; M[:n,n]=1; M[n,[j*KK for j in range(N)]]=1
    R=np.zeros((n+1,len(x)))
    for i,xx in enumerate(x): R[:n,i]=0. if np.isinf(xx) else np.log(np.abs(z-xx))
    R[n]=1; S=np.linalg.solve(M,R); return S[n],S[[j*KK for j in range(N)]]
def costs(iv,npt=6,iters=3,maxwin=99):
    N=len(iv); f=(np.arange(npt)+.5)/npt; f=.5-.5*np.cos(np.pi*f); Y=[iv[j][1]+(iv[j+1][0]-iv[j][1])*f for j in range(N-1)]
    HR={};HL={}
    for i in range(N):
        for k in range(i,N):
            if i>0: HR[i,k]=harm(iv[i:k+1],np.concatenate(Y[:i]))      # gaps 0..i-1 lie left of comps i..k
            if k<N-1: HL[i,k]=harm(iv[i:k+1],np.concatenate(Y[k:]))    # gaps k..N-2 lie right of comps i..k
    C=np.full(N-1,np.inf); cR=[np.full(npt,np.inf) for _ in range(N-1)]; cL=[np.full(npt,np.inf) for _ in range(N-1)]
    for it in range(iters):
        for j in range(N-1):
            for (i,k),(g,o) in HR.items():
                if i<=j: continue
                sl=slice(j*npt,(j+1)*npt); tot=g[sl].copy(); bad=False
                for l in range(i,k+1):
                    r=max(C[l:k]) if l<k else 0.
                    if not np.isfinite(r): bad=True;break
                    tot+=r*o[l-i,sl]
                if not bad: cR[j]=np.minimum(cR[j],tot)
            for (i,k),(g,o) in HL.items():
                if k>j: continue
                sl=slice((j-k)*npt,(j-k+1)*npt); tot=g[sl].copy(); bad=False
                for l in range(i,k+1):
                    r=max(C[i:l]) if l>i else 0.
                    if not np.isfinite(r): bad=True;break
                    tot+=r*o[l-i,sl]
                if not bad: cL[j]=np.minimum(cL[j],tot)
            C[j]=np.minimum(cR[j],cL[j]).max()
    return C
def bound(iv,x0):
    C=costs(iv); N=len(iv); best=np.inf; arg=None
    for i in range(N):
        for k in range(i,N):
            g,o=harm(iv[i:k+1],np.array([x0])); tot=g[0]
            for l in range(i,k+1):
                r=max(C[l:k]) if l<k else 0.
                tot+=r*o[l-i,0]
            if tot<best: best=tot; arg=(i,k)
    return best,arg,C
def mk(z,N,d,x0): # parametrise: comps weights and gaps
    a=np.exp(z[:N]-max(z[:N])); a=a/a.sum()*d; g=np.exp(np.clip(z[N:2*N-1],-14,8))*d
    if np.isinf(x0): t=0.; 
    else:
        tot=g.sum(); room=1-d
        if tot>room*.999: g=g/tot*room*.999
        t=1-d-g.sum()
    iv=[]
    for j in range(N):
        iv.append((t,t+a[j])); t+=a[j]+(g[j] if j<N-1 else 0)
    return iv
def run(args):
    N,d,seed=args; x0=-np.inf if d is None else 0.; dd=1. if d is None else d; rng=np.random.default_rng(seed); L=np.log(4/dd)
    f=lambda z:(lambda v:-v if np.isfinite(v) and abs(z).max()<9 else 9.)(bound(mk(z,N,dd,x0),x0)[0]-L)
    best=(9,None)
    for it in range(3):
        z=np.concatenate([rng.uniform(-4,0,N),rng.uniform(-5,0,N-1)])
        try: R=minimize(f,z,method='Nelder-Mead',options=dict(maxiter=250*N,xatol=1e-3,fatol=1e-6))
        except Exception as e: continue
        if R.fun<best[0]: best=(R.fun,R.x)
    return -best[0],best[1]
if __name__=="__main__":
    # check with two intervals
    iv=[(.3,.7),(.8,1.)]; print("check two intervals",bound(iv,0.))
    for N in (2,3,4):
        for d in (None,.1,.3,.5,.6,.7,.85):
            with Pool(8) as P: r=P.map(run,[(N,d,s) for s in range(12)])
            b=max(r,key=lambda t:t[0]); dd=1. if d is None else d; iv=mk(b[1],N,dd,-np.inf if d is None else 0.); B=bound(iv,-np.inf if d is None else 0.)
            print("N=%d delta=%s: max excess %.4f"%(N,d,b[0]),"E/delta:",[(round((p-iv[-1][1])/dd,3),round((q-iv[-1][1])/dd,3)) for p,q in iv],"window",B[1],"gap costs",np.round(B[2],3),flush=True)
