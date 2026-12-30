# Curated by Paata Ivanisvili
# D3.6: fraction of the flux to a disc N (|z|<=1) that is caught by M small arcs (length eps*s) at distance s, spacing theta*s; all on the level of N.
# exact by symmetry: outer potential V0=log|z|; charge m on each arc from m*[sum_j G(z_0,z_j) + self term]=log(1+s); G = Green function of |z|>1.
import numpy as np
def frac(M,theta,eps):
    s=2*np.pi/(M*theta-2*np.pi) if M*theta>2*np.pi else None       # spacing 2 pi (1+s)/M = theta s
    R=1+s; z=R*np.exp(2j*np.pi*np.arange(M)/M); z0=R
    G=np.log(np.abs((1-z0*np.conj(z[1:]))/(z0-z[1:]))).sum()
    l=eps*s; selfG=np.log((R*R-1)/(l/4))                            # capacity of a segment of length l is l/4
    m=np.log(R)/(G+selfG); return s,M*m
for eps in (1e-1,1e-2,1e-4,1e-8):
    print("eps",eps,[tuple(np.round(frac(M,4.0,eps),5)) for M in (50,500,5000)]," 1/log(1/eps)=",round(1/np.log(1/eps),4))
n=np.arange(1,10**6); p=np.array(2*np.pi/4/(np.log(8*(n+1.0)**2)+1.0)); print("prod(1-p_n), eps_n=(n+1)^-2, N=10^2,10^4,10^6:",[float(np.exp(np.log1p(-p[:k]).sum())) for k in (100,10**4,10**6-1)]," sum eps_n:",float((1/(n+1.0)**2).sum()))
