# Curated by Paata Ivanisvili
# An optimal map for the cost |x-y| that is not monotone on transport rays, for which (I_T) does not give the sharp bound.
# One ray of (E0): s >= 0 with the law e^{-s}ds, C = [a,oo), T(a+tau)=R(tau), R exchanges two layers [0,s1), [s1,s2) of equal mass.
import numpy as np
a,s1=1.0,0.2; s2=-np.log(2*np.exp(-s1)-1); assert s2<a
def R(tau):
    # mass-preserving, increasing on each of the two layers
    if tau<s1:  return -np.log(np.exp(-s1)-(1-np.exp(-tau)))      # [0,s1)->[s1,s2)
    if tau<s2:  return -np.log(1-(np.exp(-s1)-np.exp(-tau)))      # [s1,s2)->[0,s1)
    return tau
for d in (.2,.5,.8):
    eta=min(d,1-d)*s1; top=d*a+eta                                 # B = {s < delta*a + eta}
    worst=-9
    for tau in np.concatenate([np.linspace(0,s2,4001)[:-1],np.linspace(s2,3,500)]):
        x=a+tau; y=R(tau); assert y<=x
        for z in np.linspace(y,x,60)[:-1]:
            worst=max(worst,max(0,min(x,top)-z)-d*(x-z))
    print('delta',d,'max( mes(B n [z,x]) - delta|x-z| ) = %.2e'%worst,' mu(A)=%.5f'%np.exp(-top),' phi=mu(C)^delta=%.5f'%np.exp(-d*a))
