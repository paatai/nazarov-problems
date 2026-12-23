# Curated by Paata Ivanisvili
# Statement 1(ii): phases D_l(y), l<=4, on a grid. Tested for all pairs: D_l>0, D_2<=D_0, D_3<=D_1, D_4<=D_2; D_1<=D_0 if d-s>=1.
# F>=0: theta=pi-D_0 is nondecreasing in y and D_0,D_1<=pi.  F<0: max D_0>pi.
import numpy as np
from scipy.special import loggamma, digamma
y=np.concatenate([np.linspace(1e-6,5,4000),np.linspace(5,400,4000)])
H=lambda x: np.imag(loggamma(x+1j*y))
def Hx(x): return H(1.0)-np.pi/2 if x==0 else (H(0.5)-np.pi+np.arctan(2*y) if x==-0.5 else H(x))
D=lambda l,s,d: H((l+s)/2)+H((l+d-s)/2)-Hx((l-1)/2)-H((l+d+1)/2)
F=lambda s,d: digamma(1.5)+digamma((d+1)/2)-digamma(s/2)-digamma((d-s)/2)
eps=1e-9; cnt=dict(pairs=0,Fpos=0,Fneg=0,d1d0=0); fail=dict(pos=0,D2D0=0,D3D1=0,D4D2=0,D1D0=0,Fpos=0,Fneg=0)
for d in list(range(2,40))+[60,100,300]:
    for s in 1+(d-1)*np.arange(1,60)/60.:
        d0,d1,d2,d3,d4=[D(l,s,d) for l in range(5)]; cnt['pairs']+=1
        fail['pos']+=min(q.min() for q in (d0,d1,d2,d3,d4))<-eps
        fail['D2D0']+=(d2-d0).max()>eps; fail['D3D1']+=(d3-d1).max()>eps; fail['D4D2']+=(d4-d2).max()>eps
        if d-s>=1: cnt['d1d0']+=1; fail['D1D0']+=(d1-d0).max()>eps
        if F(s,d)>=0: cnt['Fpos']+=1; fail['Fpos']+=not(np.diff(d0).max()<eps and d0.max()<np.pi+eps and d1.max()<np.pi+eps)
        else: cnt['Fneg']+=1; fail['Fneg']+=not(d0.max()>np.pi)
print('counts',cnt); print('failures (tolerance 1e-9)',{k:int(v) for k,v in fail.items()})
print('F(4,11)=%.4f F(4,12)=%.4f F(5,7)=%.4f F(5,8)=%.4f F(6,6)=%.4f'%tuple(F(a,a+b) for a,b in ((4,11),(4,12),(5,7),(5,8),(6,6))))
