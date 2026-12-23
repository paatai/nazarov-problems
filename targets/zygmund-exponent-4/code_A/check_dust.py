# Curated by Paata Ivanisvili
# checks the combinatorial claims of the dust theorem on random and adversarial placements (floats, interval lists)
import random, bisect, math
def merge(iv):
    iv=sorted(iv); out=[]
    for a,b in iv:
        if out and a<=out[-1][1]+1e-15: out[-1][1]=max(out[-1][1],b)
        else: out.append([a,b])
    return out
def mod1(iv):
    out=[]
    for a,b in iv:
        k=math.floor(a); a-=k; b-=k
        if b<=1: out.append([a,b])
        else: out.append([a,1.0]); out.append([0.0,b-1])
    return merge(out)
def meas(iv): return sum(b-a for a,b in iv)
def inter(A,B):
    i=j=0; out=[]
    while i<len(A) and j<len(B):
        a=max(A[i][0],B[j][0]); b=min(A[i][1],B[j][1])
        if b>a: out.append([a,b])
        if A[i][1]<B[j][1]: i+=1
        else: j+=1
    return out
def compl(iv,lo,hi):
    out=[]; p=lo
    for a,b in merge([x for x in iv if x[1]>lo and x[0]<hi]):
        if a>p: out.append([p,a])
        p=max(p,b)
    if p<hi: out.append([p,hi])
    return out
WRAP=[False]
def dist_iv(a,b,c,d):
    sh=(-1,0,1) if WRAP[0] else (0,)
    return min(max(0.0,c+k-b,a-d-k) for k in sh)
def far(c,x):  # largest distance of a point of c to x (circular if WRAP)
    sh=(-1,0,1) if WRAP[0] else (0,)
    return min(max(max(0,x[1]+k-c[1]),max(0,c[2]-x[2]-k)) for k in sh)
def run(seed,L,Q,M,d1,rhos,R,adv):
    rnd=random.Random(seed)
    d=[None]+[d1/Q**(j-1) for j in range(1,L+1)]+[0.0]  # d[1..L], d[L+1]=0
    I=[0.0,M*d1]
    holes=[]  # (level,a,b)
    coarse_ends=[]
    for j in range(1,L+1):
        ncell=round(M*d1/d[j])
        new=[]
        for k in range(ncell):
            if rnd.random()<0.15: continue
            c0=k*d[j]; ln=rnd.uniform(0.2,1)*rhos[j-1]*d[j]
            mode=rnd.random()
            if adv and mode<0.3: a=c0+rnd.choice([0,1])*(d[j]-ln)
            elif adv and mode<0.6 and coarse_ends:
                i=bisect.bisect(coarse_ends,c0); a=None
                for e in coarse_ends[max(0,i-1):i+2]:
                    if c0<=e<=c0+d[j]-ln: a=e; break
                    if c0<=e-ln<=c0+d[j]-ln: a=e-ln; break
                if a is None: a=c0+rnd.uniform(0,d[j]-ln)
            else: a=c0+rnd.uniform(0,d[j]-ln)
            a=min(max(a,c0),c0+d[j]-ln); new.append((j,a,a+ln))
        holes+=new
        coarse_ends=sorted(coarse_ends+[x for h in new for x in (h[1],h[2])])
    E=compl([[a,b] for _,a,b in holes],*I); mu=meas(E); A=M*d1/mu
    n=int(8*R/mu)
    assert Q>=8*A and d1<=mu/4, ("hyp",Q,A,d1,mu)
    # circle: complement of I is [Md1,1]; root 0 cluster (periodic: also near 0 from the left)
    root0=[[M*d1,1.0]] if M*d1<1-1e-12 else []
    WRAP[0]=not root0
    clusters=[]  # dict(root, comps=[(level,a,b)], group)
    if root0: clusters.append(dict(root=0,comps=[(0,M*d1-1,0.0),(0,M*d1,1.0)],group=[(0,M*d1-1,0.0),(0,M*d1,1.0)]))
    comp_index=[]
    maxgroup=0
    for j in range(1,L+1):
        lev=sorted(h for h in holes if h[0]==j)
        dl=d[j]/4
        # groups
        groups=[]; cur=[lev[0]] if lev else []
        for h in lev[1:]:
            if h[1]-cur[-1][2]<=dl: cur.append(h)
            else: groups.append(cur); cur=[h]
        if cur: groups.append(cur)
        # wrap-around (circle) when I is whole circle
        if not root0 and len(groups)>1 and groups[0][0][1]+1-groups[-1][-1][2]<=dl:
            groups[0]=groups.pop()+groups[0]
        for g in groups: maxgroup=max(maxgroup,len(g))
        snap=[(ci,c[1],c[2]) for ci,cl in enumerate(clusters) for c in cl['comps']]
        new=[]
        for g in groups:
            near=[ci for ci,a,b in snap if any(dist_iv(h[1],h[2],a,b)<=dl for h in g)]
            if near: new.append((rnd.choice(near),g))
            else: new.append((None,g))
        for ci,g in new:
            if ci is None: clusters.append(dict(root=j,comps=list(g),group=list(g)))
            else: clusters[ci]['comps']+=g
    assert maxgroup<=2,("group",maxgroup)
    # chain bound: point of comp level j>s within 0.61 d_{s+1} of comps level<=s, s>=root
    for cl in clusters:
        comps=sorted(cl['comps'],key=lambda x:x[0])
        for s in range(cl['root'],L):
            low=[c for c in comps if c[0]<=s]; hi=[c for c in comps if c[0]>s]
            for c in hi:
                dd=min(far(c,x) for x in low)  # farthest point of c from nearest low comp
                assert dd<=0.61*d[s+1]+1e-14,("chain",cl['root'],s,c,dd,0.61*d[s+1])
    # stages
    c_=128*A
    known=E  # A_{L+1}
    worst=0
    for r in range(L,0,-1):
        t=d[r]/(c_*n); lay=n*t
        roots=[cl for cl in clusters if cl['root']==r]
        H=[]
        for cl in roots:
            for h in cl['group']: H.append([h[1]-0.65*d[r+1],h[2]+0.65*d[r+1]])
            for c in cl['comps']:
                assert any(h[1]-0.65*d[r+1]-1e-14<=c[1]+k and c[2]+k<=h[2]+0.65*d[r+1]+1e-14 for h in cl['group'] for k in (-1,0,1)),"cluster not in hull"
        H=merge(H)
        # boundary layer known (mod 1)
        Hm=mod1(H)
        layer_mod=inter(mod1([[a-lay,a] for a,b in H]+[[b,b+lay] for a,b in H]),compl(Hm,0.0,1.0))
        unk=compl(known,0.0,1.0)
        bad=meas(inter(layer_mod,unk))
        if bad>=1e-12:
            print("FAIL seed",seed,"adv",adv,"L",L,"Q",Q,"M",M,"r",r,"d",d,"lay",lay,"n",n,"A",A,"mu",mu)
            for b in inter(layer_mod,unk):
                if b[1]-b[0]<1e-13: continue
                print(" bad interval",b)
                for ci,cl in enumerate(clusters):
                    for c in cl['comps']:
                        if dist_iv(c[1],c[2],b[0],b[1])<=d[r]*0.3: print("   near comp cluster",ci,"root",cl['root'],"comp",c,"dist",dist_iv(c[1],c[2],b[0],b[1]))
                break
            return None
        # excluded measure for shifts kt<=nt to the right
        ex=mod1([[a-lay,a] for a,b in unk])
        exm=meas(inter(ex,known)); worst=max(worst,exm/mu)
        assert exm<=mu/2,("excluded",exm/mu)
        known=merge(known+Hm)
    # final set contains I' (or everything)
    if root0:
        lo,hi=0.61*d1,M*d1-0.61*d1
    else: lo,hi=0.0,1.0
    miss=(hi-lo)-meas(inter(known,[[lo,hi]]))
    assert miss<1e-12,("final",miss)
    return mu,A,n,worst,len(holes)
tot=0; w=0
fails=0
for seed in range(60):
    for adv in (0,1):
        L=random.Random(seed).choice([2,3]); Q=random.Random(seed+7).choice([9,12,16])
        M=random.Random(seed+3).choice([8,12,16]); 
        if seed%5==0: M=16
        r=run(seed,L,Q,M,1/16,[1/64]*L,1,adv); tot+=1
        if r is None:
            fails+=1
            if fails>=2: raise SystemExit
            continue
        w=max(w,r[3])
print("instances",tot,"all assertions hold; largest excluded/mu",w,"last",r)
