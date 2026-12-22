# Curated by Paata Ivanisvili
# Supplement S3: spectra {b^i} u {b^i+b^j} with a FIXED ratio b; largest P(|f|<=eps) found by random starts and gradient steps. Evidence only.
import numpy as np
rng=np.random.default_rng(11); S=40000; eps=(.02,.1,.3)
for b in (4,10):
    for n in (3,5,7,9):
        X=rng.integers(0,b,size=(S,n+20)); x=np.zeros((S,n))
        for i in range(n): x[:,i]=sum(X[:,i+l]*float(b)**(-l-1) for l in range(18))      # b^i x mod 1
        Z=np.exp(2j*np.pi*x); I=[(i,j) for i in range(n) for j in range(i)]; M=np.hstack([Z]+[(Z[:,i]*Z[:,j])[:,None] for i,j in I])
        best=(0,None)
        for t in range(10):
            c=rng.normal(size=M.shape[1])+1j*rng.normal(size=M.shape[1])
            if t%3==1: c[:n]*=.1
            if t%3==2: c[n:]*=.1
            c/=np.linalg.norm(c)
            for it in range(60):
                f=M@c; w=1/(np.abs(f)**2+.05**2); g=(M.conj()*(f*w)[:,None]).mean(0); c=c-.4*g; c/=np.linalg.norm(c)
            a=np.abs(M@c); q=[(a<=e).mean() for e in eps]
            if q[1]>best[0]: best=(q[1],q)
        print(f"b={b} n={n}: largest P(|f|<=eps) found for eps={eps}: {np.round(best[1],4)}",flush=True)
