# Curated by Paata Ivanisvili
import numpy as np
rng=np.random.default_rng(1); I=[1,0,3,2]; J=[2,3,0,1]; n=200000; X=np.exp(rng.normal(size=(n,4))*.7); q=2+rng.exponential(3,size=(n,1)); m=(q-1)[:,0]
g=X; G=g**(q-1); w=g**(q-2); Di=(g-g[:,I])/2; Dj=(g-g[:,J])/2; Ei=(G-G[:,I])/2; Ej=(G-G[:,J])/2; T=np.stack([Ei*Ej/w,(q-2)/2*(Di*Ej+Dj*Ei),-(q-1)*w*Di*Dj]); t=T.sum(0).sum(1); sc=np.abs(T).sum(0).sum(1)
a,b,c,d=g.T; P=b/a; S=c/a; k=a*d/(b*c); c1=(m-1)*k-m+k**(1-m); c2=k**m-1-m*(k-1); c3=(m-1)*k**m-m*k**(m-1)+1; r=a**q[:,0]/4*(c1*P*S+c2*(P*S**m+P**m*S)+c3*P**m*S**m)
e=np.abs(t-r)/sc; print("relative error: median %.2e max %.2e"%(np.median(e),e.max()),"| min c1,c2,c3",c1.min(),c2.min(),c3.min(),"| min t/scale",(t/sc).min())
