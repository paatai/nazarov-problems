# Curated by Paata Ivanisvili
# Paper audit 1 (zygmund-union-transfer): Proposition 8.1 for p = 2, 3, 5 (counts, R = 1, multiplicities),
# and: the same pairs satisfy the hypotheses of Theorem 1.7 with M = Z_1, K = 2 (clusters r_x + {s_L : x in L} + {t_H : x in H}).
import itertools
from collections import Counter
def run(p):
    V=list(itertools.product(range(p),repeat=4))              # matrices (m11,m12,m21,m22)
    lines=[(1,t) for t in range(p)]+[(0,1)]
    sub=lambda gens: {tuple(sum(c*g[i] for c,g in zip(cs,gens))%p for i in range(4)) for cs in itertools.product(range(p),repeat=2)}
    def cosets(W):
        seen=set(); out=[]
        for x in V:
            if x in seen: continue
            C=frozenset(tuple((a+b)%p for a,b in zip(x,w)) for w in W); seen|=C; out.append(C)
        return out
    Ls=[]; Hs=[]
    for a in lines: Ls+=cosets(sub([(a[0],0,a[1],0),(0,a[0],0,a[1])]))   # a y^T
    for b in lines: Hs+=cosets(sub([(b[0],b[1],0,0),(0,0,b[0],b[1])]))   # y b^T
    assert len(Ls)==len(Hs)==p*p*(p+1)
    I=sum(1 for L in Ls for H in Hs if L&H); assert I==p**3*(p+1)**2
    assert all(len(L&H) in (0,p) for L in Ls for H in Hs)
    names=[('r',x) for x in V]+[('t',j) for j in range(len(Hs))]+[('s',i) for i in range(len(Ls))]
    val={n:3**k for k,n in enumerate(names)}
    L1=[(val[('r',x)]+val[('s',i)],x) for i,L in enumerate(Ls) for x in L]
    L2=[(val[('r',x)]+val[('t',j)],x) for j,H in enumerate(Hs) for x in H]
    assert min(a for a,_ in L1)>max(b for b,_ in L2)
    assert len(L1)==len(L2)==p**4*(p+1)
    if p<=3:
        R=lambda S: max(Counter(a-b for a,_ in S for b,_ in S if a!=b).values())
        M=Counter(a-b for a,_ in L1 for b,_ in L2)
        print('p',p,'R1',R(L1),'R2',R(L2),'values of M',sorted(set(M.values())),'popular',sum(1 for v in M.values() if v>1),'= #I',I)
        clusters={}
        for v,x in L1+L2: clusters.setdefault(x,[]).append(v)
        Rc=max(max(Counter(a-b for a in C for b in C if a!=b).values()) for C in clusters.values())
        cross=Counter()
        All=L1+L2
        for a,x in All:
            for b,y in All:
                if x!=y: cross[a-b]+=1
        print('   clusters:',len(clusters),'of size',{len(C) for C in clusters.values()},'R(cluster)',Rc,'largest multiplicity between different clusters',max(cross.values()))
    else: print('p',p,'counts ok, #I',I)
for p in (2,3,5): run(p)
