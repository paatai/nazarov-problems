# Independent check of the combinatorial claims of Sections 4 and 5 (exact arithmetic), n = 1 and n = 2.
# K is the number of levels; the identities do not depend on it, so a small K is used here.
from fractions import Fraction as F
import itertools, sys, random
random.seed(5)
def cube(b,s): return (tuple(b),s)
def inside(A,B): return all(B[0][i]<=A[0][i] and A[0][i]+A[1]<=B[0][i]+B[1] for i in range(len(A[0])))
def disjoint(A,B): return any(A[0][i]+A[1]<=B[0][i] or B[0][i]+B[1]<=A[0][i] for i in range(len(A[0])))
def parts(R,N,r):
    n=len(R[0]); l=R[1]; q=[x+l/2 for x in R[0]]; E=list(itertools.product((0,1),repeat=n))
    sub={(i,e):cube([q[k]-l*F(e[k],2**i) for k in range(n)],l*F(1,2**i)) for i in range(1,N+1) for e in E}
    Fq=cube([x-l*F(1,2**(N+1)) for x in q],l*F(1,2**(N+1))); cells=[]
    for i in range(1,N):
        s=l*F(1,2**(r+i)); D=cube([x-l*F(1,2**(i+1)) for x in q],l*F(1,2**i))
        for e in E:
            b,L=sub[(i,e)]
            for z in itertools.product(range(2**r),repeat=n):
                P=cube([b[k]+z[k]*s for k in range(n)],s)
                if not inside(P,D):
                    assert disjoint(P,D); cells.append(P)
    return q,sub,Fq,cells
def prime(P): return cube([x+P[1]/4 for x in P[0]],P[1]/4)
def dist0(q,P): return max(max(P[0][k]-q[k],q[k]-P[0][k]-P[1],F(0)) for k in range(len(q)))
def far0(q,P): return max(max(abs(P[0][k]-q[k]),abs(P[0][k]+P[1]-q[k])) for k in range(len(q)))
def run(n,N,r,K):
    Q0=cube([F(0)]*n,F(1)); eps=F(1,2**(n*(N-1))); lev=[[Q0]]; S=[]; ok=True; massF=F(0)
    for j in range(K):
        nxt=[]; xj=F(4)**(n*j)
        for R in lev[j]:
            q,sub,Fq,cells=parts(R,N,r); ones=(1,)*n
            assert sum(P[1]**n for P in cells)==(1-eps)*R[1]**n and Fq[1]**n==eps*R[1]**n/4**n
            for P in cells: assert 2**(r-1)*P[1]<=dist0(q,P) and far0(q,P)<=2**r*P[1]
            fam=[R]+[sub[(i,e)] for i in range(2,N+1) for e in itertools.product((0,1),repeat=n)]; S+=fam
            assert sum(inside(Fq,Q) for Q in fam)==N; massF+=xj*Fq[1]**n
            nxt+=[prime(P) for P in cells]
        assert F(4)**(n*(j+1))*sum(P[1]**n for P in nxt)==(1-eps)**(j+1)
        lev.append(nxt)
    assert massF==sum(eps*(1-eps)**j for j in range(K))/4**n
    # smallest cube of S that strictly contains Q, number of children, Carleson/sparse constant 8/3
    S=sorted(set(S),key=lambda Q:-Q[1]); ch={Q:0 for Q in S}; ratio=0; mass={Q:Q[1]**n for Q in S}; par={}
    byside={}
    for Q in S: byside.setdefault(Q[1],set()).add(Q)
    sides=sorted(byside)
    for Q in S:
        for s in sides:
            if s<=Q[1]: continue
            c=[P for P in byside[s] if inside(Q,P)]
            if c: par[Q]=c[0]; ch[c[0]]+=1; ratio=max(ratio,c[0][1]/Q[1]); break
    for Q in reversed(S):
        if Q in par: mass[par[Q]]+=mass[Q]
    carl=max(mass[Q]/Q[1]**n for Q in S)
    assert ratio<=2**(r+3) and max(ch.values())<=2**(n*(r+1)) and carl<=F(8,3)
    print('n=%d N=%d r=%d K=%d: |S|=%d, max ratio 2^%d (claimed 2^%d), max children %d (claimed %d), Carleson %.4f (claimed 8/3)'%(n,N,r,K,len(S),ratio.numerator.bit_length()-1,r+3,max(ch.values()),2**(n*(r+1)),float(carl)))
    return lev,parts
for a in [(1,2,4,2),(1,4,4,2),(1,6,5,2),(2,2,4,1),(2,4,4,1),(1,3,4,3)]: run(*a)
