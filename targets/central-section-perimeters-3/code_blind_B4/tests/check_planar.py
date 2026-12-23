# test (floating point): random symmetric convex polygons of perimeter 2 pi that satisfy the necessary conditions of Section 4; compare A with the bounds l(rho0), A^+(rho0,a)
import numpy as np, sys
from low3 import m_of
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1); M0=np.sqrt(np.pi**2/4-1)
low=np.array([list(map(float,l.split())) for l in open('lower_table.txt')])
def ell(r):
    i=min(max(np.searchsorted(low[:,0],r)-1,0),len(low)-1); return low[i,3]+low[i,4]*(r-low[i,2])
mus=np.linspace(.3,4.6,87)
from scipy.special import iv,modstruve
J1=mus*np.pi*(iv(1,mus)+modstruve(-1,mus)); zz=np.linspace(0,2.5,251); cum=np.concatenate([np.zeros((len(mus),1)),np.cumsum(.5*(lambda f:(f[:,1:]+f[:,:-1]))(2*np.sinh(mus[:,None]*zz/np.sqrt(1+zz**2)))*(zz[1]-zz[0]),1)],1)
def up(r,a): k=np.array([np.interp(abs(a),zz,c) for c in cum]); return np.min(mus*np.pi-2*r*np.log(J1+k))
def hull(P):   # symmetric hull, vertices counterclockwise, upper half listing
    from scipy.spatial import ConvexHull
    Q=np.vstack([P,-P]); h=ConvexHull(Q); return Q[h.vertices]
def per(V): return np.sum(np.hypot(*(np.roll(V,-1,0)-V).T))
def rho(V,ang):
    e=np.array([np.cos(ang),np.sin(ang)]); W=np.roll(V,-1,0); d=W-V; c=V[:,0]*d[:,1]-V[:,1]*d[:,0]; q=e[0]*d[:,1]-e[1]*d[:,0]; return np.min(np.where(q>1e-14,c/np.where(q>1e-14,q,1),np.inf))
def Afun(V,ang):
    """A for the point P0 at the angle ang; closed formula"""
    c,s=np.cos(ang),np.sin(ang); R=np.array([[c,s],[-s,c]]); W=(R@V.T).T; r0=rho(V,ang); a=np.arctan2(W[:,1],W[:,0]); up_=W[(a>1e-9)&(a<np.pi-1e-9)]; up_=up_[np.argsort(np.arctan2(up_[:,1],up_[:,0]))]
    X,Y=up_[:,0],up_[:,1]; t=r0*np.log(Y[0]/(2*r0))+r0*np.log(Y[-1]/(2*r0))
    if len(up_)>1:
        cr=X[:-1]*Y[1:]-X[1:]*Y[:-1]; d=Y[1:]-Y[:-1]; L=np.where(np.abs(d)>1e-7,(np.log(Y[1:])-np.log(Y[:-1]))/np.where(np.abs(d)>1e-7,d,1),2/(Y[1:]+Y[:-1])); t+=np.sum(cr*L)
    # slopes of the two edges at P0
    p=np.array([r0,0.]); s1=up_[0]-p; s2=p+up_[-1]; sl=[s1[0]/s1[1], s2[0]/s2[1]]        # X-a Y=r0  -> a=(X-r0)/Y for the next vertex; previous vertex is -W[-1]
    return r0,t,sl
def admissible(V):
    d=np.hypot(*V.T)
    if d.max()>M0+1e-9: return False
    for v,dd in zip(V,d):
        if dd>1 and rho(V,np.arctan2(v[1],v[0])+np.pi/2)<m_of(min(dd,M0-1e-9))-1e-9: return False
    return True
def make(P): V=hull(P); return V*(2*np.pi/per(V))
gl=9; gu=9; cnt=0; best=None
def gaps(V,ang):
    r0,t,sl=Afun(V,ang); lo,hi=min(sl),max(sl); a=0. if lo<=0<=hi else min(abs(lo),abs(hi)); 
    if r0<.577: return 9,9,r0,t,a
    return t-ell(r0),up(r0,max(abs(lo),abs(hi)))-t,r0,t,a
import time
t0=time.time(); res={}
while time.time()-t0<float(sys.argv[2] if len(sys.argv)>2 else 60):
    K=rng.integers(2,6); a=rng.uniform(0,np.pi,K); P=np.c_[np.cos(a),np.sin(a)]*rng.uniform(.6,1.25,K)[:,None]
    try: V=make(P)
    except Exception: continue
    if not admissible(V): continue
    ang=np.arctan2(*V[rng.integers(len(V))][::-1]) if rng.random()<.7 else rng.uniform(0,np.pi)
    g=gaps(V,ang); cnt+=1
    # hill climbing on the lower gap or the upper gap
    which=rng.integers(2); st=.08; Pc=V[:len(V)//2]; cur=g[which]
    for it in range(160):
        Pn=Pc+rng.normal(size=Pc.shape)*st; angn=ang+rng.normal()*st*(rng.random()<.5)
        try: Vn=make(Pn)
        except Exception: continue
        if not admissible(Vn): continue
        gn=gaps(Vn,angn)[which]
        if gn<cur: cur=gn; Pc=Vn[:len(Vn)//2]; ang=angn; V=Vn
        else: st*=.985
    g=gaps(V,ang); key=(int(which),round(g[2]*20)/20)
    if key not in res or cur<res[key][0]: res[key]=(cur,g[2],g[3],g[4],V[:len(V)//2])
print('polygons',cnt)
for k in sorted(res): print('lower gap' if k[0]==0 else 'upper gap',f'rho0={res[k][1]:.3f} gap={res[k][0]:.4f} A={res[k][2]:.4f}',' '.join(f'({p[0]:.2f},{p[1]:.2f})' for p in res[k][4]))
