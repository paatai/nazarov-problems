# Monte Carlo iteration of Pi^2 on the generating measure N (law of (v1 x v2) x (v3 x v4), weight = length), started near a prism C x [-1,1].
# Prints the deviation F = inf over shears of int min(|v3|, H(v')) dN (normalized by the mass), and P(K)=|Pi K|/|K|^2 estimates.  Evidence only.
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(4); M=400000
def start(ang,p,tilt):
    n=len(ang); b=rng.random(M)<0.5; i=rng.choice(n,M,p=np.array(p)/sum(p)); v=np.zeros((M,3)); v[:,0]=np.cos(ang)[i]; v[:,1]=np.sin(ang)[i]; v[:,2]=tilt*rng.normal(size=M)
    e=np.zeros((M,3)); e[:,2]=1; e[:,:2]=tilt*rng.normal(size=(M,2)); return np.where(b[:,None],v,e)          # equal total length in base and axis
def dev(v,U,p):
    H=lambda q: sum(pi*np.abs(q[:,0]*u[1]-q[:,1]*u[0]) for pi,u in zip(p,U)); w=v[rng.integers(0,M,60000)]
    f=lambda x: np.minimum(np.abs(w[:,2]-w[:,:2]@x[:2]),H(w[:,:2]-np.outer(w[:,2],x[2:]))).mean(); r=minimize(f,np.zeros(4),method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-7,fatol=1e-9)); return r.fun
def step(v):
    a=[v[rng.integers(0,M,4*M)] for _ in range(4)]; T=np.cross(np.cross(a[0],a[1]),np.cross(a[2],a[3])); L=np.linalg.norm(T,axis=1); k=rng.choice(len(L),M,p=L/L.sum()); x=T[k]/L[k][:,None]; return x*np.sign(x[:,2:3]+1e-300)
def whiten(v,g):                                             # keep base and axis masses balanced by a diagonal map (GL(3) invariance)
    s=np.abs(v[:,2])>0.7; r=s.mean()/(1-s.mean()); w=v*np.array([1,1,1/r]); L=np.linalg.norm(w,axis=1); k=rng.choice(M,M,p=L/L.sum()); return w[k]/L[k][:,None]
def PK(v):
    a=[v[rng.integers(0,M,M)] for _ in range(4)]; d=np.abs(np.einsum('ij,ij->i',a[0],np.cross(a[1],a[2]))).mean()*4/3
    b=[v[rng.integers(0,M,M)] for _ in range(6)]; n=[np.cross(b[2*i],b[2*i+1]) for i in range(3)]; return 8*np.abs(np.einsum('ij,ij->i',n[0],np.cross(n[1],n[2]))).mean()*4/3/d**2
for name,ang,p in (('hexagonal base',np.arange(3)*np.pi/3,[1,1,1]),('square base',np.arange(2)*np.pi/2,[1,1])):
    U=np.stack([np.cos(ang),np.sin(ang)],1); p=np.array(p)/sum(p); v=start(ang,p,1e-3); out=[]
    for k in range(9): out.append((dev(v,U,p),PK(v))); v=whiten(step(v),None)
    F=np.array([o[0] for o in out]); print(name,'F:',np.array2string(F,precision=5)); print('   growth per step of Pi^2:',np.round(F[1:]/F[:-1],3)); print('   P(K):',np.round([o[1] for o in out],3))
