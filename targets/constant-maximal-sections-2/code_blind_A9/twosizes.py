# Curated by Paata Ivanisvili
import numpy as np
from families import arc, quotient
A=arc('poly',np.random.default_rng(5)); Bl=arc('ball',np.random.default_rng(0))
S=lambda a: float(np.sum((421*(a[1]**2-3*a[0]**2)**11+2257.2*(a[1]**2-3*a[0]**2)**10*a[0]**2+3168*(a[1]**2-3*a[0]**2)**9*a[0]**4)*a[3]))
sa,sb=S(A),S(Bl); print('tau0 of the large slice alone', quotient([A],[lambda p:1.0]))
for rho in (0.1,0.05,0.02,0.01,0.005):
    out=[]
    for be in (0.02,0.05,0.1,0.15,0.2,0.3,0.5):
        W=be*(sa/sb)*rho**-23; q=quotient([A,Bl],[lambda p:1.0,lambda p,W=W,rho=rho: W*rho**p]); out.append(q[0])
    print('rho=%.3f  beta=0.02..0.5: '%rho,' '.join('%10.3g'%q for q in out))
