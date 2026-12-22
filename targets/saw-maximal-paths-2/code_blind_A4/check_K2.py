# Curated by Paata Ivanisvili
# Test of Statement K2: explicit choice of c and of the lattice path (Section 5 of blind_reconstruction_A4.md),
# on contours of random trees and on paths with many thin fingers. Evidence only.
import random
rnd=random.Random(4)
def contour(n,p_branch):
    # contour of a random tree on the coarse lattice: a self-avoiding polygon on the doubled lattice, cut open
    T={(0,0)}; E=set(); act=[(0,0)]
    while len(T)<n:
        k=len(act)-1 if rnd.random()<p_branch else rnd.randrange(len(act))
        v=act[k]; ds=[(1,0),(-1,0),(0,1),(0,-1)]; rnd.shuffle(ds)
        for d in ds:
            w=(v[0]+d[0],v[1]+d[1])
            if w not in T:
                T.add(w); E.add((v,w)); E.add((w,v)); act.append(w); break
        else: act.pop(k)
    adj={}
    def add(a,b): adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    for (x,y) in T:
        A,B,C,D=(2*x,2*y),(2*x+1,2*y),(2*x+1,2*y+1),(2*x,2*y+1)
        if ((x,y),(x,y-1)) not in E: add(A,B)
        else: add(A,(A[0],A[1]-1)); add(B,(B[0],B[1]-1))
        if ((x,y),(x+1,y)) not in E: add(B,C)
        else: add(B,(B[0]+1,B[1])); add(C,(C[0]+1,C[1]))
        if ((x,y),(x,y+1)) not in E: add(C,D)
        else: add(C,(C[0],C[1]+1)); add(D,(D[0],D[1]+1))
        if ((x,y),(x-1,y)) not in E: add(D,A)
        else: add(D,(D[0]-1,D[1])); add(A,(A[0]-1,A[1]))
    st=rnd.choice(list(adj)); P=[st]; prev=None; cur=st
    while True:
        nx=[z for z in adj[cur] if z!=prev]; z=nx[0]
        if z==st: break
        P.append(z); prev,cur=cur,z
    assert len(P)==4*n   # the contour is one cycle through all points (used in Section 6.3)
    return P
def is_path(P): return len(set(P))==len(P) and all(abs(a[0]-b[0])+abs(a[1]-b[1])==1 for a,b in zip(P,P[1:]))
def nb(z): return [(z[0]+1,z[1]),(z[0]-1,z[1]),(z[0],z[1]+1),(z[0],z[1]-1)]
def check(s,xi,rhomin):
    S=set(s); idx={z:i for i,z in enumerate(s)}
    d2=lambda z:(z[0]-xi[0])**2+(z[1]-xi[1])**2
    y=min(s,key=d2); r2=d2(y)
    if r2<rhomin**2: return None
    if min((s[0][0]-y[0])**2+(s[0][1]-y[1])**2,(s[-1][0]-y[0])**2+(s[-1][1]-y[1])**2)<=9: return None
    m=idx[y]
    # symmetry mapping xi-y to (a,b), a>=b>=0
    vx,vy=xi[0]-y[0],xi[1]-y[1]
    sx=1 if vx>=0 else -1; sy=1 if vy>=0 else -1; sw=abs(vy)>abs(vx)
    a,b=(abs(vy),abs(vx)) if sw else (abs(vx),abs(vy))
    def back(p): # from normal coordinates to original
        u,v=p
        if sw: u,v=v,u
        return (y[0]+sx*u,y[1]+sy*v)
    def mono(p):
        P=[p]; u,v=p
        while (u,v)!=(a,b):
            if u!=a: u+=1 if a>u else -1
            else: v+=1 if b>v else -1
            P.append((u,v))
        return P
    diag=0
    for sg in (1,-1):
        if a>=b+2: P=[(1,0)]+mono((2,0))
        else:
            diag=1
            eps = 1 if back((0,-1))==s[m+1] else -1
            assert back((0,-1))==s[m+eps] and back((-1,0))==s[m-eps]
            P=[(1,0)]+mono((2,0)) if sg==eps else [(0,1)]+mono((0,2))
        Q=[back(p) for p in P]
        assert is_path(Q) and Q[-1]==xi and Q[0] in nb(y)
        assert all(d2(z)<r2 for z in Q)
        assert all(z in (y,s[m+2*sg]) for z in nb(Q[0]) if z in S)
        assert all(w not in S for z in Q[1:] for w in nb(z))
    return diag
cnt=0; dg=0
for t in range(60):
    s=contour(rnd.choice([100,300,900]),rnd.choice([0.3,0.8,0.97])); assert is_path(s)
    X=[z[0] for z in s]; Y=[z[1] for z in s]
    for _ in range(60):
        r=check(s,(rnd.randint(min(X)-30,max(X)+30),rnd.randint(min(Y)-30,max(Y)+30)),9)
        if r is not None: cnt+=1; dg+=r
f=0
for slope in (0.3,0.5,0.8,1.0,1.2,1.5,2.0):
    # vertical hairpins whose tops lie along a line of the given slope
    P=[]
    for i in range(40):
        top=-int(round(slope*2*i)); bot=-int(round(slope*80))-5
        P+=[(2*i,y) for y in (range(bot,top+1))]+[(2*i+1,y) for y in range(top,bot-1,-1)]
    assert is_path(P)
    for _ in range(300):
        r=check(P,(rnd.randint(-20,120),rnd.randint(-60,120)),9)
        if r is not None: f+=1; dg+=r
print("K2: checked",cnt,"cases on tree contours and",f,"on finger paths, near-diagonal cases:",dg,"- no failure")
