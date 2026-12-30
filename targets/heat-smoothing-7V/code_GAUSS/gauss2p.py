# Curated by Paata Ivanisvili
# (1) algebra of the key inequality in Gauss space, time sigma=1/2 log(1+2 tau): c0^{-1}|psi'_zetabar|^2 - q^2/2 = psi'' - (2/(1+2tau))(-psi')   (one coordinate)
import sympy as sp
x,y,t=sp.symbols('x y tau',positive=True)
psi=x**2/(2*(1+t))+y**2/(2*t)+sp.log(t*(1+t))/2
Db=lambda f:(sp.diff(f,x)+sp.I*sp.diff(f,y))/2; D=lambda f:(sp.diff(f,x)-sp.I*sp.diff(f,y))/2
c0=sp.simplify(D(Db(psi))); pd=sp.diff(psi,t); a=Db(pd); q=sp.simplify(Db(a)/c0)
lhs=sp.simplify(sp.expand(a*sp.conjugate(a)).subs(sp.conjugate(x),x))/c0-q**2/2; rhs=sp.diff(pd,t)-2/(1+2*t)*(-pd)
print('c0 =',sp.factor(c0),'  q =',sp.factor(q),'  difference lhs-rhs =',sp.simplify(lhs-rhs))
# (2) direct numerical check n=1: k_p(f) >= (2/p) d for random Hermite tails, and convexity of log N*_sigma
import numpy as np
from scipy.optimize import minimize
X=np.linspace(-11,11,4401); g=np.exp(-X*X/2)/np.sqrt(2*np.pi)*(X[1]-X[0])
def he(n,z):
    h=[np.ones_like(z),z]
    for k in range(1,n+1): h.append((z*h[-1]-np.sqrt(k)*h[-2])/np.sqrt(k+1))
    return np.array(h[:n+1])
H=he(14,X); rng=np.random.default_rng(0)
for p in (3.,4.,6.):
    res=[]
    for d in (1,2,4,6):
        lev=np.arange(d,min(d+7,15)); B=H[lev]
        def k(c):
            f=c @ B; Nf=(c*lev) @ B; A=np.abs(f)**(p-2)*f*g; return (A @ Nf)/(A @ f)
        res.append((d,min(minimize(k,rng.normal(size=len(lev)),method='BFGS').fun for _ in range(12))/d))
    print('p=%g  2/p=%.4f 1/(p-1)=%.4f  min k_p/d over tails (n=1):'%(p,2/p,1/(p-1)),' '.join('d=%d: %.4f'%r for r in res),flush=True)
# convexity: N_sigma(K)^{p'}=E|K(sqrt(1+tau)X+i sqrt(tau)Y)|^{p'}
xg,wg=np.polynomial.hermite_e.hermegauss(48); wg=wg/wg.sum(); XX,YY=np.meshgrid(xg,xg,indexing='ij'); WW=(wg[:,None]*wg[None,:]).ravel()
def logNs(f,sig,p,D=9):
    pp=p/(p-1); tau=(np.exp(2*sig)-1)/2; Z=(np.sqrt(1+tau)*XX+1j*np.sqrt(tau)*YY).ravel(); M=he(D,Z)[:D+1]*np.exp(-sig*np.arange(D+1))[:,None]; fs=np.pad(f,(0,D+1-len(f)))*np.exp(-sig*np.arange(D+1))
    def obj(v):
        K=v @ M; A=np.abs(K)**2+1e-14; I=(WW*A**(pp/2)).sum(); l=fs @ v; gr=(M*(WW*A**(pp/2-1)*np.conj(K))).sum(1).real*pp; return np.log(I)/pp-np.log(l), gr/(I*pp)-fs/l
    r=minimize(obj,fs/np.linalg.norm(fs),jac=True,method='BFGS',options=dict(gtol=1e-9,maxiter=500)); return -r.fun
worst=9
for t in range(14):
    p=[3.,4.,6.][t%3]; f=rng.normal(size=5)*(rng.random(5)<.8); f[2]+=1; h=.12
    for s0 in (.15,.4,.8):
        a,b,c=[logNs(f,s0+e*h,p) for e in (-1,0,1)]; worst=min(worst,(a+c-2*b)/h**2)
print('n=1, 14 random f (degree<=4), p=3,4,6: min second derivative of log N*_sigma in sigma: %.5f'%worst)
