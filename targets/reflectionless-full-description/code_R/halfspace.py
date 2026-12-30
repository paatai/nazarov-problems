# Curated by Paata Ivanisvili
# check of (ii) for the half-space measure on the line: field of t_+^{b/2} dt, constant on t > 0, sign and exponent for t < 0
import numpy as np
from scipy.integrate import quad
def F(t,b):
    """int_0^inf [k(t-r)+ r^{-b}] r^{b/2} dr (renormalized field)"""
    if t<0: 
        # int_0^inf [r^{-b}-(r+T)^{-b}] r^{b/2} dr, r = T x; split at 1, x = 1/y for x > 1
        T=-t; a=quad(lambda x:(x**-b-(1+x)**-b)*x**(b/2),0,1)[0]+quad(lambda y:(1-(1+y)**-b)*y**(b/2-2),0,1,limit=400)[0]; return a*T**(1-b/2)
    g=lambda x:((1-x)**-b if x<1 else -(x-1)**-b)*x**(b/2)+x**(-b/2)
    I=quad(lambda x:x**(b/2)-1,0,1,weight='alg',wvar=(0,-b))[0]+1/(1-b)+1/(1-b/2)      # x in (0,1)
    # x in (1,inf), x = 1/y: [-(1-y)^{-b}+1] y^{b/2-2} dy
    J=quad(lambda y:(-1+(1-y)**b)*y**(b/2-2),0.5,1,weight='alg',wvar=(0,-b))[0]+quad(lambda y:(1-(1-y)**-b)*y**(b/2-2),0,0.5,limit=400)[0]
    return (I+J)*t**(1-b/2)
for b in (0.3,0.5,0.8): print("beta",b,"F(1), F(2) on the support:",round(F(1.,b),7),round(F(2.,b),7)," F(-1), F(-2):",round(F(-1.,b),6),round(F(-2.,b),6),"log2 ratio %.4f (1-beta/2 = %.4f)"%(np.log2(F(-2.,b)/F(-1.,b)),1-b/2))
