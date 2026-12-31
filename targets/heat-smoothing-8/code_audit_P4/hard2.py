# Curated by Paata Ivanisvili
# (1) long search for c* at the second level (M>0, V arbitrary real), starts far from products; (2) chain with k averages, exact minimisation over V for given lambda: is min_V J'' >= 0 ?
import numpy as np, sys, time
from scipy.optimize import minimize
from multiprocessing import Pool
from t1 import Full,Rad
from crit import cstar
def mk(kind,n): S=Full(n) if kind=='full' else Rad(n); return S,np.array([S.N(e) for e in np.eye(S.dim)]).T
def search(a):
    kind,n,rho,r,q,seed=a; S,Nm=mk(kind,n); Pm=S.ker(rho); m=S.dim; rng=np.random.default_rng(seed); t0=time.time(); best=0.; k=np.arange(m)
    f=lambda th: -cstar(S,Pm,Nm,r,q,th)
    while time.time()-t0<100:
        c=[]
        for t in range(60):
            th=rng.normal(size=m)*10.**rng.uniform(-1,1.2)
            if t%3==1: th=np.log(np.abs(np.cos(rng.uniform(0,3)*k+rng.uniform(0,6))+rng.uniform(-1,1)*np.cos(rng.uniform(0,3)*k))+10.**rng.uniform(-6,0))*rng.uniform(.5,3)
            if t%3==2: th=np.logaddexp(rng.normal()*k+rng.normal()*5,rng.normal()*k+rng.normal(size=m)*.3)
            try: c.append((f(th),tuple(th)))
            except Exception: pass
        c.sort(key=lambda x:x[0])
        for v,z in c[:2]:
            try: o=minimize(f,np.array(z),method='L-BFGS-B',options=dict(maxiter=150),bounds=[(-40,40)]*m); best=max(best,-o.fun)
            except Exception: pass
            if time.time()-t0>110: break
    return a,best
def minV(S,Nm,Ps,cs,r,th):          # levels: M_1=e^th, M_{i+1}=P_i(M_i^r), rho_i'=cs[i]; J=E M_k^r ; returns min_V J''/(scale)
    mu=S.mu; m=S.dim; Ms=[np.exp(th-th.max())]
    for P in Ps: Ms.append(P@(Ms[-1]**r))
    # M_i' = L_i V + l_i
    Ls=[-np.eye(m)]; ls=[np.zeros(m)]
    for P,c,M,Mn in zip(Ps,cs,Ms[:-1],Ms[1:]): D=P*(r*M**(r-1)); Ls.append(D@Ls[-1]); ls.append(D@ls[-1]-c*(Nm@Mn))
    H=np.zeros((m,m)); g=np.zeros(m); c0=0.; pos=0.
    def sq(w,L,l):
        nonlocal H,g,c0,pos
        H=H+(L.T*w)@L; g=g+L.T@(w*l); c0+=(w*l*l).sum(); pos+=(np.abs(w)*l*l).sum()
    al=mu*r*Ms[-1]**(r-1); sq(mu*r*(r-1)*Ms[-1]**(r-2),Ls[-1],ls[-1])
    for i in range(len(Ps)-1,-1,-1):   # al as a measure: sum al K'' , K''=P(w''-2cN w'+c^2 N^2 w)
        b=Ps[i].T@al; M=Ms[i]; c=cs[i]; nb=Nm.T@b; w=M**r
        g=g+Ls[i].T@(-c*nb*r*M**(r-1)); c0+=-2*c*(nb*r*M**(r-1)*ls[i]).sum()+c*c*((Nm.T@nb)*w).sum(); pos+=c*c*(np.abs(nb)*np.abs(Nm@w)).sum()
        sq(b*r*(r-1)*M**(r-2),Ls[i],ls[i]); al=b*r*M**(r-1)
    # al * M_1'' , M'' = -N^2M + 2 N V + V^2/M - 2 V NM/M + (NM)^2/M
    M=Ms[0]; NM=Nm@M; H=H+np.diag(al/M); g=g+Nm.T@al-al*NM/M; c0+=(al*(NM**2/M-Nm@NM)).sum(); pos+=(al*NM**2/M).sum()
    d=1/np.sqrt(np.diag(H)); return (c0-(d*g)@np.linalg.solve(d[:,None]*H*d+1e-14*np.eye(m),d*g))/pos
def chain(a):
    kind,n,r,k,lam,rho,seed=a; S,Nm=mk(kind,n); m=S.dim; Ps=[S.ker(rho*lam**i) for i in range(k-1)]; cs=[lam**(i+1) for i in range(k-1)]; rng=np.random.default_rng(seed); j=np.arange(m); best=9.; t0=time.time()
    f=lambda th: minV(S,Nm,Ps,cs,r,th)
    c=[]
    for t in range(400):
        u=t%4; th=rng.normal(size=m)*10.**rng.uniform(-1.5,1) if u==0 else rng.uniform(-4,4)*np.log(j+10.**rng.uniform(-3,1)) if u==1 else -(j-rng.uniform(0,m))**2*10.**rng.uniform(-2,1)/m if u==2 else np.cumsum(rng.normal(size=m))*10.**rng.uniform(-1.5,.7)
        try: v=f(th); c.append((v if np.isfinite(v) else 9.,tuple(th)))
        except Exception: pass
    c.sort(key=lambda x:x[0]); best=c[0][0]
    for v,z in c[:6]:
        try: o=minimize(lambda t: np.nan_to_num(f(t),nan=9.),np.array(z),method='L-BFGS-B',options=dict(maxiter=150),bounds=[(-40,40)]*m); best=min(best,o.fun)
        except Exception: pass
        if time.time()-t0>60: break
    return a,best
if __name__=="__main__":
    j1=[(kd,n,rho,r,q,5) for r,q in ((1.5,1.5),(1.3,1.7)) for rho in (.003,.1) for kd,n in (('full',1),('full',4),('rad',15),('rad',40))]
    j2=[(kd,n,r,k,lam,rho,5) for r,k in ((1.5,3),(1.5,4),(1.3,4)) for lam in (3.,6.) for rho in (1e-3,.05) for kd,n in (('full',1),('full',2),('full',3),('rad',12),('rad',30))]
    with Pool(8) as P: R1=dict(P.imap(search,j1,chunksize=1)); R2=dict(P.imap(chain,j2,chunksize=1))
    for r,q in ((1.5,1.5),(1.3,1.7)):
        for rho in (.003,.1): print("two averages r=%.1f q=%.1f rho=%g: c* = "%(r,q,rho)," ".join("%s%d: %.4f"%(kd,n,R1[(kd,n,rho,r,q,5)]) for kd,n in (('full',1),('full',4),('rad',15),('rad',40))))
    for r,k in ((1.5,3),(1.5,4),(1.3,4)):
        for lam in (3.,6.):
            for rho in (1e-3,.05): print("chain r=%.1f, %d powers (p=%.2f), lambda=%g rho=%g: min_V J''/scale: "%(r,k,2*r**k,lam,rho)," ".join("%s%d: %.2e"%(kd,n,R2[(kd,n,r,k,lam,rho,5)]) for kd,n in (('full',1),('full',2),('full',3),('rad',12),('rad',30))))
