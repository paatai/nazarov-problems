# Proposition 6, evidence only.  (a) average of the projections P_M^z over z = (2M+1)/(2n+1) I ;  (b) tau_k = ||P_{M'}^z e_k^o||^2 for k<=M  against M'/(n d).
import numpy as np
from math import factorial
def Jy(n):                                   # matrix of J_y in the basis |n,m>, m=-n..n
    m=np.arange(-n,n+1); c=np.sqrt(n*(n+1)-m[:-1]*(m[:-1]+1)); Jp=np.diag(c,-1); return (Jp-Jp.T)/(2j)
def wigner(n):                               # d(theta)=exp(-i theta J_y), real orthogonal
    w,V=np.linalg.eigh(Jy(n)); return lambda th:(V@np.diag(np.exp(-1j*th*w))@V.conj().T).real
for n in [40,120,300]:
    d=wigner(n); N=n+.5; worst=0; out=[]
    # (a): mean over z of |d^n_{m k}(theta)|^2 summed over |m|<=M equals (2M+1)/(2n+1) for every k
    th=np.arccos(np.polynomial.legendre.leggauss(60 if n<100 else 40)[0]) if n<=120 else None
    if th is not None:
        x,wt=np.polynomial.legendre.leggauss(2*n+2); acc=np.zeros((2*n+1,2*n+1))
        if n==40:
            for xi,wi in zip(x,wt): acc+=wi/2*d(np.arccos(xi))**2
            M=5; s=acc[n-M:n+M+1].sum(0); print(f'(a) n={n} M={M}: max deviation of the average from (2M+1)/(2n+1): {np.abs(s-(2*M+1)/(2*n+1)).max():.2e}')
    for M,Mp in [(1,1),(3,1),(1,3),(5,5),(10,4),(4,10)]:
        for D in [0.1,0.2,0.4,0.7,1.0]:
            if D<3*(M+Mp)/n: continue
            W=d(D)**2; tau=W[n-Mp:n+Mp+1][:,n-M:n+M+1].sum(0).max(); worst=max(worst,tau*n*D/Mp); out.append((M,Mp,D,round(tau*n*D/Mp,2)))
    print(f'(b) n={n}: max of tau_k n d/M\' over the tested (M,M\',d), d>=3(M+M\')/n: {worst:.3f}')
# without invariance: ||P_{M'}^z P_M^o||^2 (largest squared singular value of the block of the Wigner matrix)
for n,M,Mp,D in [(300,3,3,.5),(300,10,10,.5),(300,20,20,.5),(300,30,30,.5)]:
    B=wigner(n)(D)[n-Mp:n+Mp+1][:,n-M:n+M+1]; print(f'norm: n={n} M={M} M\'={Mp} d={D}: MM\'/(nd)={M*Mp/(n*D):.2f}  ||P\' P||^2={np.linalg.svd(B,compute_uv=False)[0]**2:.3f}   max tau_k={ (B**2).sum(0).max():.3f}')
