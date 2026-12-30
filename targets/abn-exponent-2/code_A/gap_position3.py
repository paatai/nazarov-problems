# Curated by Paata Ivanisvili
# Trajectory (theta_1, theta_2, theta_0) at the point x of S with the worst drop of theta_1, along the path of the gap.
import os
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
from conv_test import build
from theta_test import canon
fr=np.linspace(.5,.97,25); r=2.6
for sl,sg,g in [([1.4,.6],[.2],.1),([1.,1.],[.5],.1),([.7,.6,.7],[.05,.4],.1),([.9,.3,.8],[.2,.3],.1)]:
    S=build(np.array(sl)*r,np.array(sg)*r); xs=np.concatenate([np.linspace(a+.03*(b-a),b-.03*(b-a),15) for a,b in S]); lab=np.concatenate([np.full(15,i) for i in range(len(S))])
    T=np.array([canon(S,build(np.array([f,1-f])*r,np.array([g])*r),xs)[0] for f in fr]); U=T[:,0]; D=np.maximum.accumulate(U,axis=0)-U
    k,j=np.unravel_index(np.argmax(D),D.shape); k0=int(np.argmax(U[:k+1,j])); i=lab[j]; a,b=S[i]
    print("S",sl,"g",g,"area 13.5: drop %.2f at x in component %d, relative position %.2f, from sigma_1/|Sigma|=%.2f to %.2f"%(D[k,j],i,(xs[j]-a)/(b-a),fr[k0],fr[k]))
    print("   th1",np.round(T[k0:k+3,0,j],2)); print("   th2",np.round(T[k0:k+3,1,j],2)); print("   th0",np.round(T[k0:k+3,2,j],2),flush=True)
