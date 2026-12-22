# Curated by Paata Ivanisvili
# Numerical illustration (not a proof) for constructor_A2.md, Theorem B: A = diag(1; 2^-k; -2^-n), B(x,x) = x_0 * (discrete Hilbert transform of x_+) in H_-.
# The n-th coordinate of x_-(0) is delta^2 c_n; sum c_n^2 grows like log N although eta is in l^2.
import numpy as np
for N in (10,30,100,300,1000,3000,10000):
    k=np.arange(1,N+1,dtype=float); eta=1/(np.sqrt(k)*np.log(k+1))
    c=np.zeros(N)
    for n in range(1,N+1):
        d=n-k; mask=d!=0
        m=1/(1+2.0**(np.clip(k-n,-1000,1000))+2.0**(-float(min(n,1000))))
        c[n-1]=np.sum(eta[mask]/d[mask]*m[mask])
    print(N, 'sum eta^2=%.4f'%np.sum(eta**2), 'sum c_n^2=%.4f'%np.sum(c**2), 'ratio to log N: %.4f'%(np.sum(c**2)/np.log(N)))
