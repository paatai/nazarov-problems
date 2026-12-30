# Curated by Paata Ivanisvili
# Test of Theorem 1.1 and Remark 2.2 (evidence only): random convex polytopes in R^3 with a rotation of order N about the z-axis.
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(1)
def body(N,m):
    P=rng.normal(size=(m,3))*np.array([1,1,.6]); a=2*np.pi*np.arange(N)/N
    return np.concatenate([np.stack([P[:,0]*np.cos(t)-P[:,1]*np.sin(t),P[:,0]*np.sin(t)+P[:,1]*np.cos(t),P[:,2]],1) for t in a])
def section(V,H,u):
    s=V @ u; pts=[]
    for f in H.simplices:
        for i,j in ((0,1),(1,2),(0,2)):
            p,q=f[i],f[j]
            if s[p]*s[q]<0: t=s[p]/(s[p]-s[q]); pts.append(V[p]+t*(V[q]-V[p]))
    return np.array(pts)
for N in range(2,9):
    worst=9
    for k in range(60):
        V=body(N,rng.integers(2,5)); H=ConvexHull(V)
        for b in rng.uniform(0,np.pi,12):
            u=np.array([np.cos(b),np.sin(b),0]); v=np.array([-np.sin(b),np.cos(b),0]); pr=lambda X:np.stack([X @ v,X[:,2]],1)
            worst=min(worst,ConvexHull(pr(section(V,H,u))).volume/ConvexHull(pr(V)).volume)
    c=np.cos(np.pi/N); x=np.pi/(2*N); v=np.array([np.cos(x),np.sin(x)]); R=np.array([[np.cos(2*np.pi*i/N),np.sin(2*np.pi*i/N)] for i in range(N)])
    # prism over the regular N-gon, angle pi/(2N) between v and a vertex
    h=(R @ v).max()+(-R @ v).max(); r=0
    for w in (v,-v):
        r+=min(c/max(np.dot(np.array([np.cos((2*i+1)*np.pi/N),np.sin((2*i+1)*np.pi/N)]),w),1e-9) for i in range(N))
    print('N=%d: smallest section/projection %.4f, cos(pi/N) %.4f, 1-tan^2(pi/2N) %.4f, prism %.4f'%(N,worst,c,1-np.tan(x)**2,r/h))
