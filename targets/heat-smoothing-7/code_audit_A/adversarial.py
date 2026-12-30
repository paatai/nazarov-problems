# Curated by Paata Ivanisvili. Adversarial tests for constructor_A.md (N213): Theorem C's differential inequality, (A1), (A2).
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(11)
def cube(n):
    N=1<<n; lev=np.array([bin(k).count("1") for k in range(N)])
    H=np.array([[1.0]])
    for _ in range(n): H=np.block([[H,H],[H,-H]])
    flip=[np.arange(N)^(1<<i) for i in range(n)]
    return N,lev,H,flip
# (a) maximize Q'/(2 c_T Q) on lines, n=3 (Q' by central differences along the line)
n=3; N,lev,H,flip=cube(n)
D=lambda i,u:(u-u[flip[i]])/2
P=lambda t,u:H @ (np.exp(-t*lev)*(H @ u))/N
def Q(f,q,t,T,L):
    a=q-1; u=P(t,f); g=P(T,u*u); G=P(T,sum(D(i,u)**2 for i in range(n))); w=g**q
    return (np.sum(w*G/g)+(L+1)/2*np.sum(w*sum(D(i,g) for i in range(n))/g))/np.sum(w)
best=-9
for q in (1.05,1.5,2.0):
    for L in (.3,2.,10.):
        for T in (.03,.3,1.):
            c=1/np.expm1(2*T); h=1e-5*min(1,T)
            def obj(f):
                q0=Q(f,q,.05,T,L)
                if q0<1e-12: return 0
                return -((Q(f,q,.05+h,T+L*h,L)-Q(f,q,.05-h,T-L*h,L))/(2*h))/(2*c*q0)
            for s in range(6):
                f0=rng.normal(size=N); r=minimize(obj,f0,method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-7,fatol=1e-10))
                best=max(best,-r.fun)
print("(a) sup of Q'/(2 c_T Q) found by optimization (n=3): %.6f  (claim <= 1)"%best)
# (b) (A1),(A2): f in T_d, analytic gradients, L-BFGS
def test(n,d,p,ts,starts=4):
    N,lev,H,flip=cube(n); idx=np.where(lev>=d)[0]; m=len(idx)
    def val(a,mult):   # log of ||M f||_p with multiplier mult(|S|), and gradient in a
        c=np.zeros(N); c[idx]=a*mult[idx]; u=H @ c; s=np.mean(np.abs(u)**p); gr=H @ (np.abs(u)**(p-1)*np.sign(u))/N/s
        return np.log(s)/p, gr[idx]*mult[idx]
    out=[]
    for t in ts:
        mt=np.exp(-t*lev); worst=9
        for s in range(starts):
            a0=rng.normal(size=m)*(rng.random(m)<.3)+1e-3*rng.normal(size=m)
            f=lambda a:(lambda x,y:(-(x[0]-y[0]),-(x[1]-y[1])))(val(a,mt),val(a,np.ones(N)))
            r=minimize(f,a0,jac=True,method="L-BFGS-B",options=dict(maxiter=400)); worst=min(worst,-(-r.fun)/t)   # kappa_*
        out.append((t,worst*np.log(np.e/t)/d))
    lam=lev.astype(float); wd=9
    for s in range(starts):
        a0=rng.normal(size=m)*(rng.random(m)<.3)+1e-3*rng.normal(size=m)
        f=lambda a:(lambda x,y:(x[0]-y[0],x[1]-y[1]))(val(a,lam),val(a,np.ones(N)))
        r=minimize(f,a0,jac=True,method="L-BFGS-B",options=dict(maxiter=400)); wd=min(wd,np.exp(r.fun)*np.log(np.e*d)/d)
    return out,wd
for n,d,p in ((8,2,4.),(9,4,4.),(10,5,4.),(10,7,3.),(10,3,2.2)):
    o,wd=test(n,d,p,(1/d,.1,.5))
    print("(b) n=%d d=%d p=%.1f: min kappa_* log(e/t)/d at t=1/d,.1,.5: %s | min ||Df||log(ed)/(d||f||) %.3f"%(n,d,p," ".join("%.3f"%x[1] for x in o),wd))
