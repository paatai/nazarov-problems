# Curated by Paata Ivanisvili
"""Hostile audit A3: the combinatorial part of Lemma 8 / Lemma 9 on real percolation configurations (own code, evidence only).
Medium: Z^3, n x n x (D+h2) sites, reservoir K_0 = all sites with level < D (open, D=3), above it site percolation with density p.  "Path" V(r): open arcs that are chosen at random, each arc enters through the top, comes down and leaves
through the top (or the sides); so every landing site has two half-strands in the medium.  From E = open sites outside V(r): B = block (2-connected component) that contains K_0, pieces, dead/live, H, as in 5.1.  Then:
 (a) every piece has exactly one neighbour in B, Lemma 5 (i), (ii);
 (b) F disjoint crossings from K_0 to the top (max-flow; decomposed into paths): every crossing whose site at the upper level lies in H is of kind (I) or (II) as in the text; for (I) the landing site is on the crossing itself;
 (c) landings with different u and different y are found for the crossings of kind (I) and (II) (matching); the half-strands of these landings that are disjoint leave through the top or the sides; their number is at most
     (min cut of the translate) + (sites at the sides), i.e. (6.2).  usage: python3 flux_count.py [seed]"""
import sys, random
import numpy as np, networkx as nx
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; rng=np.random.default_rng(seed); rnd=random.Random(seed)
U=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; add=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2])
def run(p,n,h2,arcs):
    D=3; top=D+h2; op={(x,y,z) for x in range(n) for y in range(n) for z in range(top) if z<D or rng.random()<p}; G=nx.Graph(); G.add_nodes_from(op); G.add_edges_from((x,add(x,e)) for x in op for e in U[::2] if add(x,e) in op)
    free={x for x in op if x[2]>=D}; V=set(); strands=[]
    for _ in range(arcs):                                                      # an arc: random site c, two disjoint paths from c to the top in the free medium
        c=rnd.choice(sorted(free-V)); S=G.subgraph(free-V); T=[x for x in S if x[2]==top-1]; Q=S.copy(); Q.add_node('t'); Q.add_edges_from((x,'t') for x in T)
        if c[2]>D+h2//2 or c not in Q: continue
        try: P=list(nx.node_disjoint_paths(Q,c,'t',cutoff=2))
        except Exception: continue
        if len(P)<2: continue
        cut=[]; 
        for q in P[:2]: i=next(i for i,x in enumerate(q) if x[2]==top-1); cut.append(q[:i+1])
        s=cut[0][::-1]+cut[1][1:]; assert len(set(s))==len(s); strands.append(s); V|=set(s)
    E=G.subgraph(op-V); r0=(0,0,0); B=max((b for b in nx.biconnected_components(E) if r0 in b and (1,0,0) in b),key=len); assert all(x in B for x in op if x[2]<D)
    pieces=[]; ud={}; live={}
    for C in nx.connected_components(E.subgraph(set(E)-B)):
        nb={y for x in C for y in G[x] if y in B}; vn={y for x in C for y in G[x] if y in V}
        if nb: assert len(nb)==1; i=len(pieces); pieces.append(C); ud[i]=next(iter(nb)); live[i]=vn
    of={x:i for i,C in enumerate(pieces) for x in C}; Gs=nx.node_connected_component(G,r0); Bp=set(B)|{x for i,C in enumerate(pieces) if not live[i] for x in C}; H=Gs-Bp
    for x in H:
        for y in G[x]:
            if y in Bp: assert y in B and (x in V or (live[of[x]] and ud[of[x]]==y))
    # crossings
    N=nx.DiGraph()
    for x in op:
        if x[2]>=D-1: N.add_edge((x,0),(x,1),capacity=1)
        if x[2]==D-1: N.add_edge('s',(x,0),capacity=1)
        if x[2]==top-1: N.add_edge((x,1),'t',capacity=1)
        for y in G[x]:
            if x[2]>=D-1 and y[2]>=D: N.add_edge((x,1),(y,0),capacity=1)
    F,f=nx.maximum_flow(N,'s','t'); kinds=[0,0,0]; la=[]; two=[]
    for a in [v for v,c in f['s'].items() if c]:
        q=[]; v=a
        while v!='t':
            if v[1]==0: q.append(v[0])
            v=next(w for w,c in f[v].items() if c); 
        k=max(i for i,x in enumerate(q) if x in Bp); 
        if k==len(q)-1: kinds[2]+=1; continue                                # ends in B': e2 in the text
        u=q[k]; assert u in B; nx1=q[k+1]
        if nx1 in V: kinds[0]+=1; la.append((u,nx1)); continue
        i=of[nx1]; assert ud[i]==u; j=k+1
        while j<len(q) and q[j] in pieces[i]: j+=1
        if j<len(q): assert q[j] in V; kinds[0]+=1; la.append((u,q[j]))
        else: kinds[1]+=1; two.append((u,live[i]))
    Y1={y for _,y in la}; assert len(Y1)==len(la); M=nx.Graph(); 
    for i,(u,fd) in enumerate(two): M.add_node(('p',i)); M.add_edges_from((('p',i),y) for y in fd-Y1)
    mt=nx.bipartite.hopcroft_karp_matching(M,[('p',i) for i in range(len(two))]) if two else {}; la+= [(two[i][0],mt[('p',i)]) for i in range(len(two)) if ('p',i) in mt]
    assert len({u for u,_ in la})==len(la)==len({y for _,y in la}); pos={x:(s,i) for s,q in enumerate(strands) for i,x in enumerate(q)}; hs=0; used=set()
    for u,y in la:                                                            # half-strands: only landings that are alone on their arc have two disjoint ones (Lemma 6 makes them all disjoint)
        s,i=pos[y]
        if s in used: continue
        used.add(s); hs+=(i>0)+(i<len(strands[s])-1)
    assert hs<=F                                                              # disjoint open paths from the landing level to the top: not more than a minimal cut (here the whole cross-section, no sides)
    return F,kinds,len(la),len(used),hs,len(H),len(Bp)
for p,n,h2,arcs in ((.5,14,10,6),(.5,14,10,25),(.6,14,10,15),(.42,16,10,12)):
    for _ in range(3): r=run(p,n,h2,arcs); print(f'p={p}, arcs {arcs}: F={r[0]}, crossings of kind I/II/ending in B\': {r[1]}, landings {r[2]} on {r[3]} arcs, disjoint half-strands {r[4]} <= F; |H|={r[5]}, |B\'|={r[6]}',flush=True)
print('ALL CHECKS PASSED')
