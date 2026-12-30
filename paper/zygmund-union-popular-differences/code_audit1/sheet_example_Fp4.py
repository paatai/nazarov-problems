# Curated by Paata Ivanisvili
# Paper audit 1: the example on the sheet N132 with sets in F_p^4 (label set, bounds 2 and 4), brute force for p <= 17.
from collections import defaultdict
import itertools
def surf(p,name):
    pts=[]
    for a in range(1,p):
        for b in range(1,p):
            v=dict(zip(name,(a,b)))
            third=({'x','y','z'}-set(name)).pop()
            v[third]=(-a-b)%p
            pts.append((v['x'],v['y'],(a*b)%p,(v['x']*v['y']*v['z'])%p,a,b))
    return pts
for p in (5,7,11,13,17):
    X={n:surf(p,n) for n in ('xy','yz','zx')}
    # E2
    m2=0
    for n in X:
        c=defaultdict(int)
        for P in X[n]:
            for Q in X[n]:
                if P[:4]!=Q[:4] and not (P[4]==Q[5] and P[5]==Q[4]):
                    c[tuple((P[k]-Q[k])%p for k in range(4))]+=1
        m2=max(m2,max(c.values()))
    m3=0; common=0
    names=list(X)
    for n in names:
        for m in names:
            if n==m: continue
            s=(set(n)&set(m)).pop()
            c=defaultdict(int); g=set()
            for P in X[n]:
                for Q in X[m]:
                    vp=P[4+n.index(s)]; vq=Q[4+m.index(s)]
                    d=tuple((P[k]-Q[k])%p for k in range(4))
                    if vp!=vq: c[d]+=1
                    else: g.add(d)
            m3=max(m3,max(c.values())); common=max(common,len(g))
    print(p,'E2 max',m2,'E3 max',m3,'labels with common value',common,'p^2 =',p*p)
