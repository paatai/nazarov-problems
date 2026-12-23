# Curated by Paata Ivanisvili
# Numerical test (evidence only) of constructor_A4.md, Theorem 20(c), m=2: F_s = sqrt(1-s) G_1 + sqrt(s) G_lam, independent isotropic plane
# waves of wave numbers 1 and lam. Prediction for the number N_R of nodal components inside a square of side R:
#   Var N_R ~ 2 (s(1-s) nu'(s))^2 * int int (K_1^2 + K_lam^2),  int int J_0(k|x-y|)^2 ~ I R^3/(pi k),  I = 2.9732 (mean of 1/|x-y|, unit square),
# where nu(s) is the mean number of nodal components per unit area. N_R = number of nodal domains that do not touch the boundary.
import os, sys, time
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np
from scipy import ndimage
ST=np.array([[1,1,0],[1,1,1],[0,1,1]])
def wave(rng,k,n,h,M):
    R=n*h; N=int(0.75*k*R)+25; th=np.pi*(np.arange(N)+rng.random())/N
    x=(np.arange(n)*h)[:,None]
    a=x*(k*np.cos(th))[None,:]; b=x*(k*np.sin(th))[None,:]
    ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b)
    out=[]
    for _ in range(M):
        xi,eta=rng.standard_normal(N),rng.standard_normal(N)
        f=(ca*xi+sa*eta)@cb.T+(ca*eta-sa*xi)@sb.T
        out.append(f/np.sqrt(N))
    return out
def count(f):
    c=0
    for g in (f>0,f<0):
        lab,m=ndimage.label(g,structure=ST)
        t=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])); c+=m-np.count_nonzero(t)
    return c
if __name__=="__main__":
    lam=float(sys.argv[1]); h=float(sys.argv[2]); mode=sys.argv[3]; rng=np.random.default_rng(int(sys.argv[4]))
    if mode=="scan":
        n=int(60/h); S=[0.0,0.005,0.01,0.02,0.04,0.08,0.15,0.3,0.5,0.7,1.0]; res={s:[] for s in S}
        for _ in range(30):
            g1,g2=wave(rng,1.0,n,h,1)[0],wave(rng,lam,n,h,1)[0]
            for s in S: res[s].append(count(np.sqrt(1-s)*g1+np.sqrt(s)*g2))
        for s in S: print("s=%.3f  EN/R^2=%.5f +- %.5f"%(s,np.mean(res[s])/60**2,np.std(res[s])/60**2/np.sqrt(30)),flush=True)
    else:
        s=float(sys.argv[5]); ds=0.15   # derivative with respect to t=log(s/(1-s)), dnu/dt = s(1-s) nu'(s)
        sp,sm=[1/(1+np.exp(-(np.log(s/(1-s))+d))) for d in (ds,-ds)]
        for R,ns in [(int(a.split(':')[0]),int(a.split(':')[1])) for a in sys.argv[6:]]:
            n=int(R/h); N0=[];D=[];t0=time.time()
            for _ in range(ns):
                g1,g2=wave(rng,1.0,n,h,1)[0],wave(rng,lam,n,h,1)[0]
                N0.append(count(np.sqrt(1-s)*g1+np.sqrt(s)*g2)); D.append((count(np.sqrt(1-sp)*g1+np.sqrt(sp)*g2)-count(np.sqrt(1-sm)*g1+np.sqrt(sm)*g2))/(2*ds))
            N0=np.array(N0,float); A=(n*h)**2; dn=np.mean(D)/A; V=N0.var(ddof=1)
            pred=2*dn**2*2.9732/np.pi*(1+1/lam)
            print("s=%.3f R=%d samples=%d EN/R^2=%.5f dnu/dt=%.5f+-%.5f Var/R^2=%.5f Var/R^3=%.3e (+-%.0f%%) predicted leading term/R^3=%.3e  time %.0fs"%(s,R,ns,N0.mean()/A,dn,np.std(D)/A/np.sqrt(ns),V/A,V/A**1.5,100*np.sqrt(2/(ns-1)),pred,time.time()-t0),flush=True)
