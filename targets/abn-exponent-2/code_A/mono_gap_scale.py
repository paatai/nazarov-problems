# Curated by Paata Ivanisvili
# Growth with the area of: (i) the largest rise of theta_i(x;.) in g (monotonicity), (ii) max_x,g theta_i(x;g)-theta_i(x;0) (comparison with g=0, i.e. (SH)).
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from conv_test import build
from theta_test import canon
gs=np.concatenate([np.linspace(0,.5,26),np.linspace(.55,2,30)])
cases=[([1.4,.6],[.2],[.7,.3]),([.6,1.4],[.1],[.7,.3]),([.7,.6,.7],[.05,.4],[.55,.45]),([.9,.3,.8],[.2,.3],[.7,.3])]
for sl,sg,c in cases:
    for r in [1.4,1.8,2.1,2.4,2.6]:
        S=build(np.array(sl)*r,np.array(sg)*r)
        xs=np.concatenate([np.linspace(a+.03*(b-a),b-.03*(b-a),21) for a,b in S])
        T=np.array([canon(S,build(np.array(c)*r,np.array([g])*r),xs)[0][:2] for g in gs])
        area=sum(sl)*sum(c)*r*r; run=T[0].copy(); rise=np.zeros(T.shape[1:]); arg=np.zeros(T.shape[1:])
        for k in range(1,len(gs)):
            d=T[k]-run; arg=np.where(d>rise,gs[k],arg); rise=np.maximum(rise,d); run=np.minimum(run,T[k])
        i=np.argmax(rise[0]); cmp0=(T-T[0]).max(axis=0)
        print("S",sl,"r",r,"area",round(area,2),"| max th1",round(T[0,0].max(),2),"| rise th1",round(rise[0].max(),3),"per area",round(rise[0].max()/area,4),"at g=",round(arg[0,i],2),"x=",round(xs[i]/r,2),
              "| rise th2",round(rise[1].max(),3),"| vs g=0: th1",round(cmp0[0].max(),3),"th2",round(cmp0[1].max(),3),flush=True)
