# Curated by Paata Ivanisvili
# local searches over admissible polygons; usage: own_polygons.py seed seconds
from own_planar import *
rng=np.random.default_rng(int(__import__('sys').argv[1])); mnL=9; mnU=9; cnt=0; atL=atU=None
def make(p):
    n=len(p)//2; an=np.cumsum(np.abs(p[:n])+1e-4); an=an/an[-1]*PI if an[-1]>0 else an; r=np.abs(p[n:])+1e-3; P=np.c_[r*np.cos(an),r*np.sin(an)]; H=hull(np.r_[P,-P]); L=np.linalg.norm(H-np.roll(H,-1,0),axis=1).sum(); return H*2*PI/L
def viol(H,V):
    r0=V[0][0]; W=np.array(V); an=np.arctan2(W[:,1],W[:,0]); k=np.searchsorted(an,PI/2)
    p,q=W[k-1],W[k]; h=p[1]+(q[1]-p[1])*p[0]/(p[0]-q[0]) if p[0]!=q[0] else p[1]; m=np.linalg.norm(H,axis=1).max()
    if not .4<r0<PI/2: return 9.,r0,h
    v=max(0,m-M0)+max(0,.577-min(r0,h))+max(0,m-Mh(max(h,.35))); 
    if r0<=M0: v+=max(0,mD(r0)-h)
    return v,r0,h
def val(p,th,sign):
    H=make(p); V,a0=upperhalf(H,th); 
    if len(V)<3: return 99,None
    v,r0,h=viol(H,V)
    if v>.3: return 50+v,None
    A=Avalue(V); i=min(np.searchsorted(tab[:,1],min(r0,M0)),126)
    f=A-(tab[i,3]+tab[i,4]*(r0-tab[i,2])) if sign>0 else mu[i]*PI-2*r0*logD(mu[i],abs(a0))-A
    return f+40*v,(v,f,r0,h,len(V)-2)
import time; t0=time.time()
while time.time()-t0<float(sys.argv[2]):
    n=rng.integers(2,6); p=np.r_[rng.random(n)+.1,1+.35*rng.normal(size=n)]; th=rng.uniform(0,PI); sign=1 if rng.random()<.7 else -1; st=.15; b,inf=val(p,th,sign)
    for _ in range(500):
        q=p+st*rng.normal(size=2*n)*(rng.random(2*n)<.5); t2=th+st*rng.normal()*.5; x,i2=val(q,t2,sign)
        if x<b: p,th,b,inf=q,t2,x,i2
        else: st*=.988
    if inf is None: continue
    cnt+=1
    if inf[0]<1e-6:
        if sign>0 and inf[1]<mnL: mnL=inf[1]; atL=inf[2:]
        if sign<0 and inf[1]<mnU: mnU=inf[1]; atU=inf[2:]
print('local searches %d: smallest A - table %.4f at (rho0,h,vertices) %s; smallest A^+ - A %.4f at %s'%(cnt,mnL,tuple(np.round(atL,3)),mnU,tuple(np.round(atU,3))))
