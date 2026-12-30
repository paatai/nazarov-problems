# Curated by Paata Ivanisvili
# Own tests for zygmund-union-transfer: Proposition 8.1 (p = 2, 3), Corollary 1.8(d), Section 8.3, Lemma 6.1.
import itertools, random
from collections import Counter, defaultdict
from fractions import Fraction
random.seed(7)
def R(X):
    C=Counter(x-y for x in X for y in X if x!=y); return max(C.values()) if C else 0
def prop81(p):
    F=range(p); V=list(itertools.product(F,repeat=4))          # matrix (x1,x2;x3,x4)
    dirs=[(1,t) for t in F]+[(0,1)]
    def cosets(sub):
        seen=set(); out=[]
        for v in V:
            if v in seen: continue
            c=frozenset(tuple((v[i]+s[i])%p for i in range(4)) for s in sub); seen|=c; out.append(c)
        return out
    Ls=[c for a in dirs for c in cosets([(a[0]*y%p,a[0]*z%p,a[1]*y%p,a[1]*z%p) for y in F for z in F])]
    Hs=[c for b in dirs for c in cosets([(y*b[0]%p,y*b[1]%p,z*b[0]%p,z*b[1]%p) for y in F for z in F])]
    assert len(Ls)==len(Hs)==p*p*(p+1)
    assert all(len(x&y)<=1 for x,y in itertools.combinations(Ls,2)) and all(len(x&y)<=1 for x,y in itertools.combinations(Hs,2))
    I=[(i,j) for i,L in enumerate(Ls) for j,H in enumerate(Hs) if L&H]
    assert len(I)==p**3*(p+1)**2 and all(len(Ls[i]&Hs[j])==p for i,j in I)
    k=0; r={}; t=[]; s=[]
    for v in V: r[v]=3**k; k+=1
    for _ in Hs: t.append(3**k); k+=1
    for _ in Ls: s.append(3**k); k+=1
    L1=[r[x]+s[i] for i,L in enumerate(Ls) for x in L]; L2=[r[x]+t[j] for j,H in enumerate(Hs) for x in H]
    M=Counter(a-b for a in L1 for b in L2)
    good={s[i]-t[j] for i,j in I}
    assert min(L1)>max(L2) and not set(L1)&set(L2) and len(L1)==len(L2)==p**4*(p+1)
    print('Prop 8.1, p=%d: #L=%d #I=%d #Lambda_1=%d R=%d,%d; M in %s, M>1 exactly on s_L-t_H: %s'%(p,len(Ls),len(I),len(L1),R(L1),R(L2),sorted(set(M.values())),{k for k in M if M[k]>1}==good))
    # energy bound of (b) for random parts
    A=defaultdict(set); worst=0
    for _ in range(200):
        d1,d2=random.random(),random.random(); A1=[a for a in L1 if random.random()<d1]; B1=[b for b in L2 if random.random()<d2]
        n=max(len(A1),len(B1)); 
        if not A1 or not B1: continue
        N=Counter(a-b for a in A1 for b in B1)
        for K in (2,3,4):
            e=sum(v*v for v in N.values() if K<=v<=n/K); worst=max(worst,e/(5*K**-.5*n*n))
        if len(L1)>200: break
    print('   (b): largest quotient energy/(5K^{-1/2}n^2) in random parts = %.3f'%worst)
prop81(2); prop81(3)
# Corollary 1.8(d): incidence graph of the projective plane of order 3 (no 4-cycle), numbers of size 3^k in random order
def pg(q):
    P=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    return [(i,len(P)+j) for i,x in enumerate(P) for j,y in enumerate(P) if sum(u*v for u,v in zip(x,y))%q==0],2*len(P)
E,n=pg(3); perm=list(range(n)); random.shuffle(perm); r=[3**perm[v] for v in range(n)]
L1=[r[u]+r[v] for u,v in E]; L2=r; M=Counter(a-b for a in L1 for b in L2)
print('Cor 1.8(d): R =',R(L1),R(L2),'; M>1 only for the two end points:',all(M[r[u]+r[v]-r[w]]==1 for u,v in E for w in range(n) if w not in (u,v)),'; max M =',max(M.values()))
# Section 8.3
for trial in range(4):
    n=14; T=[]; used=set(); tr=list(itertools.combinations(range(n),3)); random.shuffle(tr)
    for a in tr:
        ps={(a[0],a[1]),(a[0],a[2]),(a[1],a[2])}
        if not ps&used and len(T)<4+4*trial: T.append(a); used|=ps
    nb=defaultdict(set)
    for u,v in used: nb[u].add(v); nb[v].add(u)
    Rg=max(len(nb[u]&nb[v]) for u in range(n) for v in range(u))
    r=[3**i for i in range(n)]; S=[{(v,):r[v] for v in range(n)},{e:r[e[0]]+r[e[1]] for e in used},{t:sum(r[v] for v in t) for t in T}]
    Rs=[R(list(X.values())) for X in S]; mult=0
    for i,j in itertools.permutations(range(3),2):
        C=Counter(a-b for x,a in S[i].items() for y,b in S[j].items() if not ((set(x)<set(y) or set(y)<set(x)) and {len(x),len(y)} in ({1,2},{2,3})))
        mult=max(mult,max(C.values()))
    print('Section 8.3: %d triples, R=%d common neighbours, R(Lambda_j)=%s, largest number of representations by non-special pairs = %d'%(len(T),Rg,Rs,mult))
    assert Rs[0]<=1 and Rs[1]<=max(1,Rg) and Rs[2]<=1 and mult<=1
