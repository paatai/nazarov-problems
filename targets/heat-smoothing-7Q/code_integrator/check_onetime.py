# Curated by Paata Ivanisvili
# N213, integrator: test of inequality (4.1) and of the bound (5.2) of paper/heat-smoothing-iterated-averages in dimension one (exact quadrature, q = 3, 5).
# lambda_0 = 5.25 (q = 3) and 6.75 (q = 5) are the numerical values found by the hostile auditor (lambda0.py). Sanity check only.
import numpy as np
from numpy.polynomial import hermite_e as He, polynomial as Po
rng=np.random.default_rng(3); worst=(np.inf,None); worst2=(np.inf,None)
def P(c,T): h=He.poly2herme(c); return He.herme2poly(h*np.exp(-T*np.arange(len(h))))
for q,m,lam in((3,1,5.25),(5,2,6.75)):
    r=q**(1/(m+1)); Lam=sum(lam**j*(q-r**j) for j in range(m+1)); cs=1/(np.e*(1+4*Lam))
    for d in(1,2,4,7):
        z,w=He.hermegauss(min(170,q*(d+6)+3)); w=w/w.sum()
        for trial in range(60):
            k=np.arange(d,d+rng.integers(1,6)); a=np.zeros(k[-1]+1); a[k]=rng.normal(size=len(k))/np.sqrt([float(np.prod(np.arange(1,i+1.))) for i in k])
            if trial%3==0: a[k]*=[(-1)**i*rng.random() for i in k]
            u=He.herme2poly(a); du=Po.polyder(u)
            for T in(.01,.05,.2,1.):
                ell=np.log(np.e/T)*rng.choice([.5,1,2]); g=P(Po.polymul(u,u),T); J=P(Po.polymul(du,du),T)
                G,JJ,dG=(Po.polyval(z,c) for c in(g,J,Po.polyder(g)))
                R=d*(1-np.exp(-2*T))**(1/ell)*(w*G**q).sum(); Lh=(w*G**(q-1)*JJ).sum()+(1+ell)*Lam/2*(w*G**(q-2)*dG**2).sum()
                worst=min(worst,(Lh/R,(q,d,T)))
                h=np.log(np.e/T); Pu=Po.polyval(z,He.herme2poly(a*np.exp(-T*np.arange(len(a))))); n0=(w*Po.polyval(z,u)**(2*q)).sum(); n1=(w*Pu**(2*q)).sum()
                worst2=min(worst2,(-np.log(n1/n0)/(2*q)/(cs*d*T/(4*h)),(q,d,T)))
print('smallest left/right in (4.1):',worst); print('smallest (decay)/(bound) in (5.2):',worst2)
