# Curated by Paata Ivanisvili
# P4 Theorem 1 on a finite grid Z = A x A (L = 2, p = 4, C = 0): the largest c for which a field exists = minimum over all chains on Z with f_i(z) = z_i (two separate LPs); value for the infinite plane is smaller
import numpy as np, sys
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
p=4.0
def grid(A): return np.array([(a,b) for a in A for b in A],float)
def field(A,r):
    Z=grid(A); n=len(Z); s=Z.sum(1); f=lambda u:np.sign(u)*abs(u)**(p-1); I,J=np.triu_indices(n,1); m=len(I); G=lil_matrix((m+n,2*n+1)); k=np.arange(m)
    for c in (0,1): G[k,2*I+c]=Z[I,c]-Z[J,c]; G[k,2*J+c]=Z[J,c]-Z[I,c]
    b=np.concatenate([(s[I]-s[J])*(f(s[I])-f(s[J])),np.zeros(n)]); i=np.arange(n); G[m+i,2*i]=-Z[:,0]; G[m+i,2*i+1]=-r*Z[:,1]; G[m+i,2*n]=abs(s)**p
    c=np.zeros(2*n+1); c[-1]=-1; R=linprog(c,A_ub=G.tocsr(),b_ub=b,bounds=[(None,None)]*(2*n)+[(None,None)],method="highs"); return R.x[-1]
def chains(A,r):
    Z=grid(A); n=len(Z); s=Z.sum(1); f=lambda u:np.sign(u)*abs(u)**(p-1); I,J=np.triu_indices(n,1); m=len(I); E=lil_matrix((2*n+1,m+n)); k=np.arange(m)
    for c in (0,1): E[2*I+c,k]=Z[I,c]-Z[J,c]; E[2*J+c,k]=Z[J,c]-Z[I,c]
    i=np.arange(n); E[2*i,m+i]=-Z[:,0]; E[2*i+1,m+i]=-r*Z[:,1]; E[2*n,m+i]=abs(s)**p; b=np.zeros(2*n+1); b[-1]=1
    c=np.concatenate([(s[I]-s[J])*(f(s[I])-f(s[J])),np.zeros(n)]); R=linprog(c,A_eq=E.tocsr(),b_eq=b,bounds=(0,None),method="highs"); return R.fun
for r in (1.05,1.5,2.,3.,6.):
    for q in (1,2,3,4,5):
        A=np.arange(-q,q+1); print("ratio",r,"grid",2*q+1,"fields %.5f chains %.5f"%(field(A,r),chains(A,r)),flush=True)
