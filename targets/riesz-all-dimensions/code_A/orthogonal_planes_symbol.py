# Curated by Paata Ivanisvili
import numpy as np
from scipy.special import loggamma
def kh(tau,k,s,N):
    t=np.asarray(tau,float)+0j
    A=np.exp(loggamma((s+1j*t)/2)+loggamma((1-1j*t)/2)-loggamma((s+1)/2))
    if abs(k-s)<1e-12:
        inv=(-1j*t/2)*np.exp(-loggamma(1-1j*t/2))
    else: inv=np.exp(-loggamma((k-s-1j*t)/2)) if k>s else ((k-s-1j*t)/2)*np.exp(-loggamma(1+(k-s-1j*t)/2))
    g=np.exp(loggamma(k/2.)+loggamma((k-s+1)/2.)-loggamma((k+1+1j*t)/2))*inv
    return A*(N-1+g),A*g
if __name__=="__main__":
    tau=np.linspace(0,40,4001)
    for k in (2,3,5,8,10,15,20,40,80):
        for N in (1,2,3,5):
            K,_=kh(tau,k,float(k),N); r=K.real/(abs(K[0]) if N>1 else 1/np.sqrt(k)); i=np.argmin(r); print('k=%d N=%d  min Re/Re(0)=%.4f at tau=%.2f ; Re at 0: %.4f'%(k,N,r[i],tau[i],K[0].real),end=' | ')
        print()
    print('s=k-1/2')
    for k in (2,3,5,8,10,15,20,40,80):
        for N in (1,2,3,5):
            K,_=kh(tau,k,k-0.5,N); r=K.real/abs(K[0]); i=np.argmin(r); print('k=%d N=%d  min=%.4f at %.2f'%(k,N,r[i],tau[i]),end=' | ')
        print()
