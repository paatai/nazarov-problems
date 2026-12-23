# Curated by Paata Ivanisvili
import numpy as np
from scipy.special import k0, iti0k0
def norm(eps,lam,n=500,L=60.):
    u=np.linspace(0,L,n+1); e=np.exp(-u); lo=e[1:]; hi=e[:-1]; t=np.sqrt(lo*hi); h=hi-lo
    T=np.r_[-t[::-1],t]; H=np.r_[h[::-1],h]; W=abs(T)**(-1+eps)
    D=abs(T[:,None]-T[None,:]); np.fill_diagonal(D,1.0); K=lam*k0(np.minimum(lam*D,600.))/np.pi
    np.fill_diagonal(K,2/(np.pi*H)*iti0k0(np.minimum(lam*H/2,50.))[1])
    M=np.sqrt(W*H)[:,None]*K*np.sqrt(H/W)[None,:]; v=np.ones(len(T)); s=0
    for i in range(40): v=M.T@(M@v); s=np.linalg.norm(v); v/=s
    return np.sqrt(s)
for eps in (.4,.2,.1,.05):
    r=[norm(eps,l) for l in (1,10,1e3,1e6)]; N=max(r); A=np.log(2)**-1*np.sqrt(2)/eps
    print('eps=%.3f  norms at lambda=1,10,1e3,1e6: %s   N*eps^(1/2)=%.3f'%(eps,np.round(r,2),N*eps**.5),flush=True)
