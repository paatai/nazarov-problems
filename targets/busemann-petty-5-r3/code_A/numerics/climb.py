# Curated by Paata Ivanisvili
# try to violate T1 > 0 and I(K) > 0 by random hill climbing over polytopes without symmetry (start: near-solutions, random, dodecahedron-like)
from lab import *
from t3 import facets
import sys
rng=np.random.default_rng(int(sys.argv[1])); tmax=float(sys.argv[2]); import time
def score(K,which,nu=500,M=90):
    K=pos(K,it=6); d=data(K,nu,M); P=d['gpsi']; g=lambda a,b:np.sum(a*b,1).mean()
    if which=='T1': return (g(P,P)+g(P,d['ga']))/g(P,P),K
    u=d['u']; h=d['h']; H=np.log(h*d['A']*np.pi); mu=h**-3.; volo=4*np.pi/3*mu.mean(); av1=(H*mu).sum()/mu.sum(); n,dd,a,vol=facets(K)
    th=(np.arange(180)+.5)*np.pi/180
    aa=np.where(np.abs(n[:,:1])<.7,[[1.,0,0]],[[0,1.,0]]); e1=np.cross(n,aa); e1/=np.linalg.norm(e1,axis=1)[:,None]; e2=np.cross(n,e1)
    w=e1[:,None]*np.cos(th)[None,:,None]+e2[:,None]*np.sin(th)[None,:,None]; r,_=K.rad(w); Hf=np.log(dd*(r**2).mean(1)*np.pi); wt=a*dd; av2=(Hf*wt).sum()/wt.sum()
    de=np.log(16*np.pi**2/9/(vol*volo)); return (av1-av2)/de,K
f=(1+5**.5)/2; ico=np.array([[0,1,f],[0,-1,f],[1,f,0],[-1,f,0],[f,0,1],[-f,0,1]]); ico/=np.linalg.norm(ico,axis=1)[:,None]
for which in ('T1','I'):
    t0=time.time(); allbest=9
    while time.time()-t0<tmax:
        k=rng.integers(6,40); N=rng.normal(size=(k,3)); N/=np.linalg.norm(N,axis=1)[:,None]; c=rng.uniform(.93,1,k)
        kind=rng.integers(3)
        if kind==0: far=fib(70); far=far[np.abs(far@ico.T).max(1)<np.cos(np.radians(27))]; N=np.r_[ico,far]; c=np.r_[np.full(6,.87),np.full(len(far),.997)]
        if kind==1: N=np.r_[ico,N]; c=np.r_[np.full(6,.9),c]
        try: b,K=score(Body(N,c),which)
        except Exception: continue
        s=.05; fail=0
        while fail<40 and time.time()-t0<tmax:
            i=rng.random(len(K.c))<.3; N2=K.N+s*rng.normal(size=K.N.shape)*i[:,None]; c2=K.c*np.exp(s*rng.normal(size=len(K.c))*i*.5)
            try: b2,K2=score(Body(N2,c2),which)
            except Exception: continue
            if b2<b: b,K,fail=b2,K2,0
            else:
                fail+=1
                if fail%12==0: s*=.5
        r=np.max(np.linalg.norm(K.V,axis=1))/K.c.min()
        if b<allbest: allbest=b; print(which,'start',kind,'facet pairs',len(K.c),'value %.4f'%b,'R/r %.3f'%r,flush=True)
