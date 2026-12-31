# Curated by Paata Ivanisvili
# Numerical test of Lemma 28 and of the remark W in ERRATA.md (d = 4, five contact points that are all necessary):
# the four points Phi(p_j) with 0 in their convex hull lie inside the unit ball.  Second part: a small thin cone with 0 near the apex has |g|/diam near 4/5.
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(5); n=0; worst=0; mx=0; gain=9; diam=0; touch=0
while n<4000:
    P=rng.normal(size=(5,4)); P/=np.linalg.norm(P,axis=1)[:,None]
    r=linprog(np.zeros(5),A_eq=np.vstack([P.T,np.ones(5)]),b_eq=[0,0,0,0,1],bounds=[(0,None)]*5)
    if r.status!=0: continue
    if min(r.x)<1e-3: continue            # five points are necessary (0 in the interior of the simplex)
    v=rng.normal(size=4); v/=np.linalg.norm(v)
    # largest a with -a v in conv P
    r=linprog(np.r_[np.zeros(5),-1],A_eq=np.vstack([np.c_[P.T,v],np.r_[np.ones(5),0]]),b_eq=[0,0,0,0,1],bounds=[(0,None)]*6); a=r.x[5]; mu=r.x[:5]
    Phi=lambda x:(1+a)**-.5*(x-(x @ v)[...,None]*v)+(((x @ v)+a)/(1+a))[...,None]*v
    J=mu>1e-9; Q=Phi(P[J]); assert J.sum()<=4 and np.linalg.norm(mu[J] @ Q)<1e-7
    mx=max(mx,np.linalg.norm(Q,axis=1).max()); touch+=(np.linalg.norm(Q,axis=1)>1-1e-9).any()
    X=rng.normal(size=(50,4)); X/=np.linalg.norm(X,axis=1)[:,None]; X*=rng.random((50,1))**.25; Y=Phi(X); s=X @ v
    worst=max(worst,abs(1-(Y**2).sum(1)-((1-(X**2).sum(1))/(1+a)+a*(1-s)**2/(1+a)**2)).max())
    # groups: mean of |p-q|^2 for points inside of the ball
    n+=1; diam=max(diam,max(np.linalg.norm(Q[i]-Q[j])*np.sqrt(1+a)-np.linalg.norm(P[J][i]-P[J][j]) for i in range(len(Q)) for j in range(len(Q))))
print('sets',n,'largest |Phi(p_j)|',mx,'sets with an image on the sphere',touch,'identity error',worst,'(1+a)^(1/2)|p_i-p_j| of images minus originals, max',diam)



from scipy.spatial import Delaunay
def cen(P):
    t=Delaunay(P); S=P[t.simplices]; v=np.abs(np.linalg.det(S[:,1:]-S[:,:1])); return (S.mean(1)*v[:,None]).sum(0)/v.sum()
B=np.array([[x,y,z] for x in (-1,1) for y in (-1,1) for z in (-1,1)])*.01
P=np.vstack([[-.001,0,0,0],np.c_[np.full(8,.5),B]]); g=cen(P); D=max(np.linalg.norm(p-q) for p in P for q in P); print('in the unit ball:',np.linalg.norm(P,axis=1).max()<1,' |g|/diam',np.linalg.norm(g)/D,' c4/2 =',0.689641/2)
