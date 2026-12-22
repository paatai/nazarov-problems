# combinatorial model of Statement B: ports on a circle; exterior non-crossing matching E (+ terminals);
# interior: (i) disk completion I0 (non-crossing matching), (ii) annulus arc systems (matching + side choice, laminar) with levels.
import itertools, sys
from functools import lru_cache
def ncm(pts):
    # all non-crossing perfect matchings of the list pts (in circular order)
    if not pts: yield []; return
    a=pts[0]
    for k in range(1,len(pts),2):
        b=pts[k]
        for m1 in ncm(pts[1:k]):
            for m2 in ncm(pts[k+1:]):
                yield [(a,b)]+m1+m2
def single_path(N, ext, intl, terms):
    # ext, intl: lists of pairs; terms: endpoints (degree-1 ports): those with no ext partner; plus dangling interior
    adj={i:[] for i in range(N)}
    for a,b in ext+intl:
        adj[a].append(b); adj[b].append(a)
    # graph has max degree 2; single path through all iff connected and acyclic
    seen=set(); start=[i for i in range(N) if len(adj[i])<2]
    if len(start)!=2: return False
    stack=[start[0]]
    while stack:
        x=stack.pop()
        if x in seen: continue
        seen.add(x); stack.extend(adj[x])
    return len(seen)==N
def arcsystems(N, m):
    # all side choices making a laminar family; return list of (arcs, maxlevel, levels)
    out=[]
    pairs=m
    for sides in itertools.product((0,1),repeat=len(pairs)):
        arcs=[]
        for (a,b),sd in zip(pairs,sides):
            a,b=min(a,b),max(a,b)
            arc=frozenset(range(a,b+1)) if sd==0 else frozenset(list(range(b,N))+list(range(0,a+1)))
            arcs.append(arc)
        ok=True
        for i in range(len(arcs)):
            for j in range(i+1,len(arcs)):
                A,B=arcs[i],arcs[j]
                if not (A<=B or B<=A or not (A&B)): ok=False;break
            if not ok: break
        if not ok: continue
        # levels: level(arc)=1+max level of arcs strictly inside, 0 if none
        order=sorted(range(len(arcs)),key=lambda i:len(arcs[i]))
        lev={}
        for i in order:
            inner=[lev[j] for j in lev if arcs[j]<arcs[i]]
            lev[i]=1+max(inner) if inner else 0
        out.append((arcs,max(lev.values()) if lev else -1,lev))
    return out
def run(N):
    worst=-1; worst_ex=None; cnt=0
    ports=list(range(N))
    ints_cache={}
    # interior candidate matchings on all N ports (s ends outside: perfect)
    for a in range(N):
        for b in range(N):
            if a==b: continue
            rest=[p for p in ports if p not in (a,b)]
            for E in ncm(rest):
                # disk completion exists?
                ok0=any(single_path(N,E,I0,(a,b)) for I0 in ncm(ports))
                if not ok0: continue
                cnt+=1
                best=99
                for I in ncm(ports):
                    if not single_path(N,E,I,(a,b)): continue
                    key=tuple(I)
                    if key not in ints_cache: ints_cache[key]=arcsystems(N,I)
                    for arcs,ml,lev in ints_cache[key]:
                        best=min(best,ml)
                if best>worst: worst=best; worst_ex=(a,b,E)
    return cnt,worst,worst_ex
for N in (4,6,8,10):
    print(N, run(N), flush=True)
