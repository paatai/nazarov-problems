# Curated by Paata Ivanisvili
"""Paper audit 1 of version 2 (N055): Lemma 2.1. (a) max over x>=0, eta of sum_{j=1}^4 atan(eta/(x+j))-sum_{j=0}^4 atan(eta/(x+19/4+j)) (< pi/2 needed);
(b) direct maximum of S_l(eta)/pi for d<=19 and all s, and for d=20..24."""
import numpy as np
from scipy.special import loggamma
eta=np.exp(np.linspace(-6,9,3001)); m=0
for x in np.linspace(0,60,1201):
    g=sum(np.arctan(eta/(x+j)) for j in range(1,5))-sum(np.arctan(eta/(x+4.75+j)) for j in range(5)); m=max(m,g.max())
print("(a) max = %.5f, pi/2 = %.5f"%(m,np.pi/2))
def G(x,e): return loggamma(x+1+1j*e).imag-np.where(x==0,np.pi/2,np.angle(x+1j*e))
for d in(4,11,15,19,20,21,24):
    best=(0,)
    for s in np.linspace(1.001,d-1.001,400):
        for l in range(0,14):
            S=G((l+s-1)/2,eta)+G((l+d+1-s)/2,eta)-G(l/2,eta)-G((l+d)/2,eta); i=S.argmax()
            if S[i]>best[0]: best=(S[i],s,l,eta[i])
            assert S.min()>-1e-9
    print("d=%d max S_l/pi = %.5f at s=%.3f l=%d eta=%.3f"%(d,best[0]/np.pi,*best[1:]))
