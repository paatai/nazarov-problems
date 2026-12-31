# Curated by Paata Ivanisvili
# test: T = one interval, S any finite union: lambda_max(S,T) <= lambda_max(J,T), |J| = |S|   (Boole folding, exact)
import numpy as np
rng=np.random.default_rng(1)
def gl(a,b,n):
    x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
def lam(S,T,n=24):
    xs,ws=[],[]
    for a,b in S:
        x,w=gl(a,b,n); xs.append(x); ws.append(w)
    x=np.concatenate(xs); w=np.concatenate(ws)
    d=x[:,None]-x[None,:]
    K=np.zeros_like(d,dtype=complex)
    for l,r in T:
        c=(l+r)/2; s=r-l
        K+=s*np.sinc(s*d)*np.exp(2j*np.pi*c*d)
    K=K*np.sqrt(w)[:,None]*np.sqrt(w)[None,:]
    return np.linalg.eigvalsh(K)[-1]
worst=-1
for it in range(3000):
    M=rng.integers(2,6)
    L=rng.dirichlet(np.ones(M)*rng.choice([.5,1,3])); g=rng.exponential(1,M-1)*10**rng.uniform(-3,.7)
    pos=0; S=[]
    for i in range(M):
        S.append((pos,pos+L[i])); pos+=L[i]+(g[i] if i<M-1 else 0)
    A=rng.uniform(.3,5)
    l1=lam(S,[(0,A)]); l0=lam([(0,1)],[(0,A)])
    worst=max(worst,(l1-l0)/(1-l0))
print("max (lam(S)-lam(J))/(1-lam(J)) =",worst)
