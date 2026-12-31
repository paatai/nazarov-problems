# Curated by Paata Ivanisvili
# First level: J(s) = E( P_{rho+c s} |P_s f|^2 )^q, 1<q<2, f real or complex on the cube. (log J)'' = A c^2 + 2 B c + C ; c*(f) = largest root; sup over f ?
# If c* were bounded uniformly in n, rho: linear rate for p = 2q.
import numpy as np, sys
from scipy.optimize import minimize
from multiprocessing import Pool
from t1 import Full
def abc(S,Pm,Nm,q,u):
    u=u/np.abs(u).max(); v=np.abs(u)**2; Nu=Nm@u; w1=-2*(np.conj(u)*Nu).real; w2=2*np.abs(Nu)**2+2*(np.conj(u)*(Nm@Nu)).real
    K=Pm@v; mu=S.mu; J=(mu*K**q).sum(); a=Pm@w1; NK=Nm@K; Kq1=mu*K**(q-1); Kq2=mu*K**(q-2)
    # K' = a - c NK ; K'' = P w2 - 2c N P w1 + c^2 N^2 K
    k2=Pm@w2; Na=Nm@a; N2=Nm@NK
    J1_0=q*(Kq1*a).sum()/J; J1_1=-q*(Kq1*NK).sum()/J
    A=(q*(q-1)*(Kq2*NK**2).sum()+q*(Kq1*N2).sum())/J-J1_1**2
    B=(-q*(q-1)*(Kq2*a*NK).sum()-q*(Kq1*Na).sum())/J-J1_0*J1_1
    C=(q*(q-1)*(Kq2*a*a).sum()+q*(Kq1*k2).sum())/J-J1_0**2
    return A,B,C,-J1_0,-J1_1
def job(a):
    n,cplx,rho,q=a; S=Full(n); m=S.dim; Pm=S.ker(rho); Nm=np.array([S.N(e) for e in np.eye(m)]).T; rng=np.random.default_rng(2)
    def f(z):
        A,B,C,_,_=abc(S,Pm,Nm,q,z[:m]+(1j*z[m:] if cplx else 0))
        if A<=1e-10*(1+abs(B)+abs(C)): return 0.
        d=B*B-A*C; return -(-B+np.sqrt(d))/A if d>0 else 0.
    st=[]
    for t in range(400):
        z=rng.normal(size=m*(1+cplx))*np.exp(rng.normal(size=m*(1+cplx))*rng.choice([0,1,2,4])); 
        if t%3==0: z=z*(rng.random(len(z))<.5)+1e-6
        st.append((f(z),t,z))
    st.sort(key=lambda x:x[0]); best=-st[0][0]
    for v,t,z in st[:8]:
        o=minimize(f,z,method='BFGS',options=dict(maxiter=300)); best=max(best,-o.fun)
    return a,best
if __name__=="__main__":
    rh=(1e-4,1e-3,.01,.1,.5); qs=(1.05,1.25,1.5,1.75); sets=[(1,0),(1,1),(2,0),(2,1),(3,0),(3,1),(4,0)]
    jobs=[(n,cx,rho,q) for q in qs for rho in rh for n,cx in sets]
    with Pool(8) as P: R=dict(P.imap(job,jobs,chunksize=1))
    for q in qs:
        print("q=%.2f (p=%.1f): c* for (n,real/complex) = "%(q,2*q)," ".join("%d%s"%(n,'rc'[cx]) for n,cx in sets))
        for rho in rh: print("   rho=%g: "%rho," ".join("%.4g"%R[(n,cx,rho,q)] for n,cx in sets),flush=True)
