# Curated by Paata Ivanisvili
"""Exact test (rational arithmetic) of the identities (3.3), (3.4) of Lemma 3.1 in small models of the classes (F), (M), (G); own code of audit 2."""
from fractions import Fraction as Fr
from itertools import product, combinations
import random
random.seed(11)
def clusters(covs):            # list of (lo,hi) -> list of (lo,hi) of clusters (overlap in at least one integer)
    out=[]
    for lo,hi in sorted(covs):
        if out and lo<=out[-1][1]: out[-1][1]=max(out[-1][1],hi)
        else: out.append([lo,hi])
    return [tuple(c) for c in out]
def subsets(L):
    for r in range(len(L)+1):
        for c in combinations(L,r): yield c
def test_prob(kind,I,Ip,imax=1):
    # noise: independent U_l uniform on {0,1}; factors are random functions of U_l, l in "support"; cover as in the paper
    fac=[];lo=min(I)-3;hi=max(I)+3
    for path,II in ((0,I),(1,Ip)):
        for k in II:
            if kind=='F': specs=[((k,k+1),(k,k+1))]                       # block k depends on U_k,U_{k+1}: blocks k, k+2 independent, neighbours dependent
            else: specs=[((k-i-1,k+i+1),(k-i-1,k+i+1)) for i in range(imax+1)]
            for sup,cov in specs:
                ls=list(range(sup[0],sup[1]+1)); tab={u:Fr(random.randint(-3,3),7) for u in product((0,1),repeat=len(ls))}; fac.append((path,k,cov,ls,tab))
    L=sorted({l for f in fac for l in f[3]}); pos={l:i for i,l in enumerate(L)}; states=list(product((0,1),repeat=len(L))); val=[[f[4][tuple(u[pos[l]] for l in f[3])] for u in states] for f in fac]
    M=len(states); cache={}
    def mean(S):
        S=tuple(sorted(S))
        if S not in cache:
            t=Fr(0)
            for j in range(M):
                x=Fr(1)
                for s in S:
                    x*=val[s][j]
                    if x==0: break
                t+=x
            cache[S]=t/M
        return cache[S]
    F0=[n for n,f in enumerate(fac) if f[0]==0]; F1=[n for n,f in enumerate(fac) if f[0]==1]
    inG=lambda n,G: G[0]<=fac[n][2][0] and fac[n][2][1]<=G[1]
    def AG(F,G): return sum((mean(S) for S in subsets([n for n in F if inG(n,G)])),Fr(0))
    phi={}; 
    for S in subsets(F0):
        if S:
            c=clusters([fac[n][2] for n in S])
            if len(c)==1: phi[c[0]]=phi.get(c[0],Fr(0))+mean(S)
    CJ={}
    for S in subsets(F0):
        for T in subsets(F1):
            if S and T:
                c=clusters([fac[n][2] for n in S+T])
                if len(c)==1: CJ[c[0]]=CJ.get(c[0],Fr(0))+mean(S+T)-mean(S)*mean(T)
    full=sum((mean(S) for S in subsets(F0+F1)),Fr(0))                 # < W W' >
    def fam(Js,start):
        yield ()
        for J in Js:
            if J[0]>=start:
                for r in fam(Js,J[1]+1): yield (J,)+r
    INF=99
    def id1(G): 
        t=Fr(0)
        for f in fam([J for J in phi if G[0]<=J[0] and J[1]<=G[1]],-INF):
            x=Fr(1)
            for J in f: x*=phi[J]
            t+=x
        return t
    ok1=all(id1(G)==AG(F0,G) for G in ((-INF,INF),(min(I),max(I)),(min(I)-1,max(I)-1),(min(I)+1,INF)))
    t=Fr(0); mem={}
    for f in fam(list(CJ),-INF):
        x=Fr(1); gaps=[(-INF,f[0][0]-1)]+[(f[i][1]+1,f[i+1][0]-1) for i in range(len(f)-1)]+[(f[-1][1]+1,INF)] if f else [(-INF,INF)]
        for J in f: x*=CJ[J]
        for G in gaps:
            if G not in mem: mem[G]=AG(F0,G)*AG(F1,G)
            x*=mem[G]
        t+=x
    return ok1,t==full,full
def test_G(I,Ip):
    bonds=[]
    for a in I:
        for b in I:
            if a<=b: bonds.append(('w',a,b))
            if b in Ip: bonds.append(('x',min(a,b),max(a,b)))
    for a in Ip:
        for b in Ip:
            if a<=b: bonds.append(('p',a,b))
    f={i:Fr(random.randint(-3,3),7) for i in range(len(bonds))}
    def pr(sel):
        x=Fr(1)
        for i in sel: x*=1+f[i]
        return x
    full=pr(range(len(bonds))); A=lambda ty,G: pr([i for i,b in enumerate(bonds) if b[0]==ty and G[0]<=b[1] and b[2]<=G[1]]); CJ={};phi={}
    for S in subsets(range(len(bonds))):
        if S:
            c=clusters([(bonds[i][1],bonds[i][2]) for i in S])
            if len(c)==1:
                x=Fr(1)
                for i in S: x*=f[i]
                if any(bonds[i][0]=='x' for i in S): CJ[c[0]]=CJ.get(c[0],Fr(0))+x
                if all(bonds[i][0]=='w' for i in S): phi[c[0]]=phi.get(c[0],Fr(0))+x
    def fam(Js,start):
        yield ()
        for J in Js:
            if J[0]>=start:
                for r in fam(Js,J[1]+1): yield (J,)+r
    t=Fr(0)
    for g in fam(list(CJ),-99):
        x=Fr(1); gaps=[(-99,g[0][0]-1)]+[(g[i][1]+1,g[i+1][0]-1) for i in range(len(g)-1)]+[(g[-1][1]+1,99)] if g else [(-99,99)]
        for J in g: x*=CJ[J]
        for G in gaps: x*=A('w',G)*A('p',G)
        t+=x
    s=Fr(0)
    for g in fam(list(phi),-99):
        x=Fr(1)
        for J in g: x*=phi[J]
        s+=x
    return s==A('w',(-99,99)),t==full,full
print('F  I=1..4 I\'=1..4',test_prob('F',[1,2,3,4],[1,2,3,4])[:2]); print('F  I=1..5, I\'={1,2,5} (broken)',test_prob('F',[1,2,3,4,5],[1,2,5])[:2])
print('M  I=1..3 I\'=1,2, i<=1',test_prob('M',[1,2,3],[1,2],1)[:2]); print('M  I=I\'={1,4} (gap), i<=1',test_prob('M',[1,4],[1,4],1)[:2])
print('G  I=1..3 I\'=1,3',test_G([1,2,3],[1,3])[:2]); print('G  I=I\'=1..3',test_G([1,2],[1,2])[:2])
