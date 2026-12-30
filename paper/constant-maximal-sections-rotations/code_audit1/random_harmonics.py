# Curated by Paata Ivanisvili
# d=3: phi=sum_j g_j P_l(<x,xi_j>) in H_l; V_phi(u) for many directions u; mean against 2 pi (P_l'(1)-P_l'(0)^2), relative oscillation against l^{-1/2}
import numpy as np
from numpy.polynomial import legendre as L
rng=np.random.default_rng(3)
def sph(n):
    x=rng.normal(size=(n,3)); return x/np.linalg.norm(x,axis=1)[:,None]
for l in (7,15,31,61):
    c=np.zeros(l+1); c[l]=1; dc=L.legder(c); J=700
    v=2*np.pi*(l*(l+1)/2-L.legval(0,dc)**2); R=[];Ms=[]
    for rep in range(3):
        xi=sph(J); g=rng.normal(size=J)/np.sqrt(J/(2*l+1))      # E phi^2 = (2l+1)/J * J * 1/(2l+1) = 1
        U=sph(50); V=[]
        for u in U:
            a=np.cross(u,[.3,.5,.81]); a/=np.linalg.norm(a); b=np.cross(u,a); t=2*np.pi*np.arange(4*l+4)/(4*l+4)
            th=np.outer(np.cos(t),a)+np.outer(np.sin(t),b)
            X=L.legval(th @ xi.T,dc) @ (g*(xi @ u)); V.append(2*np.pi*X.var())
        V=np.array(V); R.append(V.std()/V.mean()); Ms.append(V.mean())
    print('l=%d mean V / formula %.3f   std over directions / mean %.3f   times sqrt(l) %.2f'%(l,np.mean(Ms)/v,np.mean(R),np.mean(R)*np.sqrt(l)))
