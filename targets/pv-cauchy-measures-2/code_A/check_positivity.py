# Curated by Paata Ivanisvili
# Lemma 3.1: S(x,y,z) >= 0 for constant Phi, and S >= -C*delta/Phi^2 for delta-Lipschitz Phi.
import numpy as np
rng=np.random.default_rng(1)
def chi(t):
    s=np.clip(t-1,0,1)
    return s*s*(3-2*s)
def S(p,phi):
    x,y,z=p; a,b,c=phi
    def k(u,v,pu,pv):
        d=u-v; return chi(np.abs(d)/(0.5*(pu+pv)))/d
    return np.real(k(x,y,a,b)*np.conj(k(x,z,a,c))+k(y,x,b,a)*np.conj(k(y,z,b,c))+k(z,x,c,a)*np.conj(k(z,y,c,b)))
n=4000000
scale=np.exp(rng.uniform(-1,2,n))
p=(rng.normal(size=(3,n))+1j*rng.normal(size=(3,n)))*scale
flat=rng.random(n)<0.4
p[:,flat]=p[:,flat].real+1j*p[:,flat].imag*10.0**rng.uniform(-6,0,flat.sum())
print("constant Phi: min S = %.3e"%S(p,np.ones((3,n))).min())
for delta in (0.01,0.003,0.001):
    u=rng.normal(size=(2,n)); u/=np.hypot(u[0],u[1])
    phi=1+delta*(u[0]*(p-p[0]).real+u[1]*(p-p[0]).imag)      # delta-Lipschitz, Phi(x)=1
    ok=(phi>0.05).all(axis=0)
    s=S(p[:,ok],phi[:,ok]); d=np.max(np.abs(p[:,ok]-p[0,ok]),axis=0)
    print("delta=%.3f: min S/delta = %.3f, min S for diam>3: %.3e"%(delta,s.min()/delta,s[d>3].min()))
