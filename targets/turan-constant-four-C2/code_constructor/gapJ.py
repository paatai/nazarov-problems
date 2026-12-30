# Curated by Paata Ivanisvili
# largest h (|I|=1) for which  Re Y(xi;0,s) >= 1/(xi-s)  follows from Goluzin's inequality, for all 0<s,xi<=1
import numpy as np
def margin(h,N=700):
    x=(np.arange(N)+.5)/N; s,xi=np.meshgrid(x,x,indexing='ij'); m=np.abs(s-xi)>1e-9
    u=lambda t:h*(t-.5)/2
    n=lambda a,b:-np.log(np.cos(2*u(a))*np.cos(2*u(b))/np.cos(u(a)+u(b))**2)
    k=np.sqrt(np.maximum(n(s,0*s),0)*np.maximum(n(s,xi),0))
    Y0=h/2*np.sin(h*xi/2)/(np.sin(h*(xi-s)/2)*np.sin(h*s/2))
    # case s<xi: Y0 e^{-k} (xi-s) >= 1 ; case s>xi: |Y0| e^{k}(s-xi) <= 1
    A=np.where(m&(s<xi),Y0*np.exp(-k)*(xi-s)-1,np.inf); B=np.where(m&(s>xi),1-np.abs(Y0)*np.exp(k)*(s-xi),np.inf)
    return A.min(),B.min(),k.max()
for h in (.5,1,1.2,1.4,1.5,1.6,1.7,1.8,1.9,2.0,2.1): print(h,*np.round(margin(h),5))
