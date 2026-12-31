# Curated by Paata Ivanisvili
# numerical check of (2.1), also for j=0 (analytic continuation), and of the bound theta(r+p)-theta(r) in (0,pi)
import numpy as np
from scipy.special import loggamma
from scipy.integrate import quad
worst=0; mn=9; mx=0
for p,q in ((7/6,5/6),(1.1856,.8144),(1.1856,.80),(2.0,1.05),(1.9,.95)):
    for j in (0,1,2,5):
        nu=q+j
        F=lambda w: .5*np.exp((p-nu)*w)*((np.expm1(-q*np.log1p(np.exp(-2*w)))+np.exp(-2*(p-q)*w) if j==0 else (1+np.exp(-2*w))**-nu)-np.exp(-2*p*w)*(1+np.exp(-2*w))**-nu)  # stable form
        for xi in (.05,.3,1.,2.7,6.,12.):
            L=40/(j-p+q) if j else 40/min(p-q,2-p+q)
            I=2*sum(quad(lambda w:F(w)*np.sin(xi*w),a,min(a+2,L),limit=200,epsabs=1e-12)[0] for a in np.arange(0,L,2)); z=loggamma((nu+p+1j*xi)/2)+loggamma((nu-p-1j*xi)/2); R=np.imag(np.exp(z-loggamma(nu)))/2
            worst=max(worst,abs(I-R)); d=np.angle(np.exp(1j*z.imag)); mn=min(mn,d); mx=max(mx,d)
print('largest difference between the two sides of (2.1): %.1e; range of theta(r+p)-theta(r): [%.4f, %.4f], pi=%.4f'%(worst,mn,mx,np.pi))
