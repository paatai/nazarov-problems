# Curated by Paata Ivanisvili
# check of Theorem 1.6 (new proof, function eta = a (N+a)^{-1} |h/a|^r) on random chains, both directions
import numpy as np
rng=np.random.default_rng(1); worst=[0,0]; le=0
for it in range(4000):
    n=rng.integers(3,8); w=rng.exponential(size=(n,n))**rng.choice([1,4]); w=np.triu(w,1); w=w+w.T; pi=rng.exponential(size=n)+.01
    N=(np.diag(w.sum(1))-w)/pi[:,None]; S=np.sqrt(pi)[:,None]*N/np.sqrt(pi)[None,:]; ev,V=np.linalg.eigh((S+S.T)/2); j=rng.integers(1,n); u=(V[:,j:] @ rng.normal(size=n-j))/np.sqrt(pi)
    p=rng.uniform(2.05,8); q=p/(p-1); E=lambda f:(pi*f).sum(); nm=lambda f,r:E(abs(f)**r)**(1/r)
    for k,(r,s) in enumerate(((q,p),(p,q))):
        a=nm(N @ u,r)/nm(u,r); h=N @ u+a*u; eta=np.linalg.solve(N+a*np.eye(n),a*abs(h/a)**r)
        Nh=np.zeros((2*n,2*n)); W=np.zeros((2*n,2*n)); W[:n,:n]=W[n:,n:]=w*eta[:,None]*eta[None,:]; D=np.diag(.5*pi*eta*((N+a*np.eye(n)) @ eta)); W[:n,n:]=D; W[n:,:n]=D; W-=np.diag(np.diag(W)); ph=np.r_[pi*eta**2,pi*eta**2]; Nh=(np.diag(W.sum(1))-W)/ph[:,None]; f=np.r_[u/eta,-u/eta]
        I=(ph*abs(f)**(s-2)*f*(Nh @ f)).sum()/(ph*abs(f)**s).sum(); worst[k]=max(worst[k],I/(2**(1+p-q)*a)); le=max(le,abs(Nh @ f-np.r_[h/eta,-h/eta]).max()/abs(h/eta).max()); assert (eta>=abs(u)**r*(1-1e-9)).all()
print('largest quotient to the bound: %.3f, %.3f (must be <= 1); identity error %.1e'%(*worst,le))
