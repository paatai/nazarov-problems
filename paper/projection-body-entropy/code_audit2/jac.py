# Curated by Paata Ivanisvili
# Jacobian of (x_1,...,x_d) -> (a_1,...,a_d) on (S^{d-1})^d: claim |da/dx| = (|det a|/|det x|)^d
import numpy as np
rng=np.random.default_rng(0)
def facets(X):
    A=np.linalg.inv(X).T; return A/np.linalg.norm(A,axis=1,keepdims=True)
def basis(v): return np.linalg.svd(v[None])[2][1:]
for d in (3,4,5):
    for _ in range(3):
        X=rng.normal(size=(d,d)); X/=np.linalg.norm(X,axis=1,keepdims=True); A=facets(X)
        Bx=[basis(x) for x in X]; Ba=[basis(a) for a in A]; n=d*(d-1); J=np.zeros((n,n)); e=1e-5
        for i in range(d):
            for k in range(d-1):
                D=[]
                for s in (1,-1):
                    Y=X.copy(); y=X[i]+s*e*Bx[i][k]; Y[i]=y/np.linalg.norm(y); D.append(facets(Y))
                dA=(D[0]-D[1])/(2*e); J[:,i*(d-1)+k]=np.concatenate([Ba[l] @ dA[l] for l in range(d)])
        print(d,'%.6f %.6f'%(abs(np.linalg.det(J)),(abs(np.linalg.det(A))/abs(np.linalg.det(X)))**d))
