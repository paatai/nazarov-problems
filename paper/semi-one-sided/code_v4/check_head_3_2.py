# Test for Section 11.2 (head {N - floor((3/2)^j)}, |F| > 3/4). Evidence only; no proof uses it.
import numpy as np
from fractions import Fraction as Fr
from math import floor
rng=np.random.default_rng(55)
k=[floor(Fr(3,2)**j) for j in range(1,2001)]
print("p_i >= k_{i-3} for 6<=i<=2000:", all(k[i-1]-k[i-2]-1>=k[i-4] for i in range(6,2001)), "| p_4,p_5 =", k[3]-k[2]-1, k[4]-k[3]-1)
def psi(nu,m,Y,n):
    l=rng.dirichlet(np.ones(m))*nu; g=rng.dirichlet(np.ones(m))*(1-nu); a=np.cumsum(np.concatenate(([0.],(l+g)[:-1]))); q=np.arange(1,n+1)
    chi=sum((np.exp(-2j*np.pi*q*s)-np.exp(-2j*np.pi*q*(s+b)))/(2j*np.pi*q) for s,b in zip(a,l)); d=2*Y*q*chi; u=np.zeros(n+1,complex); u[0]=1
    for j in range(1,n+1): u[j]=np.dot(d[:j],u[j-1::-1])/j
    return u
w1=w2=0
for _ in range(400):
    nu=rng.uniform(.3,.98); Y=rng.uniform(.3,9); n=int(rng.integers(1,9)); u=psi(nu,int(rng.integers(1,6)),Y,k[n-1]+2)
    G=np.sqrt(np.cumsum(abs(u)**2)); w1=max(w1,G[2]/G[1]/(1+Y))
    ks=k[:n]; N=k[n-1]+1; C=np.zeros((N,n+1),complex)
    for j,q in enumerate([0]+ks): C[:q+1,j]=np.conj(u[q::-1])
    e=C[:,0]; Q,_=np.linalg.qr(C[:,1:]); d=np.linalg.norm(e-Q@(Q.conj().T@e)); mu=1/d
    w2=max(w2, mu/((1+Y)*np.exp(3*(1-nu)*Y)))
print("max Gamma(2)/Gamma(1)/(1+log(1/rho)):", round(w1,3), "| max exact mu_J / ((1+log 1/rho) rho^{-3(1-nu)}):", round(w2,3), "(both must be <= 1)")
