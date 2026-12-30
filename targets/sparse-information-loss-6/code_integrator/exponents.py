# Curated by Paata Ivanisvili
# Exact rational test of the exponents in paper/sparse-information-loss-different-weights-2 (not used in the proofs).
import random
from fractions import Fraction as F
from itertools import combinations
H=F(1,2); random.seed(1); n1=n2=0
def test(x):                      # x = the numbers 1/p_1,...,1/p_M with the sum 1, M = m+1
    global n1
    M=len(x); m=M-1; q=sorted(x,reverse=True); S=[None]+[sum(q[:k]) for k in range(1,m+1)]; last=q[-1]
    eps=[None]+[m+1-k+(k-S[k])/min(S[k],H) for k in range(1,m+1)]; kap=[None]+[m-k+k*max(F(2),1/S[k]) for k in range(1,m+1)]
    for k in range(1,m+1):
        assert (eps[k]==kap[k]==m-k+k/S[k]) if S[k]<=H else (eps[k]==m+1+k-2*S[k] and kap[k]==m+k)
    fe=min(eps[1:m]+[2*m-2+2*last]); fn=min(kap[1:m]+[F(2*m-1)])
    for r in range(1,m+1):                       # r = |C|, the functions that are not spread
        for C in combinations(range(M),r):
            T=sum(x[l] for l in C); th=min(T,H); I=M-r
            e=I+(r-T)/th if I>=2 else (m-T)/th
            ka=e if T<=H else e+2*T-1
            assert e>=fe and ka>=fn and ka>=(kap[r] if I>=2 else 2*m-1); n1+=1
    agree=(fe==min(eps[1:])); q1,q2=1/q[0],1/q[1]; qM=1/last
    cond=True if m>=5 else (q1<=2+2/qM if m==3 else (q1<=3+2/qM or 1/q1+1/q2>=1/(2+1/qM)) if m==4 else False)
    assert agree==cond,(x,agree,cond)
    if q[0]>=H: assert fn==m+1==kap[1]
    if m>=3: assert fn==min(kap[1:m])
    if m==2 and q[0]<H: assert fn==3 and kap[1]==1+1/q[0]
for t in range(6000):
    M=random.randint(3,9); w=[random.randint(1,random.choice([3,10,60])) for _ in range(M)]; s=sum(w); test([F(a,s) for a in w]); n2+=1
for m,e,k in ((3,F(5),5),(4,F(34,5),7),(5,F(8),8),(6,F(69,7),10),(7,F(11),11)):   # the table
    x=[F(1,m+1)]*(m+1); S=[None]+[F(j,m+1) for j in range(1,m+1)]
    assert min(m+1-j+(j-S[j])/min(S[j],H) for j in range(1,m+1))==e and min(m-j+j*max(F(2),1/S[j]) for j in range(1,m+1))==k
    p=F(m+1,m); print('m =',m,' gamma_2: lower',1/(p*e),' upper',1/(p*min(e,2*m-2+F(2,m+1))),' beta_2',1+F(1,k)); test(x)
print(n2,'exponent vectors,',n1,'pairs (I,C): all identities and inequalities hold')
