# Curated by Paata Ivanisvili
# check of the macroscopic formula 1/R_k(x) = (v(x)-v(t_k))/v'(t_k): the functions 1, 1/R_1, 1/R_2, ... of x span a space of dimension 2 up to O(1/n)
import numpy as np, sys, mpmath as mp
mp.mp.dps=120
def Rk(lam,T,xs,top=True):
    m=len(T); l=lam[-1] if top else lam[0]; Lp=lam[:-1] if top else lam[1:]; B=mp.matrix(m,m)
    for j in range(m):
        for k in range(m): B[j,k]=mp.expj(Lp[j]*T[k])
    C=B**-1
    L=lambda x: [mp.fsum(C[k,j]*mp.expj(Lp[j]*x) for j in range(m)) for k in range(m)]
    dL=lambda x: [mp.fsum(C[k,j]*mp.mpc(0,Lp[j])*mp.expj(Lp[j]*x) for j in range(m)) for k in range(m)]
    et=[mp.expj(l*t) for t in T]; dq=[]
    for k in range(m):
        d=dL(T[k]); dq.append(mp.mpc(0,l)*et[k]-mp.fsum(et[i]*d[i] for i in range(m)))
    out=[]
    for x in xs:
        Lx=L(x); q=mp.expj(l*x)-mp.fsum(et[k]*Lx[k] for k in range(m)); out.append([dq[k]*Lx[k]/q for k in range(m)])
    return out
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for n in (10,20,40):
        m=n-1; 
        for s,kind in ((.6,'unif'),(1.,'two'),(1.,'unif')):
            lam=np.linspace(0,1,n)*s*m if kind=='unif' else np.concatenate([np.linspace(0,.02,n//2),np.linspace(.98,1,n-n//2)])*s*m
            T=np.sort(np.concatenate([.7+.1*(np.arange(m//2)+.5)/(m//2),.95+.05*(np.arange(m-m//2)+.5)/(m-m//2)])); xs=np.concatenate([np.linspace(0,.65,6),[.83,.86,.9]])
            o=Rk([mp.mpf(float(a)) for a in lam],[mp.mpf(float(a)) for a in T],[mp.mpf(float(x)) for x in xs])
            ks=[0,m//3,m//2,2*m//3,m-1]; M=np.array([[1.]+[complex(1/o[i][k]) for k in ks] for i in range(len(xs))]); M=M/np.linalg.norm(M,axis=0); sv=np.linalg.svd(M)[1]
            h=[abs(complex((mp.mpf(float(xs[0]))-mp.mpf(float(T[k])))*o[0][k])) for k in ks]
            print("n=%d s=%.1f %s sing. values"%(n,s,kind),np.round(sv,6),"|h_k(0)|",np.round(h,4),flush=True)
