# Curated by Paata Ivanisvili
# Map of the relaxation value (lp_fine.solve), calibrated: divided by u_num(0)/u_exact(0) of the same mesh (edge error of the scheme).
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, sys, time
from lp_fine import mesh, lam, solve
n=int(sys.argv[1]); e=mesh(n,60.); L,c=lam(e)
cal=np.linalg.solve(L[:n,:n],np.ones(n))[0]/np.sqrt(.25-c[0]**2)
Rs=[.7,1,1.5,2,3,4,6,8,12,16,24,32,48]; t0=time.time()
print("n",n,"calibration",round(cal,5))
for s2 in [.02,.05,.08,.1,.15,.2,.3,.4]:
    out=[]
    for h in [.001,.003,.01,.03,.1,.25]:
        v=[]
        for R in Rs:
            x,_=solve(s2,h,L,e,n,int(np.argmin(np.abs(e-R)))); v.append(x if x==x else -1)
            if x!=x: break
        out.append("h=%g: %.4f (R=%g)"%(h,max(v)/cal,Rs[int(np.argmax(v))]))
    print("s2",s2,"|","  ".join(out),"|",round(time.time()-t0),"s",flush=True)
