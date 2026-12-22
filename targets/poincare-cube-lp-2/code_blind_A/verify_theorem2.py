"""Exact verification of the finite identity used in the proof of Theorem 2 (Section 3 of the report).  Only integer and rational arithmetic decides.

Notation at a point x of {-1,1}^n, for h: {-1,1}^n -> R and a constant c:  v_i = D_i h, H_ij = D_i D_j h (i != j), T_ijk = D_i D_j D_k h (distinct), u = c + sum_i v_i.
F(h) = E(c+Delta h)^4 - c^4 - E|grad h|^4 ,  G(h) = -(d/dt) F(e^{-t Delta} h) at t = 0.
IDENTITY:  12 F(h) + G(h) = E[ a.A.a + sum_i b_i.B.b_i + sum_{i!=j} (g_ij.C.g_ij + g'_ij.E.g'_ij) + sum_{i,j,k distinct} ( sum_l w_l.D.w_l + sum_{l!=m} w_l.O.w_m ) ].

Part 1: the matrices A, B, C, E, D+2O, D-O are positive definite (exact LDL^T).
Part 2: the identity for n = 5, as an identity between quartic forms in c and the Fourier coefficients of h.  The coefficient of z_{A1} z_{A2} z_{A3} z_{A4} (z_0 = c, z_A = Fourier
        coefficient of h, A1^A2^A3^A4 = empty) is, on both sides, a polynomial of degree <= 5 in the seven intersection counts, so n = 5 implies all n (see the report).
"""
from fractions import Fraction as Fr
import itertools, sys
import numpy as np
q=lambda rows: [[Fr(x) for x in r.split()] for r in rows]
A=q(["15 3","3 2/3"])
B=q(["69 39 -31 76 -52 26 -15","39 167/6 -22 52 -36 18 -10","-31 -22 61/3 -41 30 -14 26/3","76 52 -41 787/8 -68 34 -19","-52 -36 30 -68 119/2 -23 15","26 18 -14 34 -23 12 -7","-15 -10 26/3 -19 15 -7 6"])
C=q(["29 8 0 0 22 -10","8 17/6 0 0 15/2 -3","0 0 17 0 0 15/2","0 0 0 283/24 0 0","22 15/2 0 0 22 -9","-10 -3 15/2 0 -9 15/2"])
E=q(["271/48 19/3","19/3 15/2"])
D=q(["31/6 -5/2 0","-5/2 20/9 0","0 0 47/18"])
O=q(["-91/48 0 0","0 5/4 0","0 0 -5/4"])
def pivots(M):
    n=len(M); M=[r[:] for r in M]; d=[]
    assert all(M[i][j]==M[j][i] for i in range(n) for j in range(n))
    for k in range(n):
        d.append(M[k][k])
        if M[k][k]<=0: return d
        for i in range(k+1,n):
            f=M[i][k]/M[k][k]
            for j in range(k,n): M[i][j]-=f*M[k][j]
    return d
comb=lambda X,Y,s: [[x+s*y for x,y in zip(a,b)] for a,b in zip(X,Y)]
ok=True
for name,M in (("A",A),("B",B),("C",C),("E",E),("D+2O",comb(D,O,2)),("D-O",comb(D,O,-1))):
    p=pivots(M); good=len(p)==len(M) and min(p)>0; ok&=good; print("positive definite %-5s %s   pivots %s"%(name,good,", ".join(map(str,p))))
def features(n):
    """list of (block name, row index in block, dict {(S,S'): integer}), one feature = one quadratic form sum coef * D_S h * D_S' h ; S = 0 means the constant c"""
    R=range(n); b=lambda *I: sum(1<<i for i in I); out=[]
    def form(terms):
        d={}
        for s,t,co in terms: d[(s,t)]=d.get((s,t),0)+co
        return d
    lev0=[form([(0,b(a),1) for a in R]), form([(b(a),b(e),1) for a in R for e in R if a!=e])]
    lev1=[]
    for i in R:
        J=[a for a in R if a!=i]
        lev1.append([form([(0,b(i),1)]), form([(b(i),b(a),1) for a in J]), form([(b(i),b(i,a),1) for a in J]), form([(b(a),b(i,a),1) for a in J]), form([(b(i,a),b(i,a),1) for a in J]),
                     form([(0,b(i,a),1) for a in J]+[(b(a),b(i,e),1) for a in J for e in J if a!=e]), form([(b(i,a),b(i,e),1) for a in J for e in J if a!=e])])
    lev2=[]
    for i,j in itertools.permutations(R,2):
        J=[a for a in R if a not in (i,j)]; H=b(i,j)
        lev2.append(([form([(0,H,1)]), form([(b(i),b(j),1)]), form([(b(i),H,1),(b(j),H,1)]), form([(H,H,1)]), form([(b(a),H,1) for a in J]), form([(H,b(i,a),1) for a in J]+[(H,b(j,a),1) for a in J])],
                     [form([(b(i),H,1),(b(j),H,-1)]), form([(H,b(i,a),1) for a in J]+[(H,b(j,a),-1) for a in J])]))
    lev3=[]
    for t in itertools.permutations(R,3):
        T=b(*t); w=[]
        for l in range(3):
            i=t[l]; j,k=[t[m] for m in range(3) if m!=l]; w.append([form([(b(i),b(j,k),1)]), form([(b(i),T,1)]), form([(b(i,j),b(i,k),1)])])
        lev3.append(w)
    return lev0,lev1,lev2,lev3
def check(n):
    N=1<<n; LCM=144; lev0,lev1,lev2,lev3=features(n)
    ev=lambda S,X: (X==0) if S==0 else (X&S==S)                   # factor c is matched with z_0 only, D_S h (S nonempty) with the sets containing S
    tab={S:np.array([1 if ev(S,X) else 0 for X in range(N)],dtype=np.int64) for S in range(N)}
    def vec(f):
        m=np.zeros((N,N),dtype=np.int64)
        for (S,T),co in f.items(): m+=co*np.outer(tab[S],tab[T])
        return m.reshape(-1)
    I=lambda M: np.array([[int(x*LCM) for x in r] for r in M],dtype=np.int64)
    assert all((x*LCM).denominator==1 for M in (A,B,C,E,D,O) for r in M for x in r)
    R=np.zeros((N*N,N*N),dtype=np.int64)
    def addblock(fs,M):
        P=np.stack([vec(f) for f in fs]); R[:]+=P.T@(I(M)@P)
    addblock(lev0,A)
    for fs in lev1: addblock(fs,B)
    for g,g2 in lev2: addblock(g,C); addblock(g2,E)
    BIG=[[ (D if l==m else O)[i][j] for m in range(3) for j in range(3)] for l in range(3) for i in range(3)]
    for w in lev3: addblock([w[l][i] for l in range(3) for i in range(3)],BIG)
    pc=[bin(x).count("1") for x in range(N)]; perms=list(itertools.permutations(range(4))); cnt=0; bad=0
    for a in range(N):
        for b in range(a,N):
            for c in range(b,N):
                d=a^b^c
                if d<c: continue
                Z=(a,b,c,d); size=lambda x: pc[x] if x else 1; s=sum(pc[x] for x in Z)
                prod=size(a)*size(b)*size(c)*size(d)-(1 if a==b==c==d==0 else 0)
                L=sum(prod-pc[Z[p[0]]&Z[p[1]]]*pc[Z[p[2]]&Z[p[3]]] for p in perms)*(12+s)*LCM
                r=sum(int(R[Z[p[0]]*N+Z[p[1]],Z[p[2]]*N+Z[p[3]]]) for p in perms); cnt+=1
                if L!=r: bad+=1
    print("identity for n = %d: %d coefficients compared, %d mismatches"%(n,cnt,bad)); return bad==0
for n in [1,2,3,4,5]+[int(a) for a in sys.argv[1:]]: ok&=check(n)     # n = 5 is what the proof needs; further n only as a cross-check
print("ALL CHECKS PASSED" if ok else "FAILED"); sys.exit(0 if ok else 1)
