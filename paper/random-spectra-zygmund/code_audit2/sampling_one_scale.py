# Curated by Paata Ivanisvili
# Lemma 6.3 when the energy is spread evenly over one scale.
# Independent small test of the chain "dimension bound -> inequality" and of Lemma 6.4's mechanism:
# one scale, M orthonormal polynomials with evenly spread energy; compare |g0|^2/(theta M) with theta*Phi+(1-theta)
import numpy as np
rng=np.random.default_rng(5)
def test(M,s,theta,G=4096):
    n=20*s; A=np.sort(rng.choice(np.arange(1,n+1),s,replace=False))
    X=np.linalg.qr(rng.normal(size=(s,M))+1j*rng.normal(size=(s,M)))[0]   # rows F(a)
    x=rng.random(G); E=np.exp(2j*np.pi*np.outer(x,A))
    Phi=(np.abs(E @ X)**2).sum(1)/M; r=[]
    for _ in range(20):
        z=rng.random(s)<theta
        g=(np.abs(E[:,z] @ X[z])**2).sum(1)/(theta*M); r.append(np.mean((g-theta*Phi-(1-theta))**2))
    return np.mean(r)*theta*M
for M,s,th in ((2,40,.3),(5,100,.2),(20,200,.2),(50,300,.1),(100,300,.3)): print(M,s,th,'theta*M*E||..||^2 = %.3f (bound 21)'%test(M,s,th))
