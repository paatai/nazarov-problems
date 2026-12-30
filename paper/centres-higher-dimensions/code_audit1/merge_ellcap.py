# Curated by Paata Ivanisvili
# Remark 6.13: the convex hull of the diameter [-e_1,e_1] and of the cap {x in S^2 : y >= 0, x^2/a^2 + z^2/c^2 <= 1}; |b-o|/mean width for a dense set of points. Evidence only.
import numpy as np, itertools
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
def q(P):
    H=ConvexHull(P); N=H.equations[:,:3]; T=H.simplices; X=P[T]; ar=np.linalg.norm(np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]),axis=1)/2; b=(ar[:,None]*X.mean(1)).sum(0)/ar.sum(); w=0
    for k in range(3): # neighbour opposite to vertex k shares the other two vertices
        nb=H.neighbors[:,k]; i,j=T[:,(k+1)%3],T[:,(k+2)%3]; w+=(np.linalg.norm(P[i]-P[j],axis=1)*np.arccos(np.clip((N*N[nb]).sum(1),-1,1))).sum()/2
    return np.linalg.norm(b)/(w/(4*np.pi))
def body(a,c,n):
    th=np.linspace(0,2*np.pi,6*n,endpoint=False); R=[np.zeros((1,2))]+[np.column_stack([a*r*np.cos(th[::max(1,int(1/r)) if r<1 else 1]),c*r*np.sin(th[::max(1,int(1/r)) if r<1 else 1])]) for r in np.linspace(0,1,n+1)[1:]]
    R=np.vstack(R); y=np.sqrt(np.maximum(0,1-(R**2).sum(1))); return np.vstack([[1,0,0],[-1,0,0],np.column_stack([R[:,0],y,R[:,1]])])
f=lambda p,n=10:-q(body(np.clip(p[0],.02,.999),np.clip(p[1],.02,.999),n))
best=min((minimize(f,x0,method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-6,maxiter=90)) for x0 in ([.2,.4],[.4,.6],[.6,.4],[.3,.8],[.8,.3])),key=lambda r:r.fun)
print('a, c =',np.round(best.x,4),' quotient:',[round(-f(best.x,n),5) for n in (10,20,40)])
