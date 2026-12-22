# Curated by Paata Ivanisvili
# constructor_A3.md (d = 8, SU(3)), evidence only.  Left sides: direct geometry in R^8 (fibre maxima and sections by root finding, quadrature on S^6, as in ratio_far.py); right sides: the one-dimensional formulas in
# z(eta) = xi^2 - 3 eta^2 along the boundary arc in the Weyl chamber, C_W = 2 pi^3 (from the volume of the unit ball).
#   (3.1) (P_K-A_K)(q);  (4.1) a_tt, a_{t eps};  Theorem 12: (P_K-A_K)''/(P_K-A_K) = 9;  a_{t eps}^2/|a_tt|/(P_K-A_K)(q) <= 4;  my remark: (P_K-M_K)''/(P_K-M_K) >= 5 at q.
# second part: closed 2D integrals for bodies without smoothness (hulls of one or two orbits): A_K(u_eps) from (2.1) on a polygon, exact second derivative of A_K and of P_K, and the same quotients.
import numpy as np
from math import pi
from numpy.polynomial.legendre import leggauss
from ratio_far import Class, TT
from bodies import Sphere, sph
CW=2*pi**3; n=7
class C8(Class):
    def __init__(s,cf): s.m=2; s.n=7; s.SP=Sphere(2,*cf); s.w=s.SP.w
    def fib(s,eps):
        t=pi/6+eps; ang=[0.4,1.0,1.7,2.5]; M=np.array([[np.cos(a)**3,np.cos(a)**2*np.sin(a),np.cos(a)*np.sin(a)**2,np.sin(a)**3] for a in ang]); return np.linalg.solve(M,np.array([s.SP.F(t,a)*np.ones_like(s.w) for a in ang]))
    def setup(s,c): s.R,s.R1=s.table(c)
    def rf(s,co,al):
        a0,a1,a2,a3=co; C,S=np.cos(al),np.sin(al); F=C*C*C*a0+C*C*S*a1+C*S*S*a2+S*S*S*a3; dF=-3*C*C*S*a0+(C*C*C-2*C*S*S)*a1+(2*C*C*S-S*S*S)*a2+3*S*S*C*a3; return np.interp(F,TT,s.R),np.interp(F,TT,s.R1)*dF,C,S
    def P(s,eps):
        co=s.fib(eps); al=np.full(s.w.size,pi/2); lo=np.full(s.w.size,.02); hi=np.full(s.w.size,pi-.02)
        for _ in range(45): r,d,C,S=s.rf(co,al); g=d*S+r*C; lo=np.where(g>0,al,lo); hi=np.where(g>0,hi,al); al=(lo+hi)/2
        r,_,C,S=s.rf(co,al); return sph(6)/n*(s.w*(r*S)**n).sum()
    def A(s,eps,t):
        co=s.fib(eps); al=np.full(s.w.size,pi/2-t)
        for _ in range(30): r,d,C,S=s.rf(co,al); al=al+np.clip(-(r*C-t)/(d*C-r*S),-.2,.2)
        r,_,C,S=s.rf(co,al); return sph(6)/n*(s.w*(r*S)**n).sum()
    def M(s,eps):
        t=0.0; d=.01
        for _ in range(6): f=[s.A(eps,t+k*d) for k in (-1,0,1)]; t+=np.clip(-(f[2]-f[0])/2/(f[2]-2*f[1]+f[0])*d,-.1,.1)
        return s.A(eps,t)
if __name__=='__main__':
    K=C8((22,16,16,12)); x,w=leggauss(400); th=pi/6*(1+x); w=pi/6*w; psi=th-pi/6
    for c in ([1,.03],[1,.08],[1,.04,.02],[1,.05,-.03,-.01],[1,-.02,.02,.015]):
        Po=np.polynomial.Polynomial(c); P1=Po.deriv(); P2=P1.deriv(); C3,S3=np.cos(3*th),np.sin(3*th); h=Po(C3); h1=-3*S3*P1(C3); h2=9*S3**2*P2(C3)-9*C3*P1(C3)
        xi=h*np.cos(psi)-h1*np.sin(psi); eta=h*np.sin(psi)+h1*np.cos(psi); de=(h+h2)*np.cos(psi)*w; z=xi**2-3*eta**2; half=-xi*np.tan(psi)+eta          # half = z'/2+4 eta = xi xi' + eta
        D=CW/16*(z**2*half**2*de).sum(); att=-CW*(z**2*de).sum(); ate=-2*CW*(z**2*eta*de).sum(); K.setup(c); e=.04
        p=[K.P(k*e) for k in (-1,0,1)]; a=[K.A(k*e,0) for k in (-1,0,1)]; m=[K.M(k*e) for k in (-1,0,1)]; d0=p[1]-a[1]; k=.03; tt=(K.A(0,k)-2*a[1]+K.A(0,-k))/k**2; te=(K.A(e,k)-K.A(e,-k)-K.A(-e,k)+K.A(-e,-k))/(4*e*k)
        dd=lambda v:(v[0]-2*v[1]+v[2])/e**2
        print('h=%s: (P-A)(q) direct %.7f formula %.7f | a_tt %.4f %.4f | a_te %.5f %.5f | (P-A)\'\'/(P-A) = %.3f | a_te^2/|a_tt|/(P-A) = %.4f | (P-M)\'\'/(P-M) = %.3f'%(c,d0,D,tt,att,te,ate,(dd(p)-dd(a))/d0,ate**2/abs(att)/D,(dd(p)-dd(m))/(p[1]-m[1])),flush=True)
