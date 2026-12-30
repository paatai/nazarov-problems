# Curated by Paata Ivanisvili
# min over l, xi of R_l(xi) = q_l^(xi)/g_l^(xi) (coercivity constant) and the asymptotic formula
#   R_l(xi) = (1/tau)[tau-b+2 b sigma xi^2/(l^2+xi^2)] + O((l^2+xi^2)^(-1/2)).
import numpy as np
from scipy.special import loggamma
def R(l,xi,d,s,a):
    tau=(s-1)/2;b=a/2
    L=loggamma
    f=lambda z: L((l+tau+1j*z)/2)+L((l+tau-1j*z)/2)-L((l+d-tau+1j*z)/2)-L((l+d-tau-1j*z)/2)
    return ((tau-b+1j*xi)*np.exp(f(xi+1j*b)-f(xi+0j))).real/tau
xi=np.concatenate([np.linspace(0,60,6001),np.geomspace(60,4000,800)])
def mn(d,s,a,lmax=400):
    best=(9e9,0,0)
    for l in list(range(0,60))+list(range(60,lmax,20)):
        v=R(l,xi,d,s,a);i=int(np.argmin(v))
        if v[i]<best[0]: best=(v[i],l,xi[i])
    return best
print("d, s, a : min R, at l, xi ; high-frequency limit 1-a/(s-1)")
for d,s,a in [(3,1.5,0.45),(4,2.5,1.4),(9,4.9,3.8),(40,4.9,3.8),(19,10.5,9.4),(19,9.0,7.9),(19,13.,11.9),(30,27.5,26.4),
              (12,8.5,4.0),(40,20.,4.0),(200,100.,3.99),(20,13.5,(13.5+1)/2),(40,33.,17.),(100,93.,47.),(300,293.,147.),
              (20,11.,9.9),(20,11.,9.99),(20,11.,9.9999),(60,30.,28.)]:
    m=mn(d,s,a); print(d,s,a,": %.5f at l=%d xi=%.3f ; %.5f"%(m[0],m[1],m[2],1-a/(s-1)))
d,s,a=7,4.3,2.6;tau=(s-1)/2;b=a/2;sig=(d+1-s)/2
for l,x in [(50,20.),(200,500.),(3,900.),(1000,10.)]:
    print("asymptotics",l,x,R(l,np.array([x]),d,s,a)[0],(tau-b+2*b*sig*x*x/(l*l+x*x))/tau)
