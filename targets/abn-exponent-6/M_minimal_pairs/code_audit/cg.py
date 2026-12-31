# Curated by Paata Ivanisvili
# [CG]: J >= b(log(4b/c)-1.001), the bound of int_r^b, G<1 on the whole parameter range, and the exact criterion (1.1) instead of (1.2)
import numpy as np
from scipy.special import ellipk,ellipe
from scipy.integrate import quad
J=lambda c,b: b*(ellipk(1-c*c/b/b)-ellipe(1-c*c/b/b))
r=np.linspace(1e-6,1/100,2001); m=min(J(x,1.)-(np.log(4/x)-1.001) for x in r); print('min over c/b<=.01 of J/b-(log(4b/c)-1.001) = %.2e'%m)
q=np.linspace(1e-6,1,4001)[:-1]; ex=np.arccosh(1/q)-np.sqrt(1-q*q); print('min of bound-exact for int_r^b: %.2e'%min(np.log(2/q)-1+q*q-ex))
def G(p,h,u):
    th=np.exp(-u); s=th*h; H=p+2; b=10*p*H/s; r0=p+h/2; qq=(h/2)/r0; z=1+1/p; L=np.log(8*b/h)-1.001; N=np.log(2*b/r0)-1+(r0/b)**2
    return z/np.sqrt(1-qq*qq)*N/L+2*np.sqrt(z/(40*p*L))+z*s/(40*p*L)
print('G at h=1,u=u_p:',[round(G(p,1.,np.log(100)+2*(p-4)),4) for p in (4,5,10,100)])
best=(0,)
for p in np.r_[4+np.geomspace(1e-9,1e4,400)]:
    up=np.log(100)+2*(p-4)
    for h in np.r_[1.,np.geomspace(1e-12,1,60)]:
        for u in np.linspace(0,min(up,600),25): 
            g=G(p,h,u)
            if g>best[0]: best=(g,p,h,u)
print('max G over p in [4,1e4], h, u<=u_p: %.5f at p=%.3f h=%.3g u=%.3f (u_p=%.3f)'%(*best,np.log(100)+2*(best[1]-4)))
# exact version with exact zeta for BOTH cases: L has the longer hull (h=1, hull R = hR<=1) or R has (hR=1): A_x/( |S|/2 ) with |R| in [sigma,1]
def crit(p,h,hR,th,mR):
    s=th*h; mR=max(mR*hR,s)
    if mR>hR: return None
    z=np.sqrt((1+max(h,hR)/p)*(1+min(h,hR)/p)); be=.5*z*s; H=p+h+hR; r0=p+h/2; c=h/2; b0=10*p*(p+2)/s; v=9
    for b in b0*np.geomspace(.05,20,13):
        if b<=c*1.01: continue
        ga=be/J(c,b); psi=ga*quad(lambda x: np.sqrt((b*b-x*x)/(x*x-c*c)),r0,b,limit=200)[0] if b>r0 else 0
        v=min(v,(np.sqrt(.5*mR*H*ga)+.25*H*ga+psi)/(.5*s))
    assert be<=.5*(mR+s)*(1+1e-12); return v
rng=np.random.default_rng(1); w=(0,)
for _ in range(1500):
    p=4+rng.exponential(1.5)*rng.integers(0,2); up=np.log(100)+2*(p-4); th=np.exp(-up*rng.choice([0,1,rng.random()])); 
    if rng.random()<.5: h,hR=1.,rng.choice([1.,rng.random()])
    else: h,hR=10**(-3*rng.random()),1.
    x=crit(p,h,hR,th,rng.choice([1.,rng.random()]))
    if x and x>w[0]: w=(x,p,h,hR,th)
print('contents <= |S|/2 always; largest (bound for A_x - |R|/2)/(|L|/2) with exact J, psi, zeta, 1500 random cases incl. L with longer hull: %.4f at p=%.3f h=%.3g hR=%.3g theta=%.3g'%w)
