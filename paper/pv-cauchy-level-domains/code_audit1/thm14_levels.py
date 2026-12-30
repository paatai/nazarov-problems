# Curated by Paata Ivanisvili
# Theorem 1.4 (constant 8): level domains at an atom with infinitely many small atoms accumulating at it.
# nu = delta_0 + sum_k m_k delta_{w_k}, w_k = 2^-k e^{i th_k}, m_k = 0.3*4^-k (k = 1..60), plus three atoms far away.
# D_t(0) is computed by a flood fill on a polar grid that is refined in the annulus | |y|/rho - 1 | < 6|c|rho/m;
# |D_t sym.diff. (-D_t)| / r_t^3 is compared with 8|c|/m for 12 random levels t in each interval.
import numpy as np
from scipy import ndimage
rng=np.random.default_rng(5)
K=np.arange(1,61); th=rng.uniform(0,2*np.pi,60)
w=np.concatenate([2.0**(-K)*np.exp(1j*th),[1.3+0.4j,-0.9+1.1j,0.2-1.7j]]); mk=np.concatenate([0.3*4.0**(-K),[0.7,0.2,0.5]])
m=1.0; c=-np.sum(mk/w)
print('8|c|/m = %.4f'%(8*abs(c)/m))
nr,nt=1200,1440
for e in [4,6,8,10,12]:
    out=[]
    for t in -m*np.log(2.0)*(e+rng.uniform(0,1,12)):        # level t+U0, so rho = e^{t/m}
        rho=np.exp(t/m); d=min(0.9,6*abs(c)*rho/m)
        r=rho*(1-d+2*d*(np.arange(nr)+0.5)/nr); ph=(np.arange(nt)+0.5)*2*np.pi/nt
        y=r[:,None]*np.exp(1j*ph)[None,:]
        F=m*np.log(np.abs(y))
        for wj,mj in zip(w,mk): F=F+mj*(np.log(np.abs(y-wj))-np.log(abs(wj)))
        S=F<t; assert S[0].all()
        lab,n=ndimage.label(np.concatenate([S,S],axis=1)); D=(lab==lab[0,0]); D=D[:,:nt]|D[:,nt:]
        assert not D[-1].any()
        dA=(r*(2*d*rho/nr)*(2*np.pi/nt))[:,None]
        area=np.pi*(rho*(1-d))**2+np.sum(D*dA); asym=np.sum((D^np.roll(D,nt//2,axis=1))*dA)
        out.append(asym/np.sqrt(area/np.pi)**3)
    print('rho in (2^-%d, 2^-%d): ratios'%(e+1,e),np.round(np.sort(out),3))
