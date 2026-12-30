# Curated by Paata Ivanisvili
# Sanity checks for the blind reconstruction N121, Part 1 (d = 3; no proof). Own program.
import numpy as np
from scipy.spatial import ConvexHull, Delaunay
from scipy.optimize import linprog
rng=np.random.default_rng(1)
def simplex(m,N): return rng.dirichlet(np.ones(m+1),N)
def ratio(T,k): return k/(k+1)*(T**(k+1)).mean()/(T**k).mean()
q=lambda w:(1-(w**2).sum(1))/2
print("bounds of Cor. 3 and the family T_c, d = 3")
low={}
for m in (1,2):
    w=simplex(m,400000); k=3-m; r=[(ratio(np.minimum(np.sqrt(q(w)),w.min(1)/c if c>0 else 9),k),c) for c in np.linspace(0,2,81)]; low[m]=max(r)
    print(" m=%d: (b) %.4f, T_0 %.4f, best T_c %.4f (c=%.3f), (c) %.4f; E q_m = %.4f, m/(2(m+2)) = %.4f"%(m,k/(k+1)*np.sqrt(m/(2*(m+2))),r[0][0],*low[m],k/(k+1)*np.sqrt(m/(2*(m+1))),q(w).mean(),m/(2*(m+2))))
def h_num(m,k,G=60):    # sup over concave T <= sqrt(q) on a grid (m = 1 only): successive linearisation
    x=np.linspace(0,1,2*G+1); T=np.sqrt(x*(1-x)); f=lambda T: k/(k+1)*np.trapezoid(T**(k+1),x)/np.trapezoid(T**k,x); n=len(x); A=np.zeros((n-2,n)); 
    for i in range(n-2): A[i,i]=1; A[i,i+1]=-2; A[i,i+2]=1
    best=f(T); cur=T
    for it in range(200):
        g=(k+1)*cur**k-best*(k+1)/k*k*cur**(k-1); s=linprog(-g,A_ub=A,b_ub=np.zeros(n-2),bounds=[(0,b) for b in np.sqrt(x*(1-x))],method='highs').x; v=[(f(cur+t*(s-cur)),t) for t in (1,.5,.25,.1,.03,.01)]; b,t=max(v)
        if b<best+1e-9: break
        best=b; cur=cur+t*(s-cur)
    return best
h1=h_num(1,2); print(" h_{1,3} on a grid: %.4f, so c_3 = %.4f"%(h1,2*h1))
def cent(P):
    D=Delaunay(P[ConvexHull(P).vertices]); X=D.points[D.simplices]; V=np.abs(np.linalg.det(X[:,1:]-X[:,:1])); return (X.mean(1)*V[:,None]).sum(0)/V.sum()
ub=max(h1,.5*np.sqrt(1/3)); best=0
for tr in range(6000):        # Theorem 1: three contact points in the plane z = 0 (0 in their hull), further points in the unit ball
    while True:
        a=rng.uniform(0,2*np.pi,3); p=np.c_[np.cos(a),np.sin(a),0*a]; b=np.sort(a); 
        if max(b[1]-b[0],b[2]-b[1],2*np.pi-b[2]+b[0])<=np.pi: break
    N=rng.integers(1,60); mode=rng.integers(3); z=rng.normal(size=(N,3)); z/=np.linalg.norm(z,axis=1)[:,None]; z[:,2]=abs(z[:,2])
    if mode==1: z=z[z[:,2]>=rng.uniform(0,.9)]; 
    if mode==2: z=z*rng.random((N,1))**.3
    if len(z)==0: z=np.array([[0,0,1.]])
    P=np.r_[p,z]; g=cent(P); D=np.sqrt(((P[:,None]-P[None])**2).sum(2).max()); best=max(best,g[2]/D)
print("Theorem 1, d = 3: largest <g,v>/diam in 6000 random polytopes %.4f; upper bound for h*_3: max(h_{1,3}, bound (c) for m = 2) = %.4f"%(best,ub))
# Theorem 2, d = 3, m = 2: K over the regular triangle with T_c; diameter and centroid
s3=np.sqrt(3); tri=np.array([[0,1/s3],[.5,-.5/s3],[-.5,-.5/s3]]); G=60; W=np.array([(i,j,G-i-j) for i in range(G+1) for j in range(G+1-i)])/G; c=low[2][1]
T=np.minimum(np.sqrt(np.maximum(q(W),0)),W.min(1)/c if c>0 else 9); P=np.r_[np.c_[W @ tri,0*T],np.c_[W @ tri,T]]; i=rng.integers(0,len(P),(2000000,2)); print("Theorem 2, d = 3, m = 2: <g,v> = %.4f (quotient of T_c %.4f), diam = %.6f, circumradius %.6f"%(cent(P)[2],low[2][0],max(np.linalg.norm(P[i[:,0]]-P[i[:,1]],axis=1).max(),1.0*np.linalg.norm(tri[0]-tri[1])),np.linalg.norm(P,axis=1).max()))
