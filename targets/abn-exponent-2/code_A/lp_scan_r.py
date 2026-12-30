# Curated by Paata Ivanisvili
# Correction of lp_map.py: relaxation WITH ghost gain, now maximized also over r (region r<|y|<1/2 of Sigma where T1 = T2 >= T0). W included or not.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys, time
from scipy.optimize import linprog
from lp_fine import mesh, lam
pi=np.pi
def solve(s2,h,L,n,nr,iR,W=True,cap=True):
    s1=1-s2; N=iR; A=L[:N,:N]; nm=N-nr; n0=n-nr; nv=2*nr+nm+n0; r=np.arange(nr); d=np.arange(nm); z=np.arange(n0)
    T1,T2,T0=(np.zeros((N,nv)) for _ in range(3))
    T1[r,r]=1; T2[r,nr+r]=1; T0[r,r]=1
    for T in (T1,T2): T[nr+d,2*nr+d]=1
    T0[nr+z,2*nr+nm+z]=1
    G=[A @ T1,A @ T2,(A @ (T1+T2))[nr:],(A @ T0)[:n],A @ (T0+T1)]; b=[np.full(N,pi*s1),np.full(N,pi*s2),np.full(nm,-2*pi*h),np.full(n,pi*(1+h)),np.full(N,2*pi*s1)]
    if W: G.append(A @ (T0+T2)); b.append(np.full(N,pi))
    O=np.zeros((nr,nv)); O[r,nr+r]=1; O[r,r]=-1; G.append(O); b.append(np.zeros(nr))
    if n0: O=np.zeros((n0,nv)); O[z,2*nr+nm+z]=1; O[z,2*nr+z]=-1; G.append(O); b.append(np.zeros(n0))
    ub=np.full(nv,np.inf)
    if cap: ub[nr:2*nr+nm]=pi*np.sqrt(s2*(1+h-s2))
    co=np.zeros(nv); co[0]=-1
    res=linprog(co,A_ub=np.vstack(G),b_ub=np.concatenate(b),bounds=np.c_[np.zeros(nv),ub],method="highs")
    return -res.fun/(pi/2) if res.status==0 else float("nan")
n=int(sys.argv[1]); e=mesh(n,60.,q=1.12); L,c=lam(e); cal=np.linalg.solve(L[:n,:n],np.ones(n))[0]/np.sqrt(.25-c[0]**2); t0=time.time()
print("n",n,"cells",len(c),"calibration",round(cal,4),flush=True)
for s2 in [float(x) for x in sys.argv[2].split(",")]:
    for h in [float(x) for x in sys.argv[3].split(",")]:
        best=[(-1,0,0)]*2
        for q,r in enumerate((.2,.3,.4,.5)):
            for R in (.7,1,1.5,2.5,4,7,12,20,35):
                v=solve(s2,h,L,n,int(round(2*n*r/1.0)) if r<.5 else n,int(np.argmin(np.abs(e-R))))
                if v!=v: break
                k=int(r==.5); best[k]=max(best[k],(round(v/cal,4),r,R))
        print("s2 %.2f h %.3f | r=1/2 only: %.4f (R=%g) | r<1/2: %.4f (r=%g, R=%g)"%(s2,h,best[1][0],best[1][2],best[0][0],best[0][1],best[0][2]),round(time.time()-t0),"s",flush=True)
