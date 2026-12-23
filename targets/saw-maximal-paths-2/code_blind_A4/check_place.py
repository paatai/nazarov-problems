# Curated by Paata Ivanisvili
# Builds the set U of Sections 6.2-6.5 of blind_reconstruction_A4.md at its true scale (distances 100, squares 20x20)
# near a long winding path s, and checks: U is disjoint from s, condition (a), and that there are at least two longest
# paths from s_m to s_m' through U (all paths are enumerated). The inequality |Z|/2 >= m'-m (which needs p_c and large M) is not tested.
import random, sys, math, numpy as np
from scipy import ndimage as ndi
sys.path.insert(0,'.')
src=open('check_K2.py').read(); exec(src[:src.index("cnt=0; dg=0")])
def k2path(s,idx,xi,m,sg):
    y=s[m]; vx,vy=xi[0]-y[0],xi[1]-y[1]; sx=1 if vx>=0 else -1; sy=1 if vy>=0 else -1; sw=abs(vy)>abs(vx)
    a,b=(abs(vy),abs(vx)) if sw else (abs(vx),abs(vy))
    def back(p):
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
    if a>=b+2: P=[(1,0)]+mono((2,0))
    else:
        eps=1 if back((0,-1))==s[m+1] else -1
        P=[(1,0)]+mono((2,0)) if sg==eps else [(0,1)]+mono((0,2))
    return [back(p) for p in P]
def allpaths(U,y,y2):
    # all simple paths from y to y2 with other sites in U (iterative; U is a cycle with tails and a small gadget)
    V=U|{y,y2}; out=[]; P=[y]; used={y}; st=[iter([w for w in nb(y) if w in U])]
    while st:
        w=next(st[-1],None)
        if w is None: st.pop(); used.discard(P.pop()); continue
        if w in used: continue
        if w==y2: out.append(tuple(P)+(w,)); continue
        P.append(w); used.add(w); st.append(iter([z for z in nb(w) if z in V and z not in used]))
        assert len(out)<20000
    return out
import time
M=420; Rw=M+200; done=0; stats=[]; t0=time.time()
for trial in range(40):
    if time.time()-t0>130 or done>=10: break
    s=contour(rnd.choice([8000,20000]),rnd.choice([0.9,0.97,0.99]))
    # centre 0 at a free site at distance 150..700 from s, off the hull
    X=np.array(s); 
    for _try in range(300):
        c=X[rnd.randrange(len(X))]; ang=rnd.random()*2*math.pi; r=rnd.randint(140,330)
        o=(int(c[0]+r*math.cos(ang)),int(c[1]+r*math.sin(ang)))
        d=np.sqrt(((X-np.array(o))**2).sum(1).min())
        if d>=130: break
    else: continue
    s=[(x-o[0],y-o[1]) for x,y in s]; idx={z:i for i,z in enumerate(s)}; Sset=set(s)
    A=np.ones((2*Rw+1,2*Rw+1),bool)
    for x,y in s:
        if abs(x)<=Rw and abs(y)<=Rw: A[x+Rw,y+Rw]=False
    D,ind=ndi.distance_transform_edt(A,return_indices=True)
    mask=D>=100; g=np.arange(-Rw,Rw+1); inside=(np.abs(g)[:,None]<=M)&(np.abs(g)[None,:]<=M); mask&=inside
    lab,_=ndi.label(mask); G=lab==lab[Rw,Rw]
    if not mask[Rw,Rw]: continue
    low=(D<100)&inside; near=np.zeros_like(low); near[1:]|=low[:-1]; near[:-1]|=low[1:]; near[:,1:]|=low[:,:-1]; near[:,:-1]|=low[:,1:]
    bd=np.argwhere(G&near); assert (D[G&near]<101).all()
    nu={}
    for i,j in bd:
        z=(int(ind[0][i,j])-Rw,int(ind[1][i,j])-Rw); nu.setdefault(z,(int(i)-Rw,int(j)-Rw))
    T=list(nu); pairs=0
    for _ in range(400):
        y,y2=rnd.choice(T),rnd.choice(T)
        if math.dist(y,y2)<420: continue
        m,m2=idx[y],idx[y2]
        if m>m2: y,y2,m,m2=y2,y,m2,m
        if m<5 or m2>len(s)-6: continue
        pairs+=1
        x1,x2=nu[y],nu[y2]
        # all squares that meet G
        gi=np.argwhere(G)-Rw; cells=set(map(tuple,np.unique(gi//20,axis=0).tolist()))
        # spanning tree (random search) and its contour with spacing 10
        root=next(iter(cells)); seen={root}; E=set(); stack=[root]
        while stack:
            v=stack.pop(rnd.randrange(len(stack))) if rnd.random()<0.5 else stack.pop()
            for d in ((1,0),(-1,0),(0,1),(0,-1)):
                w=(v[0]+d[0],v[1]+d[1])
                if w in cells and w not in seen: seen.add(w); E.add((v,w)); E.add((w,v)); stack.append(w)
        assert seen==cells
        seg=[]
        for v in cells:
            p=[(20*v[0]+5+10*i,20*v[1]+5+10*j) for i,j in ((0,0),(1,0),(1,1),(0,1))]
            for (a,b),dv in (((0,1),(0,-1)),((1,2),(1,0)),((2,3),(0,1)),((3,0),(-1,0))):
                w=(v[0]+dv[0],v[1]+dv[1])
                if (v,w) in E:
                    for q in (p[a],p[b]): seg.append((q,(q[0]+10*dv[0],q[1]+10*dv[1])))
                else: seg.append((p[a],p[b]))
        seg={tuple(sorted(e)) for e in seg}; assert len(seg)==4*len(cells)
        Z=set()
        for a,b in seg:
            for t in range(11): Z.add((a[0]+(b[0]-a[0])*t//10,a[1]+(b[1]-a[1])*t//10))
        assert len(Z)==40*len(cells) and all(sum(w in Z for w in nb(z))==2 for z in Z)
        gam=[]
        for xi,mm,sg in ((x1,m,1),(x2,m2,-1)):
            P=k2path(s,idx,xi,mm,sg); v=(xi[0]//20,xi[1]//20); q=(20*v[0]+5,20*v[1]+5); z=P[-1]
            while z!=q:
                z=(z[0]+(1 if q[0]>z[0] else -1),z[1]) if z[0]!=q[0] else (z[0],z[1]+(1 if q[1]>z[1] else -1)); P.append(z)
            k=next(i for i,z in enumerate(P) if any(w in Z for w in nb(z))); P=P[:k+1]
            Q=[]
            for z in P:
                if z in Q: Q=Q[:Q.index(z)+1]
                else: Q.append(z)
            assert not set(Q)&Z; gam.append(Q)
        U0=set(gam[0])|Z|set(gam[1]); ps=allpaths(U0,y,y2); best=max(map(len,ps)); pi0=next(p for p in ps if len(p)==best); on=set(pi0)
        far=[e for e in seg if all(min(math.dist(q,x1),math.dist(q,x2))>140 for q in e) and e[0] in on and e[1] in on and ((e[0][0]+e[1][0])//2,(e[0][1]+e[1][1])//2) in on]
        if not far: continue
        a,b=rnd.choice(far); c=((a[0]+b[0])//2,(a[1]+b[1])//2); Gam={(c[0]+i,c[1]+j) for i in (-1,0,1) for j in (-1,0,1)}
        U=U0|Gam; ps=allpaths(U,y,y2); L=max(map(len,ps)); top=[p for p in ps if len(p)==L]
        assert L==best+4 and len(top)>=2
        assert not U&Sset
        touch={w for z in U for w in nb(z) if w in Sset}
        assert touch<= {s[m],s[m+2],s[m2],s[m2-2]} and s[m] in touch and s[m2] in touch
        assert L-2>=len(Z)//2
        done+=1; stats.append((len(cells),len(T),len(ps),len(top)))
        print('ok',stats[-1],round(time.time()-t0),flush=True)
        if pairs>=2: break
print("places built and checked:",done,"; (squares, touching points, paths through U, longest paths):",stats[:12])
