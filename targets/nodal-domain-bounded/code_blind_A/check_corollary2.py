"""Corollary 2(iii): f0=g*g, g=(1+|w|^2)^{k/2} e^{-|w|^2}; ratio of f0 to (1+|w|^2)^k e^{-|w|^2/2} must stay between two positive constants."""
import numpy as np
x=np.linspace(-6,6,601); X,Y=np.meshgrid(x,x); dv=(x[1]-x[0])**2; W=np.exp(-2*(X**2+Y**2))
for k in (0,.5,1,2,3.5):
    r=[]
    for w in (0,.5,1,2,3,5,8,12,20,40,100):
        I=(((1+(w/2+X)**2+Y**2)*(1+(w/2-X)**2+Y**2))**(k/2)*W).sum()*dv
        r.append(I/(1+w*w)**k)
    print("k=%.1f  ratio min %.4f max %.4f   limit |w|->infinity should be (pi/2) 16^{-k/2}=%.4f"%(k,min(r),max(r),np.pi/2*16**(-k/2)))
# spectral density of (b-|x|^2)e^{-|x|^2/2} is (b-2+|w|^2) e^{-|w|^2/2}/(2 pi): check by numerical integration
from scipy.special import j0
from scipy.integrate import quad
worst=0
for b in (2.,2.5,6.):
    for t in (0,1.,1.7,3.):
        val=quad(lambda r:(b-2+r*r)*np.exp(-r*r/2)*j0(r*t)*r,0,14,epsabs=1e-12,limit=400)[0]
        worst=max(worst,abs(val-(b-t*t)*np.exp(-t*t/2)))
print("covariance / spectral density pair of Corollary 2(iii): largest error %.1e"%worst)
