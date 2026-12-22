# Curated by Paata Ivanisvili
# Point masses mu = M delta_1: Conjecture X and the inequality |v(1)|^2 <= Psi_n(||v||^2) of Proposition 4 for all K with |K| <= 3, max K <= 9,
# 13 values of M up to 300 (50-digit arithmetic).  For K = {1..n} both are equalities (Theorem 2, Proposition 4).
import itertools
from mpmath import mp, mpf, mpc, matrix, lu_solve
mp.dps=50
def series1(M,m):          # delta for M*delta_1: exp(-2M z/(1-z))
    d=[mpf(1)]
    for j in range(1,m+1): d.append(-sum(2*M*q*d[j-q] for q in range(1,j+1))/j)
    return d
def solve(d,K):
    m=max(K); A=matrix(len(K),m)
    for i,k in enumerate(K):
        for j in range(1,k+1): A[i,j-1]=d[k-j]
    y=lu_solve(A*A.T,matrix([-d[k] for k in K])); v=A.T*y; v=[mpf(1)]+[v[i] for i in range(m)]
    return v,sum(x*x for x in v)
def Esum(t,n):
    e=[mpf(1)]
    for j in range(1,n+1): e.append(sum(2*t*q*e[j-q] for q in range(1,j+1))/j)
    return e
def Psi(n,c):
    lo,hi=mpf(0),mpf(1)
    while sum(x*x for x in Esum(hi,n))<c: hi*=2
    for _ in range(160):
        mid=(lo+hi)/2
        if sum(x*x for x in Esum(mid,n))<c: lo=mid
        else: hi=mid
    return sum(Esum(lo,n))**2
worstS=(0,);worstX=(0,)
for M in [mpf(x) for x in ('0.1','0.5','1','2','3','5','8','12','20','40','80','150','300')]:
    bS=(0,);bX=(0,)
    d=series1(M,9)
    for n in (1,2,3):
        D=sum(x*x for x in Esum(M,n))
        for K in itertools.combinations(range(1,10),n):
            v,c=solve(d,K); r=c/D; v1=sum(v)**2; s=v1/Psi(n,c) if c>1+mpf(10)**-30 else mpf(1)
            if r>bX[0]: bX=(r,K)
            if s>bS[0] and tuple(K)!=tuple(range(1,n+1)): bS=(s,K)
    print('M=%s  max cost^2/D^2 = %s at %s;  max |v(1)|^2/Psi over K != {1..n}: %s at %s'%(mp.nstr(M,4),mp.nstr(bX[0],8),bX[1],mp.nstr(bS[0],8),bS[1]),flush=True)
