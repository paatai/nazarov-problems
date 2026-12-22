# Proposition 5: uniformity in n of the barrier. J1 zeros, Hilb's formula, size of P_n at the zeros of J1.
import numpy as np
from scipy.special import jn_zeros, j0, eval_legendre
z=jn_zeros(1,4000)
print("first zeros of J1",z[:4],"max gap",np.diff(z).max(),"min |J0(t)| sqrt(t)",(abs(j0(z))*np.sqrt(z)).min())
bad=0; worst=9; werr=0
for n in (50,200,1000,3000):
    nu=n+.5
    for R in np.concatenate([np.linspace(1,30,59),np.linspace(31,0.2*n,60)]):
        if R>0.2*n: continue
        t=z[(z>=R)&(z<=R+8)]
        if len(t)<2: bad+=1; continue
        t1,t2=t[0],t[1]; v=eval_legendre(n,np.cos(np.array([t1,t2])/nu))
        if v[0]*v[1]>=0: bad+=1
        worst=min(worst,min(abs(v[0])*np.sqrt(t1),abs(v[1])*np.sqrt(t2)))
        th=np.array([t1,t2])/nu; werr=max(werr,(abs(v-np.sqrt(th/np.sin(th))*j0(nu*th))/(np.sqrt(th)*n**-1.5)).max())
print("failures",bad,"min |P_n| sqrt(t) =",worst,"max error/(theta^(1/2) n^(-3/2)) =",werr)
