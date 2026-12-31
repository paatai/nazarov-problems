# Curated by Paata Ivanisvili
# Hostile audit 2 of N027 (b), Theorem 8: the limit problem as a linear program.  For given theta find M=N_->0 on the grid i/K, 0<i<=K, with
# M concave, exp(2 s/theta) M concave, q M(s) >= M(s') for s'<=s, q=1/(1-2^-d).  Smallest feasible theta (bisection) against theta_d.
import numpy as np
from scipy.optimize import linprog, brentq
from scipy.sparse import lil_matrix
def feasible(theta,q,K):
    s=np.arange(1,K+1)/K; n=K; rows=[]; A=lil_matrix((2*(n-2)+n-1+1,n)); r=0
    for i in range(1,n-1):
        A[r,i-1]=1;A[r,i]=-2;A[r,i+1]=1;r+=1
        e=np.exp(2*(s[i-1:i+2]-s[i])/theta); A[r,i-1]=e[0];A[r,i]=-2*e[1];A[r,i+1]=e[2];r+=1
    # M(0+)>=0 for the concave extensions to 0: M_1 >= M_2/2, same for exp(2s/theta)M (positivity on (0,1))
    A[r,0]=-1;A[r,1]=0.5;r+=1
    # M is concave, so q M(s)>=M(s') for all s'<=s follows from q M(1) >= M(s')
    for i in range(n-1): A[r,i]=1;A[r,n-1]=-q;r+=1
    c=np.zeros(n); Aeq=np.zeros((1,n)); Aeq[0,K//2]=1
    res=linprog(c,A_ub=A.tocsr()[:r],b_ub=np.zeros(r),A_eq=Aeq,b_eq=[1],bounds=[(0,None)]*n,method="highs"); return res.status==0
for d in (1,2,3,4,6):
    q=1/(1-2.0**-d); f=lambda t:(t/2)*np.exp(2/t-1)-q; th=4/(8-np.e) if d==1 else brentq(f,1,2); out=[]
    for K in (16,32,64,128):
        lo,hi=0.4,2.2
        for _ in range(22):
            md=(lo+hi)/2
            if feasible(md,q,K): hi=md
            else: lo=md
        out.append(hi)
    print("d",d,"q %.4f"%q,"theta_d = %.5f"%th,"LP, K=16,32,64,128:",["%.5f"%x for x in out])
