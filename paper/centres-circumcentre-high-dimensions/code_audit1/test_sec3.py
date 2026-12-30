# Curated by Paata Ivanisvili
# Paper audit 1 of N121: (a) the expansion of c_n in Theorem 2, numerically; (b) random tests of Lemma 3.1 in R^1 and R^2 and its sharpness.
import mpmath as mp, numpy as np, math
from scipy.optimize import minimize, linprog
mp.mp.dps=30
def cn(n):
    def Xi(g):
        eta=mp.mpf(n+1)/n*g
        # t = eta + (1-eta)(1-s^2)
        f=lambda s: (1-(1-eta)*s*s-g)*mp.exp((n-2)*mp.log1p(-(1-eta)*s*s))*mp.sqrt((1-eta)*s*s*(2-(1-eta)*s*s))*2*s*(1-eta)
        k=min(1,20/mp.sqrt(n*(1-eta)))
        return mp.quad(f,[0,k/2,k,1] if k<1 else [0,.5,1])-mp.exp(n*mp.log(eta))/((n-1)*mp.mpf(n)*(n+1))
    lo=mp.mpf(n)/(n+1)*(1-mp.mpf(3)*mp.mpf(n)**(-mp.mpf(4)/3)) if n>30 else mp.mpf('0.2'); hi=mp.mpf(n)/(n+1)*(1-mp.mpf(10)**-12)
    return mp.findroot(Xi,(lo,hi),solver='anderson',tol=1e-40,maxsteps=200)
print("kappa=(9/8)^(1/3) =",mp.nstr(mp.mpf(9)/8**1 and mp.cbrt(mp.mpf(9)/8),10))
for n in (2,3,4,5,10): print("c_%d = %s"%(n,mp.nstr(cn(n),12)))
for n in (100,1000,10**4,10**5,10**6,10**8): 
    c=cn(n); print("n=%d: (1-1/n-c_n) n^(4/3) = %s"%(n,mp.nstr((1-mp.mpf(1)/n-c)*mp.mpf(n)**(mp.mpf(4)/3),10)))
rng=np.random.default_rng(5)
def proj(Y,P,c):
    # nearest point of {y: <y,p_j> >= -c} by Dykstra's algorithm
    X=Y.copy(); inc=np.zeros((len(P),)+Y.shape)
    for _ in range(400):
        for j,p in enumerate(P):
            Z=X+inc[j]; v=Z @ p+c; X=Z-np.minimum(v,0)[:,None]*p; inc[j]=Z-X
    return X
def lemma(P,z,wt,eps):
    s2=wt @ (z**2).sum(1); a=math.sqrt(3*s2)/math.sqrt(1-4*eps**2); best=-9
    for c in np.linspace(eps*a,a,12):
        f=lambda x: (lambda W: wt @ ((z-x)*W).sum(1)-.5*wt @ (W**2).sum(1))(proj(z-x,P,c))
        g=lambda x: -(wt @ proj(z-x,P,c))
        r=minimize(f,np.zeros(z.shape[1]),jac=g,method='BFGS',options=dict(gtol=1e-9)); x0=r.x
        pr=wt @ ((((z-x0) @ P.T).min(1)>=-c-1e-7).astype(float)); E1=wt @ np.linalg.norm(z-x0,axis=1)
        assert E1<=c+s2/c+1e-7
        best=max(best,pr-c/a)
    return best
worst=9
for it in range(60):
    dim=1 if it%3==0 else 2
    if dim==1: P=np.array([[1.],[-1.]])
    else:
        while True:
            P=rng.normal(size=(rng.integers(3,6),2)); P/=np.linalg.norm(P,axis=1)[:,None]
            if linprog(np.zeros(len(P)),A_eq=np.vstack([P.T,np.ones(len(P))]),b_eq=[0,0,1],bounds=(0,None)).status==0: break
    m=rng.integers(3,30); z=rng.normal(size=(m,dim))*np.exp(rng.normal(size=(m,1))*rng.choice([0,1,2])); wt=rng.random(m)**rng.choice([1,4]); wt/=wt.sum(); z-=wt @ z
    worst=min(worst,lemma(P,z,wt,rng.choice([.05,.15,.25])))
print("Lemma 3.1: 60 random laws, smallest value of max_c (Prob - c/a) = %.4f (must be >= 0)"%worst)
n=4001; z=np.linspace(-1,1,n)[:,None]; wt=np.ones(n)/n; s=math.sqrt((z**2).mean())
print("uniform law on a segment, p = +-1: Prob(|z|<=c) / (c/(sqrt3 sigma)) for c = .2,.5,.9: ",[round(float((abs(z)<=c).mean()/(c/(math.sqrt(3)*s))),4) for c in (.2,.5,.9)])
