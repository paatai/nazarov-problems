# Curated by Paata Ivanisvili
# Which constraints of the relaxation are needed? Calibrated values (as in lp_map.py) with hull / determinant (W) / pair-sum (Q) switched off one at a time.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np, time
from lp_fine import mesh, lam, solve
n=30; e=mesh(n,60.); L,c=lam(e); cal=np.linalg.solve(L[:n,:n],np.ones(n))[0]/np.sqrt(.25-c[0]**2)
Rs=[.7,1,1.5,2,3,4,6,8,12,16,24,32,48]; t0=time.time(); print("n",n,"calibration",round(cal,4))
for s2 in [.1,.2,.35]:
    for h in [.001,.01,.1]:
        out=[]
        for name,kw in [("all",{}),("no hull",dict(hull=False)),("no W",dict(W=False)),("no Q",dict(pair=False)),("only Q",dict(hull=False,W=False)),("only W",dict(hull=False,pair=False)),("only hull",dict(W=False,pair=False))]:
            v=[]; st=0
            for R in Rs:
                x,res=solve(s2,h,L,e,n,int(np.argmin(np.abs(e-R))),**kw)
                if res.status==3: st=3; break
                if x!=x: break
                v.append(x)
            out.append("%s: %s"%(name,"unbounded" if st==3 else "%.3f (R=%g)"%(max(v)/cal,Rs[int(np.argmax(v))])))
        print("s2",s2,"h",h,"|","  ".join(out),"|",round(time.time()-t0),"s",flush=True)
