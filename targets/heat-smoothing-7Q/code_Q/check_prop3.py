# Curated by Paata Ivanisvili
# N213, Line Q: numerical check of Proposition 3 of constructor_Q.md (m = 2, n = 1, Gauss space): sum q_{j+1} E R_j >= 0 if rho_j = lambda^j; random positive g. uses gauss() of check_m2.py
import numpy as np, warnings; warnings.filterwarnings('ignore')
s=open('check_m2.py').read(); exec(s[:s.index("rng=np.random.default_rng(1)")]); i=s.index("def gauss("); j=s.index("for p in [((1.5,1.4,1.3)"); exec(s[i:j])
rng=np.random.default_rng(12)
for r in (1.3,1.5,1.7):
    for lam in (1.,3.,10.,30.):
        v=[]
        for k in range(6):
            R1,R2=rng.uniform(.1,.9,2); a,b=gauss((r,r,r),(1.,lam,lam**2),R1,R2,rng,M=90,X=11.,sc=.5)
            if np.isfinite(a): v.append((a,b))
        v=np.array(v); print('r %.1f lambda %4.0f: min of sum q E R_j = %.5f (Hessian formula %.5f), %d samples'%(r,lam,v[:,0].min(),v[:,1].min(),len(v)))
