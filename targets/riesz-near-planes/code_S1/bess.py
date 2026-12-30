# Curated by Paata Ivanisvili
# log of Lambda_k(w) = int_{S^{k-1}} exp(w sigma_1) dsigma (normalized) and ratio Lambda'/Lambda, for real k>=1, vectorized
import numpy as np
from scipy.special import gammaln, ive
def log_iv(nu,w):
    # uniform Debye expansion for nu>=12, else ive
    w=np.asarray(w,float)
    if nu<25:
        with np.errstate(divide='ignore'):
            v=ive(nu,w)
        out=np.log(np.maximum(v,1e-300))+w
        small=v<1e-290
        if np.any(small):
            ww=np.maximum(w,1e-300)
            ser=nu*np.log(ww/2)-gammaln(nu+1)+np.log1p((ww/2)**2/(nu+1)*(1+(ww/2)**2/(2*(nu+2))*(1+(ww/2)**2/(3*(nu+3)))))
            out=np.where(small,ser,out)
        return out
    z=np.maximum(w,1e-300)/nu
    q=np.sqrt(1+z*z); t=1/q
    eta=q+np.log(z/(1+q))
    u1=(3*t-5*t**3)/24
    u2=(81*t**2-462*t**4+385*t**6)/1152
    u3=(30375*t**3-369603*t**5+765765*t**7-425425*t**9)/414720
    u4=(4465125*t**4-94121676*t**6+349922430*t**8-446185740*t**10+185910725*t**12)/39813120
    ser=1+u1/nu+u2/nu**2+u3/nu**3+u4/nu**4
    return nu*eta-0.5*np.log(2*np.pi*nu)-0.5*np.log(q)+np.log(ser)
def logLam(k,w):
    # Gamma(k/2)(2/w)^{k/2-1} I_{k/2-1}(w)
    nu=k/2-1
    w=np.asarray(w,float)
    ww=np.maximum(w,1e-12)
    return gammaln(k/2)+nu*np.log(2/ww)+log_iv(nu,ww)
def ratLam(k,w):
    # Lambda'(w)/Lambda(w)= I_{k/2}(w)/I_{k/2-1}(w)
    ww=np.maximum(np.asarray(w,float),1e-12)
    return np.exp(log_iv(k/2,ww)-log_iv(k/2-1,ww))
if __name__=="__main__":
    import mpmath as mp
    for k in (3,10,51,60,200):
        for w in (0.1,3.,50.,500.):
            nu=mp.mpf(k)/2-1
            ex=mp.log(mp.gamma(mp.mpf(k)/2)*(2/mp.mpf(w))**nu*mp.besseli(nu,w))
            r=mp.besseli(nu+1,w)/mp.besseli(nu,w)
            print(k,w,float(ex)-float(logLam(k,w)),float(r)-float(ratLam(k,w)))
