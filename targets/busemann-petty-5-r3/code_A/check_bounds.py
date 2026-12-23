# Curated by Paata Ivanisvili
# Test of (2.1) in constructor_A.md: S_K isotropic; quotient 1/2 int int |<u,v>| dS dS / (|K| int 1/h dS) <= (1+sqrt5)/4 = 0.80902, and min_u h A_K / |K| over the facet normals.
import numpy as np
from itertools import product
from scipy.spatial import HalfspaceIntersection, ConvexHull
def poly(N,c):
    H=np.concatenate([np.c_[N,-c],np.c_[-N,-c]]); V=HalfspaceIntersection(H,np.zeros(3)).intersections; return np.unique(np.round(V,10),axis=0)
def data(V):
    h=ConvexHull(V); P=V[h.simplices]; a=.5*np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1); return h.equations[:,:3],-h.equations[:,3],a,h.volume
def section(n,d,u,M=2000):
    a=np.array([1.,0,0]) if abs(u[0])<.7 else np.array([0,1.,0]); e1=np.cross(u,a); e1/=np.linalg.norm(e1); e2=np.cross(u,e1); t=(np.arange(M)+.5)*np.pi/M
    w=e1*np.cos(t)[:,None]+e2*np.sin(t)[:,None]; r=1/np.max(w@(n/d[:,None]).T,axis=1); return np.pi*np.mean(r*r)
def isotropic(V):
    for _ in range(200):
        n,d,a,v=data(V); Q=np.einsum('i,ij,ik->jk',a,n,n); Q=3*Q/np.trace(Q); w,U=np.linalg.eigh(Q)
        if abs(w-1).max()<1e-9: break
        V=V@(U@np.diag(w**.25)@U.T)
    return V/np.cbrt(data(V)[3])
f=(1+5**.5)/2; ico=np.array([[0,1,f],[0,-1,f],[1,f,0],[-1,f,0],[f,0,1],[-f,0,1]]); ico/=np.linalg.norm(ico,axis=1)[:,None]
B={'cube':np.array(list(product((1,-1),repeat=3)),float),'octahedron':np.r_[np.eye(3),-np.eye(3)],'icosahedron':np.r_[ico,-ico],'dodecahedron':poly(ico,np.ones(6)),
   'rhombic dodecahedron':poly(np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1.]])/2**.5,np.ones(6))}
i=np.arange(200)+.5; z=1-i/200; p=np.pi*(1+5**.5)*i; s=np.sqrt(1-z*z); ball=np.stack([s*np.cos(p),s*np.sin(p),z],1); far=ball[np.abs(ball@ico.T).max(1)<np.cos(np.radians(27))]
B['ball, 12 caps of 28 deg']=poly(np.r_[ico,far],np.r_[np.full(6,np.cos(np.radians(28))),np.full(len(far),.998)])
rng=np.random.default_rng(0)
for k in (4,5,6,7,9,12,20):
    N=rng.normal(size=(k,3)); N/=np.linalg.norm(N,axis=1)[:,None]; B['random, %d pairs of facets'%k]=poly(N,rng.uniform(.8,1,k))
for name,V in B.items():
    V=isotropic(V); n,d,a,v=data(V); q=.5*(a@np.abs(n@n.T)@a)/(v*(a@(1/d))); m=min(d[j]*section(n,d,n[j]) for j in range(0,len(n)))/v
    print('%-28s quotient %.5f   min h A/|K| over facet normals %.5f'%(name,q,m)); assert q<=(1+5**.5)/4+1e-6 and m<=q+1e-6
