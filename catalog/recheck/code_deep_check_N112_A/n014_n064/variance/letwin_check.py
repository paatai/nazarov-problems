# Curated by Paata Ivanisvili
# numerical check of tr(H tau H Q) >= tau^{ab} tr(H d_a tau H d_b tau) for random tau>0, H>0 and symmetric third derivatives C (Section 3, step 3)
import numpy as np
rng=np.random.default_rng(0); worst=9
for _ in range(20000):
    n=int(rng.integers(2,6)); A=rng.normal(size=(n,n)); tau=A @ A.T+.05*np.eye(n); A=rng.normal(size=(n,n)); H=A @ A.T; C=rng.normal(size=(n,n,n)); C=sum(np.transpose(C,p) for p in ((0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)))/6; ti=np.linalg.inv(tau)
    Q=np.einsum('iab,bc,jcd,da->ij',C,ti,C,ti); l=np.trace(H @ tau @ H @ Q); r=np.einsum('ab,ij,ajk,kl,bli->',ti,H,C,H,C); worst=min(worst,(l-r)/l)
print('min relative difference',worst)
