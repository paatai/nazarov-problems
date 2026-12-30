# Curated by Paata Ivanisvili
# Q_k(r)-J_k(r) = O(n^-2): Laplace integrals by the trapezoidal rule (exact up to rounding for periodic analytic integrands)
import numpy as np
from math import lgamma,exp
M=4096; psi=2*np.pi*np.arange(M)/M
def J(k,r): return np.mean(np.exp(1j*r*np.cos(psi))*np.exp(1j*k*psi))*(-1j)**k
def Q(n,k,r):
    t=r/(n+.5); w=exp(0.5*(lgamma(n-k+1)+lgamma(n+k+1))-lgamma(n+1))
    return w*np.mean((np.cos(t)+1j*np.sin(t)*np.cos(psi))**n*np.exp(1j*k*psi))*(-1j)**k
# normalisation: sum_k Q_k(r)^2 = 1 and addition theorem at two points
n=60; r1,r2,d=3.1,5.7,0.8
s=sum((1 if k==0 else 2*np.cos(k*d))*Q(n,k,r1).real*Q(n,k,r2).real for k in range(n+1))
a,b=r1/(n+.5),r2/(n+.5); cg=np.cos(a)*np.cos(b)+np.sin(a)*np.sin(b)*np.cos(d)
P=np.polynomial.legendre.Legendre.basis(n)(cg); print('addition theorem defect',abs(s-P),' max imag',max(abs(Q(n,k,r1).imag) for k in range(10)))
for k in (0,1,2,3,5,8):
    print(k,[ '%.3e'%(n*n*max(abs(Q(n,k,r)-J(k,r)) for r in np.linspace(0,10,41))) for n in (50,100,200,400,800)])
s=sum((1 if k==0 else 2*np.cos(k*d))*Q(n,k,r1).real*Q(n,k,r2).real for k in range(26))
print('addition theorem defect with k<=25:',abs(s-P))
