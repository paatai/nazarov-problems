# Curated by Paata Ivanisvili
# Test of (3.3): pv int log|t| |t-1|^(-1-b) dt = -c_b, and of e^x >= 1+x+min(x^2,|x|)/3.
import numpy as np
from scipy.integrate import quad
for b in (1.1,1.3,1.5,1.8):
    f=lambda t: np.log(1/t)*(1-t**(b-1))*((1-t)**(-1-b)+(1+t)**(-1-b))
    c=quad(f,0,0.5,limit=400)[0]+quad(f,0.5,1-1e-9,limit=400)[0]
    # pv: pair t=1+u and t=1-u for u<1, then the rest
    g=lambda u: (np.log(1+u)+np.log(abs(1-u)))*u**(-1-b)
    pv=quad(g,1e-7,0.5,limit=400)[0]+quad(g,0.5,1,limit=400,points=None)[0]+quad(g,1,2,limit=400)[0]+quad(g,2,50,limit=400)[0]+quad(g,50,np.inf,limit=400)[0]
    print("beta",b," c_beta",round(c,6)," -pv",round(-pv,6)," ratio",round(-pv/c,6))
x=np.concatenate([np.linspace(-60,60,2400001)])
print("min of e^x-1-x-min(x^2,|x|)/3:",np.min(np.exp(np.minimum(x,50))-1-x-np.minimum(x*x,abs(x))/3))
