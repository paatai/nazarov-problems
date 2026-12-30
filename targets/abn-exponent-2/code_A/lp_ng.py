# Curated by Paata Ivanisvili
# Relaxation WITHOUT ghost gain (all costs >= 0), Sigma = I = [-1/2,1/2] (worst case by the time change, log 1.53), |S| = 1, lengths s1 >= s2, gap h.
# Region |y|<r of I: T1 = T0 = t1 >= T2 = t2;  r<|y|<1/2: T1 = T2 = m >= T0 = l0;  |y|>1/2: T1 = T2 = m, T0 = 0.  Outside |y|>R: m = const = minf (free).
# Constraints: types, Lambda(T1+T2) <= 0 where T1=T2, hull, pair sum Q, cap m,t2 <= tau2 = pi sqrt(s2(1+h-s2)).  Value = max t1(0)/(pi/2), calibrated.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys, time
from scipy.optimize import linprog
from lp_fine import mesh, lam
pi=np.pi
def solve(s2,h,L,e,c,n,nr,cap=True):
    s1=1-s2; N=len(c); R=e[-1]; out=(1/(R-c)+1/(R+c))/pi; nm=N-nr; n0=n-nr; nv=2*nr+nm+1+n0
    r=np.arange(nr); d=np.arange(nm); z=np.arange(n0); A=np.hstack([L,-out[:,None]])       # last column: value at infinity
    def M(): return np.zeros((N+1,nv))
    T1,T2,T0=M(),M(),M()
    T1[r,r]=1; T2[r,nr+r]=1; T0[r,r]=1
    for T in (T1,T2): T[nr+d,2*nr+d]=1; T[N,2*nr+nm]=1
    T0[nr+z,2*nr+nm+1+z]=1
    G=[A @ T1,A @ T2,(A @ (T1+T2))[nr:],(A @ T0)[:n],(A @ (T0+T1))[:n]]; b=[np.full(N,pi*s1),np.full(N,pi*s2),np.zeros(nm),np.full(n,pi*(1+h)),np.full(n,2*pi*s1)]
    O=np.zeros((nr,nv)); O[r,nr+r]=1; O[r,r]=-1; G.append(O); b.append(np.zeros(nr))
    if n0: O=np.zeros((n0,nv)); O[z,2*nr+nm+1+z]=1; O[z,2*nr+z]=-1; G.append(O); b.append(np.zeros(n0))
    ub=np.full(nv,pi*(1+h)); 
    if cap: ub[nr:2*nr+nm+1]=pi*np.sqrt(s2*(1+h-s2))
    co=np.zeros(nv); co[0]=-1
    res=linprog(co,A_ub=np.vstack(G),b_ub=np.concatenate(b),bounds=np.c_[np.zeros(nv),ub],method="highs")
    return -res.fun/(pi/2) if res.status==0 else float("nan")
if __name__=="__main__":
    n=int(sys.argv[1]); e=mesh(n,30.,q=1.15); L,c=lam(e); cal=np.linalg.solve(L[:n,:n],np.ones(n))[0]/np.sqrt(.25-c[0]**2); t0=time.time()
    print("n",n,"cells",len(c),"calibration",round(cal,4),flush=True)
    for s2 in [float(x) for x in sys.argv[2].split(",")]:
        for h in [float(x) for x in sys.argv[3].split(",")]:
            v=[(round(solve(s2,h,L,e,c,n,max(1,int(round(2*n*r))))/cal,4),r) for r in (.15,.25,.35,.45,.5)]
            print("s2 %.3f h %.3f | max %.4f at r=%g |"%((s2,h)+max(v)),v,round(time.time()-t0),"s",flush=True)
