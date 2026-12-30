# Curated by Paata Ivanisvili
# Own exact check of the numbers in Section 3 of A9 (dim E = 26, F != 0), written from the formulas (3.2), (3.5), (5.2) of maximal-sections-cartan/constructor_A5.md.
from fractions import Fraction as Q
import sympy as sp
s,eta,tau,z,sg=sp.symbols('s eta tau z sigma')
R=sp.Rational
A1=-eta*s*(2*(784*s**4-752*s**2+193)*z**11+R(264,5)*(784*s**4-352*s**2+33)*z**10*eta**2+704*(784*s**4-32*s**2+3)*z**9*eta**4)
A2=-(1120*s**4-1316*s**2+421)*z**11-R(198,5)*(1120*s**4-532*s**2+57)*z**10*eta**2-352*(2240*s**4-84*s**2+9)*z**9*eta**4
A3=-eta*s*(4224*(5*s**2-2)*z**10+R(14080,3)*(130*s**2-3)*z**9*eta**2)
A4=-R(924,5)*(28*s**2-13)*z**10-4928*(56*s**2-1)*z**9*eta**2
A5=-68992*eta*s*z**9; A6=-R(24640,3)*z**9
t=tau*s
full=sp.expand((A1*t+A2*t**2+A3*t**3+A4*t**4+A5*t**5+A6*t**6))
full=sp.Poly(full,s); co={m[0]:c for m,c in full.terms()}; assert all(k%2==0 for k in co)
P=sum(c*sg**(k//2) for k,c in co.items())
ser=1+R(7,2)*sg+R(63,8)*sg**2+R(231,16)*sg**3+R(3003,128)*sg**4       # (1-sigma)^(-7/2)
assert sp.simplify(sp.series((1-sg)**R(-7,2),sg,0,5).removeO()-ser)==0
E=sp.Poly(sp.expand(P*ser),sg); psi=[sp.expand(E.coeff_monomial(sg**k)) for k in range(5)]
S=-sp.Poly(psi[1],tau).coeff_monomial(tau**2); J=-sp.Poly(psi[1],tau).coeff_monomial(tau)
print('S density:',S,'\nJ density:',J)
def mono(e): return {m:Q(int(c.p),int(c.q)) for m,c in sp.Poly(sp.expand(e),tau,z,eta).terms()}
d2=mono(sp.diff(psi[2],tau)); d3=mono(sp.diff(psi[3],tau))
# upper bounds with M0=int z^11=1
def qa(k,i): return Q(2,7)*(Q(2*i+1,k+1)+Q(1,6))
q0,q1,q2,q3=[qa(10-i,i) for i in range(4)]; s0,s1,s2=Q(421),Q(11286,5),Q(3168)
B12=s0*qa(11,0)+s1*qa(11,0)*qa(10,1)+s2*qa(11,0)*qa(10,1)*qa(9,2); th=B12/(4*s0)
g1=Q(23*24,21*22); g2=Q((23*24)**2,19*20*21*22)
print('int eta^2 rho <= %.4f int z^12, theta=%s=%.6f gamma1=%s gamma2=%.5f'%(B12,th,th,g1,g2))
from math import isqrt
def up(x):          # rational upper bound of sqrt
    n=10**9; v=Q(isqrt(int(x*n*n))+1,n); assert v*v>=x; return v
Z10=th*g1; Z9=qa(9,0)*Z10; W9=th*th*g2
tail={(1,10,1):up(Z10*q0),(1,9,3):up(Z9*q0*q1),(2,10,0):Z10,(2,9,2):Z9,(3,9,1):up(W9*Z9),(4,9,0):W9}   # tau^i z^k eta^j
def split(d):
    lin={};rest=Q(0);rest2=Q(0)
    for (i,k,j),c in d.items():
        if i==0: continue
        if i==1: lin[(k,j)]=c
        else: rest+=abs(c)*tail[(i-1,k,j)]; rest2+=i*abs(c)*tail[(i-1,k,j)]
    return [lin.get((11,0),Q(0)),lin.get((10,2),Q(0)),lin.get((9,4),Q(0))],rest,rest2
def bound(c,rest):
    # smallest K (to 1e-3) with |c0+c1 M1+c2 M2| + rest <= K(s0+s1 M1+s2 M2) for 0<=M1<=q0, 0<=M2<=q1 M1 : check the vertices of the cone section
    K=Q(0)
    for M1,M2 in ((Q(0),Q(0)),(q0,Q(0)),(q0,q0*q1)):
        v=abs(c[0]+c[1]*M1+c[2]*M2)+rest; K=max(K,v/(s0+s1*M1+s2*M2))
    return K
c2,r2,r22=split(d2); c3,r3,r33=split(d3)
K2,K22,K3=bound(c2,r2),bound(c2,r22),bound(c3,r3)
print('coefficients G2',c2,'rest %.1f, rest of second derivative %.1f'%(r2,r22)); print('coefficients G3',c3,'rest %.1f'%r3)
print('best constants: |G2|<=%.3f S, |psi2\'\'|<=%.3f S, |G3|<=%.3f S (text: 6.6, 11.5, 47)'%(K2,K22,K3)); assert K2<=Q(66,10) and K22<=Q(115,10) and K3<=47
L3,L4=Q(3008,229635),Q(-128,229635)
def total(K2,K22,K3):
    T0=up(Q(272,10))/2; T1=up(Q(185))/2+K2/2*T0
    return 8+L3*T1**2-L4*((up(Q(5900))+K3*T0)*T1+K22/2*T1**2),T0,T1
print('total with the constants of the text: %.4f (T0 %.4f, T1 %.4f)'%total(Q(66,10),Q(115,10),Q(47))); print('total with best constants: %.4f'%total(K2,K22,K3)[0]); assert total(Q(66,10),Q(115,10),Q(47))[0]<Q(136,10)
# (6.1) recheck: ||p||^2 <= const * S by moments r^j, using p1,p3,p4 of the text; test on the extreme rays is done numerically in own_random.py
