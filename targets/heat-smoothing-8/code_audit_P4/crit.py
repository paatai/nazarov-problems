# Curated by Paata Ivanisvili
# J = E K^q, K = P_rho(M^r), rho' = c, flow with a=1: M' = -V, V real and ARBITRARY (this contains G and the normalisation, so J''>=0 for all V <=> log J convex)
# M M'' = -M N^2 M + 2 M N V + V^2 - 2 V N M + (N M)^2  (equality case of (F2), eps = 0)
# J''/q = r^2 E W M^{r-2}V^2 + 2r E V(Th + c M^s N W) - r E NM Th + c^2 E NW N(M^r) + b E K^{b-1}( r P(M^s V) + c N K )^2 ; s=r-1, b=q-1, W=P(K^b), Th=N(W M^s)-W M^{s-1} N M
# min over V is A c^2 + 2 B c + C ; c* = largest root: log J is convex for all flows iff c >= c*(M) for all M
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
from t1 import Full,Rad
def abc(S,Pm,Nm,r,q,th):
    mu=S.mu; s=r-1; b=q-1; th=th-th.max(); M=np.exp(th); K=Pm@(M**r); W=Pm@(K**b); NM=Nm@M; NK=Nm@K; NW=Nm@W; Th=Nm@(W*M**s)-W*M**(s-1)*NM
    J=(mu*K**q).sum()
    # variable: V = M*v ; quadratic form H v^2 with weights mu
    d=mu*W*M**r; Q=(Pm*M**r)            # P(M^s V) = Q v
    H=r*r*np.diag(d)+b*r*r*(Q.T*(mu*K**(b-1)))@Q
    l0=r*mu*M*Th; l1=r*mu*M**r*NW+b*r*(Q.T@(mu*K**(b-1)*NK))
    D=1/np.sqrt(np.diag(H)); H2=D[:,None]*H*D; L=np.linalg.cholesky(H2+1e-15*np.eye(len(D))); u0=np.linalg.solve(L,D*l0); u1=np.linalg.solve(L,D*l1)
    A=(mu*(NW*(Nm@M**r)+b*K**(b-1)*NK**2)).sum()-u1@u1; C=-r*(mu*NM*Th).sum()-u0@u0; B=-u0@u1
    return A/J,B/J,C/J
def cstar(S,Pm,Nm,r,q,th):
    A,B,C=abc(S,Pm,Nm,r,q,th); 
    if not np.isfinite(A+B+C) or A<=1e-9*(1+abs(B)+abs(C)) : return 0.
    dsc=B*B-A*C
    return (-B+np.sqrt(dsc))/A if dsc>0 else 0.
def job(a):
    kind,n,rho,r,q=a; S=Full(n) if kind=='full' else Rad(n); Pm=S.ker(rho); m=S.dim; Nm=np.array([S.N(e) for e in np.eye(m)]).T; rng=np.random.default_rng(1); k=np.arange(m)
    f=lambda th: -cstar(S,Pm,Nm,r,q,th); st=[]
    for t in range(300):
        u=t%6
        if u==0: th=rng.normal(size=m)*10.**rng.uniform(-1.5,.8)
        elif u==1: th=rng.uniform(-4,4)*np.log(k+10.**rng.uniform(-3,1))
        elif u in (2,5): th=-(k-(rng.uniform(0,m) if u==2 else m/2))**2*10.**rng.uniform(-2,1)*rng.choice([1,1,-1])/m
        elif u==3: th=k*rng.normal()*10.**rng.uniform(-1,.6)
        else: th=np.cumsum(rng.normal(size=m))*10.**rng.uniform(-1.5,.7)
        try: st.append((f(th),t,th))
        except Exception: pass
    st.sort(key=lambda x:x[0]); best=-st[0][0]
    for v,t,z in st[:5]:
        try: o=minimize(f,z,method='L-BFGS-B',options=dict(maxiter=200),bounds=[(-30,30)]*m); best=max(best,-o.fun)
        except Exception: pass
    return a,best
if __name__=="__main__":
    sets=[('full',1),('full',2),('full',3),('rad',4),('rad',10),('rad',30),('rad',80)]; rh=(1e-4,.01,.1,.5,1.5)
    pq=[tuple(float(y) for y in x.split(':')) for x in sys.argv[1].split(',')]
    jobs=[(kd,n,rho,r,q) for r,q in pq for rho in rh for kd,n in sets]
    with Pool(8) as P: R=dict(P.imap(job,jobs,chunksize=1))
    for r,q in pq:
        print("r=%.2f q=%.2f (p=%.2f): critical speed ratio c* for n=1,2,3 | radial n=4,10,30,80"%(r,q,2*r*q))
        for rho in rh: print("   rho=%g: "%rho," ".join("%.3f"%R[(kd,n,rho,r,q)] for kd,n in sets),flush=True)
