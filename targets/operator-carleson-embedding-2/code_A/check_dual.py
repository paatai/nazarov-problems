# Curated by Paata Ivanisvili
import numpy as np
# Theorem 4: b_m = m^{-1}(1+log m)^{-1/2}; T strictly lower triangular, S=T^*T; corners
def norm(A): return np.linalg.norm(A,2)
for n in (32,64,128,256,512,1024):
    idx=np.arange(n+1)
    m=idx[:,None]-idx[None,:]
    T=np.where(m>0,1.0/np.maximum(m,1)/np.sqrt(1+np.log(np.maximum(m,1))),0.0)[1:,:n]   # rows l=2..n+1, cols j=1..n
    S=T.T@T
    ks=[k for k in (1,2,4,n//8,n//4,n//2,3*n//4,n-2)]
    c1=max(norm(S[k:,:k]) for k in ks)
    # P_{<=k}T^*P_{>k}T P_{<=k}: rows l>k  <-> row index l-2 >= k-1
    c2=max(norm(T[k-1:,:k])**2 for k in ks)
    one=np.ones(n)/np.sqrt(n)
    print(n,'||T||^2=',round(norm(T)**2,3),'/log n=',round(norm(T)**2/np.log(n),3),' corner S',round(c1,3),' corner T^2',round(c2,3),' max S_ij(1+|i-j|)',round(float((S*(1+np.abs(m[:n,:n]))).max()),3))
