# Curated by Paata Ivanisvili
# Hostile audit of constructor_A16.md: independent numerical test (to about 12 digits) of (2.2), even AND odd powers of tau.
# Test functions h = 1_{|x|<=1} and h = 1_{|x|<=1} tr x^3 (tr x^3 is a harmonic polynomial of degree 3 on R^15).
# By averaging over the rotations that fix u: int_{<x,u>=t,|x|<=1} tr x^3 = p(u) kappa_14 [ t^3 (1-t^2)^7 - (3/16) t (1-t^2)^8 ],  p(u)=tr u^3 = 3s-12 s^3-12 s y^2 (|u|=1),
# so l0(A_h(u,0)-A_h(u,tau s)) = -kappa_14 [ (459/16) tau + (45/2) tau^3 ];   for h=1_B: -kappa_14 [357 tau^2+63 tau^4].
# Right side: (1/sqrt2) int_B h Lap Psi_tau ; Green: int_B p Lap Psi_j = (deg Psi_j - deg p) int_S p Psi_j.
import numpy as np
from math import gamma, pi, sqrt
k14=pi**7/gamma(8); S14=2*pi**7.5/gamma(7.5)
# spherical triangle of the chamber: x = v/|v|, v = p1 w1+p2 w2+p3 w3 with w_i the fundamental coweights (gaps (1,0,0),(0,1,0),(0,0,1)), p in the simplex
Gi=np.linalg.inv(np.array([[2.,-1,0],[-1,2,-1],[0,-1,2]]))
n=60; g,w=np.polynomial.legendre.leggauss(n); g=(g+1)/2; w=w/2
U,V=np.meshgrid(g,g,indexing="ij"); W=np.outer(w,w)*(1-U); a,b,c=U,(1-U)*V,(1-U)*(1-V)
q=np.stack([a,b,c],-1); nr=np.sqrt(np.einsum('...i,ij,...j',q,Gi,q))
A,B,C=a/nr,b/nr,c/nr; dom=W/nr**3          # solid angle up to a constant factor
D=(A+B)*(B+C)*(A+B+C); pi2=(A*B*C*D)**2; Z=(pi2*dom).sum(); mean=lambda F: (F*pi2*dom).sum()/Z
x1=A+B+C; x2=B+C; x3=C; m=(x1+x2+x3)/4; tr3=(x1-m)**3+(x2-m)**3+(x3-m)**3+(0-m)**3
Psi1=24*(A/(A+B)-C/(B+C)+(A-C)/(A+B+C)); Psi2=12*(A*A+C*C+3*A*C+6*B*(A+B+C))/D; Psi3=12*(A-C)/D; Psi4=3/D
rows=[("tau^1",(0-3)*S14*mean(tr3*Psi1)/sqrt(2),-459/16*k14),("tau^3",(-2-3)*S14*mean(tr3*Psi3)/sqrt(2),-45/2*k14),
      ("tau^2",(-1-0)*S14*mean(Psi2)/sqrt(2),-357*k14),("tau^4",(-3-0)*S14*mean(Psi4)/sqrt(2),-63*k14)]
for r in rows: print("coefficient of %s: right side of (2.2) %.12f , exact left side %.12f , quotient-1 = %.1e"%(r[0],r[1],r[2],r[1]/r[2]-1))
print("first formula of (2.2), h=1_B: -12 sqrt2 int_B 1/D = %.12f , exact A_tt = -14 kappa_14 = %.12f"%(-12*sqrt(2)*S14*mean(1/D)/12,-14*k14))
F=((15*A*A+25*A*B+20*A*C+20*B*B+25*B*C+15*C*C)*(A+B)*(B+C)-2*B**4)/D
print("mean of f=F/(60 sqrt2) over the sphere %.14f ; exact mean of |<x,q>|: %.14f"%(mean(F)/(60*sqrt(2)),gamma(7.5)/(sqrt(pi)*gamma(8))))
