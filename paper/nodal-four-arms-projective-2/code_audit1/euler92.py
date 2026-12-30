# Curated by Paata Ivanisvili
# Random test of (9.2) and Lemma 9.1 on a triangulated sphere (site colouring of an icosphere).
# g^- <= g^+ differ only inside disjoint discs, at distance >= 1 from their boundary cycles.
import random, itertools, sys
from collections import deque
def icosphere(k):
    t=(1+5**.5)/2
    V=[(-1,t,0),(1,t,0),(-1,-t,0),(1,-t,0),(0,-1,t),(0,1,t),(0,-1,-t),(0,1,-t),(t,0,-1),(t,0,1),(-t,0,-1),(-t,0,1)]
    F=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    nrm=lambda p:tuple(c/sum(x*x for x in p)**.5 for c in p); V=[nrm(p) for p in V]
    for _ in range(k):
        mid={}; G=[]
        def m(a,b):
            e=(min(a,b),max(a,b))
            if e not in mid: V.append(nrm(tuple((V[a][i]+V[b][i])/2 for i in range(3)))); mid[e]=len(V)-1
            return mid[e]
        for a,b,c in F:
            x,y,z=m(a,b),m(b,c),m(c,a); G+=[(a,x,z),(b,y,x),(c,z,y),(x,y,z)]
        F=G
    A=[set() for _ in V]
    for a,b,c in F: A[a]|={b,c};A[b]|={a,c};A[c]|={a,b}
    return A
A=icosphere(4); n=len(A); print('vertices',n)
def dist(s,R):
    d={s:0};q=deque([s])
    while q:
        v=q.popleft()
        if d[v]==R: continue
        for w in A[v]:
            if w not in d: d[w]=d[v]+1;q.append(w)
    return d
def comps(S):
    S=set(S);lab={};c=0
    for v in S:
        if v in lab: continue
        lab[v]=c;q=[v]
        while q:
            a=q.pop()
            for w in A[a]:
                if w in S and w not in lab: lab[w]=c;q.append(w)
        c+=1
    return lab
random.seed(7); bad=0; tot=0; esum=0; strict=0; wmin=None
for trial in range(1500):
    R=random.choice([3,4,5]); cent=[];used=set()
    order=list(range(n));random.shuffle(order)
    for v in order[:400]:
        D=dist(v,R)
        if used & set(D): continue
        cent.append(D); used|=set(w for u in D for w in A[u])|set(D)
        if len(cent)>=random.randint(1,14): break
    # correlated background colouring + sparse changes inside the discs
    base=[random.gauss(0,1) for _ in range(n)]
    for _ in range(random.choice([0,1,2,4])): base=[(base[v]+sum(base[w] for w in A[v]))/(1+len(A[v])) for v in range(n)]
    gm=[x>0 for x in base]; gp=gm[:]
    for D in cent:
        inner=[v for v in D if D[v]<=R-1]; r=random.choice([.05,.2,.5,1.])
        hub=random.choice(inner)
        for v in inner:
            if random.random()<r and (v==hub or random.random()<.5 or v in A[hub]): gm[v]=False; gp[v]=True
    bd=set(v for D in cent for v in D if D[v]==R)
    def count(g,sg):
        lab=comps([v for v in range(n) if g[v]==sg]); return lab,{lab[v] for v in bd if g[v]==sg}
    Pm,npm=count(gm,True);Pp,npp=count(gp,True);Nm,nnm=count(gm,False);Np,nnp=count(gp,False)
    E=0;Wp=set();Wm=set()
    for D in cent:
        B=[v for v in D]; c=[v for v in D if D[v]==R]
        def part(g,sg):
            lab=comps([v for v in B if g[v]==sg]); d={}
            for v in c:
                if g[v]==sg: d.setdefault(lab[v],set()).add(v)
            return {frozenset(s) for s in d.values()}
        a,b=part(gm,True),part(gp,True); E+=len(a)-len(b)
        for blk in a-b: Wp.add(Pm[next(iter(blk))])
        a2,b2=part(gp,False),part(gm,False)
        for blk in a2-b2: Wm.add(Np[next(iter(blk))])
    lhs=(len(npm)-len(npp))+(len(nnp)-len(nnm)); tot+=1; esum+=E
    if lhs!=E or len(Wp)+len(Wm)<E: bad+=1
    if len(Wp)+len(Wm)>E: strict+=1
print('trials',tot,'sum of e_c',esum,'violations of (9.2) or #W>=sum e:',bad,'strict cases',strict)
