# Curated by Paata Ivanisvili
# sanity check of Theorem 4: K_S <= K_J for step weights rho = 1 - sum c_i 1_{I_i}, I_i nested intervals containing 0 (double precision)
import numpy as np
rng=np.random.default_rng(5); g,w=np.polynomial.legendre.leggauss(40)
def K(S,I,c):
    X=np.concatenate([(l+r)/2+(r-l)/2*g for l,r in S]); W=np.concatenate([(r-l)/2*w for l,r in S]); D=X[:,None]-X[None,:]; A=np.eye(len(X),dtype=complex); q=np.sqrt(W)
    for (a,b),ci in zip(I,c): A-=ci*(b-a)*np.sinc((b-a)*D)*np.exp(1j*np.pi*(a+b)*D)*q[:,None]*q[None,:]
    return (q @ np.linalg.solve(A,q.astype(complex))).real
m=9
for k in range(1500):
    n=rng.integers(2,5); e=np.cumsum(rng.exponential(1,2*n)); S=[(e[2*i],e[2*i+1]) for i in range(n)]; L=sum(r-l for l,r in S); s=1.2/L; S=[(l*s,r*s) for l,r in S]
    p=rng.integers(1,5); a=np.sort(rng.exponential(.5,p))[::-1]; b=np.sort(rng.exponential(.5,p))[::-1]; c=rng.dirichlet(np.ones(p))*rng.uniform(.5,.999)
    I=[(-x,y) for x,y in zip(a,b)]; r=K([(0,1.2)],I,c)/K(S,I,c); m=min(m,r)
print('min K_J/K_S over 1500 random cases:',m)
