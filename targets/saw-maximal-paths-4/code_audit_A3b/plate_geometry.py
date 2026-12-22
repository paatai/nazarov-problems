"""Geometry of the plates in Lemma 8 (d = 2, 3, 4; random normals, random position of A): evidence only.
Checked: (a) every site of CC with level between the lowest and the highest level of Pi+z' is in Pi+z'; levels of Pi+z';
(b) |S(Pi)|, |S(CC)|, |Pi| against h a^(d-2), h a^(d-2), h a^(d-1); (c) a walk that starts in CC minus S(CC) at a level in
[t0+1,2h] and leaves CC visits Lam0 (in CC), S(CC) or crosses Pi+z' inside CC."""
import numpy as np, itertools, sys
rng=np.random.default_rng(7)
def frame(d,axis):
    if axis: Q=np.eye(d)
    else: Q,_=np.linalg.qr(rng.normal(size=(d,d)))
    return Q            # Q[:,0]=nu, the others span the hyperplane
def test(d,a,h,axis,nw):
    Q=frame(d,axis); nu=Q[:,0]; W=Q[:,1:]
    c=rng.normal(size=d); c=c/np.linalg.norm(c)*np.sqrt(d)*rng.random()*0.99 if not axis else np.zeros(d)
    zp=np.round((3*h+3*np.sqrt(d))*nu); assert np.linalg.norm(zp-(3*h+3*np.sqrt(d))*nu)<=np.sqrt(d)
    R=int(np.ceil(np.sqrt((a/2*np.sqrt(d-1))**2+(6*h+2)**2)))+2
    g=np.stack(np.meshgrid(*[np.arange(-R,R+1)]*d,indexing='ij'),-1).reshape(-1,d)
    lev=g@nu; pr=g@W; inA=(np.abs(pr)<=a/2).all(1); am=a/2-2*np.sqrt(d); inAm=(np.abs(pr)<=am).all(1)
    e=1e-9
    lz=lev-zp@nu; pz=pr-zp@W; Pz=(np.abs(pz)<=a/2+e).all(1)&(lz>=-h-e)&(lz<=2*h+e)
    CC=inAm&(lev>=-h)&(lev<=6*h); low,high=zp@nu-h,zp@nu+2*h
    assert low>=2*h+2*np.sqrt(d)-e and high<=6*h, (low,high,h)
    assert Pz[CC&(lev>=low)&(lev<=high)].all()
    def lat(mask,half):
        s=np.zeros(len(g),bool)
        for i in range(d):
            for sg in (1,-1): s|=(np.abs(pr+sg*W[i])>half).any(1)
        return mask&s
    Pi=inA&(lev>=-h)&(lev<=2*h); SP=lat(Pi,a/2); SC=lat(CC,am)
    rat=(SP.sum()/(h*a**(d-2)),SC.sum()/(h*a**(d-2)),Pi.sum()/(h*a**(d-1)))
    t0=-h+rng.random()*(h/2-1); st=g[CC&~SC&(lev>=t0+1)&(lev<=2*h)]; cnt=[0,0,0]
    for _ in range(nw):
        x=st[rng.integers(len(st))].copy(); vis0=visS=cross=False; phase=0; drift=rng.normal(size=d)*rng.choice([0,.5,2])
        while True:
            w=np.exp(np.concatenate([drift,-drift])); k=rng.choice(2*d,p=w/w.sum()); x[k%d]+=1 if k<d else -1
            l=x@nu; q=x@W; ins=(np.abs(q)<=am).all() and -h<=l<=6*h
            if not ins: break
            if t0<=l<t0+1: vis0=True
            if any((np.abs(q+sg*W[i])>am).any() for i in range(d) for sg in (1,-1)): visS=True
            if l<low: phase=0
            elif l<low+1 and phase==0: phase=1
            if phase==1 and l>high-1 and l<=high: cross=True
        assert vis0 or visS or cross; cnt[0]+=vis0; cnt[1]+=visS; cnt[2]+=cross
    return rat,cnt
def sampled(d,a,h,axis,npts,nw):
    """d = 4, 5: no full grid; random points of CC for (a), random walks for (c)"""
    Q=frame(d,axis); nu=Q[:,0]; W=Q[:,1:]; zp=np.round((3*h+3*np.sqrt(d))*nu); assert h>=4*np.sqrt(d)
    low,high=zp@nu-h,zp@nu+2*h; assert low>=2*h+2*np.sqrt(d)-1e-9 and high<=6*h+1e-9; am=a/2-2*np.sqrt(d)
    pts=np.round((rng.uniform(-a/2,a/2,(npts,d-1))@W.T)+rng.uniform(-h,6*h,(npts,1))*nu)
    q=pts@W; l=pts@nu; m=(np.abs(q)<=am).all(1)&(l>=low)&(l<=high); assert (np.abs((pts-zp)[m]@W)<=a/2+1e-9).all()
    t0=-h+rng.random()*(h/2-1); lat=lambda q: any((np.abs(q+sg*W[i])>am).any() for i in range(d) for sg in (1,-1))
    st=[x for x in pts[(np.abs(q)<=am).all(1)&(l>=t0+1)&(l<=2*h)] if not lat(x@W)]; cnt=[0,0,0]
    for _ in range(nw):
        x=st[rng.integers(len(st))].copy(); v=[False]*3; ph=0; dr=rng.normal(size=d)*rng.choice([0,.5,2])
        while True:
            w=np.exp(np.concatenate([dr,-dr])); k=rng.choice(2*d,p=w/w.sum()); x[k%d]+=1 if k<d else -1; l=x@nu; q=x@W
            if not((np.abs(q)<=am).all() and -h<=l<=6*h): break
            v[0]|=t0<=l<t0+1; v[1]|=lat(q)
            if l<low: ph=0
            elif l<low+1 and ph==0: ph=1
            v[2]|=(ph==1 and high-1<l<=high)
        assert any(v); cnt=[c+y for c,y in zip(cnt,v)]
    return int(m.sum()),cnt
for d,a,hs,n in [(2,120,(8,12),60),(3,44,(7,8),14)]:
    mx=np.zeros(3); tot=np.zeros(3,int)
    for i in range(n):
        rat,c=test(d,a,hs[i%len(hs)],i%5==0,60); mx=np.maximum(mx,rat); tot+=c
    print("d=%d a=%d: %d plates; max |S(Pi)|/(h a^(d-2))=%.2f, |S(CC)|/(h a^(d-2))=%.2f, |Pi|/(h a^(d-1))=%.2f; walks via Lam0/S(CC)/top: %s"%(d,a,n,*mx,tot),flush=True)
for d,a,h in [(4,60,9),(5,80,10)]:
    P=0; tot=np.zeros(3,int)
    for i in range(20): m,c=sampled(d,a,h,i%5==0,20000,40); P+=m; tot+=c
    print("d=%d a=%d h=%d: 20 plates, %d sampled sites of CC at the levels of Pi+z', all in Pi+z'; walks via Lam0/S(CC)/top: %s"%(d,a,h,P,tot),flush=True)
print("no failure")
