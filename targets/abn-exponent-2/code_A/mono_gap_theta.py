# Curated by Paata Ivanisvili
# Is theta_1(x) (norm of F -> F_1(x), ||F||_{L2(S^c)} <= 1, F in PW_Sigma) decreasing in the gap g of Sigma, for every x in S?
# Reports, for each scale r, the largest rise  max_{g<g'} theta_i(x;g') - theta_i(x;g)  over x in S.
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from conv_test import build
from theta_test import canon
gs=[0.0,.02,.04,.07,.1,.15,.2,.27,.35,.45,.6,.8,1.0,1.4,2.0]
cases=[([1.4,.6],[.2],[.7,.3]),([1.2,.8],[.4],[.6,.4]),([.6,1.4],[.1],[.7,.3]),([.9,.3,.8],[.2,.3],[.7,.3]),([1.,1.],[.6],[.85,.15]),([.7,.6,.7],[.05,.4],[.55,.45])]
for sl,sg,c in cases:
    for r in [1.0,1.4,1.8]:
        S=build(np.array(sl)*r,np.array(sg)*r)
        xs=np.concatenate([np.linspace(a+.03*(b-a),b-.03*(b-a),25) for a,b in S])
        T=[]
        for g in gs:
            Sig=build(np.array(c)*r,np.array([g])*r)
            (t1,t2,t0),L=canon(S,Sig,xs); T.append((t1,t2))
        T=np.array(T)   # g, component, x
        rise=np.zeros(T.shape[1:]); run=T[0].copy()
        for k in range(1,len(gs)):
            rise=np.maximum(rise,T[k]-run); run=np.minimum(run,T[k])
        i=np.argmax(rise[0]); j=np.argmax(rise[1])
        print("S",sl,sg,"Sig",c,"r",r,"area",round(sum(sl)*sum(c)*r*r,2),"| max theta1(g=0)",round(T[0,0].max(),2),"-> (g=2)",round(T[-1,0].max(),2),
              "| rise theta1",round(rise[0].max(),3),"at theta1=",round(T[0,0,i],2),"| rise theta2",round(rise[1].max(),3),"at theta2=",round(T[0,1,j],2),flush=True)
