# Curated by Paata Ivanisvili
# Evidence for constructor_A.md, section 8, item (2): inequality (4.1) for exponentials, Lemma 1, Lemma 2.
import numpy as np
from scipy.stats import beta as B
from scipy.integrate import quad
from scipy.special import betainc
rng=np.random.default_rng(0)
def E(g,d,n=4000): # E g(T), T~Beta(d,1-d), Gauss-Jacobi
    from scipy.special import roots_jacobi
    x,w=roots_jacobi(120,-d,d-1); t=(x+1)/2; return (w*g(t)).sum()/w.sum()
bad=0; mn=9
for _ in range(20000):
    d=rng.uniform(.02,.98); F=rng.uniform(.01,.99); s=rng.choice([-1,1])*10**rng.uniform(-2,1.7); z=rng.uniform(F,1) if rng.random()<.5 else 1.0
    P=lambda x: np.expm1(s*np.minimum(x,z))/s
    if z==1.0:
        l=F**d*E(lambda t: P(1-(1-F)*t)/(1-(1-F)*t),d); r=P(F)**d*P(1.0)**(1-d); mn=min(mn,l/r-1)
print("min of L/R-1 over 10^4 exponentials (z=1): %.2e"%mn)
# identity and normalization
for d,F in ((.3,.05),(.5,.2),(.7,.5),(.4,.8)): print(d,F,"E[1/X]-F^-d = %.1e"%(E(lambda t:1/(1-(1-F)*t),d)-F**-d),"mean X - (dF+1-d) = %.1e"%(E(lambda t:1-(1-F)*t,d)-(d*F+1-d)))
# convexity of x/P for random log-concave f (piecewise log-affine)
mn=9
for _ in range(2000):
    k=rng.integers(1,6); br=np.sort(rng.random(k)); sl=np.sort(rng.normal(0,10**rng.uniform(-1,1.5),k+1))[::-1]; x=np.linspace(0,1,2001); m=(x[1:]+x[:-1])/2; j=np.searchsorted(br,m); lf=np.concatenate(([0],np.cumsum(sl[j]*np.diff(x)))); f=np.exp(lf-lf.max()); PP=np.concatenate(([0],np.cumsum((f[1:]-f[:-1])/np.where(np.abs(np.log(f[1:]/f[:-1]))<1e-12,1,np.log(f[1:]/f[:-1]))*np.diff(x)+np.where(np.abs(np.log(f[1:]/f[:-1]))<1e-12,f[1:]*np.diff(x),0)))); h=x[1:]/PP[1:]; dd=np.diff(h,2); mn=min(mn,(dd/np.abs(h[1:-1])).min())
print("min second difference of x/P (relative): %.1e"%mn)
