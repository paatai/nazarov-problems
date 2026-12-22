# Curated by Paata Ivanisvili
# Claim 2 as a statement of linear algebra (evidence only).  Directions: the N-th roots of unity, N even.  A polygon Q gives the vector
# L(Q) = (total length of the sides with direction w^k)_k ; the sides of a polygon Omega as in Claim 2 give 0 in the quotient by
# [u]+[-u].  A dissection into copies g_1 Q,...,g_n Q gives  sum g_i L(Q) = 0 in this quotient (rotations: k -> k+a; reversed copies: k -> a-k).
# Test: for an odd number n of isometries the kernel of sum g_i lies in the kernel of all functionals of Claim 2 (exact arithmetic).
import random
from fractions import Fraction as F
random.seed(11)
def rank(M):
    M=[r[:] for r in M]; rk=0; rows=len(M); cols=len(M[0]) if M else 0
    for c in range(cols):
        p=next((i for i in range(rk,rows) if M[i][c]!=0),None)
        if p is None: continue
        M[rk],M[p]=M[p],M[rk]; piv=M[rk][c]
        for i in range(rk+1,rows):
            if M[i][c]!=0:
                f=M[i][c]/piv; M[i]=[a-f*b for a,b in zip(M[i],M[rk])]
        rk+=1
    return rk
def functionals(N):
    odd=N
    while odd%2==0: odd//=2
    step=N//odd                 # w^step generates the roots of unity of odd order in the group
    M={(step*i)%N for i in range(odd)}
    seen=set(); out=[]
    for k in range(N):
        if k in seen: continue
        row=[F(0)]*N
        for m in M:
            row[(k+m)%N]=F(1); row[(k+m+N//2)%N]=F(-1); seen|={(k+m)%N,(k+m+N//2)%N}
        out.append(row)
    return out
tot=0; even_bad=0; even=0
for N in (4,6,8,10,12,16,18,20,24,30,40):
    h=N//2; fun=functionals(N)
    for rep in range(60):
        n=random.choice([1,3,5,7,9,11]); par=rep%4==3
        if par: n+=1
        g=[(random.randrange(N),random.random()<0.5) for _ in range(n)]
        Op=[[F(0)]*N for _ in range(h)]
        for a,r in g:
            for k in range(N):
                t=((a-k) if r else (a+k))%N
                if t<h: Op[t][k]+=1
                else: Op[t-h][k]-=1
        ok=rank(Op+fun)==rank(Op)
        if not par:
            tot+=1; assert ok,(N,g)
        else:
            even+=1; even_bad+=not ok
print('odd numbers of isometries:',tot,'tests, Claim 2 holds in all of them; even numbers:',even,'tests, the relations fail in',even_bad)
