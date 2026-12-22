# Lemma 1*: for every non-crossing exterior matching E (terminals a,b) and every gap g (between port g and g+1 mod N)
# there are level-<=1 laminar arc systems giving a single path a..b in which g is covered by exactly 0 arcs and by exactly 1 arc.
from lib import ncm,is_path,arcsys
bad=0; cnt=0
for N in (2,4,6,8,10):
    ports=tuple(range(N)); allI=list(ncm(ports))
    for a in range(N):
        for b in range(N):
            if a==b: continue
            rest=tuple(p for p in ports if p not in (a,b))
            for E in ncm(rest):
                cnt+=1
                ok0=[False]*N; ok1=[False]*N
                for I in allI:
                    if not is_path(N,E+I): continue
                    for arcs,ml,lev in arcsys(N,I):
                        if ml>1: continue
                        for g in range(N):
                            c=sum(g in A[0] for A in arcs)
                            if c==0: ok0[g]=True
                            if c==1: ok1[g]=True
                if not (all(ok0) and all(ok1)): bad+=1; print('FAIL',N,a,b,E,ok0,ok1)
    print('N',N,'configurations',cnt,'failures',bad,flush=True)
