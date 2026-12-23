# Curated by Paata Ivanisvili
"""Independent tests for AUDIT_paper_3.md (Sections 3 and 5). Evidence only.
 1. Lemma 3.1: all longest passages of the three rooms, by complete enumeration
 2. Lemma 3.2: brute force in small boxes: random configurations, link sets with a unique longest open filling, random sets U with (P1), (P2),
    one or two places in disjoint rectangles; all longest open fillings after the surgeries are compared with the prediction
 3. Lemma 5.2: random self-avoiding paths near a face of a cube, d = 2, 3, 4
usage: python3 check.py [seconds for part 2]"""
import random,sys,itertools,time
rnd=random.Random(2212); E2=[(1,0),(-1,0),(0,1),(0,-1)]
def nb(x): return [(x[0]+a,x[1]+b) for a,b in E2]
def paths(a,b,S):                                      # all self-avoiding paths from a to b with the other sites in S
    out=[]; st=[(a,)]
    while st:
        p=st.pop()
        for y in nb(p[-1]):
            if y==b: out.append(p+(b,))
            elif y in S and y not in p: st.append(p+(y,))
    return out
def longest_passages(u,v,U):
    P=[p for p in paths(u,v,set(U)-{u,v}) if len(p)>2]; m=max(map(len,P),default=0); return [p for p in P if len(p)==m]
print('1. rooms:')
for c in (-2,-1,0):
    U={(a,k) for a in (0,1) for k in (1,2)}|{(a,k) for a in range(c,c+4) for k in range(3,7)}; L=longest_passages((0,0),(1,0),U)
    print('   c=%2d: %d sites, longest passages: %d, each with %d sites of the room'%(c,len(U),len(L),len(L[0])-2))

def fillings(L,S):                                     # all open fillings of the link set L in the set S of open sites
    res=[()]
    for (a,b) in L:
        new=[]
        for r in res:
            used={x for p in r for x in p}
            if a in used or b in used: continue
            forb={x for q in L for x in q}-{a,b}
            for p in ([(a,)] if a==b else paths(a,b,S-used-forb)): new.append(r+(p,))
        res=new
    return res
def longest(F): m=max((sum(map(len,r)) for r in F),default=0); return [r for r in F if sum(map(len,r))==m]
lib=[]                                                 # small sets U for the step (0,0),(1,0) with at least two longest passages
for _ in range(60000):
    U={rnd.choice(((0,1),(1,1)))}; z=rnd.randint(3,11)
    while len(U)<z: U.add(rnd.choice([y for x in U for y in nb(x) if y not in U and y not in ((0,0),(1,0)) and -2<=y[0]<=3 and y[1]>=1]))
    if {(0,1),(1,1)}<=U and frozenset(U) not in lib and len(lib)<120 and len(longest_passages((0,0),(1,0),U))>=2: lib.append(frozenset(U))
sym=[(a,b,c,d) for a,b,c,d in itertools.product((-1,0,1),repeat=4) if abs(a*d-b*c)==1 and abs(a)+abs(b)==1]
T=float(sys.argv[1]) if len(sys.argv)>1 else 60; t0=time.time(); st=[0,0,0]; wrong=0; two=0
while time.time()-t0<T:
    n=rnd.choice((6,7)); w=rnd.choice((8,10,12)); box={(i,j) for i in range(w) for j in range(n)}; L=[]; base=set()
    for row in ((0,1),(n-1,n-2))[:rnd.choice((1,1,2))]:  # nearly straight disjoint paths from the left to the right side
        q=[(0,rnd.choice(row))]
        while q[-1][0]<w-1:
            x=q[-1]
            if rnd.random()<.25 and len(q)>1 and q[-2][0]!=x[0]: q.append((x[0],row[0] if x[1]==row[1] else row[1]))
            else: q.append((x[0]+1,x[1]))
        L.append((q[0],q[-1])); base|=set(q)
    if rnd.random()<.3 and len(L)==1: z=(rnd.randrange(w),n-1); L.append((z,z)); base.add(z)
    S={x for x in box if rnd.random()<.25}|base; F=longest(fillings(L,S)); st[0]+=1
    if len(F)!=1: continue
    r=F[0]; V={x for q in r for x in q}; places=[]
    for q in r:
        for i in range(len(q)-1):
            for u,v in ((q[i],q[i+1]),(q[i+1],q[i])):
                for g in sym:
                    if (g[0],g[2])!=(v[0]-u[0],v[1]-u[1]): continue
                    for W in rnd.sample(lib,12):
                        U={(u[0]+g[0]*a+g[1]*b,u[1]+g[2]*a+g[3]*b) for a,b in W}
                        if not U<=box or U&V: continue
                        N={y for x in U for y in nb(x)}-U
                        if N<=box and N&V=={u,v}:
                            H=U|N; places.append((u,v,U,N,longest_passages(u,v,U),(min(x[0] for x in H),max(x[0] for x in H),min(x[1] for x in H),max(x[1] for x in H))))
    if not places: continue
    ch=[rnd.choice(places)]; rnd.shuffle(places)
    for q in places:
        a,b=ch[0][5],q[5]
        if a[1]<b[0] or b[1]<a[0] or a[3]<b[2] or b[3]<a[2]: ch.append(q); break
    S2=set(S)
    for u,v,U,N,lp,_ in ch: S2|=U; S2-=N-{u,v}
    got={tuple(sorted(min(q,q[::-1]) for q in f)) for f in longest(fillings(L,S2))}; exp=set()
    for combo in itertools.product(*[q[4] for q in ch]):
        g=[]
        for q0 in r:
            q0=list(q0)
            for q,lp in zip(ch,combo):
                for i in range(len(q0)-1):
                    if (q0[i],q0[i+1])==(q[0],q[1]): q0[i:i+2]=lp; break
                    if (q0[i],q0[i+1])==(q[1],q[0]): q0[i:i+2]=lp[::-1]; break
            q0=tuple(q0); g.append(min(q0,q0[::-1]))
        exp.add(tuple(sorted(g)))
    st[len(ch)]+=1; wrong+=got!=exp
print('2. surgery: %d configurations, tests with one place %d, with two places %d, wrong %d'%(st[0],st[1],st[2],wrong))

def test_face(d,C,steps):
    t=4*C+10; h=rnd.randint(1,C); far=t+40; e=lambda i,s=1: tuple(s*(j==i) for j in range(d)); add=lambda x,y: tuple(a+b for a,b in zip(x,y))
    off=[rnd.randint(-2,2) for _ in range(d)]; p=[tuple([t+h,x]+off[2:]) for x in range(-far,far+1)]; S=set(p); ok=lambda x: max(map(abs,x))>t and x not in S
    U=[e(i,s) for i in range(d) for s in (1,-1)]
    for _ in range(steps):                             # local moves: insert or remove a bump, flip a corner
        i=rnd.randrange(far-22,far+22); i=min(i,len(p)-5); a,b=p[i],p[i+1]; m=rnd.random()
        if m<.45:
            f=rnd.choice(U); x,y=add(a,f),add(b,f)
            if x!=b and y!=a and ok(x) and ok(y) and abs(x[0]-t)<12: p[i+1:i+1]=[x,y]; S|={x,y}
        elif m<.6:
            if sum(abs(q-r) for q,r in zip(p[i],p[i+3]))==1: S-={p[i+1],p[i+2]}; del p[i+1:i+3]
        else:
            c=p[i+2]; z=tuple(q+r-s for q,r,s in zip(a,c,b))
            if z!=b and ok(z): S.remove(b); S.add(z); p[i+1]=z
    phi=lambda x: x[0]+sum(map(abs,x[1:]))/4
    if not any(y[0]>t and max(map(abs,y[1:]))<=t and phi(y)<=t+C for y in p): return None
    for i in range(1,len(p)-1):
        y=p[i]
        if not(t<y[0]<=t+C and max(map(abs,y[1:]))<=4*C): continue
        for v in (p[i-1],p[i+1]):
            a=tuple(q-r for q,r in zip(v,y))
            if a[0]: continue
            R={tuple([y[0]-k]+[y[l]+j*a[l] for l in range(1,d)]) for j,k in list(itertools.product((0,1),(1,2)))+list(itertools.product((-1,0,1,2),(3,4,5,6)))}
            if R&S: continue
            if {add(x,f) for x in R for f in U}&S=={y,v}: return True
    return False
print('3. Lemma 5.2:')
for d,num,st_ in ((2,300,1500),(3,300,2500),(4,150,2500)):
    r=[test_face(d,rnd.randint(1,4),st_) for _ in range(num)]; print('   d=%d: hypotheses true in %d of %d random paths, no room found in %d'%(d,sum(x is not None for x in r),num,sum(x is False for x in r)),flush=True)
