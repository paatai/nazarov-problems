# Curated by Paata Ivanisvili
# As gap_position.py, but for theta_0 on S (the function on the alpha-plane), and with the location of the drops of theta_1:
# margin th1-th0 at the place and time of the worst drop of theta_1 (> 0 means the point lies in D_0, where theta_1 = theta_2 must decrease).
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from conv_test import build
from theta_test import canon
fr=np.linspace(.5,.97,25)
cases=[([1.4,.6],[.2]),([1.,1.],[.5]),([.7,.6,.7],[.05,.4]),([.9,.3,.8],[.2,.3])]
for sl,sg in cases:
    for g in [.1,.4]:
        for r in [1.8,2.2,2.6]:
            S=build(np.array(sl)*r,np.array(sg)*r)
            xs=np.concatenate([np.linspace(a+.03*(b-a),b-.03*(b-a),15) for a,b in S])
            T=np.array([canon(S,build(np.array([f,1-f])*r,np.array([g])*r),xs)[0] for f in fr])   # f, (1,2,0), x
            def worst(U):
                run=np.maximum.accumulate(U,axis=0); D=run-U; k,j=np.unravel_index(np.argmax(D),D.shape); return D[k,j],k,j
            d0,k0,j0=worst(T[:,2]); d1,k1,j1=worst(T[:,0]); tot=T[-1,2]-T[0,2]
            in1=T[:,0]-T[:,2]<.35   # points where theta_1 is not larger than theta_0 (region D_1 or D_2), up to O(1)
            print("S",sl,"g",g,"area",round(2*r*r,1),"| th0 on S: worst drop %.2f (at th0=%.2f), total change %.2f..%.2f"%(d0,T[k0,2,j0],tot.min(),tot.max()),
                  "| th1: worst drop %.2f, there th1-th0=%.2f, th1-th2=%.2f"%(d1,T[k1,0,j1]-T[k1,2,j1],T[k1,0,j1]-T[k1,1,j1]),flush=True)
