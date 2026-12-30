# Curated by Paata Ivanisvili
# (A) Theorem 1 with corners: ratio of f=phi_w(S_n) on the cube (exact binomial sums) against the Gaussian ratio
# (B) Remark 6: kernel formula on the cube with and without the factor x_j; "sup = int E|a.(xi-sx)|" tested for n=3
import numpy as np, itertools
from scipy.stats import binom, norm
from scipy.integrate import quad
def cube_ratio(phi,p,n):
    k=np.arange(n+1); S=(2*k-n)/np.sqrt(n); w=binom.pmf(k,n,.5); h=2/np.sqrt(n); f=phi(S)
    g=.5*np.sqrt(k*(f-phi(S-h))**2+(n-k)*(phi(S+h)-f)**2); m=(w*f).sum(); return (w*g**p).sum()/(w*abs(f-m)**p).sum()
print("(A) ramp phi_w, corners at +-w")
for p,w in ((1.05,.05),(1.02,.02),(1.1,.1)):
    phi=lambda s:np.clip(s/w,-1,1); N=w**-p*(2*norm.cdf(w)-1); D=2*quad(lambda x:(x/w)**p*norm.pdf(x),0,w)[0]+2*norm.sf(w)
    print(f" p={p} w={w}: Gauss {N/D:.6f}; cube n=10^3,10^4,10^5,10^6,10^7:",[round(float(cube_ratio(phi,p,n)),6) for n in (10**3,10**4,10**5,10**6,10**7)])
print("(B) n=3, random g: (Tg)_j(x) - [x_j] int_0^1 E[(xi_j-s x_j) g(xi)] ds/(1-s^2)")
n=3; X=np.array(list(itertools.product([1,-1],repeat=n))); idx={tuple(x):i for i,x in enumerate(X)}; rng=np.random.default_rng(0); g=rng.normal(size=8)
A=[s for r in range(1,n+1) for s in itertools.combinations(range(n),r)]; W={s:np.prod(X[:,list(s)],axis=1) for s in A}
Tg=np.zeros((8,n))
for s in A:
    c=(g*W[s]).mean()/len(s)
    for j in s: Tg[:,j]+=c*W[s]
t,wt=np.polynomial.legendre.leggauss(40); t=(t+1)/2; wt=wt/2
def form(x,j,g):
    r=0
    for s,ww in zip(t,wt):
        P=np.prod((1+s*x*X)/2,axis=1); r+=ww*(P*(X[:,j]-s*x[j])*g).sum()/(1-s*s)
    return r
F=np.array([[form(x,j,g) for j in range(n)] for x in X])
print(" max error without the factor x_j:",np.abs(Tg-F).max()," with it:",np.abs(Tg-F*X).max())
for a in (np.array([1.,1.,1.]),np.array([1.,2.,3.])):
    x=np.ones(3); K=np.zeros(8); M=0
    for s,ww in zip(*[np.concatenate([(u*np.diff(b)[i]+b[i]) for i in range(len(b)-1)]) for b,u in ((np.linspace(0,1,41),t),)]*1,np.concatenate([wt/40]*40)):
        P=np.prod((1+s*x*X)/2,axis=1); L=(X-s*x) @ a; K+=ww*P*L/(1-s*s); M+=ww*(P*np.abs(L)).sum()/(1-s*s)
    print(f" a={a}: sup over |g|<=1 of a.Tg(1) = {np.abs(K).sum():.6f};  int E|a.(xi-s)| ds/(1-s^2) = {M:.6f};  sqrt(pi/2)|a| = {np.sqrt(np.pi/2)*np.linalg.norm(a):.6f}")
