# Curated by Paata Ivanisvili
# Independent check of Lemma 2 (vector valued, atoms at 0), Theorem 1 (random weights K, random pi, normalised to (P)), Corollary (cube)
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh
rng=np.random.default_rng(11)
def nrm(X): return np.sqrt((X**2).sum(-1))
def h0(X,q):
    a=nrm(X); s=np.where(a>0,a,1.0); return X*(np.where(a>0,s**(q-1),0.0))[...,None]
# Lemma 2
def L2(X,p,q):
    X=X-(p[:,None]*X).sum(0); a=nrm(X); X=X/a.max(); a=a/a.max(); k=1-1/q
    e=((p[:,None]*h0(X,q)).sum(0)**2).sum(); v=(p*a**(2*q)).sum()-(p*a**q).sum()**2
    return (k*k*v-e)/(p*a**(2*q)).sum()
w=1
for t in range(60000):
    q=rng.choice([1.001,1.05,1.25,1.5,2,2.5,3,5,10,30]); m=rng.integers(2,7); d=rng.integers(1,4)
    X=rng.normal(size=(m,d))*np.exp(rng.normal(size=(m,1))*rng.choice([0,1,2])); p=rng.dirichlet(np.ones(m)*rng.choice([.2,1,3]))
    if rng.random()<.3 and m>2:            # atom at 0 after centring
        X[0]=0; r=X[1:]; r-=(p[1:,None]*r).sum(0)/p[1:].sum(); X[1:]=r
    w=min(w,L2(X,p,q))
print("Lemma 2: min slack (random)",w)
# minimise the ratio kappa^2 Var/|E h0|^2
best=9
for q in (1.5,2,3,6):
    for s in range(6):
        m=4;d=1
        def F(z):
            X=z[:m].reshape(m,1); p=np.exp(z[m:]-z[m:].max()); p/=p.sum(); X=X-(p[:,None]*X).sum(0); a=nrm(X); k=1-1/q
            e=((p[:,None]*h0(X,q)).sum(0)**2).sum(); v=(p*a**(2*q)).sum()-(p*a**q).sum()**2
            return k*k*v/(e+1e-14*(p*a**(2*q)).sum())
        r=minimize(F,rng.normal(size=2*m),method="Nelder-Mead",options=dict(maxiter=6000,xatol=1e-10,fatol=1e-13)); best=min(best,r.fun)
print("Lemma 2: inf of kappa^2 Var/|E h0|^2 found:",best,"(1 = sharp)")
# Theorem 1
def G(a,b,P): return .5*nrm(a)**P+.5*nrm(b)**P-nrm((a+b)/2)**P
def ratio(f,pi,K,P,extra=False):
    f=f-(pi[:,None]*f).sum(0); a=nrm(f); num=(K*G(f[:,None,:],f[None,:,:],P)).sum(); den=(pi*a**P).sum()
    if extra:
        k=1-2/P; den+=k*(1-k)*((pi*a**P).sum()-(pi*a**(P/2)).sum()**2)
    return num/den
def normK(K,pi):
    m=len(pi); K=(K+K.T)/2; np.fill_diagonal(K,0); L=.5*(np.diag(K.sum(1))-K)      # sum K (h(x)-h(y))^2/4 = h^T L h
    V=np.diag(pi)-np.outer(pi,pi); U=np.linalg.svd(np.ones((1,m)))[2][1:].T
    lam=eigh(U.T @ L @ U,U.T @ V @ U,eigvals_only=True)[0]; return K/lam
res={}
for P in (2.0,2.2,3.0,4.0,6.0,12.0):
    mn=9;mn2=9
    for t in range(60):
        m=rng.integers(2,6); d=rng.integers(1,3); pi=rng.dirichlet(np.ones(m)*rng.choice([.5,2])); K=np.exp(rng.normal(size=(m,m))*rng.choice([0,1,3])); K=normK(K,pi)
        for ex in (False,True):
            r=minimize(lambda z:ratio(z.reshape(m,d),pi,K,P,ex),rng.normal(size=m*d),method="BFGS",options=dict(maxiter=400))
            if ex: mn2=min(mn2,r.fun)
            else: mn=min(mn,r.fun)
    res[P]=(mn,mn2)
print("Theorem 1: min over f of sum K G_p / E|f|^p, random (pi,K) with constant 1 in (P):",{k:round(v[0],9) for k,v in res.items()})
print("   with the extra term kappa(1-kappa)Var|f|^{p/2} in the denominator:",{k:round(v[1],9) for k,v in res.items()})
# Corollary
def cube(f,n,P):
    f=f-f.mean(0); A=f.reshape((2,)*n+(-1,)); s=0
    for j in range(n):
        M=(A+np.flip(A,j))/2; s+=(nrm(f)**P).mean()-(nrm(M)**P).mean()
    return s/(nrm(f)**P).mean()
for n in (2,3,4):
    out=[]
    for P in (2.5,3.0,4.0,8.0):
        mn=9
        for t in range(8):
            r=minimize(lambda z:cube(z.reshape(2**n,1),n,P),rng.normal(size=2**n),method="BFGS",options=dict(maxiter=600)); mn=min(mn,r.fun)
        out.append((P,round(mn,8)))
    print("cube n=",n,"min of sum_j(||f||^p-||E_jf||^p)/||f||^p:",out)
