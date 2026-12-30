# Curated by Paata Ivanisvili
# (A) SC Section 1: 4G_p(a,b) - |R(a)-R(b)|^2 - alpha(|R(a)|-|R(b)|)^2 >= 0 for vectors; sharpness of alpha=1-2/p
# (B) SC Theorem 2: sup |Phi-X^2| / ((|X-Y|+|X-Z|)(|X|+|Y|+|Z|)) over p in [2,oo) ; claim <= 10
# (C) STAR Lemma 2, Lemma 3 (i); two-point hypercontractive inequality for random averaging (supplement)
import numpy as np
rng=np.random.default_rng(0)
def G(a,b,p): n=lambda v:np.linalg.norm(v,axis=1); return .5*n(a)**p+.5*n(b)**p-n((a+b)/2)**p
def R(a,p): n=np.linalg.norm(a,axis=1)[:,None]+1e-300; return n**(p/2-1)*a
N=400000
for p in (2.,2.1,2.5,3.,4.,6.,10.,40.,200.):
    a=rng.normal(size=(N,2)); a/=np.linalg.norm(a,axis=1)[:,None]; r=np.where(rng.random(N)<.5,rng.random(N),1-rng.exponential(size=N)*10.**-rng.integers(1,5,size=N)); r=np.abs(r)
    ang=np.where(rng.random(N)<.5,0,np.where(rng.random(N)<.3,np.pi,rng.random(N)*2*np.pi)); c,s=np.cos(ang),np.sin(ang); b=r[:,None]*np.stack([c*a[:,0]-s*a[:,1],s*a[:,0]+c*a[:,1]],1)
    al=1-2/p; A=((R(a,p)-R(b,p))**2).sum(1); B=(np.linalg.norm(R(a,p),axis=1)-np.linalg.norm(R(b,p),axis=1))**2; g=4*G(a,b,p); ok=g>1e-9
    print(f"(A) p={p}: min(4G-LHS)={ (g-A-al*B).min():.2e}; min relative {((g-A-al*B)/g)[ok].min():.2e}; with alpha+0.02: {((g-A-(al+.02)*B)/g)[ok].min():.3e}")
best=0
for p in (2.,2.01,2.2,3.,5.,20.,1e3,1e6):
    X=1.; e=10.**-rng.uniform(-3,4,size=(N,2))*np.where(rng.random((N,2))<.5,1,-1); Y=X+e[:,0]; Z=X+e[:,1]; aa,bb=2/p,1-1/p
    Phi=np.abs(Y)**bb*np.sign(Z)*np.abs(Z)**bb; q=np.abs(Phi-1)/((np.abs(1-Y)+np.abs(1-Z))*(1+np.abs(Y)+np.abs(Z))); best=max(best,q.max()); print(f"(B) p={p}: sup ratio {q.max():.4f}")
for p in (2.,2.5,4.,10.,50.):
    u=rng.normal(size=(N,2))*10.**rng.uniform(-3,1,size=(N,1)); v=rng.normal(size=(N,2)); st=lambda w:np.linalg.norm(w,axis=1)[:,None]**(p-2)*w
    m=(np.linalg.norm(u,axis=1)**p+np.linalg.norm(v,axis=1)**p); L2=((st(u)-st(v))*(u-v)).sum(1)/4; g=G(u,v,p); print(f"(C) p={p}: STAR Lemma 2 min (G-L)/m {((g-L2)/m).min():.1e}; Lemma 1 min (pL-G)/m {((p*L2-g)/m).min():.1e}",end="; ")
    w=9
    for sg in (.01,.1,.5,1.):
        r=p+sg*(p-1)/2; a=(u+v)/2; nr=lambda x,s:np.linalg.norm(x,axis=1)**s; M=(.5*nr(u,p)+.5*nr(v,p))**(1/p); w=min(w,(1-(sg*nr(a/M[:,None],r)+(1-sg)*.5*(nr(u/M[:,None],r)+nr(v/M[:,None],r)))).min())
    print(f"hypercontractive two-point inequality, r=p+sigma(p-1)/2: min(1-LHS)={w:.1e}")
