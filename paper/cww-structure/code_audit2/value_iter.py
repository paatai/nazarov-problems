# Curated by Paata Ivanisvili
"""Independent of the paper: monotone value iteration from below for the least supersolution on [1,infinity).
Known data only: B(1)=1/2 and B=c*Phi on [sqrt3,inf) with c from Eriksson.  Between the nodes B is interpolated affinely in Phi (B is concave in Phi, so all iterates are <= B)."""
import numpy as np
from scipy.special import erfc
c=1.286112477438938998; s3=np.sqrt(3.); Phi=lambda x: np.sqrt(np.pi/2)*erfc(x/np.sqrt(2))
n=3001
# nodes: graded towards 1 and uniform
x=np.unique(np.concatenate([np.linspace(1,s3,n),1+(s3-1)*np.linspace(0,1,600)**2])); t=Phi(x); order=np.argsort(t); ts=t[order]
B=0.5+(c*Phi(s3)-.5)*(Phi(1.)-t)/(Phi(1.)-Phi(s3)); B[0]=.5; B[-1]=c*Phi(s3)
tau=np.concatenate([np.linspace(0,1,4001)[1:-1]**1.5]); tau=tau[tau<.95]
r=np.sqrt(1-tau**2)
A=(x[:,None]-tau)/r; C=(x[:,None]+tau)/r; tA=Phi(A); tC=Phi(C); okA=A>=1
def ev(tq,y,Bs): return np.where(y>=s3,c*tq,np.interp(tq,ts,Bs))
for it in range(400):
    Bs=B[order]; v=np.where(okA,.5*(ev(tA,A,Bs)+ev(tC,C,Bs)),-1); new=np.maximum(B,v.max(1)); d=(new-B).max(); B=new
    # concave majorant in Phi (B is concave in Phi) by a few sweeps of the upper hull
    pts=list(zip(ts,B[order])); hull=[]
    for q in pts:
        while len(hull)>1 and (hull[-1][1]-hull[-2][1])*(q[0]-hull[-2][0])<=(q[1]-hull[-2][1])*(hull[-1][0]-hull[-2][0]): hull.pop()
        hull.append(q)
    hx,hy=np.array(hull).T; B[order]=np.interp(ts,hx,hy)
    if d<1e-13: break
print("iterations",it,"last change",d)
paper={1.05:.4637180,1.1:.4292885,1.2:.3658957,1.3:.3095623,1.4:.2600733,1.5:.2153063,1.6:.1766489,1.7:.1436703}
for k,v in paper.items(): print(k,"value iteration %.9f"%np.interp(Phi(k),ts,B[order]),"paper %.7f"%v)
