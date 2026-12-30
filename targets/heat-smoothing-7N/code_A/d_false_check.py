# Curated by Paata Ivanisvili
# Check of the steps in the refutation of inequality (D):  R=(F_+^r+theta F_-^r)^{1/2}, r=2p/(p+2), s=2/p, F real in the tail space T_D of {-1,1}^n.
#  (1) dist_{L2}(R,R^s P_{D-1})^2 >= c E|F|^r, c=(1/4)(1-theta^{(1-s)/2})^2 theta^s   (after F -> -F if necessary, so that E F_+^r >= E F_-^r)
#  (2) E R Delta R <= r^2/(4(r-1)) E Phi(F) Delta F <= r^2/(4(r-1)) ||F||_r^{r-1} ||Delta F||_r,  Phi(t)=sgn(t)|t|^{r-1}
import numpy as np, itertools
rng=np.random.default_rng(7)
def cube(n):
    X=np.array(list(itertools.product([1,-1],repeat=n))); S=[c for k in range(n+1) for c in itertools.combinations(range(n),k)]
    W=np.array([np.prod(X[:,list(c)],axis=1) if c else np.ones(len(X)) for c in S]).T.astype(float); return X,np.array([len(c) for c in S]),W
worst1=1e9; worst2=-1e9; cnt=0; skipped=0
for n,D in ((4,1),(5,2),(6,2),(6,3),(7,3),(8,4)):
    X,lev,W=cube(n); N=len(X); E=lambda u:u.mean()
    for p in (2.3,3.,4.,6.,12.):
        s=2/p; r=2*p/(p+2)
        for th in (.05,.25,.6):
            for kind in range(4):
                c=np.where(lev>=D,rng.normal(size=len(lev)),0.)
                if kind==1: c*=np.exp(-1.5*(lev-D))
                F=W @ c
                if kind==2: F=np.where(rng.random(N)<.1,1.,0.)*rng.normal(size=N); F=W @ np.where(lev>=D,W.T @ F/N,0.)       # peaked
                if kind==3: F=W @ np.where(lev==D,rng.normal(size=len(lev)),0.)
                if abs(F).max()<1e-9: skipped+=1; continue          # F=0: nothing to test
                if E(np.maximum(F,0)**r)<E(np.maximum(-F,0)**r): F=-F
                Fp,Fm=np.maximum(F,0),np.maximum(-F,0); R=np.sqrt(Fp**r+th*Fm**r); A=(R**s)[:,None]*W[:,lev<=D-1]
                g=np.linalg.lstsq(A,R,rcond=None)[0]; dist2=E((R-A @ g)**2); bound=.25*(1-th**((1-s)/2))**2*th**s*E(abs(F)**r); worst1=min(worst1,dist2/bound)
                lap=lambda u:W @ (lev*(W.T @ u/N)); e=E(R*lap(R)); Phi=np.sign(F)*abs(F)**(r-1); C=r*r/4/(r-1); m=C*E(Phi*lap(F)); h=C*E(abs(F)**r)**((r-1)/r)*E(abs(lap(F))**r)**(1/r); worst2=max(worst2,e/m,m/h); cnt+=1
print("cases",cnt,"skipped (F=0)",skipped," min dist^2/bound = %.3f (must be >= 1)   max of the two quotients in (2) = 1%+.1e (must be <= 1)"%(worst1,worst2-1))
assert np.isfinite(worst1) and np.isfinite(worst2)
