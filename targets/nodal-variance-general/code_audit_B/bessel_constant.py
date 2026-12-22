"""Bessel constants (Section 10, Lemma 12.1 of [I]): the largest eigenvalue of the matrix K(q_p-q_p') for points with mutual distances >= 1 in a square
of side R (it is a lower bound for B(R), and by duality B(R) is the supremum of such eigenvalues over the choices of the points q_p).
Bounded density (unit disc): bounded.  Plane wave (unit circle, density 1 and density 1+cos 2 theta): grows like R."""
import numpy as np
from scipy.special import j0,j1,jv
rng=np.random.default_rng(1)
for R in (10,20,40,60):
    g=np.arange(0,R+.1,1.); P=np.array([(a,b) for a in g for b in g]); Q=P+rng.uniform(-.5,.5,P.shape)*0
    D=P[:,None]-P[None]; r=np.hypot(D[...,0],D[...,1]); th=np.arctan2(D[...,1],D[...,0]); rr=np.where(r>0,r,1.)
    K1=np.where(r>0,2*j1(rr)/rr,1.); K2=j0(r); K3=j0(r)-jv(2,r)*np.cos(2*th)
    it=lambda K: np.linalg.eigvalsh(K)[-1] if len(K)<=1700 else __import__('scipy.sparse.linalg',fromlist=['eigsh']).eigsh(K,k=1)[0][0]
    e=[it(K) for K in (K1,K2,K3)]; print("R=%d  points %d  largest eigenvalue: disc density %.2f | circle %.2f (/R %.3f) | circle, density 1+cos2t %.2f (/R %.3f)"%(R,len(P),e[0],e[1],e[1]/R,e[2],e[2]/R),flush=True)
