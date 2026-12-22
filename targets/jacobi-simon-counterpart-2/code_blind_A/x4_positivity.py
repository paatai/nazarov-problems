# Positivity of the weight-6 part for A=x^4, modulo telescoping terms: P6 + sum t_i N_i + sum c_j B_j = z^T G z, G > 0
import numpy as np, cvxpy as cp, pickle
from x4_general import *
from sympy.polys.matrices import DomainMatrix
K=6; D=dens(K)
ms=[m for k in range(1,6) for m in monos(k)]
B=[trunc(R.from_dict({m:QQ(1)})-shift(m,K),K) for m in ms]
rows=sorted({m for f in B+[D] for m,c in f.terms() if weight(m)<=5})
Am=DomainMatrix([[f.get(r,QQ(0)) for f in B] for r in rows],(len(rows),len(ms)),QQ)
ns=Am.nullspace().to_Matrix(); print('nullspace dimension',ns.rows)
aug=DomainMatrix([[f.get(r,QQ(0)) for f in B]+[D.get(r,QQ(0))] for r in rows],(len(rows),len(ms)+1),QQ); rr,piv=aug.rref(); rr=rr.to_Matrix()
sol=[QQ(0)]*len(ms)
for i,pc in enumerate(piv): sol[pc]=QQ(rr[i,len(ms)].p,rr[i,len(ms)].q)
P6=part(D-sum((c*f for c,f in zip(sol,B)),R(0)),6)
N=[]; Nvec=[]
for i in range(ns.rows):
    f=sum((QQ(ns[i,j].p,ns[i,j].q)*B[j] for j in range(len(ms)) if ns[i,j]!=0),R(0)); assert trunc(f,5)==0
    N.append(part(f,6)); Nvec.append(sum((QQ(ns[i,j].p,ns[i,j].q)*R.from_dict({ms[j]:QQ(1)}) for j in range(len(ms)) if ns[i,j]!=0),R(0)))
B6=[]; m6=monos(6)
for m in m6: B6.append(part(R.from_dict({m:QQ(1)})-shift(m,K),6))
for f,g in zip(Nvec,N): print('null:',f,' ->',g)
zmon=[(3,0,0,0,0,0),(2,1,0,0,0,0),(1,2,0,0,0,0),(0,3,0,0,0,0),(1,0,1,0,0,0),(0,1,1,0,0,0),(1,0,0,1,0,0),(0,1,0,1,0,0),(0,0,0,0,1,0),(0,0,0,0,0,1)]
names=['Y3','Y2Q','YQ2','Q3','YW','QW','YS','QS','v','Z']
G=cp.Variable((10,10),symmetric=True); t=cp.Variable(len(N)); c=cp.Variable(len(B6)); lam=cp.Variable()
allm=set()
for i in range(10):
    for j in range(10): allm.add(tuple(a+b for a,b in zip(zmon[i],zmon[j])))
for f in [P6]+N+B6: allm|=set(f.keys())
cons=[]
for m in allm:
    lhs=sum(G[i,j] for i in range(10) for j in range(10) if tuple(a+b for a,b in zip(zmon[i],zmon[j]))==m)
    rhs=float(P6.get(m,0))+sum(float(f.get(m,0))*t[i] for i,f in enumerate(N) if f.get(m,0)!=0)+sum(float(f.get(m,0))*c[i] for i,f in enumerate(B6) if f.get(m,0)!=0)
    cons.append(lhs==rhs)
cons+=[G>>lam*np.eye(10)]
pr=cp.Problem(cp.Maximize(lam),cons+[lam<=1]); pr.solve(solver=cp.CLARABEL)
print(pr.status,'lambda =',lam.value); np.set_printoptions(linewidth=170,precision=3,suppress=True)
if G.value is not None: print(names); print(G.value); print('t',t.value); print('c',{str(R.from_dict({m:QQ(1)})):round(float(x),3) for m,x in zip(m6,c.value)}); print('eig',np.linalg.eigvalsh(G.value))
