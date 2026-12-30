# Curated by Paata Ivanisvili
# Theorem 1.3, tests with measures of finite energy (evidence, not proof).  Random tests; the report quotes a run with other seeds, so the last digits differ.  Clusters x_i + rho_i*omega, omega spread over infinitely many
# orthogonal directions: inner products x_i.x_j for ALL pairs (also i=j), norms^2 |x_i|^2+rho_i^2.  Last part: two clusters, Section 10 (3).
import numpy as np
rng=np.random.default_rng(7)
def mats(x,rho,s,ka):
    r=np.sqrt((x**2).sum(1)+rho**2); dot=x @ x.T
    w=np.log(r)[:,None]-np.log(r)[None]; t=dot/(r[:,None]*r[None]); D=2*np.cosh(w)-2*t; h=ka/2; la=(s-1)/2
    k=2*D**(-la-1)*(np.cosh((h-1)*w)-t*np.cosh(h*w)); return k,D**(-la)
def positive(s,ka,trials=500):
    best=9e9
    for tr in range(trials):
        m=rng.integers(1,6); n=rng.integers(2,14)
        mode=tr%3
        if mode==0: # same direction, different radii
            x=np.zeros((n,1)); x[:,0]=np.exp(rng.uniform(0,rng.uniform(.1,3),n)); t0=rng.uniform(.2,.995,n) if rng.random()<.5 else np.full(n,rng.uniform(.2,.995)); rho=x[:,0]*np.sqrt(1/t0-1)
        else:
            x=rng.normal(size=(n,m))*np.exp(rng.normal(size=(n,1))); rho=np.linalg.norm(x,axis=1)*np.exp(rng.uniform(-3,1,n))
        k,P=mats(x,rho,s,ka); sc=1/np.sqrt(np.diag(P)); k=k*sc[:,None]*sc[None]; P=P*sc[:,None]*sc[None]; k=(k+k.T)/2
        # minimise v^T k v / v^T P v over v>=0 by projected gradient from several starts
        for st in range(3):
            v=rng.random(n)**2
            for it in range(150):
                q=v @ k @ v; e=v @ P @ v; gr=2*(k @ v)/e-2*q/e**2*(P @ v); v=np.maximum(v-0.2*gr*np.linalg.norm(v)/(np.linalg.norm(gr)+1e-12)/(1+it/20),0)
                if v.sum()==0: break
                v/=np.linalg.norm(v); best=min(best,(v @ k @ v)/(v @ P @ v))
    return best
for s in (7,8,10,13,17,25): print("positive measures, s=%g kappa=(s+1)/2=%.1f: smallest Q/E found %.4f"%(s,(s+1)/2,positive(s,(s+1)/2)))
def signed(s,ka,trials=4000):
    best=9
    for tr in range(trials):
        n=rng.integers(2,14)
        if tr%2: x=np.exp(rng.uniform(0,rng.uniform(.1,3),n))[:,None]; rho=x[:,0]*np.sqrt(1/rng.uniform(.2,.995)-1)
        else: x=rng.normal(size=(n,rng.integers(1,6)))*np.exp(rng.normal(size=(n,1))); rho=np.linalg.norm(x,axis=1)*np.exp(rng.uniform(-3,1,n))
        k,P=mats(x,rho,s,ka); sc=1/np.sqrt(np.diag(P)); k=(k+k.T)/2*sc[:,None]*sc[None]; P=P*sc[:,None]*sc[None]
        ev,U=np.linalg.eigh(P); keep=ev>1e-7; V=U[:,keep]/np.sqrt(ev[keep]); best=min(best,np.linalg.eigvalsh(V.T @ k @ V)[0])
    return best
for s,ka in ((3,1.5),(5,3),(5,3.9),(6,4),(7,4),(9,4),(20,4),(9,2)): print("signed s=%g kappa=%g: min Q/E = %.4f%s"%(s,ka,signed(s,ka),"  bound 1-4/(s-1)=%.4f"%(1-4/(s-1)) if ka==4 else ""))
# two clusters, Section 10 (3): ratio |k(u,t0)|/k(0,t0) maximal over u,t0
def ratio(s,ka):
    h=ka/2; la=(s-1)/2; best=0
    for u in np.linspace(.01,1.5,300):
        t0=np.linspace(np.exp(-u),1,2001)[1:-1]
        lk=np.cosh((h-1)*u)-t0*np.cosh(h*u)
        with np.errstate(all='ignore'):
            val=np.where(lk<0,-lk/(1-t0)*((1-t0)/(np.cosh(u)-t0))**(la+1),0)
        best=max(best,val.max())
    return best
for th in (.55,.6,.7,.8): print("theta=%.2f:"%th,[ (s,round(float(ratio(s,th*(s-1))),3)) for s in (20,50,100,200,400,800)])
print("kappa=(s+1)/2:",[(s,round(float(ratio(s,(s+1)/2)),4)) for s in (7,10,20,50,100,400,800)])
