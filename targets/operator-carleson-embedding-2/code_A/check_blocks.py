# Curated by Paata Ivanisvili
import numpy as np, mpmath as mp
# Theorem 3: block matrices M_p (mu) and M'_p (conjugate measure), L=4
L=4
def logr(l):   # log r_l, r_l = 1-1/N_l, N_l=L^(2l-2)
    N=float(L)**(2*l-2)
    return np.log1p(-1.0/N)
def n(j): return float(L)**(2*j-1)
def norm(A): return np.linalg.norm(A,2)
for d in (4,8,16,32,64,128,256):
    ls=np.arange(2,d+1); js=np.arange(1,d+1)
    lr=np.array([logr(l) for l in ls])
    # exponents for mu, block p=0:  r_l^{n_j}
    M0=np.zeros((d-1,d)); 
    for a,l in enumerate(ls):
        for b,j in enumerate(js):
            if j<l: M0[a,b]=np.exp(n(j)*lr[a])/(l-j)
    best=0
    for k in range(1,d+1):
        p=n(k)
        for q in (n(k), n(k)*2, n(k)*L):   # several p in [n_k, n_{k+1})
            A=np.zeros((d-1,d))
            for a,l in enumerate(ls):
                m=min(k,l-1)
                j=js[:m]
                A[a,:m]=np.exp(np.maximum((q-np.array([n(t) for t in j]))*lr[a],-700))/(l-j)
            best=max(best,norm(A))
        if d>64 and k>40 and k<d-3: 
            pass
    print(d,'C(mu)>=',round(norm(M0)**2,3),' ratio to log^2 d',round(norm(M0)**2/np.log(d)**2,3),' C(conj mu)=',round(best**2,3))
