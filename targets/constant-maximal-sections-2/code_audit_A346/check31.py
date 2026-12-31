# Curated by Paata Ivanisvili. Test of (3.1) of constructor_A4 on random C_N-symmetric polytopes in R^3 (E = xy-plane).
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(1)
def area2(p):  # area of convex hull of planar points
    return ConvexHull(p).volume
def section_area(hull,pts,u):
    # K ∩ u^perp: intersect all edges with the plane <x,u>=0
    d=pts@u; out=[]
    edges=set()
    for s in hull.simplices:
        for i in range(3):
            a,b=sorted((s[i],s[(i+1)%3])); edges.add((a,b))
    for a,b in edges:
        if d[a]*d[b]<0:
            t=d[a]/(d[a]-d[b]); out.append(pts[a]+t*(pts[b]-pts[a]))
    for i in np.where(np.abs(d)<1e-12)[0]: out.append(pts[i])
    q=np.array(out); v=np.array([-u[1],u[0],0.]); e=np.array([0,0,1.])
    return area2(np.c_[q@v,q@e])
for N in (2,3,4,5,7):
    P0=rng.normal(size=(6,3)); P0[:,2]*=0.7
    pts=[]
    for k in range(N):
        c,s=np.cos(2*np.pi*k/N),np.sin(2*np.pi*k/N); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); pts.append(P0@R.T)
    pts=np.vstack(pts); H=ConvexHull(pts); pts=pts[H.vertices]; H=ConvexHull(pts)
    # surface integrals: triangles, exact normals; int |nu_E|(1-cos beta) dH^2 by quadrature on triangles
    rhs=0; nuE=0; bmax=0
    for s,eq in zip(H.simplices,H.equations):
        a,b,c=pts[s]; n=eq[:3]; A=0.5*np.linalg.norm(np.cross(b-a,c-a)); m=40
        lam=[(i/m,j/m,1-i/m-j/m) for i in range(m+1) for j in range(m+1-i)]
        X=np.array([l[0]*a+l[1]*b+l[2]*c for l in lam]); r=np.hypot(X[:,0],X[:,1]); rn=np.hypot(n[0],n[1])
        dot=(X[:,0]*n[0]+X[:,1]*n[1])/np.where(r>0,r,1)
        w=np.ones(len(lam)); val=np.average(rn-dot,weights=w)
        rhs+=A*val; nuE+=A*rn
        if rn>1e-9: bmax=max(bmax,np.arccos(np.clip(dot/rn,-1,1)).max())
    th=np.linspace(0,2*np.pi,721)[:-1]; PI=[];AI=[]
    for t in th:
        u=np.array([np.cos(t),np.sin(t),0.]); v=np.array([-u[1],u[0],0.])
        PI.append(area2(np.c_[pts@v,pts[:,2]])); AI.append(section_area(H,pts,u))
    IP=np.mean(PI)*2*np.pi; IA=np.mean(AI)*2*np.pi
    print(N,"lhs %.5f rhs %.5f | (1/2)IP %.5f = int|nuE| %.5f | IA/IP %.4f >= cos(pi/N) %.4f | beta max %.4f <= %.4f"%(0.5*(IP-IA),rhs,0.5*IP,nuE,IA/IP,np.cos(np.pi/N),bmax,np.pi/N))
