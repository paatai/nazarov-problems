# s ends inside Q: N odd ports, terminal a (end of O_0), exterior matching E on the other N-1 ports,
# interior: matching on N-1 ports plus one dangling port c.  Conditions for Statement B:
#  (b) dangling port c not covered by any arc (then it descends to D at its own angle),
#  (a) at every gap g: an outermost arc covering g (carrying the detour), or the dangling connection extended to g (allowed if c reaches g uncovered).
from depth2 import ncm, is_path, arcsys, detour_ok
import itertools
def ncm_dang(ports):
    for i,c in enumerate(ports):
        rest=ports[:i]+ports[i+1:]
        for m in ncm(rest):
            # planarity with the spoke at c: chords must not separate... in a disk always ok
            yield c,m
def covered_port(arcs,c):
    return any(c in pts and not (min(pts,key=lambda x:0) is None) and c not in ends for (gaps,pts),ends in arcs)
def run(N):
    ports=tuple(range(N)); res=[0,-1,None]
    allI=[]
    for c in ports:
        rest=tuple(p for p in ports if p!=c)
        for m in ncm(rest): allI.append((c,m))
    for a in range(N):
        rest=tuple(p for p in ports if p!=a)
        for E in ncm(rest):
            goodI=[(c,m) for c,m in allI if is_path(N,E+m)]
            if not goodI: continue
            res[0]+=1
            worst_g=-1; ok_b=99
            for c,m in goodI:
                for arcs,ml,lev in arcsys(N,m):
                    # (b): c not inside any arc's pts (other than as endpoint; c is unmatched so never an endpoint)
                    if all(c not in A[1] for A in arcs): ok_b=min(ok_b,ml)
            for g in range(N):
                bg=ok_b
                for c,m in goodI:
                    for arcs,ml,lev in arcsys(N,m):
                        d=detour_ok(arcs,lev,g)
                        if d is not None: bg=min(bg,max(ml,d)); continue
                        # dangling connection extended from c to gap g along uncovered positions
                        if all(c not in A[1] for A in arcs):
                            # can we go from c to g without crossing arcs? c and g must be in the same uncovered component
                            covgaps=set().union(*[A[0] for A in arcs]) if arcs else set()
                            # moving along layer 'deep' below all arcs is possible at positions not covered? deeper positions are free iff no arc covers them at the top -> allow going around everything at level ml+1
                            bg=min(bg,ml+1)
                worst_g=max(worst_g,bg)
            if worst_g>res[1]: res[1]=worst_g; res[2]=(a,E,'b-level',ok_b)
    return res
for N in (3,5,7,9): print('odd',N,run(N),flush=True)
