# Curated by Paata Ivanisvili
# Own test of Lemma 5.3: rank 3m of the values and gradients of spherical harmonics of degree n at m points y_i (y_i != +-y_j).
# Basis of H_n (complex): x -> (a(z_j).x)^n, z_j = r exp(2 pi i j/(2n+1)); normalised rows by the exact covariance P_n.
import numpy as np
from numpy.polynomial import legendre as L
from scipy.optimize import minimize
def cov(Y,n):                                          # covariance of (f, grad f in an orthonormal frame, scaled) from the zonal kernel P_n(x.y)
    c=np.zeros(n+1); c[n]=1; P=lambda t:L.legval(t,c); D=lambda t:L.legval(t,L.legder(c)); D2=lambda t:L.legval(t,L.legder(c,2))
    s=np.sqrt(2/(n*(n+1))); F=[]
    for y in Y:
        u=np.linalg.svd(y[None])[2][1:]; F.append(u)
    m=len(Y); K=np.zeros((3*m,3*m))
    for i in range(m):
        for j in range(m):
            t=np.clip(Y[i] @ Y[j],-1,1); A=np.zeros((3,3)); A[0,0]=P(t)
            A[0,1:]=s*D(t)*(F[j] @ Y[i]); A[1:,0]=s*D(t)*(F[i] @ Y[j]); A[1:,1:]=s*s*(D2(t)*np.outer(F[i] @ Y[j],F[j] @ Y[i])+D(t)*F[i] @ F[j].T)
            K[3*i:3*i+3,3*j:3*j+3]=A
    return K
def lam(v,n,m,sep):
    Y=v.reshape(m,3); Y=Y/np.linalg.norm(Y,axis=1)[:,None]; g=np.abs(Y @ Y.T-np.eye(m)).max(); pen=max(0,g-np.cos(sep))
    return np.linalg.eigvalsh(cov(Y,n))[0]+50*pen
rng=np.random.default_rng(0)
import sys
for n in map(int,sys.argv[1:] or (6,7,8,9,10,11,13)):
    best=9
    for trial in range(25 if n<10 else 14):
        r=minimize(lam,rng.normal(size=12),args=(n,4,.5),method='Nelder-Mead',options=dict(maxiter=1500,fatol=1e-12,xatol=1e-7)); best=min(best,r.fun)
    circ=[np.linalg.eigvalsh(cov(np.array([[np.cos(a),np.sin(a),0] for a in np.arange(4)*np.pi/4]),n))[0],np.linalg.eigvalsh(cov(np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,1]/np.sqrt(3)]),n))[0]]
    print('n = %2d: smallest eigenvalue, 4 points at distance >= 0.5 (minimised): %.2e; four on a great circle: %.2e; axes and diagonal: %.2e'%(n,best,*circ),flush=True)
