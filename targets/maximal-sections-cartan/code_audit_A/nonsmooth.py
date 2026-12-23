# Curated by Paata Ivanisvili
# (6.2) for bodies without smoothness, closed one-dimensional integrals (mpmath, 30 digits).  int f1 dS_K = (1/n) int rho^n (Delta+n) f1 should hold for every invariant convex body.
#  (A) K = {x : lambda_max(x) <= 1}: all outer normals lie in the focal set theta = 0, f1 = sqrt3/2 there, and all tangent planes have the distance sqrt(3/2) from 0:
#      int f1 dS_K = (sqrt3/2) d Vol(K)/sqrt(3/2),  rho = sqrt(3/2)/cos(theta).
#  (B) K = {lambda_max - lambda_min <= 1}: rho = 1/(sqrt2 cos(theta-pi/6)); normals u_{pi/6} (f1 = 1), distance 1/sqrt2, and the edges have no surface area:  int f1 dS_K = d Vol(K) sqrt2.
#  (C) wrong pairing as a control: the same with (Delta+n) f1 replaced by n f1.
from mpmath import mp, mpf, quad, sin, cos, sqrt, pi
mp.dps=30
for m in (1,2,4,8):
    n=3*m+1; d=n+1; I=lambda g: quad(lambda t: g(t)*sin(3*t)**m,[0,pi/6,pi/3])
    D=lambda t: 3*m*sin(2*t+pi/6)/sin(3*t)
    rA=lambda t: sqrt(mpf(3)/2)/cos(t); rB=lambda t: 1/(sqrt(2)*cos(t-pi/6))
    for nm,r,c in (('A',rA,(sqrt(3)/2)/sqrt(mpf(3)/2)),('B',rB,sqrt(2))):
        L=c*I(lambda t: r(t)**d); R=quad(lambda t: r(t)**n*3*m*sin(2*t+pi/6)*sin(3*t)**(m-1),[0,pi/6,pi/3])/n
        print('m=%d body %s: left %s right %s difference %s | control %s'%(m,nm,mp.nstr(L,15),mp.nstr(R,15),mp.nstr(L-R,3),mp.nstr(L-I(lambda t: r(t)**n*cos(t-pi/6)),3)))
