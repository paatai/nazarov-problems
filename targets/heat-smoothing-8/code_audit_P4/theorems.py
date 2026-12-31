# Curated by Paata Ivanisvili
# P4 Theorem 1, P4/P4b Theorems 1,2: minimise/maximise over complex f in T_d(n), n<=5, small r and t included
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
from scipy.integrate import quad
from tests import Cube
CC={n:Cube(n) for n in (2,3,4,5)}
def q1(a):
    n,d,r,c,seed=a; C=CC[n]; idx=np.where(C.lev>=d)[0]; rng=np.random.default_rng(seed); best=np.inf
    def fg(z):
        k=len(idx); co=np.zeros(C.N,complex); co[idx]=z[:k]+1j*z[k:]; f=C.H @ co; s=np.abs(f).max(); f=f/s; v=np.abs(f)**2; h=C.P(r,v); G=C.G(f); Nh=C.Nn(h); D=(v*h).mean(); A=4*(G*h).mean()+(2+c)*(v*Nh).mean(); Q=A/D
        g=4*(.5*sum((h+h[j])*(f-f[j]) for j in C.fl)+2*C.P(r,G)*f)+(2+c)*4*Nh*f-Q*4*h*f; g=(C.H @ g)[idx]/C.N/D/s; return Q/(4*d),np.r_[g.real,g.imag]/(4*d)
    for t in range(12):
        z=rng.normal(size=2*len(idx))*np.tile(rng.random(len(idx))<rng.uniform(.3,1),2)*(1 if t%2 else np.r_[np.ones(len(idx)),np.zeros(len(idx))])
        if not np.abs(z).max(): continue
        best=min(best,minimize(fg,z,jac=True,method="L-BFGS-B",options=dict(maxiter=300)).fun)
    return n,d,r,c,best
def q2(a):
    n,d,p,t,seed=a; C=CC[n]; idx=np.where(C.lev>=d)[0]; e=np.exp(-t*C.lev[idx]); rng=np.random.default_rng(seed); best=np.inf
    def fg(z):
        k=len(idx); c=z[:k]+1j*z[k:]; co=np.zeros(C.N,complex); co[idx]=c; f=C.H @ co; s=np.abs(f).max(); f=f/s; co[idx]=c*e/s; g=C.H @ co; A=(np.abs(f)**p).mean(); B=(np.abs(g)**p).mean()
        gr=((C.H @ (np.abs(f)**(p-2)*f))[idx]/A-e*(C.H @ (np.abs(g)**(p-2)*g))[idx]/B)/C.N/s; return (np.log(A)-np.log(B))/p,np.r_[gr.real,gr.imag]
    for k in range(10):
        z=rng.normal(size=2*len(idx))*np.tile(rng.random(len(idx))<rng.uniform(.3,1),2)*(1 if k%2 else np.r_[np.ones(len(idx)),np.zeros(len(idx))])
        if not np.abs(z).max(): continue
        best=min(best,minimize(fg,z,jac=True,method="L-BFGS-B",options=dict(maxiter=300)).fun)
    return n,d,p,t,best/(d*t)
if __name__=="__main__":
    with Pool(8) as P:
        R=P.map(q1,[(n,d,r,c,1) for n in (3,4,5) for d in range(1,n+1) for r in (.001,.03,.3,1.5) for c in (.3,2.,10.,40.)],chunksize=1)
        W=lambda x:(1-np.exp(-x[2]))**(2/x[3]); assert all(np.isfinite(x[4]) for x in R)
        m=min(R,key=lambda x:x[4]/W(x)); print("P4 Theorem 1: min (left side)/(right side) = %.4f at n,d,r,C = %s; claim >= 1"%(m[4]/W(m),m[:4]))
        m=min(R,key=lambda x:x[4]); print("    without the factor (1-e^-r)^(2/C): min (left side)/(4d J) = %.4f at %s"%(m[4],m[:4]))
        for r in (.001,.03,.3,1.5): print("      r=%g: "%r,["C=%g: %.4f"%(c,min(x[4] for x in R if x[2]==r and x[3]==c)) for c in (.3,2.,10.,40.)])
        R=P.map(q2,[(n,d,p,t,2) for n in (3,4,5) for d in range(1,n+1) for p in (2.2,3.,4.,5.,8.,12.,17.) for t in (.003,.03,.2,1.,3.)],chunksize=1)
        for p in (2.2,3.,4.,5.,8.,12.,17.):
            k=int(np.ceil(np.log2(p)))-1; row=[]
            for t in (.003,.03,.2,1.,3.):
                eff=min(x[4] for x in R if x[2]==p and x[3]==t); bd=1/(4*(np.e*(2+np.log(1/t)))**k) if t<=1 else 1/(8*(2*np.e)**k); th=0
                for A in np.geomspace(.2,30,40): tau=t/(1+A)**k; th=max(th,quad(lambda s:(-np.expm1(-2*A*s))**(1/A),0,tau)[0]/t)
                row.append((t,round(float(eff),3),float('%.2g'%th),float('%.2g'%bd))); assert eff>=th>=bd-1e-12
            print(f"P4b p={p} k={k}: (t, smallest true rate/d, best rate from Theorem 1, rate of Theorem 2):",row)
