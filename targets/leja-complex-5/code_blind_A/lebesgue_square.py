"""Floating-point illustration for blind_reconstruction_A.md (not used in the proofs).
Leja sequences (tau=1) on the boundary of the square [-1,1]^2, grid of 32000 points: Lambda_n on the grid, max_k log(||w_n||/|w_n'(x_k)|), and the case n=2."""
import numpy as np
from check_inequalities import square, leja
Z=square(8000)
for i0,name in ((4000,"midpoint of a side"),(0,"corner"),(1234,"generic point")):
    X=leja(Z,801,i0)
    for n in (2,3,10,50,100,200,400,800):
        x=X[:n]; D=np.log(np.maximum(abs(x[:,None]-x[None,:]),1e-300)); np.fill_diagonal(D,0); dw=D.sum(1); lam=0.; mx=-1e9
        for c in range(0,len(Z),2000):
            A=abs(Z[c:c+2000,None]-x[None,:]); hit=A<1e-13; L=np.log(np.where(hit,1.,A)); S=L.sum(1); T=np.exp(S[:,None]-L-dw[None,:]); T=np.where(hit.any(1)[:,None],hit*1.,T); lam=max(lam,T.sum(1).max()); mx=max(mx,np.where(hit.any(1),-1e9,S).max())
        print(f"start: {name:20s} n={n:4d}  Lambda_n={lam:9.2f}  Lambda_n/n={lam/n:6.3f}  max_k log(||w_n||/|w_n'(x_k)|)={mx-dw.min():6.2f}")
