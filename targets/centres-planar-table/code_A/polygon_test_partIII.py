# Curated by Paata Ivanisvili
"""Independent numerical test of Theorem III (no part of the proof): maximize |b-s|/D over polygons with n fixed normals
theta_i=2 pi i/n (edge lengths x_i>=0), many random starts, SLSQP with the constraints |P_i-P_j|<=1 (D<=1)."""
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
def setup(n):
    th=2*np.pi*(np.arange(n)+.5)/n; U=np.stack([np.sin(th),np.cos(th)],1); T=np.stack([np.cos(th),-np.sin(th)],1)   # travel direction (clockwise)
    return th,U,T
def geom(x,T):
    P=np.vstack([[0,0],np.cumsum(x[:,None]*T,0)])[:-1]           # P_i start of edge i
    return P
def obj(x,T,n):                                                  # e=(0,1): (b_y-s_y)
    P=geom(x,T); Q=P+x[:,None]*T; L=x.sum(); by=((P[:,1]+Q[:,1])/2*x).sum()/L
    sy=P[:,1].mean()                                             # exterior angles are all 2 pi/n: Steiner point=mean of the vertices
    return by-sy
def solve(args):
    n,seed=args; rng=np.random.default_rng(seed); th,U,T=setup(n)
    x0=rng.gamma(.4+rng.random(),1,n)
    x0+= -U @ np.linalg.lstsq(U.T @ U,U.T @ x0,rcond=None)[0]; x0=np.maximum(x0,0)
    P=geom(x0,T); x0/=np.linalg.norm(P[:,None]-P[None],axis=2).max()
    iu=np.triu_indices(n,1)
    def cons(x): P=geom(x,T); return 1-((P[iu[0]]-P[iu[1]])**2).sum(1)
    def jac(x):
        P=geom(x,T); d=P[iu[1]]-P[iu[0]]; A=np.zeros((len(iu[0]),n))
        for r,(i,j) in enumerate(zip(*iu)): A[r,i:j]=-2*(T[i:j] @ d[r])
        return A
    r=minimize(lambda x:-100*obj(x,T,n),x0,method='SLSQP',bounds=[(0,1)]*n,constraints=[{'type':'ineq','fun':cons,'jac':jac},{'type':'eq','fun':lambda x:T.T @ x,'jac':lambda x:T.T}],options=dict(maxiter=400,ftol=1e-10))
    x=np.maximum(r.x,0); P=geom(x,T); D=np.linalg.norm(P[:,None]-P[None],axis=2).max()
    return obj(x,T,n)/D if np.linalg.norm(T.T @ x)<1e-7 else 0
if __name__=="__main__":
    for n in (16,24,32):
        with Pool(8) as p: v=sorted(p.map(solve,[(n,s) for s in range(48)]),reverse=True)
        print('n=%d'%n,'best values of |b-s|/D:',[round(float(t),6) for t in v[:6]],' C_5=0.04057788')
