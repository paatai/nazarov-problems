# Curated by Paata Ivanisvili
# Where does the sign condition 0 < Theta_k(T;a,s) < pi of Lemma B1 hold for integer pairs (s,t), t = d-s >= 2?
# Theta_k = phi((k+s+a)/2)+phi((k+t-a)/2)-phi((k-1+a)/2)-phi((k+d+1-a)/2), phi(z) = Im log Gamma(z+iT).
import numpy as np
from scipy.special import loggamma, digamma
T=np.concatenate([np.geomspace(1e-3,1,160),np.geomspace(1.02,400,240)])
def phi(z):
    z=np.asarray(z,float)
    return np.where(z>0, loggamma(np.where(z>0,z,1.0)+1j*T).imag, loggamma(np.where(z>0,1.0,z+1)+1j*T).imag-np.arctan2(T,z))
def Theta(k,a,s,t): 
    d=s+t; return phi((k+s+a)/2)+phi((k+t-a)/2)-phi((k-1+a)/2)-phi((k+d+1-a)/2)
A=[0,.01,.05,.1,.25,.5,.75,.9,.99]
good=set(); info={}
for s in range(2,31):
    for t in range(2,31):
        mx=-9; mn=9; bad={}
        for k in range(0,41):
            for a in A:
                th=Theta(k,a,s,t); mn=min(mn,th.min()/T[th.argmin()] if th.argmin()<5 else th.min())
                e=(th-np.pi)/np.minimum(T,1)           # first order at T=0 for k=0
                if e.max()>-1e-9: bad.setdefault(k,[]).append((a,float(T[e.argmax()]),float(th.max()/np.pi)))
        dig=digamma(s/2)+digamma(t/2)<digamma((s+t+1)/2)+digamma(1.5)
        if not bad: good.add((s,t))
        info[s,t]=(bad,dig,mn)
print('min of Theta (>0 expected) over all cases:',min(v[2] for v in info.values()))
print('pairs with s<=t for which the condition holds and s>=4:',sorted(p for p in good if 4<=p[0]<=p[1]))
print('all pairs with min(s,t)<=3 hold:',all((s,t) in good for s in range(2,31) for t in range(2,31) if min(s,t)<=3))
print('symmetric:',all(((t,s) in good)==((s,t) in good) for s,t in info))
print('condition <=> digamma inequality (k=0,T->0,a=0):',all(((p in good)==info[p][1]) for p in info))
for p in [(6,6),(5,8),(4,12),(12,4),(7,7),(8,8),(10,10),(15,15)]:
    b=info[p][0]; print(p,'bad modes k:',sorted(b),'; k=0: values of a:',[x[0] for x in b.get(0,[])],'max Theta_0/pi (a=0): %.5f'%(Theta(0,0,*p).max()/np.pi),' range of T for a=0,k=0: %.3g..%.3g'%((lambda th:(T[th>np.pi].min(),T[th>np.pi].max()) if (th>np.pi).any() else (0,0))(Theta(0,0,*p))))
