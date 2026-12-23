# Curated by Paata Ivanisvili
# control: with BOTH means prescribed the minimal costs for signs and for multipliers differ for some single weights
import itertools, sys, numpy as np
import importlib.util
sys.argv=['x','5','2','0']; spec=importlib.util.spec_from_file_location('m','single_weight_onesided_lp.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from scipy.optimize import linprog
n=m.n; rows=m.rows
def mincost(P,w,T,pattern,signs):
    A=[];b=[];Ae=[];be=[]
    for i in range(n):
        for s in (1,-1):
            v=np.zeros(3*n); v[3*i]=-s; v[3*i+1]=s; v[3*i+2]=-1; A.append(v); b.append(0)
        if T[i]:
            v=np.zeros(3*n); v[3*i]=1; v[3*i+1]=1; v[3*i+2]=-1; A.append(v); b.append(0)
    for k in (0,1):
        v=np.zeros(3*n); v[k::3]=1/n; Ae.append(v); be.append(P[k])
    for (vp,vq),pt in zip(rows,pattern):
        if signs: Ae.append(vp if pt else vq); be.append(0)
        else:
            s=1 if pt else -1; A.append(-s*vp); b.append(0); A.append(s*vq); b.append(0)
    c=np.zeros(3*n)
    for i in range(n): c[3*i+2]=w[i]/n
    r=linprog(c,A_ub=np.array(A),b_ub=b,A_eq=np.array(Ae),b_eq=be,bounds=[(None,None)]*(3*n),method='highs')
    return r.fun if r.status==0 else np.inf
rng=np.random.default_rng(8); cnt=0; big=0; N=80
for t in range(N):
    w=np.exp(rng.uniform(0,2,n)); T=rng.random(n)<0.6
    if not T.any(): T[0]=True
    P=rng.uniform(0,3,2)
    gs=min(mincost(P,w,T,pt,True) for pt in itertools.product((0,1),repeat=len(rows))); gm=min(mincost(P,w,T,pt,False) for pt in itertools.product((0,1),repeat=len(rows)))
    if gs>gm*(1+1e-7): cnt+=1; big=max(big,gs/gm-1)
print('prescribed means: trials',N,'cases with a strictly smaller cost for multipliers',cnt,'largest relative gain %.4f'%big)
