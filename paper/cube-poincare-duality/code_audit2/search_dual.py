# Curated by Paata Ivanisvili
# Floating point, evidence only.  Multi-start optimisation (L-BFGS) of the ratio of the two sides of the dual inequalities:
#  (A) dual inequality |Eg|^q+E|Tg|^q <= E|g|^q  for q in {4,3,2.5}
#  (B) the stronger form of (7.1) in Fix 3: |Eg|^q + (2/pi)^(q-4) E|Tg|^q <= E|g|^q  for q in {5,6,8,12}
#  (C) the quartic inequality for complex-valued g (Problem 9.3)
import numpy as np, sys, time
from scipy.optimize import minimize
rng=np.random.default_rng(5)
def setup(n):
    N=1<<n; W=np.array([[(-1)**bin(S&x).count('1') for S in range(N)] for x in range(N)],float)   # W[x,S]
    c=np.array([bin(S).count('1') for S in range(N)])
    Tm=np.zeros((n,N,N))
    for j in range(n):
        d=np.array([(1.0/c[S] if (S>>j)&1 else 0.0) for S in range(N)])
        Tm[j]=(W*d)@W.T/N
    return N,Tm
def run(n,q,kap,nst,cplx=False,tag=""):
    N,Tm=setup(n); m=2 if cplx else 1
    def f(z):
        g=z.reshape(m,N); mean=g.mean(1)
        h=np.einsum('jxy,ay->ajx',Tm,g)
        A2=(mean**2).sum(); T2=(h**2).sum((0,1)); G2=(g**2).sum(0)
        L=(A2+1e-300)**(q/2)+kap*np.mean(T2**(q/2)); Rr=np.mean(G2**(q/2))
        dL=q*(A2+1e-300)**(q/2-1)*mean[:,None]*np.ones((m,N))/N + kap*q/N*np.einsum('jxy,ajx->ay',Tm,h*(T2+1e-300)**(q/2-1))
        dR=q*G2**(q/2-1)*g/N
        return np.log(Rr)-np.log(L), (dR/Rr-dL/L).ravel()
    best=-1; cnt=0; loc=[]
    for k in range(nst):
        t=k%5
        z=rng.standard_normal((m,N)) if t==0 else rng.choice([-1.,1.],(m,N))+.05*rng.standard_normal((m,N)) if t==1 else rng.standard_cauchy((m,N)) if t==2 else (rng.random((m,N))<rng.random())+.05*rng.standard_normal((m,N)) if t==3 else rng.standard_normal((m,N))*np.exp(1.5*rng.standard_normal((m,N)))
        r=minimize(f,z.ravel()/np.abs(z).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=3000,maxcor=20,ftol=1e-15,gtol=1e-11))
        v=np.exp(-r.fun); loc.append(round(v,6))
        if v>best: best=v; bz=r.x.reshape(m,N)
    u=np.unique(loc)[::-1][:6]
    print(f"{tag} n={n} q={q} kappa={kap:.5f} cplx={cplx}: max ratio {best:.12f}; largest distinct local values {u}",flush=True)
for n in (2,3,4,5): 
    for q in (4,3,2.5): run(n,q,1.0,120,tag="(A)")
run(6,4,1.0,60,tag="(A)")
for n in (2,3,4,5):
    for q in (5,6,8,12): run(n,q,(2/np.pi)**(q-4),60,tag="(B)")
for n in (2,3,4): run(n,4,1.0,100,cplx=True,tag="(C)")
