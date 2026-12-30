# Curated by Paata Ivanisvili
# Paper audit 1, N055: direct test of Proposition 14.9 on discrete clouds (diagonal terms omitted; small blobs with many points).
# Q_p(nu)=sum_{i!=j}(X(x_i)-X(x_j)).K(x_i-x_j) m_i m_j ; ratio to sup_t (nu(B(p,t))/t^beta)^2 must stay above a positive number.
# Also a case where (14.2) fails badly (d=60, s=31, kappa=29.9): the form can become small/negative for radial nu.
import numpy as np
rng=np.random.default_rng(5)
def Q(X,m,s,kap):
    r=np.linalg.norm(X,axis=1); V=X*(r**(-kap))[:,None]
    D=X[:,None,:]-X[None,:,:]; R=np.sqrt((D**2).sum(-1)); np.fill_diagonal(R,1.0)
    W=((V[:,None,:]-V[None,:,:])*D).sum(-1)*R**(-s-1); np.fill_diagonal(W,0)
    return m@W@m
def supn(X,m,beta):
    r=np.linalg.norm(X,axis=1); o=np.argsort(r); c=np.cumsum(m[o]); return ((c/(r[o]**beta))**2).max()
for d,s,kap in [(3,1.5,0.4),(4,2.7,1.6),(6,4.5,3.4),(12,9.0,7.9),(19,10.5,9.4)]:
    best=np.inf; beta=(s-1+kap)/2
    for trial in range(60):
        n=700; typ=trial%4
        U=rng.normal(size=(n,d)); U/=np.linalg.norm(U,axis=1)[:,None]
        if typ==0: X=U*np.exp(rng.normal(size=n)*1.5)[:,None]
        elif typ==1: X=U*np.exp(rng.choice([-2.,0.,2.],size=n)+0.05*rng.normal(size=n))[:,None]
        elif typ==2: X=rng.normal(size=(n,d))*0.4+np.eye(d)[0]*rng.choice([1.,3.,9.],size=n)[:,None]
        else:
            X=U*rng.random(n)[:,None]**(1/d); X[:,2:]*=0.3
        m=np.ones(n)/n
        best=min(best,Q(X,m,s,kap)/supn(X,m,beta))
    print('d,s,kappa=',d,s,kap,'min ratio Q/sup^2 =',best)
