# Curated by Paata Ivanisvili
# (A) Lemma 6.1(a): |Q(r)-J(r)|_{l2(Z)} * N^2/(r+r^3) must stay bounded for 0<r<pi N.
# (B) Lemma 8.1: geodesic distance on the sphere of radius N against the Euclidean one in
#     normal coordinates about q, for |x|<=1, |z|=r (discs about x != q).
import numpy as np
from scipy.special import jv
def Q(n,theta):
    # normalized: Q_k = sqrt((n-k)!/(n+k)!) P_n^k(cos theta), positive near 0; downward-stable via ODE-free recurrence in degree
    x=np.cos(theta); s=np.sin(theta); out=np.zeros(n+1)
    logc=0.0
    for k in range(n+1):
        if k>0: logc+=0.5*np.log((2*k-1)/(2.0*k))
        # start: P_k^k normalized = prod sqrt((2j-1)/(2j)) s^k
        lp=logc+(k*np.log(s) if k>0 else 0.0)
        if lp<-600: out[k]=0.0; continue
        p0=np.exp(lp); pm=0.0
        for m in range(k,n):
            a=(2*m+1)/np.sqrt((m+1)**2-k*k); b=np.sqrt(m*m-k*k)/np.sqrt((m+1)**2-k*k)
            p0,pm=a*x*p0-b*pm,p0
        out[k]=p0
    return out
print('(A) n, r, |Q|^2 (must be 1), ratio |Q-J| N^2/(r+r^3)')
worst=0
for n in (20,60,200,500):
    N=n+0.5
    for r in (0.5,2,5,10,0.25*N,0.5*N,1.0*N,2.0*N,3.0*N):
        if r>=np.pi*N: continue
        q=Q(n,r/N); ks=np.arange(0,n+1); w=np.where(ks==0,1,2)
        K=int(max(n,r)+60); kk=np.arange(0,K+1); J=jv(kk,r); qq=np.zeros(K+1); qq[:n+1]=q
        ww=np.where(kk==0,1,2); d=np.sqrt((ww*(qq-J)**2).sum()); ratio=d*N*N/(r+r**3); worst=max(worst,ratio)
        print(n,round(r,2),round((w*q*q).sum(),9),round(ratio,5))
print('largest ratio',round(worst,4))
print('(B) max over angle of |d_X(x,z)-|x-z||, |x|=1, against r/N^2')
for N in (1e3,1e4):
    for r in (3,30,0.1*N):
        om=np.linspace(0,2*np.pi,721); a=1/N; b=r/N
        import mpmath as mp
        mp.mp.dps=40; m=0
        for o in om[::12]:
            c=mp.cos(a)*mp.cos(b)+mp.sin(a)*mp.sin(b)*mp.cos(o)
            dx=N*mp.acos(c); de=mp.sqrt(1+mp.mpf(r)**2-2*r*mp.cos(o)); m=max(m,abs(dx-de))
        print(int(N),r,mp.nstr(m,4),'ratio to r/N^2:',mp.nstr(m*N*N/r,4))
