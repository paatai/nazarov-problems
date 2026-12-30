# Curated by Paata Ivanisvili. Follow-up of check31.py: exact facet integrals and the N=2 outlier for beta.
import numpy as np
from scipy.spatial import ConvexHull
exec(open('check31.py').read().split("for N in (2,3,4,5,7):")[0])
def body(N,rng):
    P0=rng.normal(size=(6,3)); P0[:,2]*=0.7; pts=[]
    for k in range(N):
        c,s=np.cos(2*np.pi*k/N),np.sin(2*np.pi*k/N); pts.append(P0 @ np.array([[c,-s,0],[s,c,0],[0,0,1]]).T)
    pts=np.vstack(pts); H=ConvexHull(pts); pts=pts[H.vertices]; return pts,ConvexHull(pts)
rng=np.random.default_rng(1)
g,w=np.polynomial.legendre.leggauss(24); g=(g+1)/2; w=w/2
for N in (2,3,4,5,7):
    pts,H=body(N,rng); rhs=0; worst=(0,None)
    for s,eq in zip(H.simplices,H.equations):
        a,b,c=pts[s]; n=eq[:3]; A=0.5*np.linalg.norm(np.cross(b-a,c-a)); rn=np.hypot(n[0],n[1])
        for i,gi in enumerate(g):      # Duffy transform, 24x24 Gauss
            X=a+gi*(b-a)[None,:]+(gi*g)[:,None]*(c-b)[None,:]; r=np.hypot(X[:,0],X[:,1])
            f=rn-(X[:,0]*n[0]+X[:,1]*n[1])/r; rhs+=2*A*w[i]*gi*np.dot(w,f)
            if rn>1e-6:
                be=np.arccos(np.clip((X[:,0]*n[0]+X[:,1]*n[1])/(r*rn),-1,1)); k=be.argmax()
                if be[k]>worst[0]: worst=(be[k],(X[k],n,r[k],rn))
    th=np.linspace(0,2*np.pi,4001)[:-1]; IP=IA=0
    for t in th:
        u=np.array([np.cos(t),np.sin(t),0.]); v=np.array([-u[1],u[0],0.])
        IP+=area2(np.c_[pts @ v,pts[:,2]]); IA+=section_area(H,pts,u)
    h=2*np.pi/len(th); IP*=h; IA*=h
    print(N,"lhs %.6f rhs %.6f  beta_max %.4f (pi/N %.4f) at r=%.2e rn=%.2e"%(0.5*(IP-IA),rhs,worst[0],np.pi/N,worst[1][2],worst[1][3]))
