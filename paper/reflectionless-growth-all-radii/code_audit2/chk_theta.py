# Curated by Paata Ivanisvili
# Test of Lemma 4.5(ii): Theta_l < pi for s_- = s-2+2e, small e
import numpy as np
from scipy.special import loggamma
G=lambda x,eta: np.imag(loggamma(x+1j*eta))
def Th(l,eta,d,s,e):
    a=(l-e)/2; M1=(s-1)/2+e; M2=(d+1-s)/2
    return G(a+M1,eta)+G(a+M2,eta)-G(a,eta)-G(a+M1+M2,eta)
eta=np.concatenate([np.logspace(-7,0,1500),np.linspace(1,60,3000)])
for d,s in ((19,10.5),(19,9.0),(15,8.5),(12,6.5),(30,4.6),(40,37.5),(18,10.0)):
    out=[]
    for e in (0.2,0.05,0.01,0.001):
        mx=max((Th(l,eta,d,s,e)).max() for l in range(0,8))/np.pi
        sl=((np.pi-Th(0,eta,d,s,e))/np.minimum(eta,1)).min(); mn=min((Th(l,eta,d,s,e)).min() for l in range(0,8))
        out.append((e,round(float(mx),5),round(float(sl),4),mn>0))
    print(d,s,' (e, max Theta/pi, min (pi-Theta_0)/min(eta,1), positive):',out)
