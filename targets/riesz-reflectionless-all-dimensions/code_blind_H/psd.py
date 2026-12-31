# Curated by Paata Ivanisvili
# Sanity test of (H1), (H2) on pairs (the limit of infinitely many extra dimensions): smallest eigenvalue of the normalized matrices.
import numpy as np
rng=np.random.default_rng(5)
def mats(p,q,z,h2,a=0.3,tau=0.2):
    n0=p-q; T=z**2+h2; D2=(z[:,None]-z[None])**2+h2[:,None]+h2[None]; f=T**-p
    K=0.25*(f[:,None]-f[None])*(T[:,None]-T[None])*D2**(-q-1)+p/(4*q)*(f[:,None]+f[None])*D2**-q-n0/(4*q)*(f[:,None]*(T**-q)[None]+f[None]*(T**-q)[:,None])
    H=((z-a)**2+h2+tau)**-q; return K,(H[:,None]+H[None])*D2**-q
def mine(K): d=np.sqrt(np.abs(np.diag(K))); M=K/d[:,None]/d[None]; return np.linalg.eigvalsh(M)[0]
def sample(n=120): r=np.exp(rng.uniform(-6,6,n)); t=rng.uniform(0,np.pi,n); return r*np.cos(t),(r*np.sin(t))**2+1e-3*r**2
for (p,q) in [(7/6,5/6),(1.1856,0.8144),(2,1.2),(0.7,0.1),(1.9,0.95),(0.4,0.3)]:
    mk=min(mine(mats(p,q,*sample())[0]) for _ in range(20)); mh=min(mine(mats(p,q,*sample())[1]) for _ in range(20)) if q<=1 else float('nan')
    print('p=%.4f q=%.4f p-q=%.3f: min eig K0 %.2e, H-term %.2e'%(p,q,p-q,mk,mh))
print('outside the hypotheses:')
for (p,q) in [(1.6,0.3),(3.5,2.9)]: print('p=%.2f q=%.2f p-q=%.2f: min eig K0 %.2e'%(p,q,p-q,min(mine(mats(p,q,*sample())[0]) for _ in range(20))))
for q in (1.5,2.5): print('q=%.2f: min eig H-term %.2e'%(q,min(mine(mats(q+0.5,q,*sample())[1]) for _ in range(20))))
