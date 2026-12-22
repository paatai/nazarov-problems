# Curated by Paata Ivanisvili
# Theorem 2: small-ball probabilities for structured polynomials with at most d active variables, n growing. Evidence only.
import numpy as np
rng=np.random.default_rng(7); S=200000; eps=np.array([.3,.1,.03,.01,.003,.001])
def show(name,f,l2):
    a=np.abs(f)/l2; p=[(a<=e).mean() for e in eps]
    q=[x for x in zip(eps,p) if x[1]>20/S]; s=np.polyfit(np.log([x[0] for x in q[-3:]]),np.log([x[1] for x in q[-3:]]),1)[0] if len(q)>=3 else float('nan')
    print(f"{name:46s} P(|f|<=eps||f||):",' '.join(f'{x:.5f}' for x in p),f" local exponent {s:.2f}")
print('eps =',eps)
z=lambda n: np.exp(2j*np.pi*rng.random((S,n)))
for D in (1,2):
    for d in (1,2,3):
        Z=z(d); f=np.prod((1-Z)**D,axis=1); show(f"prod_(i<={d}) (1-z_i)^{D}",f,np.sqrt((abs(f)**2).mean()))
for n in (2,8,32,128):
    Z=z(n); Y=Z.sum(1)/np.sqrt(n)
    f=(Y**2-(Z**2).sum(1)/n); show(f"d=2: off-diagonal part of (sum z/sqrt n)^2, n={n}",f,np.sqrt((abs(f)**2).mean()))
    R=Z.real.sum(1)/np.sqrt(n/2); q=(Z.real**2).sum(1)/(n/2); f=R**2-q; show(f"d=2, real: (sum cos)^2 - diagonal, n={n}",f,np.sqrt((abs(f)**2).mean()))
for n in (4,16,64):
    # small top-degree part, lower part with a multiple zero
    Z=z(n); W=(Z[:,:n//2]*Z[:,n//2:]).sum(1)/np.sqrt(n//2)
    for t in (.3,.1,.03): f=t*W+(1-Z[:,0])*(1-Z[:,1])/2; show(f"d=2: {t}*chaos+(1-z1)(1-z2)/2, n={n}",f,np.sqrt((abs(f)**2).mean()))
