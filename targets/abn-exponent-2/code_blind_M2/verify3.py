# Curated by Paata Ivanisvili
# Direct test of Claim 1 and of Theorem A: random finite unions Sigma of intervals, two blocks of length c=1 with a random gap;
# largest eigenvalue of P_S P_Sigma P_S (Gauss-Legendre) against lambda(2|Sigma|).  Then sharper: alternating maximization over Sigma was done in test1.py
import numpy as np, time
rng=np.random.default_rng(11)
t,wt=np.polynomial.legendre.leggauss(26); t=t/2; wt=wt/2; s=np.sqrt(wt)
def lam(x):
    u,wu=np.polynomial.legendre.leggauss(40);u=u/2;wu=wu/2
    K=x*np.sinc(x*(u[:,None]-u[None,:]));q=np.sqrt(wu);return np.linalg.eigvalsh(q[:,None]*K*q[None,:])[-1]
W=[0.1,0.3,0.6,1,1.5,2,3]; LAM={w:lam(2*w) for w in W}
def top(gap,al,be):
    x=np.concatenate([t-gap/2-.5,t+gap/2+.5]); ss=np.concatenate([s,s]); D=x[:,None]-x[None,:]; K=np.zeros_like(D,complex)
    for a,b in zip(al,be): K+=np.exp(-1j*np.pi*(a+b)*D)*(b-a)*np.sinc((b-a)*D)
    return np.linalg.eigvalsh(ss[:,None]*K*ss[None,:])[-1]
t0=time.time();worst=1;cnt=0
while time.time()-t0<60:
    N=rng.integers(1,5); w=W[rng.integers(len(W))]; L=rng.dirichlet(np.ones(N))*w; g=rng.exponential(size=N)*rng.choice([.01,.1,.5])
    be=np.cumsum(L+g); al=be-L; m0=(al[0]+be[-1])/2; al-=m0;be-=m0
    gap=rng.choice([0,rng.exponential()*.05,rng.exponential()*.5,rng.exponential()*2])
    if rng.random()<.4 and gap>0:
        D=1+gap; k=np.arange(N)-(N-1)/2; al=k/D-L/2; be=k/D+L/2
        if N>1 and np.any(al[1:]<be[:-1]): continue
    if np.abs(be).max()*(1+gap)>9: continue
    d=LAM[w]-top(gap,al,be); cnt+=1
    if d<worst: worst=d; info=(w,int(N),round(float(gap),4))
print('tests',cnt,'min of lambda(2cw)-||P_Sigma P_S||^2 = %.3e'%worst,info)
