"""Test of Lemmas 5, 6 and of the "Paths" part of Lemma 8 (evidence only).
Random open sites in a box, a solid cube K1 of open sites, r = ARBITRARY disjoint open paths with ends on the inner
boundary of the box (not longest).  B = block of E = open sites outside r that contains K1; pieces, dead/live, B', H.
Checked by brute force:
 (5i),(5ii); (6) for every pair of landings with different u, y on one strand the connection through K1 exists, has more
 than |K1|/2 inner sites, is contained in E, and gives a filling of the same link set;
 (8) for F disjoint open crossings of a slab: every crossing that has no H site in a layer Lam0 and no B' site in a later
 layer Lam1 gives a landing (kind I) or a crossing piece (kind II); in kind I all sites after u up to y are above Lam0."""
import random, sys, itertools
import networkx as nx
def nb(x):
    for i in range(len(x)):
        for s in (1,-1): yield x[:i]+(x[i]+s,)+x[i+1:]
def ham_cycle(c0,k,d):
    """Hamiltonian cycle of the cube c0+[0,k)^d, k even"""
    if d==2:
        c=[(0,j) for j in range(k)]
        for i in range(1,k):
            r=range(k-1,0,-1) if i%2==1 else range(1,k); c+=[(i,j) for j in r]
        c+=[(i,0) for i in range(k-1,0,-1)]
    else:
        G=nx.grid_graph([k]*d); base=[ham_cycle((0,)*(d-1),k,d-1)]; b=base[0]; p=b  # snake over layers with path, closed by a column
        # path in layers without the site b[0], column over b[0]
        c=[]; q=b[1:]
        for i in range(k): c+=[x+(i,) for x in (q if i%2==0 else q[::-1])]
        c+=[b[0]+(i,) for i in range(k-1,-1,-1)]
    c=[tuple(a+o for a,o in zip(x,c0)) for x in c]; n=len(c)
    assert n==k**d==len(set(c)) and all(c[(i+1)%n] in set(nb(c[i])) for i in range(n)); return c
def run(d,N,k,p,ns,rng,st):
    box=list(itertools.product(range(N),repeat=d)); c0=tuple(rng.randrange(2,N-k-1) for _ in range(d))
    K1=set(tuple(a+b for a,b in zip(c0,y)) for y in itertools.product(range(k),repeat=d))
    op=set(x for x in box if x in K1 or rng.random()<p); bd=[x for x in op if min(x)==0 or max(x)==N-1]
    r=[]; V=set()
    for _ in range(ns):
        c=[x for x in bd if x not in V and x not in K1]
        if not c: break
        x=rng.choice(c); w=[x]; S={x}; L=rng.randrange(2,6*N)
        while True:
            o=[y for y in nb(w[-1]) if y in op and y not in V and y not in S and y not in K1]
            if not o: break
            y=rng.choice(o); w.append(y); S.add(y)
            if len(w)>=L and (min(y)==0 or max(y)==N-1): break
        while w and not(min(w[-1])==0 or max(w[-1])==N-1): S.discard(w.pop())
        if len(w)>=2: r.append(w); V|=S
    G=nx.Graph(); G.add_nodes_from(op); G.add_edges_from((x,y) for x in op for y in nb(x) if y in op)
    E=G.subgraph(op-V); B=None
    for b in nx.biconnected_components(E):
        if len(b&K1)>=2: B=set(b); assert K1<=B
    Gs=nx.node_connected_component(G,next(iter(K1))); u_of={}; pid={}; live={}; comps=[]
    for D in nx.connected_components(E.subgraph(set(E)-B)):
        us={y for x in D for y in nb(x) if y in B}
        if not us: continue
        assert len(us)==1; i=len(comps); comps.append(D); u_of[i]=us.pop()
        for x in D: pid[x]=i
        live[i]=any(y in V for x in D for y in nb(x))
    Bp=set(B)|{x for x in pid if not live[pid[x]]}; H=Gs-Bp
    for x in pid:                                                      # Lemma 5 (i)
        for y in nb(x):
            if y in op and pid.get(y)!=pid[x]: assert y==u_of[pid[x]] or y in V; st['5i']+=1
    for x in H:                                                        # Lemma 5 (ii)
        for y in nb(x):
            if y in Bp:
                assert y in B and (x in V or (live[pid[x]] and u_of[pid[x]]==y)); st['5ii']+=1
    land={}
    for x in V:
        for y in nb(x):
            if y in B: land.setdefault((y,x),None)
            elif y in pid: land.setdefault((u_of[pid[y]],x),pid[y])
    hc=ham_cycle(c0,k,d); pos={x:i for i,x in enumerate(hc)}; ell=len(hc)//2
    BG=E.subgraph(B)
    for w in r:                                                        # Lemma 6
        ix={x:i for i,x in enumerate(w)}; ls=[l for l in land if l[1] in ix]; prs=[(a,b) for a,b in itertools.combinations(ls,2) if a[0]!=b[0] and a[1]!=b[1]]
        rng.shuffle(prs)
        for a,b in prs[:6]:
            if ix[a[1]]>ix[b[1]]: a,b=b,a
            F=nx.DiGraph()
            for x in B: F.add_edge((x,0),(x,1),capacity=1)
            for x,y in BG.edges: F.add_edge((x,1),(y,0),capacity=1); F.add_edge((y,1),(x,0),capacity=1)
            for x in (a[0],b[0]): F.add_edge('s',(x,0),capacity=1)
            for x in K1: F.add_edge((x,1),'t',capacity=1)
            val,fl=nx.maximum_flow(F,'s','t'); assert val==2
            ps=[]
            for x in (a[0],b[0]):
                q=[x]
                while q[-1] not in K1: q.append(next(y[0] for y,f in fl[(q[-1],1)].items() if f and y!='t'))
                ps.append(q)
            assert not set(ps[0])&set(ps[1]); i,j=pos[ps[0][-1]],pos[ps[1][-1]]; n=len(hc)
            arc=[hc[(i+t)%n] for t in range((j-i)%n+1)]; arc2=[hc[(i-t)%n] for t in range((i-j)%n+1)]; arc=max(arc,arc2,key=len); assert len(arc)>ell
            def conn(l):
                if land[l] is None: return []
                D=comps[land[l]]; g=G.subgraph(D); src=[x for x in D if l[0] in nb(x)]; tg=[x for x in D if l[1] in nb(x)]
                return nx.shortest_path(g,src[0],tg[0])
            inner=conn(a)[::-1]+ps[0][:-1]+arc+ps[1][:-1][::-1]+conn(b)
            assert len(inner)==len(set(inner))>ell and all(x in op and x not in V for x in inner)
            full=w[:ix[a[1]]+1]+inner+w[ix[b[1]]:]; assert len(set(full))==len(full) and all(full[t+1] in set(nb(full[t])) for t in range(len(full)-1)) and full[0]==w[0] and full[-1]==w[-1]
            st['6']+=1; st['6piece']+=(land[a] is not None)+(land[b] is not None)
    # paths part of Lemma 8 for slabs in direction e_1 (either orientation)
    for sgn in (1,-1):
        lev=(lambda x:x[0]) if sgn==1 else (lambda x:N-1-x[0]); lo,hi=1,N-2
        F=nx.DiGraph()
        S=[x for x in Gs if lo<=lev(x)<=hi]; SS=set(S)
        for x in S:
            F.add_edge((x,0),(x,1),capacity=1)
            for y in nb(x):
                if y in SS: F.add_edge((x,1),(y,0),capacity=1)
            if lev(x)==lo: F.add_edge('s',(x,0),capacity=1)
            if lev(x)==hi: F.add_edge((x,1),'t',capacity=1)
        if 's' not in F or 't' not in F: continue
        val,fl=nx.maximum_flow(F,'s','t'); st['F']+=val
        for x0 in [y[0] for y,f in fl['s'].items() if f]:
            q=[x0]
            while True:
                y=[y for y,f in fl[(q[-1],1)].items() if f][0]
                if y=='t': break
                q.append(y[0])
            q2=[]                                                       # remove loops of the flow
            for x in q:
                if x in q2: q2=q2[:q2.index(x)]
                q2.append(x)
            q=q2
            for t0 in range(lo,hi-1):
                if any(lev(x)==t0 and x in H for x in q): continue
                for t1 in range(t0+1,hi+1):
                    if any(lev(x)==t1 and x in Bp for x in q): continue
                    j=next(i for i,x in enumerate(q) if lev(x)==t1); kk=max(i for i in range(j) if q[i] in Bp); u=q[kk]
                    assert u in B
                    y=q[kk+1]
                    if y in V: k2=kk+1
                    else:
                        D=pid[y]; assert live[D] and u_of[D]==u; k2=kk+1
                        while k2<len(q) and pid.get(q[k2])==D: k2+=1
                        if k2==len(q): st['II']+=1; assert any(lev(x)>=t1 for x in q[kk+1:]); continue
                        assert q[k2] in V
                    assert (u,q[k2]) in land and all(lev(x)>t0 for x in q[kk+1:max(j,k2)+1]); st['I']+=1
if __name__=="__main__":
    from collections import Counter
    rng=random.Random(20261222); st=Counter()
    for (d,N,k,p,ns,m) in [(2,18,4,.72,5,60),(2,26,6,.68,8,40),(2,22,4,.8,9,40),(3,9,4,.45,6,30),(3,10,4,.6,10,16),(3,9,2,.4,5,30)]:
        for _ in range(m): run(d,N,k,p,ns,rng,st)
        print(d,N,k,p,ns,m,dict(st),flush=True)
    print("no failure")
