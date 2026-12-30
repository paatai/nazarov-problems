# Curated by Paata Ivanisvili
# two intervals: simplified closed-form bounds; excess over log(4/delta), maximised on a grid
import numpy as np
def exc(d,B,g):
    A=d-B; a=1-d-g; b=a+A; L=np.log(4/d)
    D1=np.arccosh(np.maximum(2*b/A-1,1)); D2=np.arccosh(2/B-1); c=np.arccosh(1+2*g/d); G=np.arccosh(2/d-1)
    w=1-2/np.pi*np.arcsin(np.sqrt(np.clip(B*a/((1-B)*(1-a)),0,1)))
    return np.minimum(np.minimum(D1,D2),G+w*c)-L
for d in (.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,.99):
    B=np.linspace(0,1,1201)[1:-1]*d; g=np.linspace(0,1,1201)[1:-1]*(1-d); BB,GG=np.meshgrid(B,g); E=exc(d,BB,GG); i=np.unravel_index(np.nanargmax(E),E.shape); print("delta=%.2f excess %.4f at B/delta=%.3f, g/(1-delta)=%.3f"%(d,E[i],BB[i]/d,GG[i]/(1-d)))
