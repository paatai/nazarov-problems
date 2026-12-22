# Curated by Paata Ivanisvili
# Model check for the second random measure (Proposition 11): deterministic part.
# levels 1..n=2^P, gamma_l^(p) -> h_j = sum_{l>j} 2^{-p(l-j)} gamma_l^{(p(l-j))}
import numpy as np
def build(P,k=None):
    n=2**P
    rows=[];
    # columns (l,p), l=2..n ; support condition: 2^{p+1}>=l-k if k given
    cols=[(l,p) for l in range(2,n+1) for p in range(P) if (k is None or (l>=k and 2**(p+1)>=l-k))]
    idx={c:i for i,c in enumerate(cols)}
    T=np.zeros((n,len(cols)))
    for j in range(1,n+1):
        for l in range(j+1,n+1):
            p=int(np.floor(np.log2(l-j)))
            if (l,p) in idx: T[j-1,idx[(l,p)]]=2.0**(-p)
    return T
for P in (3,4,5,6,7,8):
    n=2**P
    full=np.linalg.norm(build(P),2)**2
    old=max(np.linalg.norm(build(P,k),2)**2 for k in sorted(set([1,2,n//8+1,n//4,n//2,3*n//4])))
    # intensity: sum_{l>k} sum_p |2^{-p} sum_{j in w_p(l), j<=k} y_j|^2 <= C |y|^2
    best=0
    for k in (n//4,n//2,3*n//4):
        rows=[]
        for l in range(k+1,n+1):
            for p in range(P):
                r=np.zeros(k)
                for j in range(max(1,l-2**(p+1)+1),min(k,l-2**p)+1): r[j-1]=2.0**(-p)
                rows.append(r)
        best=max(best,np.linalg.norm(np.array(rows),2)**2)
    print(P,n,'full norm^2 (=C(mu) in the model)',round(full,3),' adjoint on known past',round(old,3),' intensity',round(best,3))
