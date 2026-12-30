# Curated by Paata Ivanisvili
# Claim 1.1: I = c_p h int eta (|x|^2/t-(p-1)) exp(-|x|^2/2t) dx + O(h^2 log 1/h), c_p=|S^p|/4, for p=2,3,4; t=1/2 and t=1/8 (other sign)
import numpy as np
from two_sheets import *
print('Curated by Paata Ivanisvili')
print('(|S^{p-1}|/2)*int sin^{p-1} against |S^p|/4:',[ (round(sph(p)/2*np.sum(np.sin(panels([0,pi/2],20)[0])**(p-1)*panels([0,pi/2],20)[1]),10), round(c_p(p),10)) for p in (2,3,4,7)])
eta=lambda r:np.where(r<1,np.maximum(1-r*r,0)**3,0); H=lambda r:3*np.exp(-2*r*r)-2.4*np.exp(-r*r)
print('p  t  h | I/h | first order/h | (I/h-first)/(h) | /(h log 1/h)')
for p,t in ((2,.5),(2,.125),(3,.5),(4,.5)):
    f1=predict(1,eta,t,p)
    for h in (.08,.02,.005,.00125):
        I=field(h,eta,H,t,p,rmax=5,nth=100)/h; print(p,t,h,'| %.5f | %.5f | %.4f | %.4f'%(I,f1,(I-f1)/h,(I-f1)/h/np.log(1/h)),flush=True)
