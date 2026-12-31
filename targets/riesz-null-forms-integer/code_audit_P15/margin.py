# Curated by Paata Ivanisvili
# floating point look at the margin of 2h r^-13 Phi / max(1/r,1-h)^2 in both charts (no proof)
import numpy as np
from region_a_poly import *
beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json')); T=table(assemble(V(L_of(beta,16))))
TT=[(e,j,float(x)*(1 if e%2==0 else np.pi**-.5)) for (e,j),x in T.items()]
print('largest |coefficient|: %.3g'%max(abs(x) for *_,x in TT))
import mpmath as mp; mp.mp.dps=50
Tm=[(e,j,mp.mpf(x.numerator)/x.denominator*(1 if e%2==0 else 1/mp.sqrt(mp.pi))) for (e,j),x in T.items() if e<=60]
def F1(k,ep): return mp.fsum(x*k**j*ep**(e+2*j-4) for e,j,x in Tm)
def F2(mu,sg): return mp.fsum(x*mu**e*sg**(e+2*j-4) for e,j,x in Tm)
best=[]
for ep in np.linspace(0,20**-.5,12):
    for k in np.linspace(0,1,21): best.append((F1(mp.mpf(k),mp.mpf(ep)),'chart1',round(k,3),round(ep,4)))
for sg in np.linspace(0,.582,25):
    for mu in np.linspace(0,1,21):
        if mu*sg<=20**-.5+1e-9: best.append((F2(mp.mpf(mu),mp.mpf(sg)),'chart2',round(mu,3),round(sg,4)))
best.sort(key=lambda x:x[0])
for b in best[:8]: print(mp.nstr(b[0],6),*b[1:])
print('largest:',mp.nstr(best[-1][0],6),*best[-1][1:])
