# Curated by Paata Ivanisvili
import numpy as np
def Ycrit(r,g):
    T0=np.sqrt((g+r)/(1+g+r)); s=np.linspace(0,12,240001); return ((1+r-1/np.cosh(s))/((2/np.pi)*np.arctan(np.exp(s)*T0))).min()
def Lam(c): return np.log(1/np.tan(np.pi*c/4))
def ok(r,g):
    sb=(1+r)/2; T=sb+g; c=g/T
    if g>=sb or 2*T/np.pi*Lam(c)+.5*(1-r)<=1+r: return True
    Y2=min(r*(1+sb/g),2*T/np.pi*Lam(c)); return Y2<=min(Ycrit(r,g),1+r)
