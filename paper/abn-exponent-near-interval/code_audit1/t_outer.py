# Curated by Paata Ivanisvili
# Lemma 5.5: total measure g of the components of E at a distance >= rho from K against 2 d(E); random sets.
import numpy as np
from martin import Martin
rng=np.random.default_rng(3)
for eta0 in (1e-2,1e-3,1e-4):
    w=0
    for tr in range(400):
        rho=10**rng.uniform(-1.5,0); eta=eta0*rho; k=rng.integers(1,5); l=rng.dirichlet(np.ones(k))*eta; comps=[(-.5,.5)]; pos=[]
        for i in range(k):
            for _ in range(200):
                d=rho*(1+rng.exponential(.3)*rng.integers(0,2))+rng.uniform(0,3*eta); sg=rng.choice([-1,1]); x=sg*(.5+d+l[i]/2)
                if all(abs(x-p)>(l[i]+q)/2*1.0001 for p,q in pos): pos.append((x,l[i])); comps.append((x-l[i]/2,x+l[i]/2)); break
        m=Martin(comps,100); w=max(w,(m.meas()-1)/(2*(m.meas()-2*m.max())))
    print("eta =",eta0,"* rho: largest g/(2 d(E)) =",round(w,4),"(must be <=1 for small eta)")
