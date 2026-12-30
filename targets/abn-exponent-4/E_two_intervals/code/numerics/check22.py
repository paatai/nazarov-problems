# Curated by Paata Ivanisvili
# checks of the elementary inequalities in the proof for pairs of two-interval sets
import numpy as np, math
from one import one
w1=w2=9; w3=0; w4=0; arg=None
Q=np.concatenate([np.geomspace(1e-6,.05,40),np.linspace(.06,.5,45)]); K=np.concatenate([np.geomspace(1e-8,.05,50),np.linspace(.055,1.,40)])
for q in Q:
    for k in K:
        m,n=one(1-q,q,k,n=20)[:2]; dl=(2/math.pi)*(math.sqrt(k*q)+(q+k)*math.atan(math.sqrt(k/q)))-k; nb=(q/math.pi)*(math.sqrt((1-q)/k)+math.atan(math.sqrt(k/(1-q))))
        w1=min(w1,(1-2*m)-dl); w2=min(w2,nb/n)
        if k<=.25 and q<=2*k:
            a=(1-q)/2; H=(1+k)*nb; ph=np.linspace(.001,math.pi-.001,3000); om=(2/math.pi)*np.arctan(math.sqrt((q+k)/(1+k))/np.tan(ph/2)); G=(a*np.sin(ph)+om*H).max(); r=(G-a)/(q/2)
            if r>w3: w3=r; arg=(q,k,H)
            w4=max(w4,H)
        if q>=2*k: assert dl>=k/(1+k),(q,k)
print('min(d - lower bound) %.2e ; min(n bound/n) %.4f ; case 3: max (max_z[..]-a)/(q/2) = %.4f at'%(w1,w2,w3),arg,'max H %.3f'%w4)
