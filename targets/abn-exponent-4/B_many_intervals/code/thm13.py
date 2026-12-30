# Curated by Paata Ivanisvili
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from comb2 import comb
r1=lambda t:(1+2*t)/np.pi*np.log(1/np.tan(np.pi*t/(2*(1+2*t))))
t1=brentq(lambda t:r1(t)-1,.01,.1); print('r1(t)=1 at t=%.6f'%t1)
def kap(l1,l2,h): return 2*comb([(-l1,0.),(h,h+l2)])[0].max()/(l1+l2)
def D(v,sig,h,H):
    k=1-sig; gs=(sig-2*(1+h)*v)/k/2
    if gs<=0: return 0.
    tau=np.sqrt((H+gs)**2-H*H)
    if tau<=v: return 0.
    A=tau**2+H*H-v*v; th=np.sqrt((np.sqrt(A*A+4*tau*tau*v*v)-A)/2); xs=np.sqrt(A); b=1-np.arctan(tau*v/(xs*(xs-H)))/np.pi if xs>H else 0
    return 2*th*b
def best(sig,h):
    a=h/(1+h); r=0
    vs=np.linspace(1e-4,sig/2,600); val=[min(D(v,sig,h,H) for H in ((1-a)/2,.5)) for v in vs]; i=int(np.argmax(val)); return val[i]/a,vs[i]
for l1 in (.25,.2,1/3.,.5):
    print('l1',l1)
    for h in (t1,.03,.02,.01,.005,.002,.001,5e-4,1e-4,1e-5):
        s=1-kap(l1,1-l1,h); m,v=best(s,h); print('   h %.5f sigma %.5f  D/a=%.3f at v=%.4f'%(h,s,m,v))
