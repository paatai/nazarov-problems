# Curated by Paata Ivanisvili
"""f = x1...xm, u = 1_{(1,...,1)} + 1_{(-1,...,-1)}: P_s u = 2^{1-m}(1-rho^2)^{m/2} cosh(tau S), tanh tau = rho.
Limit s->infinity with v = +-1: exp(M_f(s)+m s) >= c_m(alpha) := m! |[t^m](cosh t)^alpha| 2^{-alpha(m-1)/2}   (exact Taylor coefficients).
Part 2: direct check on all points of the cube with the best v (fast Walsh transform, no symmetry used)."""
from fractions import Fraction as F
import math, numpy as np
def coeff(m,a):   # [t^m](cosh t)^a, a Fraction: y' cosh = a y sinh
    c=[F(0)]*(m+1); c[0]=F(1); ch=[F(1,math.factorial(j)) if j%2==0 else F(0) for j in range(m+1)]; sh=[F(1,math.factorial(j)) if j%2 else F(0) for j in range(m+1)]
    for n in range(1,m+1): c[n]=(a*sum(c[j]*sh[n-1-j] for j in range(n))-sum(F(j)*c[j]*ch[n-j] for j in range(1,n)))/n
    return c[m]
for p in (F(201,100),F(5,2),F(3),F(4),F(6),F(8),F(10),F(20),F(100),F(1000)):
    a=1-2/p; row=[(m,float(math.factorial(m)*abs(coeff(m,a)))*2**(-float(a)*(m-1)/2)) for m in range(2,31,2)]
    m0=next(m for m,c in row if c>1); print("p=%-6s smallest even m with c_m>1: %d ; c_m for m=%d,%d,%d: %s"%(float(p),m0,m0-2,m0,m0+2,["%.4g"%dict(row)[k] for k in (m0-2,m0,m0+2)]))
def direct(m,p,rho):
    K=2**m; bits=(np.arange(K)[:,None]>>np.arange(m))&1; x=1-2*bits; f=x.prod(1).astype(float); lev=bits.sum(1); al=1-2/p
    def wht(g):
        g=g.copy(); h=1
        while h<K:
            g=g.reshape(-1,2*h); A,B=g[:,:h].copy(),g[:,h:].copy(); g[:,:h]=A+B; g[:,h:]=A-B; g=g.reshape(-1); h*=2
        return g
    P=lambda g:wht(wht(g)*rho**lev)/K; u=np.zeros(K); u[0]=u[-1]=1
    return np.sqrt(np.mean(P(f*P(u)**al)**2))/(rho**m*np.mean(u*u)**(al/2))
for m,p in ((6,3),(6,4),(8,4),(8,8),(10,4),(10,20)):
    print("m=%d p=%g: ||P(f (P u)^alpha)||_2/(rho^m ||u||^alpha) for rho=.05,.1,.2,.3,.5,.7: %s"%(m,p,[round(float(direct(m,p,r)),4) for r in (.05,.1,.2,.3,.5,.7)]))
