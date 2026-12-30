# Curated by Paata Ivanisvili
# Pólya's inequality |{t real: |q(t)|<=c}| <= 4 (c/2)^(1/m), q monic with real zeros: end points of the set computed as roots of q=c and q=-c
import numpy as np
rng=np.random.default_rng(0); w=0
def meas(x,c):
    q=np.poly(x); r=[]
    for s in (c,-c):
        p=q.copy(); p[-1]-=s; z=np.roots(p); r+=list(z.real[np.abs(z.imag)<1e-6*(1+np.abs(z))])
    r=np.sort(r); tot=0
    for a,b in zip(r[:-1],r[1:]):
        if b>a and abs(np.prod((a+b)/2-x))<=c: tot+=b-a
    return tot
for k in range(20000):
    m=int(rng.integers(1,8)); x=np.sort(rng.normal(size=m))*rng.choice([.01,.3,1,3]); c=10**rng.uniform(-3,1.5)
    if k%5==0: x=np.cos(np.pi*(np.arange(m)+.5)/m); c=2*(1/2)**m*(1+rng.normal()*1e-3*(k%10==0))
    w=max(w,meas(x,c)/(4*(c/2)**(1/m)))
print('max ratio',w)
