# Curated by Paata Ivanisvili
# find sparse feasible combos at d=inf: minimise l1 norm of family coefficients given b_1>=(1+t)^-6, b_l>=0
import numpy as np, sys
from lpgen import *
import run_inf2 as R
from scipy.optimize import linprog
s=float(sys.argv[1]); ks=[float(a) for a in sys.argv[2].split(',')]; lams=[float(a) for a in sys.argv[3].split(',')]
R.Ls=list(range(0,16))+[18,20,24,30,40,60,100,200,1000]
fams=[Family(1.0)]+[Family(k,lams=lams) for k in ks]
labels=[]
for f in fams:
    for c in range(f.ns.shape[1]): labels.append((f.k,c))
A=build(fams,s,np.inf,R.Ls,R.taus)
colsc=np.abs(A).max(axis=0); A=A/colsc
Lrep=np.repeat(np.array(R.Ls),len(R.taus)); trep=np.tile(R.taus,len(R.Ls))
W=np.where(Lrep==1,(1+trep)**-6.0,0.0)
n=A.shape[1]
# x=u-v, min sum(u+v), A x >= W
r=linprog(np.ones(2*n),A_ub=np.hstack([-A,A]),b_ub=-W,bounds=[(0,None)]*(2*n),method='highs-ds')
print('status',r.status,'l1',None if r.x is None else r.fun)
if r.x is not None:
    x=r.x[:n]-r.x[n:]
    print('min',(A@x-W).min())
    # translate back to physical coefficients per family: vector in (q.., c_lam)
    pos=0
    for f in fams:
        m=f.ns.shape[1]
        xs=x[pos:pos+m]/colsc[pos:pos+m]; pos+=m
        if np.abs(xs).max()<1e-12: continue
        v=f.ns@xs
        print('k=%.3f'%f.k,'q=',np.array2string(v[:f.n+1],precision=5),'atoms',[(l,float('%.5g'%c)) for l,c in zip(f.lams,v[f.n+1:]) if abs(c)>1e-9])
