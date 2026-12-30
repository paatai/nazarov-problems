# Curated by Paata Ivanisvili
# |Sigma| and g fixed, gap moved from the middle to the end (sigma_2 -> 0). Prediction (kappa >= 0): theta_1 increases on S, theta_2 decreases on S and off S.
# Reported: largest violation of each monotonicity (max over x of the largest drop of theta_1 / rise of theta_2 along the path), and the total change.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from conv_test import build
from theta_test import canon
def viol(T,sgn):
    # largest move against the direction sgn along axis 0
    run=T[0].copy(); v=np.zeros(T.shape[1:])
    for k in range(1,len(T)):
        v=np.maximum(v,sgn*(run-T[k])); run=np.maximum(run,T[k]) if sgn>0 else np.minimum(run,T[k])
    return v
fr=np.linspace(.5,.97,25)   # sigma_1/|Sigma|
cases=[([1.4,.6],[.2]),([1.,1.],[.5]),([.7,.6,.7],[.05,.4]),([.9,.3,.8],[.2,.3])]
for sl,sg in cases:
    for g in [.1,.4]:
        for r in [1.8,2.2,2.6]:
            S=build(np.array(sl)*r,np.array(sg)*r); L=S[-1][1]-S[0][0]
            xs=np.concatenate([np.linspace(a+.03*(b-a),b-.03*(b-a),15) for a,b in S])
            gaps=[(S[i][1],S[i+1][0]) for i in range(len(S)-1)]
            ts=np.concatenate([np.linspace(a+.1*(b-a),b-.1*(b-a),4) for a,b in gaps]+[S[-1][1]+L*np.array([.03,.1,.25,.5]),S[0][0]-L*np.array([.03,.1,.25,.5])])
            X=np.concatenate([xs,ts]); n=len(xs); T=[]
            for f in fr:
                Sig=build(np.array([f,1-f])*r,np.array([g])*r); T.append(canon(S,Sig,X)[0][:2])
            T=np.array(T); t1=T[:,0,:n]; t2=T[:,1,:n]; out=np.maximum(T[:,1,n:],0)
            print("S",sl,sg,"g",g,"area",round(2*r*r,1),"| th1 on S: drop %.2f (total change %.2f..%.2f)"%(viol(t1,1).max(),(t1[-1]-t1[0]).min(),(t1[-1]-t1[0]).max()),
                  "| th2 on S: rise %.2f (total %.2f..%.2f)"%(viol(t2,-1).max(),(t2[-1]-t2[0]).min(),(t2[-1]-t2[0]).max()),
                  "| th2+ off S: rise %.2f (max value %.2f -> %.2f)"%(viol(out,-1).max(),out[0].max(),out[-1].max()),flush=True)
