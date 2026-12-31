# Curated by Paata Ivanisvili : tests of Lemma G (pointwise), Cor. G1 and Lemma E(c)
import numpy as np
rng=np.random.default_rng(5)
def usolve(cells,h):
    D=(cells[:,None]-cells[None,:]).astype(float); A=-1/(np.pi*h)/(D**2-.25); return np.linalg.solve(A,np.ones(len(cells)))
h=1/600.
worst=-9; worstm=-9
for trial in range(60):
    m=rng.integers(2,6); L=rng.integers(20,200,m); g=np.maximum(1,(rng.exponential(1,m-1)*rng.choice([3,30,150])).astype(int))
    x=0; T=[]; 
    for i in range(m): T.append((x,x+L[i])); x+=L[i]+(g[i] if i<m-1 else 0)
    # new gaps between 0 and old gaps
    gn=np.array([rng.integers(0,gi+1) for gi in g]); s=np.concatenate([[0],np.cumsum(g-gn)])
    c=np.concatenate([np.arange(a,b) for a,b in T]); c2=np.concatenate([np.arange(a-s[i],b-s[i]) for i,(a,b) in enumerate(T)])
    u=usolve(c,h); u2=usolve(c2,h); worst=max(worst,np.max(u-u2)); worstm=max(worstm,u.max()-u2.max())
print('Lemma G: max over 60 random T of max_x (u_T(x)-u_T2(phi x)) = %.2e ; max m(T)-m(T2) = %.2e'%(worst,worstm))
# reference: interval
c=np.arange(0,600); print('check u of (0,1): max',usolve(c,h).max(),'exact 0.5')
# Lemma E(c)
bad=0
for _ in range(200000):
    l=1.; eR,eL=rng.uniform(0,1.5,2); gR=rng.uniform(0,eR); gL=rng.uniform(0,eL); eta=rng.uniform(0,gR); ze=rng.uniform(0,gL)
    a=(1.5*eta+ze>=eR+.5*eL-.5*l) and (eta+1.5*ze>=eL+.5*eR-.5*l) and (2*eta+ze>=3*eR-l-2*gR) and (eta+2*ze>=3*eL-l-2*gL)
    l2=l+eta+ze; r,q=eR-eta,eL-ze; GR,GL=gR-eta,gL-ze
    b=(r+.5*q<=.5*l2) and (q+.5*r<=.5*l2) and (3*r<=l2+2*GR) and (3*q<=l2+2*GL)
    bad+=(a!=b)
print('Lemma E(c): disagreements',bad)
