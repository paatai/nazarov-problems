# Curated by Paata Ivanisvili
"""Can an equilateral triangle of side 1 be cut into n congruent convex k-gons (n <= 5)?  Exact rational arithmetic.

Usage: python3 five_pieces.py n k          (needs networkx)

A dissection gives a 3-connected planar graph G on n+3 vertices: the n pieces and the three outer sides, which form a
marked triangular face.  A face of G is a vertex of the dissection.  At each face a piece has either a corner or a flat
angle (a corner of another piece in the middle of a side; only at inner vertices, and at most once per vertex).
For every such pattern and every labelling of the corners of the pieces (reflections allowed) two necessary linear
systems are solved: the angle sums at all vertices, then the lengths: every segment of the dissection has one length,
the segments along a side of a piece add up to the length of that side of the prototile, and the segments along each
outer side add up to 1.  "sides>0" means that the length system has a solution with positive sides of the prototile.
The conditions are necessary, not sufficient: sides and angles of the prototile are not compared here.  For a surviving
system one point of its solution space is printed ("dim" is the dimension of that space), so a printed side may be 0.

Result for n = 5 (output.txt).  k = 5: no graph.  k = 4: no system has positive sides.  k = 3: two systems survive, both
with the unique solution: angles 30, 60, 90 degrees and sides 1/3, 2/3, 2/3; this is impossible, because the sides of
such a triangle are proportional to 1, sqrt(3), 2.  k >= 6 is excluded for every n by counting corners.
Controls: n = 2 (two halves), n = 3 (three triangles 120-30-30; three kites 120-90-60-90), n = 4 (four triangles).
"""
import sys, itertools, collections
from fractions import Fraction as Fr
import networkx as nx
from networkx.generators.atlas import graph_atlas_g
n,k=int(sys.argv[1]),int(sys.argv[2]); V=n+3
def polyhedra(N):
    """all 3-connected planar graphs on N<=8 vertices, by adding one vertex to every graph of the atlas on N-1 vertices"""
    out=collections.defaultdict(list)
    for H in graph_atlas_g():
        if H.number_of_nodes()!=N-1: continue
        low=[v for v in H if H.degree(v)<2]
        if low: continue                       # an old vertex has degree >=3 in G, hence >=2 in H
        two=[v for v in H if H.degree(v)==2]
        for d in range(3,N):
            for U in itertools.combinations(range(N-1),d):
                if not set(two)<=set(U): continue
                m=H.number_of_edges()+d
                if m>3*N-6 or 2*m<3*N: continue
                G=H.copy(); G.add_edges_from((N-1,u) for u in U)
                if not nx.check_planarity(G)[0]: continue
                if nx.node_connectivity(G)<3: continue
                key=(m,tuple(sorted(dict(G.degree()).values())),nx.weisfeiler_lehman_graph_hash(G,iterations=3))
                if any(nx.is_isomorphic(G,X) for X in out[key]): continue
                out[key].append(G)
    return [G for L in out.values() for G in L]
def solve(rows,nv):
    """exact elimination; rows = lists of length nv+1.  returns None (inconsistent) or (particular, basis)"""
    M=[[Fr(x) for x in r] for r in rows]; piv=[]; r=0
    for c in range(nv):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; q=M[r][c]; M[r]=[x/q for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                q=M[i][c]; M[i]=[x-q*y for x,y in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==len(M): break
    if any(all(x==0 for x in R[:nv]) and R[nv]!=0 for R in M): return None
    free=[c for c in range(nv) if c not in piv]; x0=[Fr(0)]*nv
    for i,c in enumerate(piv): x0[c]=M[i][nv]
    B=[]
    for f in free:
        b=[Fr(0)]*nv; b[f]=Fr(1)
        for i,c in enumerate(piv): b[c]=-M[i][f]
        B.append(b)
    return x0,B
def strict(ineq):
    """ineq: list of (coeffs, const): coeffs.t+const>0; exact Fourier-Motzkin"""
    I=[(tuple(a),c) for a,c in ineq]
    while I and len(I[0][0])>0:
        P=[];N=[];Z=set()
        for a,c in I:
            if a[-1]>0: P.append((tuple(x/a[-1] for x in a[:-1]),c/a[-1]))
            elif a[-1]<0: N.append((tuple(x/-a[-1] for x in a[:-1]),c/-a[-1]))
            else: Z.add((a[:-1],c))
        for a,c in P:
            for b,d in N: Z.add((tuple(x+y for x,y in zip(a,b)),c+d))
        I=list(Z)
        if not I: return True
    return all(c>0 for a,c in I)
def box(sol,hi,nv):
    x0,B=sol; return strict([([b[i] for b in B],x0[i]) for i in range(nv)]+[([-b[i] for b in B],hi-x0[i]) for i in range(nv)])
G8=polyhedra(V); print('3-connected planar graphs on',V,'vertices:',len(G8),dict(sorted(collections.Counter(G.number_of_edges() for G in G8).items())),flush=True)
Bang={0:6,1:3,2:1}; cache={}
types=set(); marked=0; patterns=0; kept=0; res=collections.Counter(); sols=[]
labs=[(r,s) for r in range(k) for s in (1,-1)]
for gi,G in enumerate(G8):
    emb=nx.check_planarity(G)[1]; nb={v:list(emb.neighbors_cw_order(v)) for v in G}
    nxt={(v,u):nb[v][(i+1)%len(nb[v])] for v in G for i,u in enumerate(nb[v])}
    face={}; faces=[]
    for u in G:
        for v in nb[u]:
            if (u,v) in face: continue
            a,b=u,v; cyc=[]
            while (a,b) not in face:
                face[(a,b)]=len(faces); cyc.append(b); a,b=b,nxt[(b,a)]
            faces.append(cyc)
    assert len(faces)==G.number_of_edges()-V+2
    for f0,F0 in enumerate(faces):
        if len(F0)!=3: continue
        S=set(F0); T=[v for v in G if v not in S]
        if any(G.degree(v)<k for v in T): continue
        marked+=1; types.add(gi)
        b={f:len(S&set(F)) for f,F in enumerate(faces) if f!=f0}
        gaps={v:[face[(u,v)] for u in nb[v]] for v in T}       # gap i lies between edges to nb[i], nb[i+1]
        assert all(f0 not in gaps[v] for v in T)
        E=[e for e in map(frozenset,G.edges()) if not e<=S]; ei={e:i for i,e in enumerate(E)}
        opts=[]
        for v in T:
            o=[]
            for C in itertools.combinations(range(len(gaps[v])),k):
                fl=[gaps[v][i] for i in range(len(gaps[v])) if i not in C]
                if all(b[f]==0 for f in fl) and len(set(fl))==len(fl): o.append((C,fl))
            opts.append(o)
        for pat in itertools.product(*opts):
            q=collections.Counter(f for _,fl in pat for f in fl)
            if any(c>1 for c in q.values()): continue
            cor=collections.Counter(gaps[v][i] for v,(C,_) in zip(T,pat) for i in C)
            if any(cor[f]==0 for f in b): continue
            patterns+=1
            F=sorted(b); fi={f:i for i,f in enumerate(F)}
            contrib=[]                                          # per tile and labelling: tuple of (face index, label)
            for v,(C,_) in zip(T,pat): contrib.append([[(fi[gaps[v][c]],(r+s*j)%k) for j,c in enumerate(C)] for r,s in labs])
            rhs=[Bang[b[f]]-3*q[f] for f in F]
            for L in itertools.product(range(len(labs)),repeat=n-1):
                L=(0,)+L; m=[[0]*k for _ in F]
                for t,l in enumerate(L):
                    for f,j in contrib[t][l]: m[f][j]+=1
                key=frozenset((tuple(a),c) for a,c in zip(m,rhs))
                if key not in cache:
                    so=solve([list(a)+[c] for a,c in key]+[[1]*k+[3*(k-2)]],k)
                    cache[key]= so is not None and box(so,Fr(3),k)
                if not cache[key]: continue
                kept+=1
                nv=len(E)+k; R=[]
                for v,(C,_),l in zip(T,pat,L):
                    r,s=labs[l]; d=len(gaps[v])
                    for j in range(k):
                        a,c=C[j],C[(j+1)%k]; row=[0]*(nv+1); i=a
                        while True:
                            i=(i+1)%d; row[ei[frozenset((v,nb[v][i]))]]+=1
                            if i==c: break
                        la,lb=(r+s*j)%k,(r+s*(j+1))%k
                        row[len(E)+(la if s==1 else lb)]-=1; R.append(row)
                for s0 in S:
                    row=[0]*(nv+1); row[nv]=1
                    for e in E:
                        if s0 in e: row[ei[e]]=1
                    R.append(row)
                so=solve(R,nv)
                if so is None: res['inconsistent']+=1; continue
                x0,B=so; ok=strict([([bb[i] for bb in B],x0[i]) for i in range(len(E),nv)])
                full=ok and strict([([bb[i] for bb in B],x0[i]) for i in range(nv)])
                res['dim %d, sides>0 %s, all segments>0 %s'%(len(B),ok,full)]+=1
                if full: sols.append(([str(x) for x in x0[len(E):]],[tuple(map(str,x)) for x in [solve([list(a)+[c] for a,c in key]+[[1]*k+[3*(k-2)]],k)[0]]],len(solve([list(a)+[c] for a,c in key]+[[1]*k+[3*(k-2)]],k)[1])))
print('n=%d k=%d: graph types %d, marked %d, flat patterns %d, angle-feasible assignments %d'%(n,k,len(types),marked,patterns,kept)); print(dict(res))
for s in sorted(set(map(repr,sols))): print('surviving system: sides, angles in units of 60 degrees, number of free angle parameters =',s)
