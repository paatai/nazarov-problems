"""Second paper audit of version 2, Section 11: largest values of computed solutions (own code, RK4, copy closure, step 0.02).
Part 1: the initial values of code/chain_numerics.py (record data), f = 1.  Part 2: the front.  Part 3: random initial values in [0,1]."""
import os, re, numpy as np
def peak(u,f,T,dt,every=2):
    """u: (samples, sites); f(t): value or vector over samples. Returns the largest value per sample over sites < n-20, with site and time."""
    u=np.atleast_2d(u).astype(float); m,n=u.shape; pk=np.zeros(m); at=[(0,0.)]*m; t=0.
    def F(v,t):
        w=np.empty_like(v); w[:,0]=f(t); w[:,1:]=v[:,:-1]**2; w[:,:-1]-=v[:,:-1]*v[:,1:]; w[:,-1]-=v[:,-1]**2; return w
    for i in range(int(round(T/dt))+1):
        if i%every==0:
            s=u[:,:n-20]; j=s.argmax(1); x=s[np.arange(m),j]
            for a in np.nonzero(x>pk)[0]: pk[a]=x[a]; at[a]=(int(j[a]),round(t,3))
        k1=F(u,t);k2=F(u+dt/2*k1,t+dt/2);k3=F(u+dt/2*k2,t+dt/2);k4=F(u+dt*k3,t+dt); u=u+dt/6*(k1+2*k2+2*k3+k4); t+=dt
    return pk,at
src=open(next(p for p in('../code/chain_numerics.py','../version_1/code/chain_numerics.py') if os.path.exists(p))).read(); rec=np.array([float(x) for x in re.search(r'record = np\.array\(\[(.*?)\]',src,re.S).group(1).replace('\n',' ').split(',')])
u=np.zeros((1,160)); u[0,:len(rec)]=rec; p,a=peak(u,lambda t:1.,12,.001,1); print(f"record data, f=1, t<=12: {p[0]:.7f} at site {a[0][0]}, t={a[0][1]} (paper: 1.44614..., j=10, t=5.118)",flush=True)
p,a=peak(np.zeros((1,140)),lambda t:1.,56,.002,1); print(f"front, f=1, zero data, t<=56: {p[0]:.7f} at site {a[0][0]}, t={a[0][1]} (paper: 1.40069...)",flush=True)
rng=np.random.default_rng(12)
def data(kind,m,n):
    if kind=='uniform': return rng.random((m,n))
    if kind=='Bernoulli(p), p random': return (rng.random((m,n))<rng.random((m,1)))*1.
    return np.array([np.repeat(rng.integers(0,2,n),rng.integers(1,rng.integers(2,60),n))[:n] for _ in range(m)])*1.
def forcing(kind,m,T):
    if kind=='1': return lambda t:1.
    if kind=='0': return lambda t:0.
    r=rng.integers(0,2,(m,int(T)+2))*1.; return lambda t:r[:,int(t)]
for n,T,m in((3000,400,1),(400,60,40)):
    for kind in('uniform','Bernoulli(p), p random','0/1 blocks of random length'):
        for fk in('1','0','random 0/1 steps'):
            p,a=peak(data(kind,m,n),forcing(fk,m,T),T,.02); k=int(p.argmax()); print(f"n={n}, T={T}, {m} sample(s), data {kind}, f={fk}: largest value {p[k]:.4f} at site {a[k][0]}, t={a[k][1]}",flush=True)
