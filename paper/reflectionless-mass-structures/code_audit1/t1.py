# Curated by Paata Ivanisvili
# own tests: (3.1), Lemmas 3.3 to 3.5, 4.2, 4.3, Theorem 8.1-type convexity, for random weights
import numpy as np
rng=np.random.default_rng(11)
k=lambda t,b: np.sign(t)*np.abs(t)**(-b)
def forces(z,w,b,rt,rw):                       # rt, rw: positions and weights of exterior masses
    F=np.zeros(len(z))
    for i in range(len(z)):
        d=z[i]-np.delete(z,i); F[i]=(np.delete(w,i)*k(d,b)).sum()+((rw*k(z[i]-rt,b)).sum() if len(rt) else 0)
    return F
def solve(w,b,theta,rt,rw,z0,lu=np.array([]),lw=np.array([]),e0=0.,iters=600):   # F_i-theta*z_i = const; last point fixed; left masses at the distances lu from z_0; F_1-F_0=e0
    z=z0.copy(); n=len(z)
    def G(z):
        F=forces(z,w,b,np.concatenate([rt,z[0]-lu]),np.concatenate([rw,lw]))-theta*z; d=F[1:]-F[:-1]; d[0]-=e0; return d
    g=np.log(np.diff(z)); zn=z[-1]
    pos=lambda g: zn-np.concatenate([np.cumsum(np.exp(g)[::-1])[::-1],[0]])
    for it in range(iters):
        r=G(pos(g)); 
        if abs(r).max()<1e-12*(1+abs(w).sum()): break
        J=np.zeros((n-1,n-1)); h=1e-6
        for j in range(n-1): e=np.zeros(n-1); e[j]=h; J[:,j]=(G(pos(g+e))-G(pos(g-e)))/(2*h)
        s=np.linalg.solve(J,-r); t=min(1,0.7/abs(s).max()); g=g+t*s
    return pos(g),abs(r).max()
bad=0; tests=0; mono=[]; mr=[]
for tr in range(40):
    b=rng.uniform(.1,.9); n=rng.integers(3,9); w=np.exp(rng.normal(0,1.2,n)); rt=np.sort(rng.uniform(1,30,4)); rw=np.exp(rng.normal(0,1,4)); lu=rng.uniform(.05,20,3); lw=np.exp(rng.normal(0,1,3)); e0=rng.choice([0,rng.uniform(0,3)])
    z,e1=solve(w,b,0,rt,rw,np.linspace(-n,0,n))           # block with right exterior, last point fixed at 0
    G,e2=solve(w,b,1.,np.array([]),np.array([]),np.linspace(-n,0,n))
    r=np.diff(G)/np.diff(z); mono.append((np.diff(np.log(r)).min(),max(e1,e2)))                 # squeezing: ratios nondecreasing
    # relaxation: block with both exteriors, F equal; left masses placed relative to the block
    zz,e3=solve(w,b,0,rt,rw,z*0.5,lu,lw,e0)
    q=np.diff(z)/np.diff(zz); mr.append((np.diff(np.log(q)).max(),np.log(q).min(),e3))
print('Lemma 3.4: min of log-ratio steps (should be >=0):',min(m[0] for m in mono),' residual',max(m[1] for m in mono))
print('Lemma 3.5: max of log-ratio steps (should be <=0):',max(m[0] for m in mr),' min log ratio (>=0):',min(m[1] for m in mr),'cases',len(mr),'residual',max(m[2] for m in mr))
# Lemma 4.2, 4.3 for trap equilibria: the three quotients and the balance
q1=[];q2=[];q3=[]
for tr in range(60):
    b=rng.uniform(.15,.85); n=rng.integers(4,14); w=np.exp(rng.normal(0,1.5,n)); x,e=solve(w,b,1.,np.array([]),np.array([]),np.linspace(-n,0,n)*w.max()**(1/(1+b)))
    F=forces(x,w,b,np.array([]),np.array([])); o=rng.integers(0,n); X=x-x[o]; C1=2**(8+b)/(b*(1-b))
    for i in range(n):
        if i==o: continue
        y=abs(X[i]); a=1/b+(w[np.abs(X)>y*(1+1e-12)]*np.abs(X[np.abs(X)>y*(1+1e-12)])**(-1-b)).sum(); lo,hi=min(0,X[i]),max(0,X[i]); nx=w[(X>=lo-1e-12)&(X<=hi+1e-12)].sum(); N=w[np.abs(X)<=y*(1+1e-12)].sum()
        q1.append(a*y**(1+b)/nx/C1); q2.append(N/(a*y**(1+b))); q3.append(N/nx)
print('Lemma 4.2(a): max a y^(1+b)/n /C1 =',max(q1),' (c): max N/(a y^(1+b)) =',max(q2),' balance: max N/n =',max(q3))
