# Curated by Paata Ivanisvili
# Symmetric functions of n variables, stable version: variable h = f wt^{1/p}, tail condition as d linear constraints, N as a difference operator (so Q >= 0 is automatic for true tail functions and for all f)
import numpy as np, warnings; warnings.filterwarnings("ignore")
from scipy.optimize import minimize
from scipy.special import gammaln
rng=np.random.default_rng(5)
def run(n,d,p,trials=3,it=4000):
    x=np.arange(n+1.0); lw=gammaln(n+1)-gammaln(x+1)-gammaln(n-x+1)-n*np.log(2); y=(n-2*x)/np.sqrt(n)
    K=np.zeros((d+1,n+1)); K[0]=1; K[1]=y
    for k in range(1,d): K[k+1]=((n-2*x)*K[k]-np.sqrt(k*(n-k+1))*K[k-1])/np.sqrt((k+1)*(n-k))
    C=K[:d]*np.exp(lw*(1-1/p)); C/=np.linalg.norm(C,axis=1)[:,None]; U,s,Vt=np.linalg.svd(C,full_matrices=True); Z=Vt[d:]           # null space
    N=np.diag(np.full(n+1,n/2.0)); 
    for i in range(n): N[i,i+1]=-.5*(n-i)*((i+1)/(n-i))**(1/p); N[i+1,i]=-.5*(i+1)*((n-i)/(i+1))**(1/p)
    A=N @ Z.T
    def fg(c):
        h=c @ Z; m=np.abs(h).max(); h=h/m; g=(A @ c)/m; a=np.abs(h)**(p-2); u=a*h; D=(np.abs(h)**p).sum(); q=(u*g).sum()/D
        G=(p-1)*(a*g)+N.T @ u-q*p*u; return q,(Z @ G)/D/m
    st=[]
    for xi in (.5,.8,1.1,1.5): st.append(np.cos(xi*np.sqrt(d)*y+np.pi/2*(d%2))*np.exp(lw/p))
    for tau in (.8,1.2,1.6,2.0):                                   # bump f = e^{tau sqrt(d) y}: h is a tilted Gaussian
        e=tau*np.sqrt(d)*y+lw/p; e-=e.max(); st.append(np.exp(e)); st.append(np.exp(e)+(-1)**d*np.exp(e[::-1]))
    for _ in range(trials): st.append(rng.normal(size=n+1)*np.exp(lw/p*rng.choice([.5,1])))
    best=(9e9,None)
    for h0 in st:
        r=minimize(fg,Z @ h0,jac=True,method="L-BFGS-B",options=dict(maxiter=it,maxfun=2*it,maxcor=40,ftol=1e-13)); 
        if r.fun<best[0]: best=(r.fun,r.x)
    h=best[1] @ Z; f=h*np.exp(-lw/p); low=max(abs((np.exp(lw)*K[k]*f).sum())/np.sqrt((np.exp(lw)*f*f).sum()) for k in range(d)); return best[0],low
if __name__=="__main__":
    print("n d p | min Q  Q/bound  Q p/d (upper bounds known: 2+o(1) for large d)  24 p Q/d if p>=log d | relative low part")
    for n,ds in ((60,(2,6,12)),(150,(4,12,30)),(400,(8,30,80))):
        for d in ds:
            for p in (3.0,4.0,6.0,12.0,40.0):
                q,low=run(n,d,p); b=2/(17*p)*d**(1-1/p); print(n,d,p,"|",round(q,4),round(q/b,2),round(q*p/d,3),round(24*p*q/d,1) if p>=np.log(d) else "-","|",f"{low:.0e}","VIOLATION" if q<b else "",flush=True)
