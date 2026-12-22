# Curated by Paata Ivanisvili
"""Hostile audit A: Lemma 3 and Example 4 (own code, standard library).
 A  Lemma 3 as a finite local statement: for d=2,3 all choices of A and of the two path neighbours of every o+a (a in A) are enumerated; those without bump and free turn that involve o have |A|>=3 (d=3), |A|=4 (d=2).
 B  an explicit path with 14 sites in Z^3 itself (no quotient) with a free site o that has exactly three neighbours on the path, is in no bump and no free turn and has distance >=3 from both ends: all hypotheses of the
    planar filling lemma (Lemma 3.1 of part 2) hold, its conclusion fails; Lemma 3 is sharp.
 C  Example 4: own generator (union-find merging, other sizes, also odd T) and the cycles made by code_A/tunnel_example.py, both tested with an own test: one closed path, all sites except the tunnels, no bump, no free turn,
    exactly 1/9 of the sites free, balls of radius 2 as in Z^3.  Second family: the exchange through a tunnel is really carried out for all places; number of cycles afterwards.
usage: python3 check_lemma3_example4.py [folder of tunnel_example.py]"""
import contextlib, importlib.util, io, itertools, os, random, sys
rnd=random.Random(3)
def units(d): return [tuple((s if i==j else 0) for i in range(d)) for j in range(d) for s in (1,-1)]
neg=lambda a: tuple(-x for x in a); dot=lambda a,b: sum(x*y for x,y in zip(a,b)); add=lambda a,b: tuple(x+y for x,y in zip(a,b))
def partA():
    for d in (2,3):
        U=units(d); best={}; n=0
        opt={a:[None]+[(b,c) for b,c in itertools.combinations([u for u in U if u!=neg(a)],2)] for a in U}
        for ch in itertools.product(*[opt[a] for a in U]):
            A={a for a,c in zip(U,ch) if c}
            if not A: continue
            ok=True; ar=set()
            for a,c in zip(U,ch):
                if c:
                    for b in c:
                        if dot(a,b)==0:
                            if b not in A: ok=False; break            # bump: step (o+a,o+a+b), direction -a: o and o+b free and open
                            ar.add((a,b))
                    if not ok: break
            if not ok or any((b,a) in ar for a,b in ar): continue       # free turn at o+a+b with y*=o
            n+=1; best[len(A)]=best.get(len(A),0)+1
        print(f'A  Lemma 3, d={d}: all {len(opt[U[0]])**len(U)} local patterns; admissible patterns by |A|: {dict(sorted(best.items()))}'); assert min(best)==(4 if d==2 else 3)
def bumps_turns(s,opn,closed=False):
    """all bumps (as pairs of inserted sites) and free turns (y*) of the path s in Z^d"""
    S=set(s); n=len(s); out=[]; U=units(len(s[0]))
    for i in range(n if closed else n-1):
        x,y=s[i],s[(i+1)%n]; b=tuple(q-p for p,q in zip(x,y))
        for e in U:
            if dot(b,e)==0 and all(z not in S and opn(z) for z in (add(x,e),add(y,e))): out.append(('bump',add(x,e),add(y,e)))
    for i in range(0 if closed else 1,n if closed else n-1):
        x,y,z=s[i-1],s[i],s[(i+1)%n]; w=tuple(a+c-b for a,b,c in zip(x,y,z))
        if w!=y and w not in S and opn(w) and sum(abs(a-c) for a,c in zip(x,z))==2 and sum((a-c)**2 for a,c in zip(x,z))==2: out.append(('turn',w))
    return out
def partB():
    s=[(3,0,0),(2,0,0),(1,0,0),(1,1,0),(1,2,0),(0,2,0),(0,1,0),(0,1,1),(0,1,2),(0,0,2),(0,0,1),(1,0,1),(2,0,1),(3,0,1)]; o=(0,0,0)
    assert len(set(s))==14 and all(sum(abs(a-b) for a,b in zip(x,y))==1 for x,y in zip(s,s[1:])) and o not in s
    nb=[u for u in units(3) if u in s]; inv=[t for t in bumps_turns(s,lambda z:True) if o in t[1:]]; assert not inv and len(nb)==3 and all(sum(abs(c) for c in e)>=3 for e in (s[0],s[-1]))
    print(f'B  path with 14 sites in Z^3: neighbours of o on it: {nb}; bumps and free turns that involve o: {len(inv)}; free neighbours of o: 3 (the planar statement would give 0)')
def test(cyc,T,L):
    """own test on (Z/T)x(Z/L)^2 of a closed path given as a list of sites"""
    w=lambda x:(x[0]%T,x[1]%L,x[2]%L); S=set(cyc); n=len(cyc); U=units(3); assert len(S)==n and all(w(x)==x for x in cyc)
    diff=lambda x,y: next(u for u in U if w(add(x,u))==y)
    st=[diff(cyc[i],cyc[(i+1)%n]) for i in range(n)]; free=[x for x in itertools.product(range(T),range(L),range(L)) if x not in S]
    b=sum(1 for i in range(n) for e in U if dot(e,st[i])==0 and w(add(cyc[i],e)) not in S and w(add(cyc[(i+1)%n],e)) not in S)
    f=sum(1 for i in range(n) if dot(st[i-1],st[i])==0 and w(add(cyc[i-1],st[i])) not in S); assert all(st[i-1]!=neg(st[i]) for i in range(n))
    return n,len(free),b,f,all(x[1]%3==1 and x[2]%3==1 for x in free)
def ball_ok(T,L):
    B=[x for x in itertools.product(range(-2,3),repeat=3) if sum(map(abs,x))<=2]; w=lambda x:(x[0]%T,x[1]%L,x[2]%L)
    if len({w(x) for x in B})<len(B): return False
    return all((sum(abs(a-b) for a,b in zip(x,y))==1)==any(w(add(x,u))==w(y) for u in units(3)) for x in B for y in B if x!=y)
def own(T,M,seed):
    r=random.Random(seed); L=3*M; w=lambda x:(x[0]%T,x[1]%L,x[2]%L); R={(0,1,0):(0,0,1),(0,0,1):(0,-1,0),(0,-1,0):(0,0,-1),(0,0,-1):(0,1,0)}; E=set(); e=lambda x,y:frozenset((w(x),w(y)))
    for t,i,j in itertools.product(range(T),range(M),range(M)):
        v=(t,3*i+1,3*j+1)
        for a in R: E.add(e(add(v,a),add(add(v,a),a))); E.add(e(add(v,a),add(add(v,a),R[a])))
        p=[(t,3*i+2+x,3*j+2+y) for x,y in ((0,0),(1,0),(1,1),(0,1))]; k=r.randint(0,1); E.add(e(p[k],p[k+1])); E.add(e(p[k+2],p[(k+3)%4]))
    def label():
        nb={}
        for f in E:
            x,y=tuple(f); nb.setdefault(x,[]).append(y); nb.setdefault(y,[]).append(x)
        assert all(len(v)==2 for v in nb.values()); lab={}; c=0
        for x in nb:
            if x in lab: continue
            st=[x]; lab[x]=c
            while st:
                y=st.pop()
                for z in nb[y]:
                    if z not in lab: lab[z]=c; st.append(z)
            c+=1
        return lab,c,nb
    lab,c,nb=label(); tries=0
    while c>1 and tries<20000:
        tries+=1; t,i,j=r.randrange(T),r.randrange(M),r.randrange(M); p=[(t,3*i+2+x,3*j+2+y) for x,y in ((0,0),(1,0),(1,1),(0,1))]; k=r.randrange(4); a,b=p[k],p[(k+1)%4]
        if r.random()<.5: a1,b1=add(a,(1,0,0)),add(b,(1,0,0)); old=(e(a,b),e(a1,b1)); new=(e(a,a1),e(b,b1))
        else: a1,b1=p[(k+3)%4],p[(k+2)%4]; old=(e(a,b),e(a1,b1)); new=(e(a,a1),e(b,b1))
        if all(f in E for f in old) and lab[w(a)]!=lab[w(a1)]: E.difference_update(old); E.update(new); lab,c,nb=label()
    if c>1: return None
    x=next(iter(nb)); cyc=[x]; prev=None
    while True:
        y=[z for z in nb[cyc[-1]] if z!=prev][0]; prev=cyc[-1]
        if y==cyc[0]: break
        cyc.append(y)
    return cyc
def partC(folder):
    for T,M in ((6,2),(7,2),(7,3),(8,2),(10,3)):
        cyc=next((c for c in (own(T,M,seed) for seed in range(11,31)) if c),None); assert cyc
        n,f,b,ft,tun=test(cyc,T,3*M); assert ball_ok(T,3*M) and b==0 and ft==0 and tun and 9*f==T*9*M*M and n+f==T*9*M*M; print(f'C  own generator: T={T}, L={3*M}: closed path with {n} sites, {f} free sites (1/9), bumps 0, free turns 0')
    sp=importlib.util.spec_from_file_location('te',os.path.join(folder,'tunnel_example.py')); te=importlib.util.module_from_spec(sp)
    with contextlib.redirect_stdout(io.StringIO()): sp.loader.exec_module(te)
    for T,M,seed in ((6,2,1),(6,3,2),(9,4,3),(12,4,4)):
        sites,deg,k,tunnel,ad,_,L=te.build(T,M,seed); x=sites[0]; cyc=[x]; prev=None
        while True:
            y=[z for z in deg[cyc[-1]] if z!=prev][0]; prev=cyc[-1]
            if y==x: break
            cyc.append(y)
        n,f,b,ft,tun=test(cyc,T,L); assert k==1 and b==0 and ft==0 and tun and 9*f==T*L*L and n+f==T*L*L and ball_ok(T,L); print(f'C  cycle of code_A: T={T}, L={L}: {n} sites, {f} free (1/9), bumps 0, free turns 0')
    # second family: own construction from the description in the text
    R={(0,1,0):(0,0,1),(0,0,1):(0,-1,0),(0,-1,0):(0,0,-1),(0,0,-1):(0,1,0)}
    for T,M in ((6,2),(6,4),(8,4)):
        L=3*M; w=lambda x:(x[0]%T,x[1]%L,x[2]%L)
        for _ in range(10**5):
            nb={}
            def e(x,y): nb.setdefault(w(x),set()).add(w(y)); nb.setdefault(w(y),set()).add(w(x))
            for i,j in itertools.product(range(M),repeat=2):
                v=(0,3*i+1,3*j+1)
                for a in R: e(add(v,a),add(add(v,a),a)); e(add(v,a),add(add(v,a),R[a]))
                p=[(0,3*i+2+x,3*j+2+y) for x,y in ((0,0),(1,0),(1,1),(0,1))]; k=rnd.randint(0,1); e(p[k],p[k+1]); e(p[k+2],p[(k+3)%4])
            x=(0,0,0); o=[x]; prev=None
            while True:
                y=[z for z in nb[o[-1]] if z!=prev][0]; prev=o[-1]
                if y==x: break
                o.append(y)
            if len(o)==8*M*M: break
        else: print('no planar cycle',T,M); continue
        cor=lambda x: x[1]%3!=1 and x[2]%3!=1
        q=next(i for i in range(len(o)) if cor(o[i-1]) and cor(o[i])); o=o[q:]+o[:q]                                   # the edge (o[-1],o[0]) is a pair of corner sites
        cyc=[(t,x[1],x[2]) for t in range(T) for x in (o if t%2==0 else o[::-1])]; n,f,b,ft,tun=test(cyc,T,L); assert b==0 and ft==0 and tun and 9*f==T*L*L
        pos={x:i for i,x in enumerate(cyc)}; two=one=0
        for t,i,j in itertools.product(range(T),range(M),range(M)):
            v=(t,3*i+1,3*j+1)
            for a in R:
                x,y=w(add(v,a)),w(add(add(v,a),R[a])); x1,y1=w(add(x,(1,0,0))),w(add(y,(1,0,0))); N=len(cyc); step=lambda x,y: (pos[x]-pos[y])%N in (1,N-1)
                if not(step(x,y) and step(x1,y1)): continue
                adj={z:[cyc[pos[z]-1],cyc[(pos[z]+1)%N]] for z in cyc}
                for g,h in ((x,y),(y,x),(x1,y1),(y1,x1)): adj[g].remove(h)
                v0,v1=w(v),w(add(v,(1,0,0)))
                for g,h in ((x,v0),(v0,v1),(v1,x1),(y,y1)): adj.setdefault(g,[]).append(h); adj.setdefault(h,[]).append(g)
                assert all(len(z)==2 for z in adj.values()); seen=1; prev,cur=x,adj[x][0]
                while cur!=x: nx=[z for z in adj[cur] if z!=prev][0]; prev,cur=cur,nx; seen+=1
                if seen==len(adj): one+=1
                else: two+=1
        print(f'C  second family, own construction: T={T}, L={L}: {n} sites, {f} free, bumps 0, free turns 0; exchange through a tunnel carried out at {one+two} places: two cycles in {two}, one cycle in {one}'); assert one==0
partA(); partB(); partC(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','code_A')); print('ALL CHECKS PASSED')
