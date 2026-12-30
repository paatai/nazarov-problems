# Curated by Paata Ivanisvili
# For symmetric polytopes P in R^3: q_i = cone-volume measure of P, m_i = law of a vertex of the random triangle for S_P; TV = sum of (m_i-q_i)^+
import numpy as np, itertools
from scipy.spatial import HalfspaceIntersection, ConvexHull
rng=np.random.default_rng(8)
def data(x,h):
    A=np.concatenate([np.hstack([x,-h[:,None]]),np.hstack([-x,-h[:,None]])])
    V=HalfspaceIntersection(A,np.zeros(3)).intersections
    n=len(h); w=np.zeros(n)
    hull=ConvexHull(V)
    for tri,eq in zip(hull.simplices,hull.equations):
        a=0.5*np.linalg.norm(np.cross(V[tri[1]]-V[tri[0]],V[tri[2]]-V[tri[0]])); d=np.abs(x @ eq[:3]); i=np.argmax(d)
        if d[i]>1-1e-6: w[i]+=a/2      # each facet counted for +-x_i
    vol=hull.volume; q=2*w*h/(3*vol)
    det=np.zeros((n,n,n))
    for i,j,l in itertools.combinations(range(n),3):
        v=abs(np.linalg.det(x[[i,j,l]])); 
        for p in itertools.permutations((i,j,l)): det[p]=v
    P=det*w[:,None,None]*w[None,:,None]*w[None,None,:]; m=P.sum((1,2))/P.sum()
    return q,m,w,vol
def sphere(n): v=rng.normal(size=(n,3)); return v/np.linalg.norm(v,axis=1,keepdims=True)
best=[]
for n in (4,5,6,7,8,10):
    b=(0,)
    for _ in range(3000):
        x=sphere(n); h=np.exp(rng.normal(size=n)*rng.uniform(0,.5))
        try: q,m,w,vol=data(x,h)
        except Exception: continue
        if abs(q.sum()-1)>1e-6: continue
        tv=np.maximum(m-q,0).sum()
        if tv>b[0]: b=(tv,q,m,x,h)
    print(n,'largest TV %.4f'%b[0],'q',np.round(b[1],3),'m',np.round(b[2],3)); best.append(b)
# octahedron-like and other special ones
s=1/np.sqrt(3); X=np.array([[s,s,s],[s,s,-s],[s,-s,s],[s,-s,-s]]); print('octahedron',data(X,np.ones(4))[:2])
for t in (0.6,0.7,0.8,0.9,1.0,1.1,1.2,1.4,1.6):
    x=np.concatenate([X,np.eye(3)]); h=np.concatenate([np.ones(4),np.full(3,t*1.0)])
    q,m,_,_=data(x,h); print('truncated octahedron/cube t %.1f: mass of cube facets q %.4f m %.4f'%(t,q[4:].sum(),m[4:].sum()))
