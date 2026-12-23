# End-to-end test of the construction in Statement B (K=20): random self-avoiding paths s, construction of s' as in the proof, full verification.
import random,sys
K=20; m=K//2; S=5; LO,HI=-5,K+5
D={(x,y) for x in range(6,K-6) for y in range(6,K-6)}
inQ=lambda p:0<=p[0]<K and 0<=p[1]<K
W0=[(0,0),(0,1),(1,0),(1,1),(0,2),(2,0)]
W=[set(W0),{(K-1-x,y) for x,y in W0},{(x,K-1-y) for x,y in W0},{(K-1-x,K-1-y) for x,y in W0}]
# clockwise ring-0 cycle, left side upwards
R0=[(0,y) for y in range(K)]+[(x,K-1) for x in range(1,K)]+[(K-1,y) for y in range(K-2,-1,-1)]+[(x,0) for x in range(K-2,0,-1)]
P=len(R0); POS={p:i for i,p in enumerate(R0)}
nb=lambda p:[(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
def corner(p):
    for i,(a,b) in enumerate(((0,0),(0,1),(1,1),(1,0))):
        x=p[0] if a==0 else K-1-p[0]; y=p[1] if b==0 else K-1-p[1]
        if x<S and y<S: return i
    return None
def inner(p): # neighbour on ring 1 (sides only)
    x,y=p
    return (1,y) if x==0 else (K-2,y) if x==K-1 else (x,1) if y==0 else (x,K-2)
def hampath(n,rng,steps):
    path=[(LO+i,LO+(j if i%2==0 else n-1-j)) for i in range(n) for j in range(n)]; pos={p:i for i,p in enumerate(path)}
    for _ in range(steps):
        if rng.random()<.5: path.reverse(); pos={p:i for i,p in enumerate(path)}
        e=path[-1]; c=[q for q in nb(e) if q in pos and pos[q]<len(path)-2]; q=rng.choice(c); i=pos[q]; path[i+1:]=path[i+1:][::-1]
        for k in range(i+1,len(path)): pos[path[k]]=k
    return path
def thin(path,rng,cuts):
    for _ in range(cuts):
        pos={p:i for i,p in enumerate(path)}; i=rng.randrange(len(path)); c=[pos[q] for q in nb(path[i]) if q in pos and i+1<pos[q]<=i+40]
        if c: j=rng.choice(c); path=path[:i+1]+path[j:]
    return path
def solve(ports,E,a,b,g,want):
    """ports: clockwise list; g: port whose clockwise gap is g; returns arcs (x,y) running clockwise from x to y, level<=1, gap g covered want times."""
    N=len(ports); idx={p:i for i,p in enumerate(ports)}
    if N==2: x,y=(a,b); return [(x,y)] if (g==x)==(want==1) else [(y,x)]
    for i in range(N):
        u,v=ports[i],ports[(i+1)%N]
        if E.get(u)==v:
            p,q=ports[i-1],ports[(i+2)%N]; rest=[z for z in ports if z not in (u,v)]; E2={k:w for k,w in E.items() if k not in (u,v)}
            def cov(arcs,z,L): # arcs covering the gap after z in the list L
                I={t:k for k,t in enumerate(L)}; n=len(L); return [A for A in arcs if (I[z]-I[A[0]])%n<(I[A[1]]-I[A[0]])%n]
            def split(arcs):
                c=cov(arcs,p,rest); I={t:k for k,t in enumerate(rest)}; n=len(rest); A=min(c,key=lambda A:(I[A[1]]-I[A[0]])%n)
                r=[B for B in arcs if B!=A]; return r+[(A[0],u),(v,A[1])]
            def ext(arcs,side):
                if side==0: A=[B for B in arcs if B[1]==p][0]; return [B for B in arcs if B!=A]+[(p,u),(A[0],v)]
                A=[B for B in arcs if B[0]==q][0]; return [B for B in arcs if B!=A]+[(v,q),(u,A[1])]
            if g not in (p,u,v):
                arcs=solve(rest,E2,a,b,g,want); return split(arcs) if cov(arcs,p,rest) else ext(arcs,0)
            if g==p: return split(solve(rest,E2,a,b,p,1)) if want==1 else ext(solve(rest,E2,a,b,p,0),1)
            if g==u: return ext(solve(rest,E2,a,b,p,0),0) if want==1 else split(solve(rest,E2,a,b,p,1))
            return split(solve(rest,E2,a,b,p,1)) if want==1 else ext(solve(rest,E2,a,b,p,0),0)
    # ladder: arcs over single gaps, alternating; gap g has parity 0 (want 1) or 1
    i0=idx[g]; par=0 if want==1 else 1
    return [(ports[(i0+par+2*k)%N],ports[(i0+par+2*k+1)%N]) for k in range(N//2)]
def route(strands,free):
    order=sorted(range(len(strands)),key=lambda i:abs(strands[i][0][0]-strands[i][1][0])+abs(strands[i][0][1]-strands[i][1][1])); used=set(); res={}
    for s,t in strands: used|={s,t}
    cnt=[0]
    def go(k,path):
        cnt[0]+=1
        if cnt[0]>2000000: raise RuntimeError('search too long')
        i=order[k]; v=path[-1]; t=strands[i][1]
        if v==t:
            res[i]=list(path)
            if k+1==len(order): return True
            return go(k+1,[strands[order[k+1]][0]])
        for w in nb(v):
            if w==t or (w in free and w not in used):
                add=w not in used; used.add(w); path.append(w)
                if go(k,path): return True
                path.pop()
                if add: used.discard(w)
        return False
    if not order: return []
    assert go(0,[strands[order[0]][0]]),'corner not drawable'
    return [res[i] for i in range(len(strands))]
def drawarcs(arcs,occ,active):
    lev={A:0 for A in arcs}
    for A in arcs:
        if any(0<(z-A[0])%P<(A[1]-A[0])%P for z in active): lev[A]=1
    cv=lambda A:{(A[0]+k)%P for k in range((A[1]-A[0])%P)}; C={A:cv(A) for A in arcs}
    for A in arcs:
        for B in arcs:
            if A!=B and C[B]<C[A]: lev[A]=1
    pieces={A:[] for A in arcs}; strands={0:[],1:[],2:[],3:[]}
    for A in arcs:
        L=lev[A]; n=(A[1]-A[0])%P; seq=[(A[0]+k)%P for k in range(n+1)]; tr=lambda i:R0[i] if L==0 else inner(R0[i])
        i=0; out=[]
        while i<=n:
            c=corner(R0[seq[i]])
            if c is None:
                q=R0[seq[i]]
                if i==0 or i==n:
                    if n==0: out.append([q])
                    elif L==0: out.append([q])
                    else: out.append([q,inner(q)] if i==0 else [inner(q),q])
                else: out.append([tr(seq[i])])
                i+=1
            else:
                j=i
                while j+1<=n and corner(R0[seq[j+1]])==c: j+=1
                s=R0[seq[i]] if i==0 else tr(seq[i]); t=R0[seq[j]] if j==n else tr(seq[j])
                out.append(('C',c,len(strands[c]))); strands[c].append((s,t)); i=j+1
        pieces[A]=out
    rt={}
    act={R0[i] for i in active}
    for c in range(4):
        cells={(x,y) for x in range(K) for y in range(K) if corner((x,y))==c}
        rt[c]=route(strands[c],cells-occ-act)
    curves={}
    for A in arcs:
        path=[]
        for z in pieces[A]: path+= rt[z[1]][z[2]] if isinstance(z,tuple) else z
        curves[A]=path
    return curves,lev
def rpath(rng):
    e1,e2=(6,m),(6,m+1); 
    for _ in range(200):
        p=[e1]; seen={e1}
        while p[-1]!=e2:
            c=[q for q in nb(p[-1]) if q in D and q not in seen]
            if not c: break
            q=rng.choice(c); p.append(q); seen.add(q)
        if p[-1]==e2: return p
    return [e1,e2]
def test(s,rng):
    vis=[]; i=0
    while i<len(s):
        if inQ(s[i]):
            j=i
            while j+1<len(s) and inQ(s[j+1]): j+=1
            vis.append((i,j)); i=j+1
        else: i+=1
    if not any(p in D for p in s): return None
    occ=set(); act=[]; cuts=[]
    for i,j in vis:
        V=set(s[i:j+1])
        if any(V<=w for w in W): occ|=V
        else: cuts.append((i,j))
    pieces=[]; st=0
    for i,j in cuts: pieces.append(s[st:i]); st=j+1
    if st<len(s): pieces.append(s[st:])
    endin=cuts[-1][1]==len(s)-1
    # active ends -> ring-0 positions
    ends=[]
    for k,(i,j) in enumerate(cuts):
        ends.append(POS[s[i]])
        if j<len(s)-1: ends.append(POS[s[j]])
    assert len(set(ends))==len(ends)
    a=POS[s[cuts[0][0]]]; E={}
    for k in range(1,len(cuts)):
        u=POS[s[cuts[k-1][1]]]; v=POS[s[cuts[k][0]]]; E[u]=v;E[v]=u
    b=None if endin else POS[s[cuts[-1][1]]]
    ports=sorted(ends)
    for x in E:
        for y in E:
            assert not (x<y<E[x]<E[y]),'crossing'
    place=POS[(0,m)]  # the place is between positions place and place+1
    r=rpath(rng); N=len(ports)
    def gapof(L,z): # last port at or before position z
        c=[p for p in L if p<=z]; return c[-1] if c else L[-1]
    tail=None
    if b is not None:
        arcs=solve(ports,E,a,b,gapof(ports,place),1)
    else:
        vb=place+.5; L=sorted(ports+[vb]); g=L[L.index(vb)-1]
        arcs=solve(L,E,a,vb,g,1); B=[A for A in arcs if vb in A][0]; arcs=[A for A in arcs if A!=B]
        if not any((place-A[0])%P<(A[1]-A[0])%P for A in arcs): tail=B
    # tail: arc from its port to the place, clockwise arrival at row m, counter-clockwise arrival at row m+1
    extra=[]
    if tail:
        if tail[1]==place+.5: extra=[(tail[0],place,'t')]
        else: extra=[(place+1,tail[1],'t')]
    A2=[(int(x),int(y)) for x,y in arcs]
    if extra:
        x,y,_=extra[0]
        if x==y: curves,lev=drawarcs(A2,occ,ports); T=[R0[x]]
        else:
            # draw the tail as an arc whose free end is the site on its own track at the place
            inside=any((B[0]-x)%P<=(y-x)%P and (B[1]-x)%P<=(y-x)%P and (B[1]-B[0])%P<=(y-x)%P for B in A2)
            if inside:
                # level 1: use an auxiliary end on ring 1 by drawing to the place and removing the ring-0 end
                curves,lev=drawtail(A2,(x,y),occ,ports,tail)
            else: curves,lev=drawarcs(A2+[(x,y)],occ,ports)
            T=curves.pop((x,y))
        e=T[-1] if tail[1]==place+.5 else T[0]
        if tail[1]!=place+.5: T=T[::-1]
        row=m if tail[1]==place+.5 else m+1
        assert e[1]==row and e[0]<=1,(e,row)
        T=T+[(x,row) for x in range(e[0]+1,6)]+(r if row==m else r[::-1])
        allc=list(curves.values())+[T]
    else:
        curves,lev=drawarcs(A2,occ,ports); allc=[]
        done=0
        for A,c in curves.items():
            for i in range(len(c)-1):
                if {c[i],c[i+1]} in ({(0,m),(0,m+1)},{(1,m),(1,m+1)}):
                    k=c[i][0]; up=c[i][1]==m; r1=r if up else r[::-1]; ra,rb=(m,m+1) if up else (m+1,m)
                    c=c[:i+1]+[(x,ra) for x in range(k+1,6)]+r1+[(x,rb) for x in range(5,k,-1)]+c[i+1:]; done+=1; break
            allc.append(c)
        assert done==1,('carrier',done)
    # assemble
    ed=set()
    for q in pieces:
        for x,y in zip(q,q[1:]): ed.add(frozenset((x,y)))
    port={}
    for k,(i,j) in enumerate(cuts):
        port[s[i]]=s[i-1]
        if j<len(s)-1: port[s[j]]=s[j+1]
    seen=set()
    for c in allc:
        assert len(set(c))==len(c) and not (set(c)&seen),'curves meet'; seen|=set(c)
        for x,y in zip(c,c[1:]): assert abs(x[0]-y[0])+abs(x[1]-y[1])==1; ed.add(frozenset((x,y)))
    for x in ends:
        q=R0[x]
        if q in seen: ed.add(frozenset((q,port[q])))
    adj={}
    for e in ed:
        x,y=tuple(e); adj.setdefault(x,[]).append(y); adj.setdefault(y,[]).append(x)
    assert all(len(v)<=2 for v in adj.values()) and len(adj[s[0]])==1
    t=[s[0]]; prev=None
    while True:
        c=[q for q in adj[t[-1]] if q!=prev]
        if not c: break
        prev=t[-1]; t.append(c[0])
    allsites=seen|{p for q in pieces for p in q}
    assert set(t)==allsites and len(set(t))==len(t)
    assert {p for p in t if not inQ(p)}=={p for p in s if not inQ(p)}
    assert {p for p in t if p in D}==set(r)
    st_={frozenset(x) for x in zip(t,t[1:])}
    assert all(frozenset((x,y)) in st_ for x,y in zip(s,s[1:]) if not inQ(x) and not inQ(y))
    return N,max(lev.values()) if lev else 0,endin,bool(tail),len(r)
def drawtail(A2,arc,occ,ports,tail):
    global inner
    # level-1 tail: add a dummy: treat the place end as lying on ring 1
    x,y=arc; old=inner
    pl=y if tail[1]!=arc[1] and tail[1]==POS[(0,m)]+.5 else x
    curves,lev=drawarcs(A2+[arc],occ,[p for p in ports])
    c=curves[arc]; q=R0[pl]
    # remove the ring-0 end at the place (the curve arrives on ring 1)
    if c[-1]==q and pl==y: c=c[:-1]
    elif c[0]==q: c=c[1:]
    curves[arc]=c; return curves,lev
if __name__=="__main__":
    seed=int(sys.argv[1]); trials=int(sys.argv[2]); rng=random.Random(seed); st={}; n=HI-LO
    path=hampath(n,rng,3000)
    for t in range(trials):
        path=hampath(n,rng,rng.choice([300,1500])) if t%10==0 else path
        for _ in range(150):
            if rng.random()<.5: path.reverse()
            pos={p:i for i,p in enumerate(path)}; q=rng.choice([q for q in nb(path[-1]) if q in pos and pos[q]<len(path)-2]); i=pos[q]; path[i+1:]=path[i+1:][::-1]
        s=thin(list(path),rng,rng.choice([0,0,20,100,300]))
        i=rng.choice([i for i in range(len(s)//2) if not inQ(s[i])] or [0]); s=s[i:]; s=s[:rng.randrange(max(2,len(s)//3),len(s)+1)]
        if inQ(s[0]): continue
        res=test(s,rng)
        if res is None: st['no D']=st.get('no D',0)+1; continue
        N,L,endin,tl,lr=res; key=('ports',N//10*10,'level',L,'ends in Q',endin,'tail',tl); st[key]=st.get(key,0)+1
    print('seed',seed,'all constructions verified:',sum(v for k,v in st.items() if k!='no D')); 
    for k in sorted(st,key=str): print(k,st[k])
