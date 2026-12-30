# Curated by Paata Ivanisvili
# Test of Lemma S3 / S7(ii) on examples with several components: K = p^{-1}([1,2]), m = 1, J = R/2pi.
# The line v = (al+2 pi k)/q (q = deg p) is the lift, starting on sheet k at infinity, of zeta = 1.5+0.5 cosh(tau+i al), tau -> 0.
import numpy as np
def ends(c,AL,n=5000):
    q=len(c)-1; d=np.polyder(c); taus=np.concatenate([np.linspace(14,3,1200),np.linspace(3,0,n)])
    A=np.concatenate([AL,-AL])[:,None]; k=np.arange(q)[None,:]
    z=abs(1.5+0.5*np.cosh(taus[0]+1j*A))**(1/q)*np.exp(1j*(A+2*np.pi*k)/q)
    for t in taus:
        w=1.5+0.5*np.cosh(t+1j*A)
        for _ in range(3): z=z-(np.polyval(c,z)-w)/np.polyval(d,z)
    N=len(AL); return z[:N],z[N:]
def thetas(c,name):
    q=len(c)-1; crit=np.roots(np.polyder(c)); print(name,'critical values',np.round(np.polyval(c,crit),4))
    AL=np.linspace(0.05,np.pi-0.05,60); up,dn=ends(c,AL); out={}
    for i,al in enumerate(AL):
        th=[]
        for k in range(q):
            D=abs(up[i,k]-dn[i]); j=int(np.argmin(D))
            th.append((k+j)%q if D[j]<1e-5 else None)
        out.setdefault(tuple(th),[]).append(round(float(al),3))
    for t,a in out.items(): print('  theta*q/2pi for sheets 0..q-1:',t,' for al in [%.3f,%.3f]'%(a[0],a[-1]),flush=True)
thetas(np.array([1,0,0,1,0],float),'p=z^4+z:')
thetas(np.array([1,0,-1,0.1,0],float),'p=z^4-z^2+0.1z:')
thetas(np.array([1,0,0,0.3,0.2,0],float),'p=z^5+0.3z^2+0.2z:')
