# Curated by Paata Ivanisvili
# (C1): v_max(h) = (1+2h) artanh sin(pi/(2(1+2h))) <= (pi/2)(1+4 s2);  smallest admissible h for given s2 (|S| = |Sigma| = 1).
# Second case (|f_1| ~ |f_2| at the maximum): A(1+(1/2-s2)/(1+h)) <= v_max/2, need A <= pi/2.
import numpy as np
from scipy.optimize import brentq
V=lambda h:(1+2*h)*np.arctanh(np.sin(np.pi/(2*(1+2*h))))
# independent check of v_max: free boundary solution, v(0) = int f G_rho(0,y) dy with 1/(2 rho) = sin(pi h/(1+2h))
from scipy.integrate import quad
def Vnum(h):
    rho=.5/np.sin(np.pi*h/(1+2*h)); G=lambda y:np.arccosh(rho/y)/np.pi
    return 2*np.pi*quad(G,0,.5)[0]-2*2*np.pi*h*quad(G,.5,rho)[0]
print("check v_max:",[(h,round(V(h),6),round(Vnum(h),6)) for h in (.02,.1,.5)])
print("V increasing as h decreases; V(inf) =",V(1e6),"pi/2 =",np.pi/2)
for s2 in [.01,.02,.05,.08,.1,.15,.2,.25,.3,1/3,.4,.5]:
    f=lambda h:V(h)-np.pi/2*(1+4*s2); g=lambda h:V(h)/2/(1+(.5-s2)/(1+h))-np.pi/2
    h1=brentq(f,1e-6,1e3); h2=brentq(g,1e-9,1e3) if g(1e-9)>0 and g(1e3)<0 else 0
    print("s2 %.3f  h0(C1) %.4f  h0(case 2) %.4f  -> h0 = %.4f"%(s2,h1,h2,max(h1,h2)))
