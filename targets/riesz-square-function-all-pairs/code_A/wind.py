# Curated by Paata Ivanisvili
# phase of B0 multiplier: theta_l(tau) = -arg M_l^{(1)}; B0 positive iff 0<theta<pi
import numpy as np
from scipy.special import loggamma
def theta(l,tau,s,d,k=1.0):
    # continuous phase via unwrap along tau
    z=(loggamma((l+s-1j*tau)/2)+loggamma((l-k+1j*tau)/2)-loggamma((l+d-s+1j*tau)/2)-loggamma((l+d+k-1j*tau)/2))
    return -np.unwrap(np.imag(z))
taus=np.linspace(1e-4,200,200001)
for (s,d) in [(6,12),(8,16),(10,20),(12,24),(20,40),(40,80)]:
    out=[]
    for l in range(0,60):
        th=theta(l,taus,s,d)
        mx=th.max(); mn=th.min()
        if mx>np.pi or mn<0: out.append((l,round(mn,2),round(mx/np.pi,2),round(taus[np.argmax(th)],1)))
    print(s,d,'bad l (l,min theta, max theta/pi, argmax tau):',out[:12],'... count',len(out))
