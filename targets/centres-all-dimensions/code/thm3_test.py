# Curated by Paata Ivanisvili
"""Numerical test of Theorem 3 for d=3 (no part of the proof): random polytopes, incentre by linear programming, s by 40000 directions, circumradius and diameter of the vertex set."""
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog, minimize
rng=np.random.default_rng(5)
U=rng.normal(size=(20000,3)); U/=np.linalg.norm(U,axis=1)[:,None]; U=np.vstack([U,-U])
def inc(P):
    H=ConvexHull(P).equations; A=np.hstack([H[:,:3],np.ones((len(H),1))]); r=linprog([0,0,0,-1],A_ub=A,b_ub=-H[:,3],bounds=[(None,None)]*3+[(0,None)],method='highs'); return r.x[:3],r.x[3]
def circ(P):
    c=P.mean(0)
    for k in range(1,800):
        j=np.argmax(((P-c)**2).sum(1)); c=c+(P[j]-c)/(k+1)
    return np.sqrt(((P-c)**2).sum(1).max())
bestR=bestD=0
for tr in range(400):
    kind=tr%3; t=10**rng.uniform(-2.5,0)
    if kind==0: P=rng.normal(size=(rng.integers(4,12),3))*np.array([1,1,t])
    else:
        al=(.81 if kind==1 else np.pi/6)*rng.uniform(.8,1.1); a=np.linspace(-al,al,9)
        x0=np.array([-1.,0,0]) if kind==1 else np.zeros(3)
        cap=np.c_[np.cos(a),np.sin(a),np.zeros(9)]; h=t*rng.uniform(0,1,size=9)
        P=np.vstack([x0,x0+[t,0,t],x0+[t,0,-t],cap+np.c_[0*a,0*a,h],cap-np.c_[0*a,0*a,h*rng.uniform(0,1)]])+rng.normal(size=(21,3))*t*rng.choice([0,.1])
    i,r=inc(P); s=P[np.argmax(U @ P.T,axis=1)].mean(0); q=np.linalg.norm(s-i)
    D=max(np.linalg.norm(p-P,axis=1).max() for p in P); bestR=max(bestR,q/circ(P)); bestD=max(bestD,q/D)
print('largest |s-i|/R = %.4f (bound 1.1153), largest |s-i|/D = %.4f (bound 0.5922)'%(bestR,bestD))
