# Curated by Paata Ivanisvili
from lab import *
from t1 import bodies
import sys
from scipy.special import eval_legendre
rng=np.random.default_rng(1)
def lamk(k): return eval_legendre(k,0.)
KM=30
for name,K in bodies().items():
    K=pos(K); q,_=np.linalg.qr(rng.normal(size=(3,3)))
    d=data(K,2400,2,q); u=d['u']; h,r=d['h'],d['r']; psi=np.log(h); psi=psi-psi.mean(); phi=np.log(r); phi-=phi.mean()
    Dpsi=np.sum(d['gpsi']**2,1).mean(); Dphi=np.sum(d['gphi']**2,1).mean(); G=u@u.T; n=len(u)
    p0,p1=np.ones_like(G),G.copy(); S=0; used=0; out=[]
    for k in range(1,KM+1):
        if k%2==0:
            ps2=(2*k+1)*(psi@(p1@psi))/n**2; e=k*(k+1)*ps2/Dpsi; m2=(2*lamk(k))**2; out.append((k,round(e,3)))
            if k==2: e2=e
            S+=e/m2; used+=e
        p0,p1=p1,((2*k+1)*G*p1-k*p0)/(k+1)
    rest=max(0,1-used); S+=rest/(2*lamk(KM+2))**2
    print('%-16s Dphi/Dpsi %.3f  B: sum m^-2 E psi_k^2/Dphi = %.3f (k=2 part %.3f, rest %.3f)'%(name,Dphi/Dpsi,S*Dpsi/Dphi,e2,rest),out[1:7],flush=True)
