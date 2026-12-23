# extended model: (1) s ends outside (N even, terminals a,b); (2) s ends inside (N odd, terminal a, one dangling port).
# For each exterior E admitting a disk completion: minimal max level of an annulus arc system giving a single path,
# and minimal max level subject to the detour condition at every gap position g (some arc covers g and no arc strictly contains it;
# for case (2) alternatively the dangling port uncovered = case (b)).
import itertools, sys
from functools import lru_cache
sys.setrecursionlimit(10000)
def ncm(pts):
    if not pts: yield (); return
    a=pts[0]
    for k in range(1,len(pts),2):
        b=pts[k]
        for m1 in ncm(pts[1:k]):
            for m2 in ncm(pts[k+1:]):
                yield ((a,b),)+m1+m2
def ncm_dangling(pts):
    # non-crossing matchings leaving exactly one point unmatched, which must not be enclosed (spoke to interior point is always drawable in a disk)
    for i,c in enumerate(pts):
        for m in ncm(pts[:i]):
            for m2 in ncm(pts[i+1:]):
                # chords on both sides of c: in a disk any chord avoiding c is fine
                yield (c, m+m2)
def is_path(N, pairs):
    adj={i:[] for i in range(N)}
    for a,b in pairs: adj[a].append(b); adj[b].append(a)
    ends=[i for i in range(N) if len(adj[i])<2]
    if len(ends)!=2: return False
    seen=set(); st=[ends[0]]
    while st:
        x=st.pop()
        if x in seen: continue
        seen.add(x); st.extend(adj[x])
    return len(seen)==N
ARC={}
def arcsys(N, I):
    if (N,I) in ARC: return ARC[(N,I)]
    out=[]
    for sides in itertools.product((0,1),repeat=len(I)):
        arcs=[]
        for (a,b),sd in zip(I,sides):
            a,b=min(a,b),max(a,b)
            # arc as set of gap positions g (gap g is between port g and g+1 mod N) plus endpoints
            gaps=frozenset(range(a,b)) if sd==0 else frozenset(list(range(b,N))+list(range(0,a)))
            pts=frozenset(range(a,b+1)) if sd==0 else frozenset(list(range(b,N))+list(range(0,a+1)))
            arcs.append((gaps,pts))
        ok=True
        for i in range(len(arcs)):
            for j in range(i+1,len(arcs)):
                A,B=arcs[i][1],arcs[j][1]
                if not (A<=B or B<=A or not (A&B)): ok=False;break
            if not ok:break
        if not ok: continue
        order=sorted(range(len(arcs)),key=lambda i:len(arcs[i][1]))
        lev={}
        for i in order:
            inner=[lev[j] for j in lev if arcs[j][1]<arcs[i][1]]
            lev[i]=1+max(inner) if inner else 0
        ml=max(lev.values()) if lev else -1
        out.append((arcs,ml,lev))
    ARC[(N,I)]=out
    return out
def detour_ok(arcs,lev,g):
    cov=[i for i in range(len(arcs)) if g in arcs[i][0]]
    if not cov: return None
    top=max(cov,key=lambda i:len(arcs[i][1]))
    return lev[top]
def covered(arcs,p):
    # port p strictly inside some arc (not an endpoint)?
    return any(p in A[1] and p not in (min_end(A)) for A in arcs)
def min_end(A): return ()
def run_even(N):
    res={'cnt':0,'free':-1,'detour':-1,'ex':None}
    ports=tuple(range(N))
    allI=list(ncm(ports))
    for a in range(N):
        for b in range(N):
            if a==b: continue
            rest=tuple(p for p in ports if p not in (a,b))
            for E in ncm(rest):
                good=[I for I in allI if is_path(N,E+I)]
                if not good: continue
                res['cnt']+=1
                bestfree=99; worstg=-1
                for I in good:
                    for arcs,ml,lev in arcsys(N,I): bestfree=min(bestfree,ml)
                for g in range(N):
                    bg=99
                    for I in good:
                        for arcs,ml,lev in arcsys(N,I):
                            d=detour_ok(arcs,lev,g)
                            if d is None: continue
                            bg=min(bg,max(ml,d))
                    worstg=max(worstg,bg)
                if bestfree>res['free']: res['free']=bestfree
                if worstg>res['detour']: res['detour']=worstg; res['ex']=(a,b,E)
    return res
for N in (4,6,8,10,12):
    print('even',N,run_even(N),flush=True)
