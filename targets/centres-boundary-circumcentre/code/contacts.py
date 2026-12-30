# Curated by Paata Ivanisvili
import numpy as np
from hull3 import run
def ang(*a):  # horizontal circle points at height hh
    return np.array([[np.cos(t),0,np.sin(t)] for t in a])
tests={}
tests['3 regular horizontal']=ang(0,2*np.pi/3,4*np.pi/3)
tests['3 near-antipodal']=ang(0.1,-0.1,np.pi)
tests['3 (0,pi-0.4,pi+0.4)']=ang(0,np.pi-0.4,np.pi+0.4)
# two low points at height -s, third at top hidden: contact {(c,-s,0),(-c,-s,0),(0,1,0)}
for s in (0.05,0.15,0.3):
    c=np.sqrt(1-s*s); tests['two low, s=%.2f + top'%s]=np.array([[c,-s,0],[-c,-s,0],[0,1,0]])
# one low point, two higher: tilt: antipodal pair tilted by angle t
for t in (0.1,0.3,0.6,1.0,1.4):
    tests['antipodal tilted %.1f'%t]=np.array([[np.cos(t),np.sin(t),0],[-np.cos(t),-np.sin(t),0]])
# low point (cos t, -sin t,0) and two points at height + q spread in z
for (s,w) in ((0.2,0.5),(0.4,0.8)):
    p=np.array([-np.sqrt(1-s*s),-s,0]); 
    # opposite points: x=c', y=q, z=+-w, hull contains 0: need q>0, midpoint (c',q,0) on ray -p
    k=np.sqrt(1-w*w); q=np.array([-p[0]*k,-p[1]*k,w]); q2=q*np.array([1,1,-1]); tests['one low s=%.1f, pair w=%.1f'%(s,w)]=np.array([p,q,q2])
for n,P in tests.items():
    b,X=run(P,N=250,it=2500,lr=0.01)
    print('%-32s %.5f'%(n,b),flush=True)
