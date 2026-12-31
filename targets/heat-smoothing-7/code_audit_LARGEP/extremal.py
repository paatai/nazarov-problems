# Curated by Paata Ivanisvili
# Extremal search: min over T_d of Q = E|f|^{p-2} f Nf / E|f|^p, (i) all functions, n <= 6; (ii) symmetric functions of n = 60 ... 300 variables
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln
rng=np.random.default_rng(3)
def opt(B,wt,Nmul,p,c0s,lev,it=600):
    # f=B^T c ; wt = weights ; Nf = B^T (lev*c)
    def fg(c):
        f=c @ B; m=np.abs(f).max(); c=c/m; f=f/m; g=(lev*c) @ B; A=np.abs(f)**(p-2); u=A*f; num=(wt*u*g).sum(); den=(wt*np.abs(f)**p).sum(); q=num/den
        dn=B @ (wt*(p-1)*A*g)+lev*(B @ (wt*u)); dd=p*(B @ (wt*u)); return q,(dn-q*dd)/den/m
    best=(9e9,None)
    for c0 in c0s:
        r=minimize(fg,c0,jac=True,method="L-BFGS-B",options=dict(maxiter=it,maxfun=2*it,maxcor=30)); 
        if np.isfinite(r.fun) and r.fun<best[0]: best=(r.fun,r.x)
    return best
bound=lambda p,d:2/(17*p)*d**(1-1/p)
print("(i) all functions: n, d, p, min Q, Q/bound, Q p/d")
low=9e9
for n in (3,4,5,6):
    N=2**n; W=np.array([[(-1)**bin(x&s).count("1") for x in range(N)] for s in range(N)],float); L=np.array([bin(s).count("1") for s in range(N)])
    for d in range(1,n+1):
        idx=np.where(L>=d)[0]
        for p in (2.5,4.0,8.0,30.0):
            q,_=opt(W[idx],np.full(N,1/N),None,p,[rng.normal(size=len(idx))*np.exp(rng.normal(size=len(idx))*(t%2)) for t in range(8 if n<6 else 4)],L[idx].astype(float)); low=min(low,q/bound(p,d))
            if n==6: print(n,d,p,round(q,4),round(q/bound(p,d),2),round(q*p/d,3))
print("smallest Q/bound for n<=6:",low,flush=True)
print("(ii) symmetric functions: n, d, p, min Q, Q/bound, Q p/d, (p>=log d: Q/(d/(24p)))")
def sym(n,kmax):
    x=np.arange(n+1); lw=gammaln(n+1)-gammaln(x+1)-gammaln(n-x+1)-n*np.log(2); wt=np.exp(lw); K=np.zeros((kmax+1,n+1)); K[0]=1; K[1]=(n-2*x)/np.sqrt(n)
    for k in range(1,kmax): K[k+1]=((n-2*x)*K[k]-np.sqrt(k*(n-k+1))*K[k-1])/np.sqrt((k+1)*(n-k))
    return K,wt
for n,ds in ((60,(2,6,12)),(150,(4,12,30)),(300,(8,24))):
    K,wt=sym(n,min(n,n))
    for d in ds:
        for p in (3.0,4.0,6.0,12.0,40.0):
            km=min(n,max(6*d,40)); ks=np.arange(d,km+1); B=K[ks]; 
            keep=np.abs(B).max(0)*wt**(1/p)>1e-14; starts=[]
            x=np.arange(n+1); y=(n-2*x)/np.sqrt(n)
            for xi in (.6,1.0,1.4,2.0):
                t=np.cos(xi*np.sqrt(d)*y+(np.pi/2)*(d%2)); starts.append(B @ (wt*t))
            for tau in (1.0,1.5,2.0): starts.append(B @ (wt*np.exp(np.minimum(tau*np.sqrt(d)*y,300)-300*(tau*np.sqrt(d)*np.sqrt(n)>300))))
            starts.append(rng.normal(size=len(ks))*np.exp(-np.arange(len(ks))/5)); starts=[s/np.abs(s).max() for s in starts if np.isfinite(s).all() and np.abs(s).max()>0]
            q,_=opt(B,wt,None,p,starts,ks.astype(float),it=1500); print(n,d,p,round(q,4),round(q/bound(p,d),2),round(q*p/d,3),round(q*24*p/d,1) if p>=np.log(d) else "-",flush=True)
