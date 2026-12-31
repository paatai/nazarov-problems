# Curated by Paata Ivanisvili
# Region (iii): t>=t1. G(t,th)=Ginf(t,th)+Rem, Ginf periodic in t with period 2 pi/k0, |Rem| <= omega(r) sin(th) for |z|=r (Lemma 6 in the report).
from vlib import *
def omega(F,T,r0log):
    """upper bound of omega(r) for log r >= r0log"""
    s=0.; lg=float(r0log)
    for a,b,c,l in T:
        if c[1]==0 and c[0].denominator==1 and c[0]<=0: continue
        k=float(abs(ac(l)*ac(c).rgamma()).upper()); d=a[0]-b[0]; e=abs(float(a[1]-b[1])); fac=2*2.1*1.01*np.exp(0.5*abs(float(d))+e*np.pi/2+0.5*0)*np.exp(0.0)
        if c[0]==7: s+=k*fac*400*np.exp(-lg)
        else: s+=k*fac*np.exp((float(c[0])-7)*lg)
    return s*1.0001
