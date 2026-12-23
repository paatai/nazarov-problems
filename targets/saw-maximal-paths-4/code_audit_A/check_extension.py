# Curated by Paata Ivanisvili
"""Hostile audit A: test of the deterministic part of the auditor's extension to all p>p_c (extension_all_p.md, Steps 3-6) on site percolation in Z^3, p=0.40, 0.50, 0.65 (p_c is about 0.312).
gamma = first n sites of a shortest open path from 0 (breadth first search in a box).  For the visited blocks (side K) an open cube g of side 2 in the block and two disjoint open g-gamma paths in a region around it are
searched (max-flow of value 2 with split sites).  Checked: Menger alternative (if there are no two such paths, one site separates g from gamma in the region); the new piece R_z is open, self-avoiding, meets g in a shortest
path and does not meet gamma outside [i_1,i_2]; |i_1-i|, |i_2-i| <= (number of sites of the region); after a greedy choice all pieces are inserted together: gamma* is an open self-avoiding path from 0 to s_n with >= n sites;
every inserted cube has a bump; for all subsets J the first n sites give different open self-avoiding paths.
usage: python3 check_extension.py [seed]"""
import itertools, random, sys
from collections import deque
import numpy as np
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 7); rnd=random.Random(1)
U=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; add=lambda a,b:(a[0]+b[0],a[1]+b[1],a[2]+b[2])
def two_paths(H,A,B):
    """vertex-disjoint A-B paths in the induced graph on the set H (at most two); returns the list of paths"""
    flow={}                                                       # flow edges between split nodes (x,0)->(x,1)->(y,0); residual search
    f=set(); S,T='s','t'
    def nbr(u):
        if u==S:
            for a in A:
                if (S,(a,0)) not in f: yield (a,0)
            return
        x,k=u
        if k==0:
            if (u,(x,1)) not in f: yield (x,1)
            for y in [add(x,e) for e in U]:
                if y in H and ((y,1),u) in f: yield (y,1)
            if (S,u) in f: yield S
        else:
            if x in B and (u,T) not in f: yield T
            for y in [add(x,e) for e in U]:
                if y in H and (u,(y,0)) not in f and not ((y,0),(y,1))==0: yield (y,0)
            if ((x,0),u) in f: yield (x,0)
    val=0
    for _ in range(2):
        par={S:None}; dq=deque([S])
        while dq and T not in par:
            u=dq.popleft()
            for w in nbr(u):
                if w not in par: par[w]=u; dq.append(w)
                if w==T: break
        if T not in par: break
        w=T; val+=1
        while par[w] is not None:
            u=par[w]
            if (w,u) in f: f.discard((w,u))
            else: f.add((u,w))
            w=u
    nxt={u:w for u,w in f if u!=S}; res=[]
    for a in A:
        if (S,(a,0)) in f:
            p=[]; u=(a,0)
            while u!=T:
                if u[1]==0: p.append(u[0])
                u=nxt[u]
            j=min(i for i,x in enumerate(p) if x in B); i0=max(i for i in range(j+1) if p[i] in A); res.append(p[i0:j+1])      # only the first site in A, only the last one in B
    return res
def separated(H,A,B):
    """is there one site whose removal separates A from B in H?"""
    def reach(v):
        st=[a for a in A if a!=v]; seen=set(st)
        while st:
            x=st.pop()
            if x in B: return True
            for e in U:
                y=add(x,e)
                if y in H and y!=v and y not in seen: seen.add(y); st.append(y)
        return False
    return any(not reach(v) for v in H)
def run(p,R,K,pad):
    N=2*R+1; op=rng.random((N,N,N))<p; o=(R,R,R); op[o]=True; isop=lambda x: 0<=x[0]<N and 0<=x[1]<N and 0<=x[2]<N and op[x]
    D={o:0}; par={}; dq=deque([o]); last=o
    while dq:
        x=dq.popleft(); last=x
        for e in U:
            y=add(x,e)
            if isop(y) and y not in D: D[y]=D[x]+1; par[y]=x; dq.append(y)
    if len(D)<5000: return None
    far=last; g=[far]
    while g[-1]!=o: g.append(par[g[-1]])
    s=g[::-1]; n=len(s); S=set(s); pos={x:i for i,x in enumerate(s)}; m=n//2; blocks={}
    for i in range(m): blocks.setdefault(tuple(c//K for c in s[i]),i)
    cand=[]; nog=nosep=0; vol=0
    for z,i in blocks.items():
        if not all(1<=c<N//K-1 for c in z): continue
        cubes=[y for y in itertools.product(*[range(K*c,K*c+K-1) for c in z]) if all(isop(add(y,t)) for t in itertools.product((0,1),repeat=3))]; ok=False
        reg={x for x in itertools.product(*[range(max(0,K*c-pad),min(N,K*c+K+pad)) for c in z]) if isop(x)}; vol=max(vol,len(reg)); rnd.shuffle(cubes); ga=S&reg
        for y in cubes[:3]:
            G={add(y,t) for t in itertools.product((0,1),repeat=3)}; w=[x for x in s if x in G]
            if len(w)>=2: P=[[w[0]],[w[-1]]]
            else:
                P=two_paths(reg,G,ga)
                if len(P)<2:
                    nosep+=1
                    if nosep<=2: assert separated(reg,G,ga)
                    continue
                assert not set(P[0])&set(P[1])
                if len(w)==1: P=[[w[0]],next(q for q in P if w[0] not in q)]
            i1,i2=pos[P[0][-1]],pos[P[1][-1]]
            if i1>i2: P=P[::-1]; i1,i2=i2,i1
            a,b=P[0][0],P[1][0]; assert a!=b and i1<i2; h=[a]
            for c in range(3):
                if h[-1][c]!=b[c]: t=list(h[-1]); t[c]=b[c]; h.append(tuple(t))
            Rz=P[0][::-1]+h[1:-1]+P[1] if len(h)>1 else None
            assert Rz[0]==s[i1] and Rz[-1]==s[i2] and len(set(Rz))==len(Rz) and all(isop(x) for x in Rz) and all(sum(abs(c-d) for c,d in zip(x,y2))==1 for x,y2 in zip(Rz,Rz[1:])) and set(Rz)&G==set(h)
            assert all(i1<=pos[x]<=i2 for x in set(Rz)&S) and all(i1<=pos[x]<=i2 for x in G&S) and abs(i1-i)<=len(reg) and abs(i2-i)<=len(reg) and i2-i1<=len(Rz)-1
            cand.append((z,i1,i2,Rz,G,h,reg)); ok=True; break
        nog+=not ok
    sel=[]
    for c in sorted(cand,key=lambda c:c[2]):
        if all((c[1]>d[2] or c[2]<d[1]) and not set(c[3])&(set(d[3])|d[4]) and not c[4]&(set(d[3])|d[4]) for d in sel): sel.append(c)      # weaker than the disjointness of the big boxes in the proof: tests more
    new=[]; i=0
    for c in sel: new+=s[i:c[1]]+c[3]; i=c[2]+1
    new+=s[i:]; T=set(new); assert len(T)==len(new)>=n and new[0]==o and new[-1]==far and all(isop(x) for x in new) and all(sum(abs(c-d) for c,d in zip(x,y))==1 for x,y in zip(new,new[1:]))
    ins=[]
    for c in sel:
        h=c[5]; a,a1=h[0],h[1]; b1=tuple(y-x for x,y in zip(a,a1)); es=[e for e in U if sum(x*y for x,y in zip(e,b1))==0 and add(a,e) in c[4]]; assert len(es)>=2
        es=[e for e in es if add(a,e) not in h and add(a1,e) not in h]; assert es; e=es[0]; q=(add(a,e),add(a1,e)); assert all(x not in T and isop(x) for x in q); j=new.index(a); k=new.index(a1); assert abs(j-k)==1; ins.append((min(j,k),q if j<k else q[::-1]))
    ins=[x for x in ins if x[0]+2*len(ins)+2<=n]; r=min(len(ins),8); ch=sorted(rnd.sample(ins,r)); res=set()
    for J in itertools.product((0,1),repeat=r):
        t=[]; prev=0
        for (j,q),f in zip(ch,J):
            if f: t+=new[prev:j+1]+list(q); prev=j+1
        t=(t+new[prev:])[:n]; assert len(t)==n==len(set(t)) and t[0]==o and all(isop(x) for x in t) and all(sum(abs(c-d) for c,d in zip(x,y))==1 for x,y in zip(t,t[1:])); res.add(tuple(t))
    assert len(res)==2**r
    return n,len(blocks),len(cand),nog,nosep,len(sel),len(ins),r,len(new)
for p,R,K,pad,runs in ((.65,30,8,4,4),(.5,34,8,6,4),(.4,36,12,8,4)):
    for _ in range(runs):
        x=run(p,R,K,pad)
        if x is None: print(f'p={p}: cluster of 0 is small'); continue
        n,bl,ca,ng,ns,se,al,r,L=x; print(f'p={p}: geodesic with n={n} sites; first half visits {bl} blocks; rerouting found in {ca}, not in {ng} (cubes separated from gamma by one site: {ns}); {se} inserted together, new path has {L} sites; {al} bumps in range; all 2^{r} subsets give different open paths with n sites',flush=True)
print('ALL CHECKS PASSED')
