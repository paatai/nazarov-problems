from lib import *
import itertools
def solve(N,E,a,b):
    """min max-level over interior arc systems making a single path a..b through all N ports"""
    ports=tuple(range(N)); best=99
    for I in ncm(ports):
        if not is_path(N,tuple(E)+I): continue
        if {x for x in range(N) if sum(x in p for p in tuple(E)+I)<2}!={a,b}: continue
        for arcs,ml,lev in arcsys(N,I): best=min(best,ml)
    return best
def with_detour(N,E,a,b,g):
    # insert two virtual ports after port g (gap g between g and g+1)
    def sh(x): return x if x<=g else x+2
    E2=tuple((sh(x),sh(y)) for x,y in E)+((g+1,g+2),); a2,b2=sh(a),sh(b); M=N+2; h,h1=g+1,g+2
    best=99
    for I in ncm(tuple(range(M))):
        if not is_path(M,E2+I): continue
        for arcs,ml,lev in arcsys(M,I):
            cov=[i for i in range(len(arcs)) if h in arcs[i][1] and h1 in arcs[i][1] and h not in I[i] and h1 not in I[i]]
            if cov:
                # carrier = outermost arc covering both virtual ports; its inner arcs at h,h+1 must be (h-1,h),(h+1,h+2) level 0 -> collapse
                if ml<=1: best=min(best,ml)
            else: best=min(best,ml)
    return best
worst=(-1,None); cnt=0
for N in (2,4,6,8,10):
    ports=range(N)
    for a in ports:
        for b in ports:
            if b==a: continue
            rest=tuple(p for p in ports if p not in (a,b))
            if len(rest)%2: continue
            for E in ncm(rest):
                cnt+=1
                v=solve(N,E,a,b)
                for g in range(N):
                    w=with_detour(N,E,a,b,g)
                    if w>worst[0]: worst=(w,(N,a,b,E,g))
                if v>1: print('LEVEL>1 without detour',N,a,b,E)
    print(N,cnt,worst,flush=True)
