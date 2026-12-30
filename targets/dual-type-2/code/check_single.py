# Curated by Paata Ivanisvili
# Linear programs for the statement "one coordinate at a time" (Theorem 6 of constructor_A.md), n = 2, 3, random rates.
import numpy as np, itertools
from scipy.optimize import linprog
rng=np.random.default_rng(2)
def solve(n,lam,const=3.0):
    S=[np.array(s) for s in itertools.product((-1,1),repeat=n)]; N=len(S); idx={tuple(s):k for k,s in enumerate(S)}
    edge={}; 
    for k,s in enumerate(S):
        for j in range(n): f=s.copy(); f[j]*=-1; edge[k,j]=edge.setdefault((min(k,idx[tuple(f)]),j),len(set(edge.values())))
    E=max(edge.values())+1; nv=E+N*n*N+1; Ae=[];be=[];Au=[]
    row=lambda:np.zeros(nv)
    for k,s in enumerate(S):
        for j in range(n):
            o=E+(k*n+j)*N
            for i in range(n):
                sg=np.array([q[i]*lam[a,i] for a,q in enumerate(S)]); ab=np.array([lam[a,i] for a in range(N)])
                if i==j: r=row(); r[o:o+N]=s[j]*sg; r[edge[k,j]]-=1; Ae.append(r); be.append(0)
                else:
                    for e in (1,-1): r=row(); r[o:o+N]=e*sg; r[edge[k,i]]-=1; Au.append(r)
                r=row(); r[o:o+N]=ab; r[edge[k,i]]-=const; Au.append(r)
    r=row(); r[:E]=1; Ae.append(r); be.append(1)
    for e in range(E): r=row(); r[e]=-1; r[-1]=1; Au.append(r)
    c=row(); c[-1]=-1
    R=linprog(c,A_ub=np.array(Au),b_ub=np.zeros(len(Au)),A_eq=np.array(Ae),b_eq=be,bounds=[(0,None)]*nv,method='highs')
    return -R.fun if R.status==0 else -1
for n,rep in ((2,60),(3,25)):
    v=[solve(n,np.exp(rng.uniform(-3,3,size=(2**n,n)))) for _ in range(rep)]
    print('n=%d: %d random systems, all feasible with g > 0: %s (smallest min g = %.2e)'%(n,rep,min(v)>0,min(v)))
