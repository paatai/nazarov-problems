# Curated by Paata Ivanisvili
# Floating point, evidence only.  The primal inequality for functions of x_1+...+x_n, that is f = f(k), k = #{j: x_j = 1};
# multi-start L-BFGS for the minimum of E|grad f|^p/(E|f|^p-|Ef|^p).  Last line: control run at p = 1.05, where the minimum is below 1.
import numpy as np, sys
from scipy.optimize import minimize
from scipy.special import gammaln
rng=np.random.default_rng(3)
def run(n,p,nst):
    k=np.arange(n+1); lw=gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)-n*np.log(2); w=np.exp(lw); w/=w.sum()
    def f(u):
        m=(w*u).sum(); d=np.diff(u)/2                       # d[k]=(u[k+1]-u[k])/2
        up=np.append(d,0); dn=np.insert(d,0,0)              # at level k: (n-k) up-neighbours, k down-neighbours
        g2=(n-k)*up**2+k*dn**2+1e-300
        A=(w*np.abs(u)**p).sum()-np.abs(m)**p; B=(w*g2**(p/2)).sum()
        if A<=1e-15*B: return 50.,np.zeros(n+1)
        dA=p*w*np.sign(u)*np.abs(u)**(p-1)-p*np.sign(m)*np.abs(m)**(p-1)*w
        c=w*(p/2)*g2**(p/2-1)
        t=(c*(n-k)*2*up)[:-1]+(c*k*2*dn)[1:]                # derivative w.r.t. d[k]
        dB=np.zeros(n+1); dB[1:]+=t/2; dB[:-1]-=t/2
        return np.log(B)-np.log(A), dB/B-dA/A
    best=1e9; z=(2*k-n)/np.sqrt(n)
    for s in range(nst):
        t=s%6
        u=np.tanh(z*rng.uniform(.2,3)+rng.normal()*.5) if t==0 else z+rng.normal()*.5 if t==1 else np.sign(z)*np.abs(z)**rng.uniform(.2,3) if t==2 else rng.standard_normal(n+1).cumsum()/np.sqrt(n) if t==3 else (z>rng.normal())+0.01*z if t==4 else np.sin(z*rng.uniform(.5,3)+rng.normal())
        r=None
        for rep in range(3):
            r=minimize(f,u/np.abs(u).max(),jac=True,method='L-BFGS-B',options=dict(maxiter=6000,maxfun=12000,maxcor=40,ftol=1e-15,gtol=1e-11)); u=r.x
        if r.fun<best: best=r.fun; bu=r.x
    print(f"p={p:.5f} n={n}: min E|grad f|^p/(E|f|^p-|Ef|^p) over functions of x_1+...+x_n = {np.exp(best):.9f}",flush=True)
for n in (10,40,100,200,400): run(n,4/3,12)
run(400,1.05,6)
