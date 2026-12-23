# Curated by Paata Ivanisvili
# Control of the elementary inequalities (2.1), (2.2), Lemma 2.1, 2.2, 3.1, 3.4 at random points (logistic scale). Floating point, control only.
import numpy as np
rng=np.random.default_rng(1)
def logit(x): return np.log(x/(1-x))
def D(p,y):
    with np.errstate(divide='ignore',invalid='ignore'):
        return np.where(p>0,p*np.log(p/y),0)+np.where(p<1,(1-p)*np.log((1-p)/(1-y)),0)
th=lambda x: np.arcsin(np.sqrt(x))
N=2_000_000
def samp(N): # points spread on logit scale up to 1e-9
    t=rng.uniform(-20,20,N); return 1/(1+np.exp(-t))
p=samp(N); y=np.where(rng.random(N)<.5,samp(N),1/(1+np.exp(-(logit(p)+rng.normal(0,1.5,N)))))
v=p*(1-p); vy=y*(1-y); s0=abs(th(p)-th(y)); d=D(p,y); h=p-y
ok=lambda name,c: print(name,"max ratio",np.nanmax(c))
ok("(2.1) upper |p-y|/(sig(2sqrt v+sig))",abs(h)/(s0*(2*np.sqrt(v)+s0)))
ok("(2.1) lower (4/pi^2)sig max(sig,sqrt v)/|p-y|",(4/np.pi**2)*s0*np.maximum(s0,np.sqrt(v))/np.maximum(abs(h),1e-300))
ok("(2.2) sig^2/D",s0**2/np.maximum(d,1e-300)*(d>1e-13))
ok("KL<=chi2: D/(h^2/vy)",d/(h*h/vy)*(d>1e-12))
l=logit(p)-logit(y); s=np.minimum(1,1/np.maximum(abs(l),1e-12))
K=np.log(p*np.exp(s*np.log(p/y))+(1-p)*np.exp(s*np.log((1-p)/(1-y))))
m=d>1e-12
ok("K(s)/(s D) (claim <=9)",(K/(s*d))[m])
ps=1/(1+np.exp(-(logit(p)+s*l)))
c1=(abs(l)<=1)&m; ok("case1 |ps-p|/|y-p| (claim <=e^2=7.39)",(abs(ps-p)/abs(y-p))[c1])
c3=(l>1)&(p<=.5); ok("case3 sqrt(p)/sigma (claim <=1/0.1422=7.03)",(np.sqrt(p)/s0)[c3]); ok("case3 v(p)/(s D) (claim <= 2e=5.44)",(v/(s*d))[c3]); ok("case3 |ps-p|/(e p)",(abs(ps-p)/(np.e*p))[c3])
c2=(l<-1)&(p<=.5); L=np.log((1-p)/(1-y)); ok("case2 L/D (claim <=36)",(L/d)[c2])
# complex bound (F2): s^N and location of |z|/s
n=10**rng.uniform(0,7,N); Dl=np.maximum(1/n,np.sqrt(v/n)); a=rng.uniform(0,2*np.pi,N); z=p+4*Dl*np.exp(1j*a); S=abs(z)+abs(1-z)
ok("Lemma 2.2: N log s (claim <=64)",n*np.log(S)); ok("F2 | |z|/s-p |/Delta (claim <=12)",abs(abs(z)/S-p)/Dl)
# F1: z point for |h|<=v
hh=rng.uniform(-1,1,N)*v; q=(p+hh); zz=(q*q/p)/(q*q/p+(1-q)**2/(1-p)); ok("Lemma 2.1(b): |z-p|/(3|h|)",abs(zz-p)/(3*abs(hh)))
# mu_n formula
def mu(n,p,g,b):
    out=0; i=0
    while True:
        x=n/2**i; w=1.0 if x<1 else (p**x+(1-p)**x)*x**(-b); out+=2**(-g*i)*w; i+=1
        if i>120: break
    return (1-2**-g)*out
r=[]
for _ in range(4000):
    nn=2**rng.integers(0,30); pp=float(samp(1)[0]); g=2.5; b=rng.choice([0,.7,1.5]); vv=pp*(1-pp); r.append(mu(nn,pp,g,b)/(nn**-g*min(nn,1/vv)**(g-b)))
print("Lemma 3.1: mu_n / formula in [",min(r),",",max(r),"]")
