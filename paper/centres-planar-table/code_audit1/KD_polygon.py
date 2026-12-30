# Curated by Paata Ivanisvili
# paper audit 1, N121: K_D as a polygon with 4001 vertices on the curve
import numpy as np
A=lambda c:np.arctanh(np.sin(c)); p=1.0253121181; B=(np.pi-p-np.sin(p))/(A(p)+np.tan(p))
for n in (4000,4001):
    th=np.linspace(-p,p,n); P=np.c_[np.sin(th)+B*A(th),np.cos(th)-B/np.cos(th)]; Q=np.roll(P,-1,0); e=Q-P; l=np.hypot(*e.T); b=((P+Q)/2*l[:,None]).sum(0)/l.sum()
    an=np.unwrap(np.arctan2(e[:,1],e[:,0])); prev=np.roll(an,1); prev[0]+=2*np.pi; w=prev-an; s=(P*w[:,None]).sum(0)/w.sum()
    print(n,"vertices: %.10f"%(np.hypot(*(b-s))/np.hypot(*(P[0]-P[-1]))), "sum of exterior angles/2pi %.6f"%(w.sum()/2/np.pi))
