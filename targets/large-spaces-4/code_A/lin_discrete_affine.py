# Curated by Paata Ivanisvili
# Affine discrete form: is there M (unit diagonal) and a shift mu such that for every n in S^m
# some coordinate satisfies |(M n)_j - mu_j| <= 1/2 - eps ?  S = {-1,0,1} (default) or {-1,1} (scaled).
import sys, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
m=int(sys.argv[1]); B=float(sys.argv[2]); tl=float(sys.argv[3]); vals=(-1,0,1) if len(sys.argv)<5 else tuple(float(x) for x in sys.argv[4].split(','))
V=list(itertools.product(vals,repeat=m))
idx={};k=0
for j in range(m):
    for i in range(m):
        if i!=j: idx[(j,i)]=k; k+=1
nA=k; mu=nA; nV=len(V); st=nA+m; N=st+nV*m+1
Bm=B*(m-1)*max(abs(v) for v in vals)+2
rows=[];lo=[];up=[]
big=1+B*(m-1)*max(abs(v) for v in vals)+Bm+1
for a,n in enumerate(V):
    r=np.zeros(N); r[st+a*m:st+a*m+m]=1; rows.append(r); lo.append(1); up.append(m)
    for j in range(m):
        for sg in (1,-1):
            r=np.zeros(N)
            for i in range(m):
                if i!=j: r[idx[(j,i)]]=sg*n[i]
            r[mu+j]=-sg
            r[st+a*m+j]=big; r[-1]=1
            rows.append(r); lo.append(-np.inf); up.append(0.5+big-sg*n[j])
c=np.zeros(N); c[-1]=-1
integ=np.r_[np.zeros(st),np.ones(nV*m),0]
bd=Bounds(np.r_[-B*np.ones(nA),-Bm*np.ones(m),np.zeros(nV*m),-5],np.r_[B*np.ones(nA),Bm*np.ones(m),np.ones(nV*m),0.5])
r=milp(c,constraints=LinearConstraint(np.array(rows),lo,up),integrality=integ,bounds=bd,options=dict(time_limit=tl,disp=False))
print('affine m',m,'B',B,'vals',vals,'status',r.status,r.message)
if r.x is not None:
    print('eps',r.x[-1],'bound',-r.mip_dual_bound if r.mip_dual_bound is not None else None)
    M=np.eye(m)
    for (j,i),kk in idx.items(): M[j,i]=r.x[kk]
    print(np.round(M,4),'mu',np.round(r.x[mu:mu+m],4))
