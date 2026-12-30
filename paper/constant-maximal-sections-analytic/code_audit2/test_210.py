# Curated by Paata Ivanisvili
# Monte Carlo check of (2.10): mean over h in SO(d) of |Y(hz)|^2 = P_k(cosh 2t(z)) ||Y||_2^2, with P_k from the sum formula in the proof of Lemma 2.7.
import numpy as np
rng=np.random.default_rng(0)
for d,k,t in ((3,4,.5),(4,5,.7),(6,3,.4)):
    al=(d-2)/2; a=rng.normal(size=d);b=rng.normal(size=d);a/=np.linalg.norm(a);b-=a*(a @ b);b/=np.linalg.norm(b);nu=a+1j*b
    A=rng.normal(size=(400000,d));A/=np.linalg.norm(A,axis=1)[:,None];B=rng.normal(size=A.shape);B-=A*(A*B).sum(1)[:,None];B/=np.linalg.norm(B,axis=1)[:,None]
    Y=lambda Z:(Z @ nu)**k+.5*(Z @ np.conj(nu))**k
    p=lambda j:np.prod([(al+i)/(i+1) for i in range(j)]); co=[p(j)*p(k-j) for j in range(k+1)]; Pk=sum(c*np.exp((k-2*j)*2*t) for j,c in enumerate(co))/sum(co)
    m=(abs(Y(np.cosh(t)*A+1j*np.sinh(t)*B))**2).mean()/(abs(Y(A.astype(complex)))**2).mean(); print('d=%d k=%d t=%.1f: %.4f (Monte Carlo), %.4f (formula)'%(d,k,t,m,Pk))
