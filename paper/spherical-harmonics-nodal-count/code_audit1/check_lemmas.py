# independent numerical tests of the statements used in the proofs (evidence only)
import numpy as np, math
from mpmath import mp, mpf, legenp, legendre, sin, cos, sqrt, pi, exp, quad, asin, log, findroot, besseljzero, factorial, binomial
from scipy.special import roots_legendre, eval_legendre, lpmv, gammaln
rng=np.random.default_rng(1)
j0=2.404825557695773
print('--- sin(theta_n) > 2/(n+1); n/sin(theta_n) < n(n+1)/2; bounds for N')
bad=0
for n in range(2,400):
    x=roots_legendre(n)[0].max(); s=math.sqrt(1-x*x)
    M=n*(n+2)/2 if n%2==0 else (n+1)**2/2
    if not(s>2/(n+1) and n/s<n*(n+1)/2 and n/s+1<M): bad+=1
print('violations',bad)
for n in (1,2,3,4,5,6,7,8):
    x=roots_legendre(n)[0].max(); s=math.sqrt(max(0,1-x*x)); print(n,'n/sin',round(n/s,4),'1+(n-1)/sin',round(1+(n-1)/s,4),'Harnack',n*n-3*n+(4 if n%2==0 else 3))
# normalized Ferrers functions by the ODE-free formula: P_n^{(j)} through Gegenbauer recurrence
def ferrers(n,j,th):
    x=np.cos(th); lam=j+0.5
    a=np.ones_like(x); 
    if n==j: b=a
    else:
        b=2*lam*x; a0=a; scale=np.zeros_like(x)
        for k in range(2,n-j+1):
            c=(2*x*(k+lam-1)*b-(k+2*lam-2)*a0)/k; a0,b=b,c
            m=np.maximum(np.abs(a0),np.abs(b)); f=np.where(m>1e100,1e-100,1.0); a0=a0*f; b=b*f; scale=scale-np.log(f)
        return b,j*np.log(np.sin(th))+scale
    return b,j*np.log(np.sin(th))
print('--- Lemma 8.1 (decay) and Lemma 8.2 (amplitude): worst ratios')
w1=-1e9; w2=1e9
for n in (2,3,5,8,14,30,56,140,280):
    th=np.linspace(1e-3,math.pi/2,40001)
    for j in sorted(set([1,2,n//28,n//4,n//2,3*n//4,n-1,n])):
        if j<1 or j>n: continue
        v,l=ferrers(n,j,th); L=np.log(np.abs(v)+1e-300)+l; mx=L.max(); p=np.sign(v)*np.exp(L-mx)
        nu=n+.5; mu=math.sqrt(j*j-.25)/nu; tau=math.asin(mu)
        k=th<=tau
        if k.sum()>3:
            t=th[k]; g=np.sqrt(np.maximum(mu**2/np.sin(t)**2-1,0)); I=np.concatenate([np.cumsum(((g[1:]+g[:-1])/2*np.diff(t))[::-1])[::-1],[0]])
            lb=0.5*np.log(mu/np.sin(t))-nu*I
            w1=max(w1,float(np.max(L[k]-mx-lb)))
        # amplitude at pi/2:  R(pi/2)*nu*(pi/2)/sqrt(mu) >= 1
        h=1e-5; u=lambda x: (lambda q:(np.sign(q[0])*np.exp(np.log(np.abs(q[0])+1e-300)+q[1]-mx)*np.sqrt(np.sin(x))))(ferrers(n,j,x))
        u0=u(np.array([math.pi/2]))[0]; du=(u(np.array([math.pi/2+h]))[0]-u(np.array([math.pi/2-h]))[0])/(2*h)
        Q=nu*nu*(1-mu*mu); R=math.sqrt(u0*u0+du*du/Q); w2=min(w2,math.pi/2*nu*R/math.sqrt(mu))
print('max of log p_j - log bound on (0,tau_j]:',w1,'(must be <= 0)');print('min of (pi/2) nu R(pi/2)/sqrt(mu):',w2,'(must be >= 1)')
