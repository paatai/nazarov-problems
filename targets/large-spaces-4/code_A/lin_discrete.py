# Curated by Paata Ivanisvili
# Discrete form of LIN with R=2: is there M (unit diagonal) such that for every n in {-1,0,1}^m, n != 0,
# some coordinate satisfies |(M n)_j| <= 1/2 - eps ?   Maximise eps (mixed integer programme, |M_ji| <= B).
import sys, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
m=int(sys.argv[1]); B=float(sys.argv[2]); tl=float(sys.argv[3])
V=[n for n in itertools.product((-1,0,1),repeat=m) if any(n) and next(x for x in n if x)==1]
idx={}
k=0
for j in range(m):
    for i in range(m):
        if i!=j: idx[(j,i)]=k; k+=1
nA=k; nV=len(V); N=nA+nV*m+1
rows=[];lo=[];up=[]
big=1+B*(m-1)+1
for a,n in enumerate(V):
    r=np.zeros(N); r[nA+a*m:nA+a*m+m]=1; rows.append(r); lo.append(1); up.append(m)
    for j in range(m):
        for sg in (1,-1):
            r=np.zeros(N)
            for i in range(m):
                if i!=j: r[idx[(j,i)]]=sg*n[i]
            r[nA+a*m+j]=big; r[-1]=1
            rows.append(r); lo.append(-np.inf); up.append(0.5+big-sg*n[j])
c=np.zeros(N); c[-1]=-1
integ=np.r_[np.zeros(nA),np.ones(nV*m),0]
bd=Bounds(np.r_[-B*np.ones(nA),np.zeros(nV*m),-5],np.r_[B*np.ones(nA),np.ones(nV*m),0.5])
r=milp(c,constraints=LinearConstraint(np.array(rows),lo,up),integrality=integ,bounds=bd,options=dict(time_limit=tl,disp=False))
print('m',m,'B',B,'status',r.status,r.message); 
if r.x is not None:
    print('eps',r.x[-1],'bound',-r.mip_dual_bound if r.mip_dual_bound is not None else None)
    M=np.eye(m)
    for (j,i),kk in idx.items(): M[j,i]=r.x[kk]
    print(np.round(M,4))
