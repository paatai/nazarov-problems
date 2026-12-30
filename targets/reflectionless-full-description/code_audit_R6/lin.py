# Curated by Paata Ivanisvili
# Hostile audit of R6: linearization of three layers per period 3 (d=2), critical wave number, independent of light.py.
import numpy as np
from scipy.special import kv, gamma, zeta
from scipy.optimize import brentq, fsolve
from math import pi, sqrt
s=1.5; b=s-1; L=3.0
def I(mu,xi,v):  # int (u^2+v^2)^(-mu-1/2) cos(xi u) du, v>0, xi>0
    return 2*sqrt(pi)/gamma(mu+0.5)*(xi/(2*v))**mu*kv(abs(mu),xi*v)
c1=sqrt(pi)*gamma(s/2)/gamma((s+1)/2)          # int (1+u^2)^(-(s+1)/2) du
phi=lambda xi,v: I((s-2)/2,xi,abs(v))/(s-1)
dphi=lambda xi,v: -v*I(s/2,xi,abs(v))
ddphi=lambda xi,v: -(I(s/2,xi,abs(v))-(s+1)*v*v*I((s+2)/2,xi,abs(v)))
def H(q,x): return zeta(q,x)
def Phi(t):   # symmetric sum sgn(t+3m)|t+3m|^-b, 0<t<3, by Hurwitz zeta (analytic continuation)
    x=t/L
    from mpmath import zeta as mz
    return float(L**(-b)*(mz(b,x)-mz(b,1-x)))
def S2(t):    # sum |t+3m|^-s
    x=(t%L)/L
    return L**(-s)*(zeta(s,x)+zeta(s,1-x)) if x>0 else L**(-s)*2*zeta(s,1)
# c2: int (1-cos u)|u|^(-s-1) du ; c3 k^(s-1) = int sgn(u)|u|^-s sin(ku) du
c2=-2*gamma(-s)*np.cos(pi*s/2); c3=2*gamma(1-s)*np.cos(pi*s/2)
def positions(w):
    def eq(p):
        p1,p2=p
        return [w[0]*Phi(p1)-w[2]*Phi(p2-p1), w[0]*Phi(p2)+w[1]*Phi(p2-p1)]
    p=fsolve(eq,[0.9,2.1],xtol=1e-13); p0=0.0
    return np.array([p0,*p]), w[1]*Phi(p[0])+w[2]*Phi(p[1])
def mat(k,w,p,M=12):
    A=np.zeros((6,6))
    for i in range(3):
        A[i,i]+=w[i]*c2*k**s
        A[3+i,3+i]+=w[i]*c3*k**(s-1)
        for j in range(3):
            A[i,i]-=w[j]*b*c1*S2(p[i]-p[j])
            for m in range(-M,M+1):
                if j==i and m==0: continue
                D=p[i]-p[j]-L*m
                A[i,j]+=w[j]*ddphi(k,D); A[i,3+j]-=w[j]*dphi(k,D)
                A[3+i,j]-=w[j]*k*dphi(k,D); A[3+i,3+j]+=w[j]*k*phi(k,D)
    return A
for w,ref in (((0.2,1,1),[(0.01,4.331297),(0.03,4.349091)]),((0.2,1.2,0.9),[(0.01,4.475375),(0.03,4.494979)])):
    p,res=positions(w)
    f=lambda k: np.linalg.det(mat(k,w,p))
    ks=np.linspace(2.0,9,300); v=[f(k) for k in ks]
    roots=[brentq(f,ks[i],ks[i+1],xtol=1e-12) for i in range(299) if v[i]*v[i+1]<0]
    (e1,k1),(e2,k2)=ref; a=(k2-k1)/(e2**2-e1**2); k0=k1-a*e1**2
    kc=max(roots); u,sv,vt=np.linalg.svd(mat(kc,w,p)); n=vt[-1]/vt[-1][0]
    print("w",w,"p",p.round(6),"force on layer 0: %.1e"%res)
    print("  roots of det:",[round(r,6) for r in roots]," extrapolated from R6 table: %.6f"%k0)
    print("  kernel (a0,a1,a2,b0,b1,b2):",n.round(6)," smallest singular values",sv[-2:])
