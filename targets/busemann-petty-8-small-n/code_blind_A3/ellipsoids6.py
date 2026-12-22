# Curated by Paata Ivanisvili
"""Numerical check (evidence only) of Proposition 3 and of Lemma 1 on ellipsoids of revolution in R^n which are not in isotropic position; they satisfy
the hypothesis dS_K=C A_K^(n+1)du.  K={|x'|^2/p^2+s^2/q^2<=1}; all integrals over S^(n-1) are integrals over the angle with the axis."""
import numpy as np
from math import lgamma
rng=np.random.default_rng(1); g,w=np.polynomial.legendre.leggauss(400); th=(g+1)*np.pi/4; w=w*np.pi/4
def Gam2(a,x,n):
    b=a**(n+1); lo=np.full_like(b,.02); hi=np.full_like(b,50.)
    for _ in range(60): m=(lo+hi)/2; d=b*(m**(n-1)+m**(n+1))<2; lo=np.where(d,m,lo); hi=np.where(d,hi,m)
    y=np.maximum((lo+hi)/2,x); return b*(1/y-y)+2/n*(1-y**-float(n))
for n in (3,4,5,6,8):
    W=w*np.sin(th)**(n-2); W/=W.sum(); E=lambda f:(W*f).sum(); worst=9; worst2=9; dev=0
    for q in (.3,.5,.8,1.0,1.25,2.,3.):
        c,s=np.cos(th),np.sin(th); r=(s*s+c*c/q**2)**-.5; k=E(r**(n-1))**(-1/(n-1)); r=k*r; P,Q=k,k*q; h=np.sqrt(P*P*s*s+Q*Q*c*c)
        # section orthogonal to u (angle th with the axis): |K|/(kappa_n)=P^(n-1)Q; A_K(u)/kappa_(n-1)=P^(n-1)Q/h(u)
        a=P**(n-1)*Q/h; N=E(r**n); v=N**((n-1)/n); s0=N**(1/n); x=h/s0; dr=np.gradient(np.log(r),th); dr=(-(s*c)*(1-1/q**2))*(s*s+c*c/q**2)**-1.; sec=np.sqrt(1+dr**2); dev=max(dev,abs(E(a)-1),abs(N/(P**(n-1)*Q)-1),abs(E(x**-float(n))-1))
        V2=E(r**(n-2)*sec**2); worst2=min(worst2,E(Gam2(a,x,n))-(V2/N**((n-2)/n)-1))
        for _ in range(60):                       # random P>=0, gamma; M(a)=sup over the values of x (here x=N^(1-1/n)/a is a function of a)
            co=rng.exponential(size=3)*rng.choice([0,1],3); f=rng.normal(size=3); Pf=lambda t:co[0]/(1+t**2)+co[1]*(np.sin(3*t)**2)+co[2]*(t>1); gf=lambda t:f[0]*np.sin(2*t)+f[1]*np.exp(-t)+f[2]*(t>1.1)
            M=a**(n+1)*(1-x+Pf(x))+(1-x**-float(n))/n+gf(x)+rng.choice([0,.05])*rng.random(); L=1+E(r**(n-1)*(sec-1)+r**(n-1)*sec*Pf(r/sec/s0)); worst=min(worst,v*(1+E(M)-E(gf(x)))-L)
    print('n=%d: max deviation of the checks (mean a=1, volume, Blaschke-Santalo equality) %.1e; min of (right-left): Proposition 3 %.2e, Lemma 1(a) %.2e'%(n,dev,worst,worst2))
