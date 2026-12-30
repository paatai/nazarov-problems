# Curated by Paata Ivanisvili
# build K_k as a fine polygon, compare with the closed formulas; random tests of F_k(K) <= m(k)
import numpy as np
from mpmath import mpf
import const34 as C
from explore import feats
def Kk(k,N=4000):
    yc,_,_=C.contact(mpf(k)); yc=float(yc); c=yc*(k-yc)
    y=np.linspace(0,yc,N); x0=np.sqrt(1-yc**2)
    acosh=np.arccosh
    x=x0+c*(acosh((k-y)/c)-acosh((k-yc)/c))
    a=np.arcsin(yc); th=np.linspace(a,np.pi-a,2*N)[1:-1]
    P=np.r_[np.c_[x,y],np.c_[np.cos(th),np.sin(th)],np.c_[-x[::-1],y[::-1]]]
    return P
for k in (float(C.k4),float(C.k3)):
    P=Kk(k); L,A,g,b,s=feats(P); F,LL,yc,cc=C.m(mpf(k))
    print('k',k,'b_y',b[1],'L',L,float(LL),'F',(b[1]-k)*L,float(F),'pi b/L',np.pi*b[1]/L,'start x',P[0],'max r',np.hypot(P[:,0],P[:,1]).max())
rng=np.random.default_rng(1)
from scipy.spatial import ConvexHull
def rnd():
    # random body with circumdisc B: contact points + random points
    t=rng.integers(2)
    if t==0:
        a=rng.uniform(0,np.pi); ang=[a,a+np.pi]
    else:
        while True:
            ang=np.sort(rng.uniform(0,2*np.pi,3)); g=np.diff(np.r_[ang,ang[0]+2*np.pi])
            if g.max()<np.pi: break
    n=rng.integers(0,40); 
    ph=rng.uniform(0,2*np.pi,n)
    if rng.random()<.6:
        c0=rng.uniform(0,2*np.pi); ph=c0+rng.uniform(-1,1,n)*rng.uniform(0,np.pi/2+.4)
    r=rng.uniform(0,1,n)**rng.choice([.01,.1,.5])
    pts=np.r_[np.c_[np.cos(ang),np.sin(ang)],np.c_[r*np.cos(ph),r*np.sin(ph)]]
    if len(pts)<3: return None
    try: h=ConvexHull(pts)
    except Exception: return None
    return pts[h.vertices]
best={'2':0,'3':0,'4':0}
for it in range(60000):
    V=rnd()
    if V is None: continue
    L,A,g,b,s=feats(V); i,j=np.triu_indices(len(V),1); D=np.sqrt(((V[i]-V[j])**2).sum(1).max())
    n=np.hypot(*b)
    best['4']=max(best['4'],n); best['2']=max(best['2'],n/D); best['3']=max(best['3'],np.pi*n/L)
print(best)
