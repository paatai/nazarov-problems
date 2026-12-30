# Curated by Paata Ivanisvili
# Check of the explicit construction for Lemma 5: exterior map of the truncated cone, psi(w)=C (w+1)^al (w-1)^(2-al)/w,
# al = 2-om/pi; vertex (big sector) <-> w=-1.  Claim: on the rays beyond the tips Re w > 0, so K = (|w|^2-1)/|w+1|^2 < 1 and
# t (1-K) >= c.   Points w on the ray R_i beyond the tip are found by solving arg psi(w) = (2-al) pi/2, |w| given.
import numpy as np
from scipy.optimize import brentq
for om in [0.05,np.pi/6,np.pi/2,2.6,3.1]:
    al=2-om/np.pi
    f=lambda ph,r: al*np.angle(r*np.exp(1j*ph)+1)+(2-al)*np.angle(r*np.exp(1j*ph)-1)-ph-(2-al)*np.pi/2
    tip=np.arccos(al-1); wt=np.exp(1j*tip); C=1/abs((wt+1)**al*(wt-1)**(2-al)/wt)
    out=[]
    for r in 1+np.logspace(-4,4,60):
        a,b=1e-9,np.pi-1e-9
        g=np.linspace(a,b,4001); v=np.array([f(x,r) for x in g]); s=np.where(v[:-1]*v[1:]<0)[0]
        sols=[brentq(f,g[i],g[i+1],args=(r,)) for i in s]
        for ph in sols:
            w=r*np.exp(1j*ph); t=C*abs(w+1)**al*abs(w-1)**(2-al)/r
            if t>1: out.append((w.real,(1-(r*r-1)/abs(w+1)**2)*t))
    out=np.array(out); print("om=%.3f tip Re w=%.3f  min Re w on the ray=%.3f  min t(1-K)=%.3f  #%d"%(om,al-1,out[:,0].min(),out[:,1].min(),len(out)))
