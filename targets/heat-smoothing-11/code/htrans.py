# Curated by Paata Ivanisvili
# Check of the h-transform p' -> p for reversible chains: q=p'<2, ft in Spec[d,oo) of (N,pi), phi=|ft|^q, mu>0, h = least h>=phi with (N+mu)h>=0.
# New chain Nh=h^{-1}(N+mu)h (Markov generator reversible w.r.t. h^2 pi, plus killing (N+mu)h/h>=0; killing = flips on X x {+-1}), f=ft/h, levels lam+mu.
# Claim: E_{h^2pi} f_p Nh f <= (1+mu/a)a(1+q+...)^{p-2} E|f|^p , a=||N ft||_q/||ft||_q ; with mu=a: ratio <= 2a(1+q)^{p-2}
import numpy as np
rng=np.random.default_rng(1)
def lcp(A,phi,it=200000,tol=1e-14):   # least h>=phi, A h>=0 (A = N+mu, M-matrix): policy iteration
    n=len(phi); act=np.ones(n,bool)   # act = contact set
    for _ in range(500):
        h=phi.copy(); F=~act
        if F.any(): h[F]=np.linalg.solve(A[np.ix_(F,F)],-A[np.ix_(F,act)] @ phi[act])
        r=A @ h; new=act.copy(); new[act&(r<-1e-13*np.abs(A).sum(1)*h.max())]=False; new[F&(h<phi-1e-13*h.max())]=True
        if (new==act).all(): return h
        act=new
    raise RuntimeError
worst=0; mr=9
for trial in range(4000):
    n=rng.integers(4,16); p=rng.choice([2.5,3,4,6,10.]); q=p/(p-1)
    w=np.exp(rng.normal(size=(n,n))*rng.uniform(.3,3))*(rng.random((n,n))<rng.uniform(.3,1)); w=np.triu(w,1); w+=np.diag(np.exp(rng.normal(size=n-1)),1); w=w+w.T
    pi=np.exp(rng.normal(size=n)*rng.uniform(.3,3)); pi/=pi.sum(); N=(np.diag(w.sum(1))-w)/pi[:,None]
    s=np.sqrt(pi); ev,U=np.linalg.eigh((s[:,None]*N/s[None,:]+(s[:,None]*N/s[None,:]).T)/2); k=rng.integers(1,n); d=ev[k]
    g=U[:,k:] @ (rng.normal(size=n-k)*np.exp(-rng.uniform(0,3)*np.arange(n-k))); ft=g/s
    a=(pi @ np.abs(N @ ft)**q)**(1/q)/(pi @ np.abs(ft)**q)**(1/q); mu=a; A=N+mu*np.eye(n); phi=np.abs(ft)**q; h=lcp(A,phi)
    assert (h>=phi*(1-1e-9)).all() and (A @ h>=-1e-8*np.abs(A).sum(1)*h.max()).all() and h.min()>0
    Nh=A*h[None,:]/h[:,None]; ph=h*h*pi; f=ft/h
    # structure: off-diagonal <=0, reversible, killing>=0, levels
    off=Nh-np.diag(np.diag(Nh)); assert (off<=1e-12*np.abs(Nh).max()).all(); assert np.allclose(ph[:,None]*Nh,(ph[:,None]*Nh).T,rtol=1e-7,atol=1e-9*np.abs(ph[:,None]*Nh).max())
    num=ph @ (np.sign(f)*np.abs(f)**(p-1)*(Nh @ f)); den=ph @ np.abs(f)**p
    R=num/den; bound=2*a*(1+q)**(p-2); worst=max(worst,R/bound); assert R<=bound*(1+1e-6)
    # spectral support of f for Nh is >= d+mu
    S=np.sqrt(ph)[:,None]*Nh/np.sqrt(ph)[None,:]; e2,V=np.linalg.eigh((S+S.T)/2); c=V.T @ (np.sqrt(ph)*f); low=np.sum(c[e2<d+mu-1e-6*ev[-1]]**2)/np.sum(c**2); assert low<1e-6,(low,d,mu)
print('4000 random chains: all structural properties hold; max of ratio/(2a(1+q)^(p-2)) =',round(worst,4))
