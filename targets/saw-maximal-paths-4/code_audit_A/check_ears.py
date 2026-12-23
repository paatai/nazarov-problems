# Curated by Paata Ivanisvili
"""Second reading of the own proof in check_section6.md, Part 1, Step 4 (own code): "ears" at a shortest open path, on site percolation in Z^2 (p=0.72) and Z^3 (p=0.40, 0.55).
gamma = shortest open path from 0 to a distant site of its cluster (n sites).  For the first site x of gamma in a visited block: breadth first search in a box around the block, without x, from the part of gamma before x to the
part after x; b = first site of the search path on the later part, a = last site before b on the earlier part.  Checked: the interior of the ear is not empty and does not meet gamma; gamma[a,b] is not longer than the ear; ears
with disjoint interiors and disjoint index intervals can be inserted together; the new path has >= n sites; all 2^r choices give different open paths with n sites from 0.   usage: python3 check_ears.py [seed]"""
import itertools, random, sys
from collections import deque
import numpy as np
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 3); rnd=random.Random(2)
def run(d,p,R,K,pad):
    N=2*R+1; op=rng.random((N,)*d)<p; o=(R,)*d; op[o]=True; U=[tuple((s if i==j else 0) for i in range(d)) for j in range(d) for s in (1,-1)]; add=lambda a,b: tuple(x+y for x,y in zip(a,b)); isop=lambda x: all(0<=c<N for c in x) and op[x]
    D={o:0}; par={}; dq=deque([o]); last=o
    while dq:
        x=dq.popleft(); last=x
        for e in U:
            y=add(x,e)
            if isop(y) and y not in D: D[y]=D[x]+1; par[y]=x; dq.append(y)
    if len(D)<N*N//4: return None
    g=[last]
    while g[-1]!=o: g.append(par[g[-1]])
    s=g[::-1]; n=len(s); pos={x:i for i,x in enumerate(s)}; bl={}
    for i in range(1,n//2): bl.setdefault(tuple(c//K for c in s[i]),i)
    ears=[]; none=0
    for z,i in bl.items():
        x=s[i]; inb=lambda y: isop(y) and y!=x and all(K*c-pad<=v<K*c+K+pad for c,v in zip(z,y)); st=[y for y in s[:i] if inb(y)]; pr={y:None for y in st}; dq=deque(st); end=None
        while dq and end is None:
            y=dq.popleft()
            for e in U:
                w=add(y,e)
                if inb(w) and w not in pr:
                    pr[w]=y; dq.append(w)
                    if w in pos and pos[w]>i: end=w; break
        if end is None: none+=1; continue
        q=[end]
        while pr[q[-1]] is not None: q.append(pr[q[-1]])
        q=q[::-1]; k=max(j for j,y in enumerate(q) if y in pos and pos[y]<i); q=q[k:]; a,b=pos[q[0]],pos[q[-1]]
        assert a<i<b and len(q)>=3 and not any(y in pos for y in q[1:-1]) and b-a+1<=len(q) and all(isop(y) for y in q) and all(sum(abs(c-v) for c,v in zip(y,w))==1 for y,w in zip(q,q[1:])); ears.append((a,b,q))
    sel=[]; used=set()
    for a,b,q in sorted(ears,key=lambda t:t[1]):
        if (not sel or a>sel[-1][1]) and not used&set(q[1:-1]): sel.append((a,b,q)); used|=set(q[1:-1])
    ext=sum(len(q)-(b-a+1) for a,b,q in sel); ok=[t for t in sel if t[1]+ext<n]; r=min(8,len(ok)); ch=sorted(rnd.sample(ok,r)); res=set()
    for S in itertools.product((0,1),repeat=r):
        t=[]; c=0
        for (a,b,q),f in zip(ch,S):
            if f: t+=s[c:a]+q; c=b+1
        t+=s[c:]; assert len(t)>=n and len(set(t))==len(t); t=t[:n]; assert t[0]==o and all(isop(y) for y in t) and all(sum(abs(u-v) for u,v in zip(y,w))==1 for y,w in zip(t,t[1:])); res.add(tuple(t))
    assert len(res)==2**r
    return n,len(bl),len(ears),none,len(sel),r
for d,p,R,K,pad,runs in ((2,.72,90,10,12,4),(3,.55,32,8,6,3),(3,.40,36,10,10,3)):
    for _ in range(runs):
        x=run(d,p,R,K,pad)
        if x is None: print(f'd={d}, p={p}: small cluster'); continue
        print('d=%d, p=%.2f: n=%d, blocks in the first half %d, ears %d (none: %d), disjoint %d, all 2^%d choices give different open paths'%((d,p)+x),flush=True)
print('ALL CHECKS PASSED')
