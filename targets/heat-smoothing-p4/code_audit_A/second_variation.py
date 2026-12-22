# Curated by Paata Ivanisvili.
# local stability of the one-variable optimizer against perturbations in all dimensions (evidence only)
import sys,time
from core1 import *
ps=[float(x) if float(x)%1 else int(float(x)) for x in sys.argv[1].split(',')]
bad=0; worst=0
for p in ps:
    for d in (1,2,3,4,6,9):
        for D in sorted({d+2,d+4,2*d+6}):
            for t in (.02,.1,.4,1.0,np.inf):
                m=None if p%2==0 else 2401
                o=OneD(p,d,D,t,m); b=o.opt(starts=5,seed=1); L=o.local(b[1])
                j1=[z for z in L if z[0]==1]; rest=[z for z in L if z[0]>1]
                top1=j1[0][1]; sec=j1[0][2]; mx=max([z[1] for z in rest]+[0]); jm=[z[0] for z in rest if z[1]==mx]
                flag='' 
                if top1>1+2e-5 or mx>1+1e-6: flag='  <<<<<< VIOLATION'; bad+=1
                worst=max(worst,mx,sec if sec==sec else 0)
                print("p=%-5s d=%d D=%d t=%-5s  log(A e^{dt})=%.8f  j=1: %.6f, %.4f  j>=2: %.4f (j=%s)%s"%(p,d,D,t,b[0],top1,sec,mx,jm[:1],flag),flush=True)
print("violations",bad,"largest eigenvalue apart from the rotation mode",worst)
