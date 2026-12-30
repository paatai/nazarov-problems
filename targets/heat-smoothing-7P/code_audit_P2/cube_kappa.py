# Curated by Paata Ivanisvili
# A stronger form of Theorem 9: M = a+beta'|T|-beta|T'|+(gamma-1)k+kappa|T||T'|, kappa' = -kappa; with b_t = beta - kappa t:
# (A1') b_t >= 0, (A2') 2 b_t+gamma-1 >= 0, (A3') a+beta' t - b_t (S-t)/2 + 2 b_t dd'/t >= 0.  (i) identity test on the cube, (ii) values of c
import warnings; warnings.filterwarnings("ignore")
import numpy as np, itertools, time, sys
import mp89
from mp89 import orb,sh,q,add,blocks,solve,mineig
# (i)
rng=np.random.default_rng(4); n=4; L=2; sets=[S for S in itertools.product((0,1),repeat=n) if any(S)]; raw={}
def g(name,s):
    k=(name,orb(s)); raw.setdefault(k,rng.normal()); return raw[k]
c=.41; be=lambda s:g('b',s); an=lambda t,s:g(t,s)-g(t,sh(s)); a=lambda s:sum(s)/2-c+an('a',s)
xor=lambda A,B:tuple((x+y)%2 for x,y in zip(A,B)); e1=e2=0
for S1,S2,S3 in itertools.product(sets,repeat=3):
    S4=xor(xor(S1,S2),S3)
    if not any(S4): continue
    s=(sum(S1),sum(S2),sum(S3),sum(S4)); T=xor(S1,S2); T1=xor(S2,S3); t=sum(T); t1=sum(T1); k=sum(min(x) for x in zip(S1,S2,S3,S4)); un=sum(max(x) for x in zip(S1,S2,S3,S4))
    M=lambda s,t,t1:a(s)+be(sh(s))*t-be(s)*t1+(an('g',s)-1)*k+an('k',s)*t*t1
    e1=max(e1,abs(M(s,t,t1)+M(sh(s),t1,t)-2*(un-c)))
    if t:
        d,d1=(s[0]-s[1])/2,(s[3]-s[2])/2; chi=lambda S,i:2*S[i]-1; R=sum((chi(S1,i)-2*d/t)*(chi(S4,i)-2*d1/t) for i in range(n) if T[i]); b=be(s)-an('k',s)*t; S=sum(s)
        e2=max(e2,abs(M(s,t,t1)-(a(s)+be(sh(s))*t-b*(S-t)/2+2*b*d*d1/t)-.5*b*R-(2*b+an('g',s)-1)*k))
print("identities of the stronger Theorem 9:",e1,e2,flush=True)
class V2(mp89.Vars):
    def __init__(self,Sv):
        super().__init__(Sv,gamma=True)
        for s in itertools.product(Sv,repeat=4):
            o,o1=orb(s),orb(sh(s))
            if o!=o1: self.idx.setdefault(('k',min(o,o1)),len(self.idx))
        self.m=len(self.idx)
def cube(Sv,kap):
    V=V2(Sv) if kap else mp89.Vars(Sv,gamma=True); pairs=[(x,y) for x in Sv for y in Sv]; bl=[]
    for t in range(0,2*max(Sv)+1):
        P=[p for p in pairs if abs(p[0]-p[1])<=t<=sum(p) and (sum(p)-t)%2==0]
        if not P: continue
        def b(s,f,d):
            add(d,V.beta(s),f)
            if kap: add(d,V.anti('k',s),-t*f)
        def f1(p,r): d={}; b(q(p,r),1.0,d); return 0.0,d
        def f3(p,r):
            s=q(p,r); S=sum(s); d={}; add(d,V.anti('a',s),1.0); add(d,V.beta(sh(s)),t); b(s,-(S-t)/2+(2*(p[0]-p[1])*(r[0]-r[1])/4/t if t else 0),d); d[0]=d.get(0,0)-1.0; return S/2,d
        def f2(p,r): s=q(p,r); d={}; b(s,2.0,d); add(d,V.anti('g',s),1.0); return -1.0,d
        if t: bl+=blocks(P,f1)
        bl+=blocks(P,f3); P2=[p for p in P if sum(p)>=t+2]
        if P2: bl+=blocks(P2,f2)
    y,info=solve(V.m,bl,eps=1e-12); return y[0],mineig(bl,y)
for S in ([4,5,6,7],[4,5,6,7,8],[8,10,12,14],[6,7,8,9,10]):
    t=time.time(); r0=cube(S,False); r1=cube(S,True); print(S,"c/d: Theorem 9",round(r0[0]/min(S),6),"with kappa",round(r1[0]/min(S),6),"min eig",f"{r0[1]:.0e} {r1[1]:.0e}",round(time.time()-t,1),"s",flush=True)
