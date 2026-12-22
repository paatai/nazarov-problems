# Curated by Paata Ivanisvili
# Statement 1: formula (2.3) for b_l against direct quadrature of the kernel, for three cut-offs r = |z|/|y| <= rcut.
# The part r > rcut is dropped; for even l the integrand decays like exp(-t), so the discrepancy should scale like 1/rcut.
import numpy as np
from scipy.special import loggamma, gamma, eval_gegenbauer
from numpy.polynomial.legendre import leggauss
def R(l,s,d,t):
    return np.exp(loggamma((l+s-1j*t)/2)+loggamma((l-1+1j*t)/2)-loggamma((l+d-s+1j*t)/2)-loggamma((l+d+1-1j*t)/2))
def formula(l,s,d,al,be,t):                       # 2 pi b_l
    C0=np.pi**(d/2)*gamma((d-s+1)/2)/gamma((s-1)/2)
    return 2*np.real((al+be-1j*al*t)*(-C0/(s-1))*R(l,s,d,t))
x,w=leggauss(60)
def panels(e):
    return (np.concatenate([(p+r)/2+(r-p)/2*x for p,r in zip(e[:-1],e[1:])]),np.concatenate([(r-p)/2*w for p,r in zip(e[:-1],e[1:])]))
def graded(b,n=30,q=0.45): return panels([0]+[b*q**k for k in range(n)][::-1])
def direct(l,s,d,al,be,taus,rcut):
    T1,W1=graded(1.0); T2,W2=panels(np.linspace(1,np.log(rcut),12)); T=np.concatenate([T1,T2]); WT=np.concatenate([W1,W2])
    ph,wp=graded(np.pi)
    P=np.cos(l*ph) if d==2 else eval_gegenbauer(l,(d-2)/2,np.cos(ph))/eval_gegenbauer(l,(d-2)/2,1.0)
    Sd=2*np.pi**((d-1)/2)/gamma((d-1)/2); r=np.exp(T)[:,None]; c=np.cos(ph)[None,:]
    D=np.sqrt((r-1)**2+4*r*np.sin(ph[None,:]/2)**2); Phi=lambda q:-q**(1-s)/(s-1)
    k=al*((1-r*c)-(r*c-r*r)*r**(-s-1))*D**(-s-1)+be*((Phi(D)-Phi(r))+r**(-s-1)*(Phi(D)-Phi(1.0)))+(al+be)*r*c*r**(-s-1)
    kl=Sd*(k*r**s*(P*np.sin(ph)**(d-2)*wp)[None,:]).sum(1)
    return np.array([2*np.sum(WT*kl*np.cos(t*T)) for t in taus])
taus=[0.0,0.3,1.0,3.0]; cuts=[3e4,3e5,3e6]; worst={c:(0,None) for c in cuts}; worstodd={c:0 for c in cuts}
for (s,d) in ((2.5,4),(1.4,2),(3.7,6),(5.0,12)):
    for l in range(4):
        for al,be in ((1,-1),(1,0.5)):
            f=np.array([formula(l,s,d,al,be,t if t else 1e-6) for t in taus])
            for c in cuts:
                e=np.abs(f-direct(l,s,d,al,be,taus,c)).max()
                if e>worst[c][0]: worst[c]=(e,(s,d,l,al,be))
                if l%2: worstodd[c]=max(worstodd[c],e)
for c in cuts: print('cut-off r<=%.0e: largest |formula-quadrature| %.2e at (s,d,l,alpha,beta)=%s; odd l only: %.2e'%(c,*worst[c],worstodd[c]))
