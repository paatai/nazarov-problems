# Curated by Paata Ivanisvili
# d = 3: sup |S psi| for the wave of zero_order.py, u taken near the critical directions eta_1(theta); expected decay lambda^{-1/2}.
# second wave: phase theta_1 (great circle {theta_1 = 0} is a level set): caustic at u = e_1, no decay.
import numpy as np, re
src=open('zero_order.py').read().split('for lam in (12,24,48):')[0]; exec(src)
rng=np.random.default_rng(0)
for lam in (48,96,192,384,768):
    m=int(max(1440,24*lam)); best=0
    for _ in range(40):
        r=0.45*np.sqrt(rng.random(40)); t=2*pi*rng.random(40); a=0.7+r*np.cos(t); b=0.6+r*np.sin(t)
        q=1+a*a+b*b; p=np.stack([2*a/q,2*b/q,(2-q)/q],-1); z=1+p[:,2]
        e=np.stack([np.ones(40),0*a,-a],-1)/z[:,None]; e=e-(e*p).sum(1)[:,None]*p; e/=np.linalg.norm(e,axis=1)[:,None]
        th=circle(e,m); k=du(lambda s:psi(s,lam),th,e[:,None,:],h=1e-5); best=max(best,np.abs(2*pi/m*k.sum(1)).max())
    th=circle(np.array([[1.0,0,0]]),m); c=np.abs((np.cos(lam*th[...,0])).mean()*2*pi)
    print('lambda=%d sup|S psi|=%.4f  times sqrt(lambda)=%.2f ; wave with phase theta_1 at u=e_1: %.3f'%(lam,best,best*np.sqrt(lam),c))
