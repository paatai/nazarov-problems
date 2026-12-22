# Curated by Paata Ivanisvili
# single weight, one-sided level sets: h(L)=sup L(P) over cost<=1, for signs and for multipliers in [-1,1]; exact LP over all cone patterns
import itertools, sys, numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(int(sys.argv[1])); depth=int(sys.argv[2]); trials=int(sys.argv[3])
n=2**depth
# variables: p_i,q_i (leaves), c_i (cost of leaf i, unweighted) ; position of a node = mean of its leaves
def node_rows():
    out=[]
    for d in range(depth):
        size=n>>d
        for k in range(2**d):
            l=range(k*size,k*size+size//2); r=range(k*size+size//2,(k+1)*size)
            vp=np.zeros(3*n); vq=np.zeros(3*n)
            for i in l: vp[3*i]-=2/size; vq[3*i+1]-=2/size
            for i in r: vp[3*i]+=2/size; vq[3*i+1]+=2/size
            out.append((vp,vq))
    return out
rows=node_rows()
def solve(L,w,T,pattern,signs):
    A=[];b=[];Ae=[];be=[]
    for i in range(n):
        for s in (1,-1):
            v=np.zeros(3*n); v[3*i]=-s; v[3*i+1]=s; v[3*i+2]=-1; A.append(v); b.append(0)
        if T[i]:
            v=np.zeros(3*n); v[3*i]=1; v[3*i+1]=1; v[3*i+2]=-1; A.append(v); b.append(0)
    v=np.zeros(3*n)
    for i in range(n): v[3*i+2]=w[i]/n
    A.append(v); b.append(1)
    for (vp,vq),pt in zip(rows,pattern):
        if signs: Ae.append(vp if pt else vq); be.append(0)
        else:
            s=1 if pt else -1; A.append(-s*vp); b.append(0); A.append(s*vq); b.append(0)
    c=np.zeros(3*n)
    for i in range(n): c[3*i]=-L[0]/n; c[3*i+1]=-L[1]/n
    r=linprog(c,A_ub=np.array(A),b_ub=b,A_eq=np.array(Ae) if Ae else None,b_eq=be if Ae else None,bounds=[(None,None)]*(3*n),method='highs')
    if r.status==3 or r.status==4: return np.inf
    return -r.fun if r.status==0 else np.nan
worst=0; ndiff=0; out=0
for t in range(trials):
    w=np.exp(rng.uniform(0,3,n)); T=rng.random(n)<rng.choice([0.3,0.5,0.8]);
    if not T.any(): T[rng.integers(n)]=True
    a=rng.uniform(-1,1); L=(1.0,a) if rng.random()<0.5 else (a,1.0)
    if t%3==0: L=(1.0,1.0)
    hs=max(solve(L,w,T,pt,True) for pt in itertools.product((0,1),repeat=len(rows)))
    hm=max(solve(L,w,T,pt,False) for pt in itertools.product((0,1),repeat=len(rows)))
    if np.isinf(hs) and np.isinf(hm): ndiff+=1; continue
    rel=(hm-hs)/hs; worst=max(worst,rel)
    if rel>1e-7: out+=1; print('DIFFERENCE',L,w,T,hs,hm)
print('depth',depth,'trials',trials,'both infinite',ndiff,'differences',out,'largest relative difference %.2e'%worst)
