# Curated by Paata Ivanisvili
# n017 B13, Theorem B24, structured starts: the block of [B5], Lemma 2, for the kernel |x1-y1||x-y|^-3: y_i=(2^-i,0), x_j=(0,2^j), sigma=sum u_i^-q, w=sum h_j^-p with u_i=2^-i, h_j=2^-3j; K1=ceil(K^(q/2)), K2=K for p<=2,
# K1=K, K2=ceil(K^(p/2)) for p>2 (norm ~ K^(1/2)). (a) ratio norm/tests with the tests on 1_R only, and with all tests of (0.1),(0.2); (b) hill climbing for the full ratio, starting from these blocks (positions, masses),
# (c) the same start for "sums" of two blocks at different places and scales.
import numpy as np, sys, time
import check_kernel as L
rng=np.random.default_rng(3)
def block(p,K,c=(0.,0.),t=1.):
    q=p/(p-1); K1,K2=(int(np.ceil(K**(q/2)-1e-9)),K) if p<=2 else (K,int(np.ceil(K**(p/2)-1e-9))); i=np.arange(1,K1+1); j=np.arange(1,K2+1); u=2.**-i; h=2.**(-3*j)
    y=np.stack([u,0*u],1); x=np.stack([0.*j,2.**j],1); s=u**-q/(u**-q).max()*1.; w=h**-p/(h**-p).max(); return np.array(c)+t*x,np.array(c)+t*y,s,w
def rat(x,y,s,w,p,full=True):
    q=p/(p-1); K=L.kern(x,y,'abs'); P=np.concatenate([x,y]); n=L.norm(w[:,None]**(1/p)*K*s[None]**(1/q),p,200); ms=L.data['abs'] if full else []
    return n/max(L.test(K,L.squares(P,y),y,s,w,p,ms),L.test(K.T,L.squares(P,x),x,w,s,q,ms))
for p in (2.,1.5,3.):
    print('(a) p=%.1f: '%p+'; '.join('K=%d: only 1_R %.2f, all tests %.2f'%(K,rat(*block(p,K),p,False),rat(*block(p,K),p)) for K in ((4,9,16,25) if p==2 else (4,9,16))),flush=True)
def climb(x,y,s,w,p,T,full=True):
    r=rat(x,y,s,w,p,full); t0=time.time(); st=.3; ev=0
    while time.time()-t0<T:
        x2,y2,s2,w2=x.copy(),y.copy(),s.copy(),w.copy()
        for A in (x2,y2):
            m=rng.random(A.shape)<.15; A[m]*=np.exp(rng.normal(size=m.sum())*st)
            if rng.random()<.2: k=rng.integers(0,len(A)); A[k]=(x if rng.random()<.5 else y)[rng.integers(0,min(len(x),len(y)))]*np.exp(rng.normal(size=2)*st)
        for a in (s2,w2): m=rng.random(len(a))<.25; a[m]*=np.exp(rng.normal(size=m.sum())*st)
        rr=rat(x2,y2,s2,w2,p,full); ev+=1
        if np.isfinite(rr) and rr>r: x,y,s,w,r=x2,y2,s2,w2,rr; st=min(st*1.3,2)
        else: st=max(st*.98,.02)
    return r,ev
T=float(sys.argv[1]) if len(sys.argv)>1 else 30
for p in (2.,1.5,3.):
    B=block(p,4); r,ev=climb(*B,p,T); print('(b) p=%.1f, start K=4: full ratio after hill climbing %.3f (%d evaluations)'%(p,r,ev),flush=True)
    A=block(p,4,(0.,0.),1.); D=block(p,3,(3.,1.),.05); C=[np.concatenate([a,d]) for a,d in zip(A,D)]; r,ev=climb(*C,p,T); print('(c) p=%.1f, start two blocks: start %.3f, after hill climbing %.3f (%d evaluations)'%(p,rat(*C,p),r,ev),flush=True)
