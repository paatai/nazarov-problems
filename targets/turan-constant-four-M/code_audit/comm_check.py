# Curated by Paata Ivanisvili
# [C(X), H_s] = 0 with H_s = i M^(s) + sum_{r != s} P_{sr}/(t_s - t_r) (own elementary proof in Section 3 of the audit), and [C(X),C(Y)] = 0.
import numpy as np, itertools
from op_check import C_op
rng=np.random.default_rng(11)
def perm(k,d,s,r):
    P=np.zeros((k**d,k**d)); 
    for idx in itertools.product(range(k),repeat=d):
        j=list(idx); j[s],j[r]=j[r],j[s]
        P[int(np.ravel_multi_index(j,(k,)*d)),int(np.ravel_multi_index(idx,(k,)*d))]=1
    return P
for k,d,n1,n2 in ((2,3,24,1),(2,4,24,1),(3,2,14,14),(3,3,12,12)):
    mu=np.sort(rng.normal(size=k))+0.3*np.arange(k); t=rng.normal(size=d)+1j*rng.normal(size=d)
    X=np.sort(rng.normal(size=k))*0.8; Y=np.sort(rng.normal(size=k))*0.8
    CX,CY=C_op(mu,t,X,n1,n2),C_op(mu,t,Y,n1,n2); err=0
    for s in range(d):
        Ms=np.kron(np.kron(np.eye(k**s),np.diag(mu)),np.eye(k**(d-s-1)))
        H=1j*Ms+sum(perm(k,d,s,r)/(t[s]-t[r]) for r in range(d) if r!=s)
        err=max(err,np.linalg.norm(CX @ H-H @ CX,2)/np.linalg.norm(CX,2)/np.linalg.norm(H,2))
    print("k",k,"d",d,"relative norm of [C(X),H_s]: %.1e"%err,"of [C(X),C(Y)]: %.1e"%(np.linalg.norm(CX @ CY-CY @ CX,2)/np.linalg.norm(CX,2)/np.linalg.norm(CY,2)))
