# Curated by Paata Ivanisvili
# Random test of the deterministic claim in Case 2 of the proof of Lemma 5.1 (evidence only):
# if a connected subset S' of the union of the bad squares has sup-diameter >= n*r, then every large square
# that intersects S' is very bad.  It is enough to test S' = a whole component of the union.
# Units: r = 1.  Large squares Q=(I,J): [nI,n(I+1)]x[nJ,n(J+1)].  Also checked: the number of large squares
# that intersect such components, and that the test is not empty.
import random, sys
from collections import deque
random.seed(5)
def king(p):
    x,y=p
    for a in (-1,0,1):
        for b in (-1,0,1):
            if a or b: yield (x+a,y+b)
def one(n,L,ps,pl):
    N=n*L; M=-(-n//4)
    small={(i,j) for i in range(N) for j in range(N) if random.random()<ps}
    large={(i,j) for i in range(L) for j in range(L) if random.random()<pl}
    cover=set(small)
    for (I,J) in large: cover|={(n*I+a,n*J+b) for a in range(n) for b in range(n)}
    seen=set(); tested=0
    memo={}
    def deep(s):                       # is there a chain of M bad small squares that starts at s ?
        if s in memo: return memo[s]
        d={s:0}; q=deque([s]); ok=(M==1)
        while q and not ok:
            u=q.popleft()
            for v in king(u):
                if v in small and v not in d:
                    d[v]=d[u]+1
                    if d[v]>=M-1: ok=True; break
                    q.append(v)
        memo[s]=ok; return ok
    def very_bad(I,J):
        if any((I+a,J+b) in large for a in (-1,0,1) for b in (-1,0,1)): return True
        for x in range(n*I-1,n*I+n+1):
            for y in range(n*J-1,n*J+n+1):
                if (x,y) in small and deep((x,y)): return True
        return False
    for s in cover:
        if s in seen: continue
        comp=[s]; seen.add(s); q=deque([s])
        while q:
            u=q.popleft()
            for v in king(u):
                if v in cover and v not in seen: seen.add(v); comp.append(v); q.append(v)
        xs=[c[0] for c in comp]; ys=[c[1] for c in comp]
        if max(max(xs)-min(xs),max(ys)-min(ys))+1<n: continue
        big=set()
        for (x,y) in comp:             # large squares that intersect the closed small square (x,y)
            for I in {(x-1)//n if x%n==0 else x//n, x//n, (x+1)//n}:
                for J in {(y-1)//n if y%n==0 else y//n, y//n, (y+1)//n}:
                    big.add((I,J))
        for (I,J) in big:
            tested+=1
            if not very_bad(I,J): return tested,(n,ps,pl,I,J)
    return tested,None
tot=0
for n in (2,3,4,5,8,9,12,16):
    for ps in (0.05,0.1,0.2,0.3,0.4):
        for pl in (0.0,0.02,0.1):
            for rep in range(6):
                t,bad=one(n,6 if n<12 else 5,ps,pl); tot+=t
                if bad: print('COUNTEREXAMPLE',bad); sys.exit(1)
print('large squares tested:',tot,'- every one of them was very bad')
