# Curated by Paata Ivanisvili
# Illustration only: (1) list of good integer pairs; (2) f(kappa,s) >= f(0,s) for s >= 3; (3) sign of Im k_l(xi) for good and for bad pairs.
import numpy as np
from scipy.special import digamma as psi, loggamma as lg
good=lambda s,d: psi(s/2)+psi((d-s)/2)<psi(1.5)+psi((d+1)/2)
rule=lambda n,d: d<=11 or min(n,d-n)<=3 or (min(n,d-n)==4 and d<=15) or (min(n,d-n)==5 and d==12)
bad=[(n,d) for d in range(4,400) for n in range(2,d-1) if good(n,d)!=rule(n,d)]
print("integer pairs, d<400, where 'good' differs from the list of the statement:",bad)
f=lambda k,s,d: psi(1.5+k/4)+psi((d+1)/2-k/4)-psi(s/2+k/4)-psi((d-s)/2-k/4)
m=min((f(k,s,d)-f(0,s,d)) for d in range(6,60) for s in np.arange(3,d-2+1e-9,0.25) for k in np.linspace(0,1.999,21))
print("min of f(kappa,s)-f(0,s):",m)
def theta(l,xi,s,k,d):           # argument of k_l(xi), continuous branch
    sig=s+k/2; A=lambda a: np.imag(lg(a+1j*xi/2))
    return A((l+sig)/2)+A((l+d-sig)/2)-A((l-1+k/2)/2)-A((l+d+1-k/2)/2)
xis=np.exp(np.linspace(-6,8,1500))
def mn(n,d): return min(min(np.sin(theta(l,xis,n+e,k,d)).min() for l in range(0,40)) for k in np.linspace(0.02,1.98,25) for e in (0,0.004))
for (n,d) in [(2,4),(2,30),(3,9),(4,12),(4,15),(5,12),(11,15),(8,12)]: print("good",(n,d),good(n,d),"min sin(Theta_l) =",mn(n,d))
for (n,d) in [(6,12),(5,13),(4,16),(4,17),(8,20)]: print("bad ",(n,d),good(n,d),"min sin(Theta_l) =",mn(n,d))
