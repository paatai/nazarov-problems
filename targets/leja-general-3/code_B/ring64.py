# Curated by Paata Ivanisvili
# Theorem 2 of constructor_B5.md: exact minimum over paths of D for the rings with n_s in [64s,128s), ell=0, by dynamic programming.
import numpy as np
def rev(q,p):
    r=0
    for i in range(p): r=2*r+((q>>i)&1)
    return r/2**p
for R in ((2,3,4,5,6,7) if __name__=="__main__" else ()):
    X=[0j]
    for s in range(1,R+1):
        p=int(np.ceil(np.log2(64*s))); X+= [s*np.exp(2j*np.pi*rev(q,p)) for q in range(2**p)]
    X=np.array(X); N=len(X)-1
    g=np.zeros(N+1)
    for t in range(1,N+1):
        S=np.cumsum(np.log(np.abs(X[t]-X[:t]))[::-1])[::-1]   # S[s]=sum_{s<=l<t} log|x_t-x_l|
        g[t]=(g[:t]+S).min()
    D=g[N]-np.log(np.abs(X[1:N])).sum()
    print(R,N,'min D = %.3f'%D,'sum log(n_s/s), s<R: %.3f'%sum(np.log(2**np.ceil(np.log2(64*s))/s) for s in range(1,R)),'bound R-1 =',R-1,flush=True)
