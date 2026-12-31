# Curated by Paata Ivanisvili
# Coarse scan of S in log-polar coordinates (exploration, not rigorous).
import numpy as np, sys
from ev import Cert
def chunk(C,x1,rho,m=4000):
    return np.concatenate([C.S(x1[i:i+m],rho[i:i+m]) for i in range(0,len(x1),m)])
def polar(C,center,rs,ths):
    R,TH=np.meshgrid(rs,ths,indexing='ij'); u=R*np.cos(TH); v=R*np.sin(TH)
    x1=u if center==1 else u-1
    return R,TH,x1.ravel(),v.ravel()
for n in sys.argv[1]:
    C=Cert(n)
    for s in [max(4/3,C.sm-C.hw),C.sm,C.sm+C.hw]:
        C.setup(s); q=C.q; th=np.linspace(0,np.pi,61)
        # near x: r in [1e-9, 0.5]
        rs=np.exp(np.linspace(np.log(1e-9),np.log(0.5),500)); R,TH,x1,v=polar(C,1,rs,th)
        F=(chunk(C,x1,v)*(R.ravel())**(2*q)).reshape(R.shape); i=np.unravel_index(np.argmin(F),F.shape)
        print(n,'s=%.5f'%s,'near x  : min |y-x|^2q S = %.6f at r=%.3e th=%.3f'%(F[i],R[i],TH[i]))
        # near 0: r in [1e-9,0.5]
        rs=np.exp(np.linspace(np.log(1e-9),np.log(0.5),500)); R,TH,x1,v=polar(C,0,rs,th)
        F=(chunk(C,x1,v)*(R.ravel())**(s/2)).reshape(R.shape); i=np.unravel_index(np.argmin(F),F.shape)
        print('            near 0  : min |y|^{s/2} S = %.6f at r=%.3e th=%.3f'%(F[i],R[i],TH[i]))
        rs=np.exp(np.linspace(np.log(0.4),np.log(1e7),500)); R,TH,x1,v=polar(C,0,rs,th)
        G=chunk(C,x1,v).reshape(R.shape); F=G*R**(2*q)*np.minimum(1,np.hypot(R*np.cos(TH)-1,R*np.sin(TH)))**(2*q)
        i=np.unravel_index(np.argmin(F),F.shape)
        print('            outside : min |y|^2q min(1,|y-x|)^2q S = %.6f at r=%.3e th=%.3f'%(F[i],R[i],TH[i]))
