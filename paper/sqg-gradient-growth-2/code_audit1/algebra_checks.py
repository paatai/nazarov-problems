# Curated by Paata Ivanisvili
# Random tests of three elementary inequalities of the paper: (4.3) "pair", (4.6) "dual", Lemma 7.1.
import numpy as np
rng=np.random.default_rng(1)
F=lambda s: np.sign(s)*np.minimum(1,np.maximum(np.abs(s)-1,0))
def Phi(s):
    t=np.abs(s); return np.where(t<=1,0,np.where(t<=2,.5*(t-1)**2,.5+(t-2)))
# (4.6)
th=rng.uniform(-1,1,10**6); s=rng.standard_cauchy(10**6)*2
r=np.abs(th)+.5*th**2+Phi(s)-th*s
print('dual: min of r-(th-F)^2/2 =',(r-.5*(th-F(s))**2).min(),'; max of r-(2+|s|)|th-F| =',(r-(2+np.abs(s))*np.abs(th-F(s))).max())
# (4.3): a, b non-decreasing in lambda; Stieltjes integrals over a grid, exact for piecewise linear paths (trapezoid)
worst=1e9
for _ in range(20000):
    n=rng.integers(3,40); z=rng.integers(0,n)              # index z is lambda=0
    a=np.cumsum(rng.exponential(1,n)*(rng.random(n)<.6)); b=np.cumsum(rng.exponential(1,n)*(rng.random(n)<.6)); a-=a[z]; b-=b[z]; a+=rng.normal(); b+=rng.normal()
    nu,mu=rng.integers(0,n,2)
    def I(f,g,i,j): # int_i^j f dg, trapezoid = exact for piecewise linear
        sg=1 if j>=i else -1; i,j=min(i,j),max(i,j)
        return sg*np.sum(.5*(f[i:j]+f[i+1:j+1])*np.diff(g[i:j+1]))
    lhs=.5*(a[nu]-b[mu])**2-.5*(a[z]-b[z])**2; rhs=I(a-b,a,z,nu)+I(b-a,b,z,mu); worst=min(worst,lhs-rhs)
print('pair: min of lhs-rhs =',worst)
# Lemma 7.1: rho*I^2 <= C ell a P0 for beta=G/rho, G=a r/(r+|Xi|), Xi increasing and odd with slope between c and C ell^c times r/h (random)
sup=0
for _ in range(4000):
    kap=10**-rng.uniform(6,30); eps=.01; ell=np.log(1/kap); a=r0=kap**eps; h=np.exp(rng.uniform(np.log(kap**(1-eps)),np.log(r0)))
    d=ell**-2*10**rng.uniform(-3,0)
    x=rng.choice([-1,1])*np.exp(rng.uniform(np.log(h)-3,0)); e=np.exp(rng.uniform(np.log(h)-3,np.log(d))) if np.log(d)>np.log(h)-3 else d
    # logarithmic grid around the zero of x+s
    g=np.unique(np.concatenate([[0,e],-x+np.concatenate([-np.logspace(-32,0,900),np.logspace(-32,0,900)]),np.linspace(0,e,400)])); g=g[(g>=0)&(g<=e)]
    y=np.abs(x+g); rho=np.minimum(1,y+h); Xi=y*r0/h*rng.uniform(.3,3); Xi=np.minimum(Xi,3*ell**4)
    beta=a*r0/(r0+Xi)/rho; m=.5*(beta[1:]+beta[:-1])*np.diff(g); I=m.sum(); P0=(m*.5*(g[1:]+g[:-1])).sum(); r=min(1,abs(x)+h)
    if P0>0: sup=max(sup,r*I*I/(a*ell*P0))
print('Lemma 7.1: sup of rho I^2/(ell a P0) =',sup)
