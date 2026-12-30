# Curated by Paata Ivanisvili
# Tropical relaxation for S = two intervals (s1 >= s2, gap h), Sigma = [-1/2,1/2]: LP for given regions
# Sigma' = [-r,r] (state 1 on top), Sigma'' = Sigma \ Sigma', D = {1/2 < |y| < R}. All functions even.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
def lam_matrix(n, dx, nR):
    # even functions on cells centred at (i+1/2)dx, i = 0..nR-1 (|y| < R), zero outside; returns Lambda at the cells
    k=np.arange(0,2*nR+2); w=np.where(k>0,1/((np.maximum(k,1)-.5)*dx)-1/((k+.5)*dx),0.)
    i=np.arange(nR)
    K=w[np.abs(i[:,None]-i[None,:])]+w[i[:,None]+i[None,:]+1]
    diag=2/(.5*dx)   # total rate = 2 * int_{dx/2}^inf dz/z^2
    return (np.diag(np.full(nR,diag))-K)/np.pi
def solve(s1,s2,h,r,R,n=40,extra=False):
    # n cells per half unit of Sigma
    dx=.5/n; nr=int(round(r/dx)); nR=int(round(R/dx)); L=lam_matrix(n,dx,nR); l=s1+s2; pi=np.pi
    # variables: t1[0:nr], t2[0:nr], m[nr:nR] , l0[nr:n]
    N1=nr; N2=nr; Nm=nR-nr; N0=n-nr; nv=N1+N2+Nm+N0
    o1=0;o2=N1;om=N1+N2;o0=N1+N2+Nm
    def lift(kind):
        M=np.zeros((nR,nv))
        if kind=="T1": M[np.arange(nr),o1+np.arange(nr)]=1; M[np.arange(nr,nR),om+np.arange(Nm)]=1
        if kind=="T2": M[np.arange(nr),o2+np.arange(nr)]=1; M[np.arange(nr,nR),om+np.arange(Nm)]=1
        if kind=="T0": M[np.arange(nr),o1+np.arange(nr)]=1; M[np.arange(nr,n),o0+np.arange(N0)]=1
        if kind=="W":
            M[np.arange(nr),o1+np.arange(nr)]=1; M[np.arange(nr),o2+np.arange(nr)]+=1
            M[np.arange(nr,n),o0+np.arange(N0)]=1; M[np.arange(nr,nR),om+np.arange(Nm)]+=1
        return L @ M
    A=[];b=[]
    T1=lift("T1");T2=lift("T2");T0=lift("T0");W=lift("W")
    A+=[T1];b+=[np.full(nR,pi*s1)]
    A+=[T2];b+=[np.full(nR,pi*s2)]
    A+=[T0[:n]];b+=[np.full(n,pi*(l+h))]
    A+=[W];b+=[np.full(nR,pi*l)]
    A+=[(T1+T2)[nr:]];b+=[np.full(nR-nr,-2*pi*h)]
    if extra: A+=[T0+T1];b+=[np.full(nR,2*pi*s1)]   # |F1|^2-|F2|^2 has type 2 s1
    # t2 <= t1, l0 <= m
    E=np.zeros((nr,nv));E[np.arange(nr),o2+np.arange(nr)]=1;E[np.arange(nr),o1+np.arange(nr)]=-1;A.append(E);b.append(np.zeros(nr))
    if N0>0:
        E=np.zeros((N0,nv));E[np.arange(N0),o0+np.arange(N0)]=1;E[np.arange(N0),om+np.arange(N0)]=-1;A.append(E);b.append(np.zeros(N0))
    c=np.zeros(nv);c[0]=-1
    res=linprog(c,A_ub=np.vstack(A),b_ub=np.concatenate(b),bounds=(0,None),method="highs")
    return (-res.fun if res.status==0 else -1), res
if __name__=="__main__":
    t0=time.time(); ex=len(sys.argv)>1
    for s2 in [.1,.05,.03]:
        for h in [.003,.01,.03]:
            best=(-1,)
            for r in [.3,.4,.45,.5]:
                for R in [.8,1.4,2.,3.,4.]:
                    v,_=solve(1-s2,s2,h,r,R,n=40,extra=ex)
                    if v>best[0]: best=(v,r,R)
            print("extra",ex,"s2",s2,"h",h,"A/(pi/2)=",round(best[0]/(np.pi/2),4),"r,R",best[1:],round(time.time()-t0),"s",flush=True)
