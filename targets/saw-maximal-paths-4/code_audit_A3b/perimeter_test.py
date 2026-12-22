"""Lemma 7 (a) and the growth step of 7 (b), tested with their exact premise (evidence only).
Premise used in the proof: for the landing sites y in the ball the parts of the strands from y to the first exit from the
ball, in both directions, are pairwise disjoint and contain no other landing site.  Part 1 enforces it by closing sites
(free open neighbours at one site of each strand only); part 2 takes arbitrary strands and uses the balls in which it holds.
Checked for all such balls B(v,rho): number of sites of B' with a neighbour in H cap B(v,rho) <= 3d |H cap dB(v,rho+1)|, and
for every y in V(r): number of open sites next to X_rho and outside X_rho <= (3d+1)(|X_{rho+1}|-|X_rho|)."""
import random, itertools, networkx as nx
from collections import Counter
from links_test import nb
def comp(S,x):
    q=[x]; s={x}
    while q:
        a=q.pop()
        for y in nb(a):
            if y in S and y not in s: s.add(y); q.append(y)
    return s
def run(d,N,p,ns,rng,st):
    box=list(itertools.product(range(N),repeat=d)); op=set(x for x in box if rng.random()<p); core=tuple(rng.randrange(1,N-3) for _ in range(d))
    K=set(tuple(a+b for a,b in zip(core,y)) for y in itertools.product(range(3),repeat=d)); op|=K; V=set(); r=[]
    for _ in range(ns):                                        # strands: biased walks from side to side
        ax=rng.randrange(d); x=tuple(rng.randrange(N) if i!=ax else 0 for i in range(d)); w=[x]; S={x}
        if x in V or x in K: continue
        for _ in range(12*N):
            o=[y for y in nb(w[-1]) if all(0<=c<N for c in y) and y not in V and y not in S and y not in K]
            if not o: break
            y=rng.choices(o,[3 if z[ax]>w[-1][ax] else 1 for z in o])[0]; w.append(y); S.add(y)
            if y[ax]==N-1: r.append(w); V|=S; break
    op|=V
    for w in r:                                                # keep free open neighbours at one site only
        c=[x for x in w[1:-1] if any(y in op and y not in V for y in nb(x))]
        y0=rng.choice(c) if c else None
        for x in w:
            if x!=y0:
                for y in nb(x):
                    if y in op and y not in V and y not in K and (y0 is None or y not in set(nb(y0))): op.discard(y)
    # sites next to y0 may still touch other sites of strands: close them unless y0 is their only strand neighbour
    for x in list(op-V):
        if x not in K and sum(y in V for y in nb(x))>1: op.discard(x)
    G=nx.Graph(); G.add_nodes_from(op); G.add_edges_from((x,y) for x in op for y in nb(x) if y in op); E=G.subgraph(op-V); B=None
    for b in nx.biconnected_components(E):
        if len(b&K)>=2: B=set(b)
    Gs=comp(op,next(iter(K))); pid={}; live=[]; u=[]
    for D in nx.connected_components(E.subgraph(set(E)-B)):
        us={y for x in D for y in nb(x) if y in B}
        if us:
            assert len(us)==1; live.append(any(y in V for x in D for y in nb(x))); u.append(us.pop())
            for x in D: pid[x]=len(live)-1
    H=Gs-B-{x for x in pid if not live[pid[x]]}; Bp=Gs-H
    land={(y,x) for x in V&Gs for y in nb(x) if y in B}|{(u[pid[y]],x) for x in V&Gs for y in nb(x) if y in pid}
    ys={}
    for w in r:
        t={y for (a,y) in land if y in set(w)}
        if len(t)>1: st['premise fails']+=1; return
    st['configurations']+=1; st['landings']+=len(land)
    for rho in range(0,N//2-1):
        for v in itertools.product(range(rho+2,N-rho-2),repeat=d):
            dist=lambda x:max(abs(a-b) for a,b in zip(x,v))
            I=[x for x in H if dist(x)<=rho]; m=sum(1 for x in H if dist(x)==rho+1); UU={y for x in I for y in nb(x) if y in Bp}
            assert len(UU)<=3*d*m,(len(UU),m); st['balls']+=1; st['balls with contacts']+=bool(UU)
            if m: st['max 100*|UU|/m']=max(st['max 100*|UU|/m'],100*len(UU)//m)
    for y in list(V&Gs)[:40]:
        R=min(min(y),N-1-max(y))-2; old=None
        for rho in range(0,R+1):
            X=comp({x for x in H if max(abs(a-b) for a,b in zip(x,y))<=rho},y)
            if old is not None:
                out={z for x in old for z in nb(x) if z in op and z not in old}; assert len(out)<=(3*d+1)*(len(X)-len(old)); st['growth steps']+=1
            old=X
def run2(d,N,p,ns,rng,st):
    box=list(itertools.product(range(N),repeat=d)); op=set(x for x in box if rng.random()<p); core=tuple(rng.randrange(1,N-3) for _ in range(d))
    K=set(tuple(a+b for a,b in zip(core,y)) for y in itertools.product(range(3),repeat=d)); op|=K; V=set(); r=[]
    for _ in range(ns):
        ax=rng.randrange(d); x=tuple(rng.randrange(N) if i!=ax else 0 for i in range(d)); w=[x]; S={x}
        if x in V or x in K: continue
        for _ in range(12*N):
            o=[y for y in nb(w[-1]) if all(0<=c<N for c in y) and y not in V and y not in S and y not in K]
            if not o: break
            y=rng.choices(o,[4 if z[ax]>w[-1][ax] else 1 for z in o])[0]; w.append(y); S.add(y)
            if y[ax]==N-1: r.append(w); V|=S; break
    op|=V; G=nx.Graph(); G.add_nodes_from(op); G.add_edges_from((x,y) for x in op for y in nb(x) if y in op); E=G.subgraph(op-V); B=None
    for b in nx.biconnected_components(E):
        if len(b&K)>=2: B=set(b)
    Gs=comp(op,next(iter(K))); pid={}; live=[]; u=[]
    for D in nx.connected_components(E.subgraph(set(E)-B)):
        us={y for x in D for y in nb(x) if y in B}
        if us:
            live.append(any(y in V for x in D for y in nb(x))); u.append(us.pop())
            for x in D: pid[x]=len(live)-1
    H=Gs-B-{x for x in pid if not live[pid[x]]}; Bp=Gs-H
    ly={x for x in V&Gs for y in nb(x) if y in B or y in pid}; where={x:(i,j) for i,w in enumerate(r) for j,x in enumerate(w)}
    for rho in range(0,N//2-1):
        for v in itertools.product(range(rho+2,N-rho-2),repeat=d):
            dist=lambda x:max(abs(a-b) for a,b in zip(x,v)); Y=[y for y in ly if dist(y)<=rho]; seen=set(Y); ok=True
            for y in Y:
                i,j=where[y]
                for s in (1,-1):
                    k=j+s
                    while ok:
                        z=r[i][k]
                        if z in seen: ok=False; break
                        seen.add(z)
                        if dist(z)>rho: break
                        k+=s
                if not ok: break
            if not ok: continue
            m=sum(1 for x in H if dist(x)==rho+1); UU={y for x in H if dist(x)<=rho for y in nb(x) if y in Bp}
            assert len(UU)<=3*d*m,(len(UU),m); st['balls']+=1; st['with contacts']+=bool(UU); st['radius>=1, contacts']+=bool(UU) and rho>0
            if m: st['max 100*|UU|/m']=max(st['max 100*|UU|/m'],100*len(UU)//m)
rng=random.Random(5); st=Counter()
for d,N,p,ns,m in [(2,16,.75,3,120),(2,22,.7,5,60)]:
    for _ in range(m): run(d,N,p,ns,rng,st)
    print("part 1",d,N,p,ns,m,dict(st),flush=True)
st=Counter()
for d,N,p,ns,m in [(2,18,.7,4,60),(3,9,.4,5,40),(3,10,.5,8,30),(3,11,.35,9,14)]:
    for _ in range(m): run2(d,N,p,ns,rng,st)
    print("part 2",d,N,p,ns,m,dict(st),flush=True)
print("no failure")
