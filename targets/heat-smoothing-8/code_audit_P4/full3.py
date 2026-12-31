# Curated by Paata Ivanisvili
# complete chain (III): M_1 = P_{rho+c s}|P_s f|^2, M_{i+1} = P_{rho_i}(M_i^r), rho_i value rho*lam^i*(1+c)/c, slope (1+c)*lam^i (i=1..k-1), J = E M_k^r, p = 2 r^k. min over f of (log J)''/scale, fixed slopes
import numpy as np, sys, time
from scipy.optimize import minimize
from multiprocessing import Pool
from t1 import Full,Rad
def job(a):
    kind,n,r,k,c,lam,rho,seed=a; S=Full(n) if kind=='full' else Rad(n); m=S.dim; Nm=np.array([S.N(e) for e in np.eye(m)]).T; mu=S.mu; ts=[rho]+[rho*lam**i*(1+c)/c for i in range(1,k)]; sl=[c]+[(1+c)*lam**i for i in range(1,k)]; Ps=[S.ker(t) for t in ts]; R=np.random.default_rng(seed)
    if kind=='rad': d=np.sqrt(mu); w0,U=np.linalg.eigh((lambda B:(B+B.T)/2)((d[:,None]*Nm)/d[None,:])); E=U/d[:,None]
    else:
        H=np.ones((1,1)); 
        for _ in range(n): H=np.kron(H,[[1,1],[1,-1]])
        E=H; w0=np.array([bin(i).count('1') for i in range(m)])
    def f(z):
        u=E@(z[:m]+1j*z[m:]); mx=np.abs(u).max()
        if mx<1e-200: return 1.
        u=u/mx; Nu=Nm@u; w,w1,w2=np.abs(u)**2,-2*(np.conj(u)*Nu).real,2*np.abs(Nu)**2+2*(np.conj(u)*(Nm@Nu)).real
        for i,(P,s) in enumerate(zip(Ps,sl)):
            K=P@w; a=P@w1; NK=Nm@K; K1=a-s*NK; K2=P@w2-2*s*(Nm@a)+s*s*(Nm@NK); w,w1,w2=K**r,r*K**(r-1)*K1,r*(r-1)*K**(r-2)*K1**2+r*K**(r-1)*K2
        J,J1,J2=(mu*w).sum(),(mu*w1).sum(),(mu*w2).sum(); g=J2/J-(J1/J)**2; return g/((mu*w1*w1/w).sum()/J-(J1/J)**2+1e-6*(J1/J)**2+1e-12)
    t0=time.time(); best=9.
    while time.time()-t0<70:
        C=[]
        for t in range(60):
            lo=R.integers(0,int(w0.max())+1); hi=lo+R.integers(0,9); msk=(w0>=lo-.5)&(w0<=hi+.5); z=np.r_[R.normal(size=m)*msk,R.normal(size=m)*msk*(t%2)]*np.exp(R.normal(size=2*m)*R.choice([0,1]))
            if np.abs(z).max()>0: C.append((f(z),tuple(z)))
        C.sort(key=lambda x:x[0])
        for v,z in C[:2]:
            o=minimize(f,np.array(z),method='L-BFGS-B',options=dict(maxiter=120)); best=min(best,o.fun,v)
            if time.time()-t0>80: break
    return a,best
if __name__=="__main__":
    jobs=[(kd,n,r,k,c,3.,rho,1) for r,k,c in ((1.25,1,1.5),(1.5,1,3.),(1.5,2,3.),(1.35,4,3.)) for rho in (.002,.05) for kd,n in (('full',4),('rad',12),('rad',40))]
    with Pool(8) as P: R=dict(P.imap(job,jobs,chunksize=1))
    for r,k,c in ((1.25,1,1.5),(1.5,1,3.),(1.5,2,3.),(1.35,4,3.)):
        for rho in (.002,.05): print("r=%.2f k=%d (p=%.2f) c=%g rho=%g: min (log J)''/scale: "%(r,k,2*r**k,c,rho)," ".join("%s%d %.3g"%(kd,n,R[(kd,n,r,k,c,3.,rho,1)]) for kd,n in (('full',4),('rad',12),('rad',40))))
