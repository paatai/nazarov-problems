# Curated by Paata Ivanisvili
# Exploration only, not used in a proof: coefficients c, b, D of the quadratic form for the groups with m = 1, 2, 4, 8
# (SO(3), SU(3), Sp(3), F_4). A negative min D shows that the pointwise positivity fails for m = 4, 8 for some pairs of orbits.
import numpy as np, sys
from numpy.polynomial.legendre import leggauss
from math import gamma,pi,sqrt
from scipy.special import roots_jacobi
def eig(y): return np.cos(y)/sqrt(2)-np.sin(y)/sqrt(6), 2*np.sin(y)/sqrt(6), -np.cos(y)/sqrt(2)-np.sin(y)/sqrt(6)
def coeffs(y,m,n=60):
    x1,x2,x3=eig(y); e=m/2-1
    t,w=roots_jacobi(n,e,e)            # weight ((1-t)(1+t))^e
    lp=(x1+x2)/2+(x1-x2)/2*t; lm=(x2+x3)/2+(x2-x3)/2*t
    wp=w*(lp-x3)**e*((x1-x2)/2)**(2*e+1); wm=w*(x1-lm)**e*((x2-x3)/2)**(2*e+1)
    LP,LM=np.meshgrid(lp,lm,indexing='ij'); Wt=np.outer(wp,wm); d=LP-LM; s=LP+LM
    Z=(Wt*d).sum(); E=lambda f:(Wt*d*f).sum()/Z
    am=gamma((m+1)/2)/(sqrt(pi)*gamma(m/2)); ec=gamma((m+1)/2)/(sqrt(pi)*gamma(m/2))*2/m if m>0 else 0   # density at 0 of cos chi ~ (1-c^2)^(m/2-1); E|cos chi|
    X1=-sqrt(1.5)*s
    A=E(am*sqrt(2)/d); Psi=E(X1*am*sqrt(2)/d); Xi=E(X1**2*am*sqrt(2)/d); F=E(d)/sqrt(2)*ec
    return np.array([A,Psi,Xi,F])
def der(y,m,h=1e-4): return (coeffs(y+h,m)-coeffs(y-h,m))/(2*h)
for m in (1,2,4,8):
    worst=[]
    for yd in (0,5,10,15,20,25,28,29.5):
        y=np.radians(yd); C=coeffs(y,m); dC=der(y,m); h=C[2]-C[3]/2; dh=dC[2]-dC[3]/2; row=[]
        for ypd in np.linspace(-29.99,29.99,61):
            al=np.radians(ypd)-y
            if abs(al)<1e-3: continue
            Cp=coeffs(np.radians(ypd),m); hp=Cp[2]-Cp[3]/2
            c=np.cos(al)*C[0]-np.sin(al)*dC[0]; b=np.sin(al)*dC[1]; D=hp-np.cos(al)*h-np.sin(al)*dh
            row.append((b*b/(c*D) if c>0 and D>0 else np.inf,ypd,c,D))
        r=max(row,key=lambda t:t[0]); worst.append(r[0]); print('m=%d y=%5.1f  max b^2/(cD)=%.4f at y\'=%.1f; min c %.4f, min D %.2e; A %.4f F %.4f'%(m,yd,r[0],r[1],min(t[2] for t in row),min(t[3] for t in row),C[0],C[3]))
