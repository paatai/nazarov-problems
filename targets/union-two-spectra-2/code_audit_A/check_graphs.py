# Curated by Paata Ivanisvili
# Theorem 1: exact checks on incidence graphs of projective planes (no 4-cycle). Evidence only.
import itertools, random
from collections import Counter, defaultdict
def plane(p):
    pts=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,a) for a in range(p)]+[(0,0,1)]
    L=len(pts); return 2*L,[(i,L+j) for i in range(L) for j in range(L) if sum(a*b for a,b in zip(pts[i],pts[j]))%p==0]
def R(S):
    c=Counter(); S=list(S)
    for x in S:
        for y in S:
            if x!=y: c[x-y]+=1
    return max(c.values()) if c else 0
rng=random.Random(5)
for p in (2,3,5):
    n,E=plane(p); r=[10**(i+1)+rng.randrange(0,1) for i in range(n)]; perm=list(range(n)); rng.shuffle(perm); r=[10**(perm[i]+1) for i in range(n)]
    L2=set(r); L1={r[u]+r[v] for u,v in E}; A=2*len(E)/n
    assert not L1&L2; R1,R2=R(L1),R(L2); Lam=sorted(L1|L2)
    # cross differences: every r_v is a difference deg(v) times
    c=Counter(a-b for a in L1 for b in L2); assert all(c[x]==p+1 for x in r)
    # (a): hill climbing over partitions, minimize R'+2K
    diffs=defaultdict(list)
    for x in Lam:
        for y in Lam:
            if x!=y: diffs[x-y].append((x,y))
    diffs={d:v for d,v in diffs.items() if len(v)>1}
    def score(col):
        inn=0; out=0
        for d,v in diffs.items():
            s=Counter(col[x] for x,y in v if col[x]==col[y]); m=sum(s.values())
            if s: inn=max(inn,max(s.values()))
            out=max(out,len(v)-m)
        return max(inn,1)+2*max(out,0)
    best=10**9
    for start in range(6 if p<5 else 2):
        k=[1,2,len(Lam)//3+1,len(Lam)][start%4]; col={x:rng.randrange(k) for x in Lam}; s=score(col)
        for it in range(1500 if p<3 else (500 if p<5 else 60)):
            x=rng.choice(Lam); o=col[x]; col[x]=rng.choice([col[rng.choice(Lam)],rng.randrange(len(Lam))]); t=score(col)
            if t<=s: s=t
            else: col[x]=o
        best=min(best,s)
    # (b): random and greedy anchorings
    adj=defaultdict(list)
    for u,v in E: adj[u].append(v); adj[v].append(u)
    kb=min(max(Counter(r[v] for u in range(n) for v in adj[u] if phi[u]!=v).values()) for phi in ({u:rng.choice(adj[u]) for u in range(n)} for _ in range(3000)))
    kc=min(max(Counter(x for (u,v),b in zip(E,bits) for x in ([r[v]] if b else [r[u]])).values()) for bits in ([rng.random()<.5 for _ in E] for _ in range(3000)))
    print(f"q={p}: |V|={n} |E|={len(E)} A={A:.0f} R(L1)={R1} R(L2)={R2}; smallest R'+2K found={best} (bound A={A:.0f}); anchoring L2->L1: smallest max multiplicity {kb} (bound A-1={A-1:.0f}); L1->L2: {kc} (bound A/2={A/2:.1f})")
