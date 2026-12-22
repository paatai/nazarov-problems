# Curated by Paata Ivanisvili
# Numerical test of Lemma 32 of NOTE_R5.md (second formula) for the body h_K = 1+0.04 F-0.006 (2F^2-1) in R^5, units kappa_4 = 1: orbit by orbit against radial integration in the hyperplane;
# and of the case y=y' of (I): M0(tau) = -m(x,x;u_s,tau) >= 0.05 min(tau^2,1).
import numpy as np
from two_angle import Pair, sphere, deg
from constant_brightness import Sect
import numpy.polynomial.chebyshev as Ch
A_,B_=.04,.006; a=np.zeros(8); a[0]=1; a[1]=A_; a[2]=-B_     # h=sum a_k T_k(cos 3 theta)
S=Sect(a); A,w=sphere(110); g,gw=np.polynomial.legendre.leggauss(24); th=np.pi/6*(1+g); wt=np.pi/6*gw
h=1+A_*np.cos(3*th)-B_*np.cos(6*th); h1=-3*A_*np.sin(3*th)+6*B_*np.sin(6*th); h2=-9*A_*np.cos(3*th)+36*B_*np.cos(6*th)
r0=h+h2; rk=[h+h1/np.tan(th-k*np.pi/3) for k in range(3)]; dens=r0*rk[0]*rk[1]*rk[2]*np.sin(3*th)*wt; nrm=(np.sin(3*th)*wt).sum()     # dH^4/|S^4| = dens/nrm
yN=th-np.pi/6; al=np.arctan2(h1,h); yx=yN+al; rr=np.hypot(h,h1)
c=(8*np.pi**2/3)/(np.pi**2/2)      # |S^4|/kappa_4
for s in (.3,.8):
    eps=-np.arcsin(s)/3
    tot={t:0.0 for t in (-.1,.05,.2)}
    for i in range(len(th)):
        P=Pair(yx[i],yN[i],A,w); m=P.m(eps,np.array(list(tot))/rr[i])
        for t,v in zip(tot,m): tot[t]+=dens[i]/nrm*c*v
    # angle convention: F(u)=cos 3 tau with tau=pi/6+y ; y of u_eps : F=-sin(3 eps)
    ta=np.pi/6+eps
    for t in tot: print('s=%.1f t=%5.2f: orbit by orbit %.7f, direct %.7f'%(s,t,tot[t],S.A(ta,t)-S.A(ta,0.0)))

ts = np.concatenate([-np.geomspace(.02, 1.2, 12), np.geomspace(.02, 1.2, 12)]); lo = 9
for y in (-30, -28, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 28, 30):
    P = Pair(y*deg, y*deg, A, w)
    for s in (.01, .1, .3, .5, .7, .9, .99): lo = min(lo, (-P.m(-np.arcsin(s)/3, ts)/np.minimum(ts**2, 1)).min())
print('min of M0(tau)/min(tau^2,1) on a grid of (y,s,tau): %.3f (needed: 0.05)' % lo)
