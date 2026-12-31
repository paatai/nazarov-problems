# Curated by Paata Ivanisvili
# (a) finite_t control with larger t: the small negative margins of 5.2(b) must shrink like log t/t; (b) random test of Theorem 1.3 as it is used in Sections 5 and 6.
import numpy as np, sys
from finite_t import test,martin,aD
if sys.argv[1]=='a':
    for E,q,k in (([(-.5,.5)],.3,.2),([(0,.6),(.75,1.15)],.14,.04)):
        for t1,t2 in ((4,8),(8,16),(16,32)): test(E,q,k,t1,t2,neta=6)
else:
    rng=np.random.default_rng(2); mn=9; mn1=9; c=0
    for _ in range(4000):
        m=int(rng.integers(2,7)); L=rng.dirichlet(np.ones(m)*rng.choice([.5,1,4])); g=np.exp(rng.uniform(-4,1,m-1))
        if L.min()<.004: continue
        u=np.concatenate([[0],np.cumsum(L[:-1]+g)]); E=list(zip(u,u+L)); X,us=martin(E,900); M=np.array([z.max() for z in us]); cg=np.concatenate([[0],np.cumsum(g)])
        if abs(np.array([z[-1] for z in us])).max()>1e-3: continue
        c+=1
        for i in range(m):
            for j in range(m):
                if j==i: continue
                mn1=min(mn1,1-2*M[i]-2*aD(abs(cg[i]-cg[j]))*M[j])
                for l in range(j+1,m):
                    if l==i: continue
                    D=min(abs(cg[i]-cg[j]),abs(cg[i]-cg[l]),abs(cg[l]-cg[j])); mn=min(mn,1-2*M[i]-2*aD(D)*(M[j]+M[l]))
    print('Theorem 1.3 random sets',c,'min of right-left: three points',mn,' two points',mn1)
