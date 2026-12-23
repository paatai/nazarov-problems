# Curated by Paata Ivanisvili
# Attack on Theorem 2 of constructor_A.md (evidence only, floating point): random invariant convex bodies, also far from the ball, m = 1, 2, 4, 8.
# h_K = polynomial in s = F(u).  P_K(u) = (1/2) int |<u,v>| s_K(v) dv and A_K(u) = (1/n) int_{C_u} rho_K^n are computed by direct quadrature on the sphere;
# no harmonic multiplier (2.1) and no closed form (E1)-(E3) is used.  l_m is applied through its definition on s^(2k) in exact rational arithmetic.
#   (a) (6.2): int f1 dS_K = (1/n) int rho^n (Delta+n) f1        (b) (6.4): l_m(P_K - A_K) = 0
import sys, numpy as np
from fractions import Fraction as Fr
from math import factorial, gamma, pi
from scipy.special import roots_jacobi, eval_gegenbauer
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def sph(k): return 2*pi**((k+1)/2)/gamma((k+1)/2)              # |S^k|
def poch(a,k):
    r=Fr(1)
    for i in range(k): r*=a+i
    return r
def ell_geg(m,i):                                              # l_m(C_{2i}^{(m/2)}) from the coefficients of s^{2k}
    L=Fr(m,2); t=Fr(0)
    for q in range(i+1):
        p=2*i-2*q; t+=(-1)**q*poch(L,2*i-q)*2**p/(factorial(q)*factorial(p))*poch(-L,p//2)/poch(Fr(1,2),p//2)
    return t
def jac(N,a,b):                                                # nodes on [0,1], weight x^(b-1)(1-x)^(a-1): Beta(b,a)
    x,w=roots_jacobi(N,a-1,b-1); return (1+x)/2,w/w.sum()
def dirs(t): return np.sqrt(2/3)*np.array([np.cos(t),np.cos(t-2*pi/3),np.cos(t+2*pi/3)])
class Sphere:                                                  # points of C_u: y e + sqrt(1-y^2) z, z off-diagonal, |z_12|^2 : |z_13|^2 : |z_23|^2 Dirichlet(m/2,m/2,m/2), real part R of the unit product
    def __init__(s,m,Ny,N2,N3,NR):
        y,wy=roots_jacobi(Ny,(3*m-2)/2,(3*m-2)/2); wy/=wy.sum(); a,wa=jac(N2,m,m/2); b,wb=jac(N3,m/2,m/2)
        if m==1: R,wR=np.array([-1.,1.]),np.array([.5,.5])
        else: R,wR=roots_jacobi(NR,(m-3)/2,(m-3)/2); wR=wR/wR.sum()
        Y,A,B,Q=np.meshgrid(y,a,b,R,indexing='ij'); s.w=np.einsum('i,j,k,l->ijkl',wy,wa,wb,wR).ravel(); s.y=Y.ravel(); A=A.ravel(); B=B.ravel(); Q=Q.ravel()
        r2=1-s.y**2; s.q=np.array([r2*A,r2*(1-A)*B,r2*(1-A)*(1-B)])/2; s.p=np.sqrt(s.q[0]*s.q[1]*s.q[2])*Q
    def F(s,tau,al):                                           # F(cos(al) u_tau + sin(al) w), w in C_u;  tr v^3 = sum d^3 + 3 sum (d_i+d_j)|x_ij|^2 + 6 Re(x12 x23 x31)
        u=dirs(tau); e=dirs(tau+pi/2); c,S=np.cos(al),np.sin(al); d=[c*u[i]+S*s.y*e[i] for i in range(3)]
        t=d[0]**3+d[1]**3+d[2]**3+3*S*S*((d[0]+d[1])*s.q[0]+(d[0]+d[2])*s.q[1]+(d[1]+d[2])*s.q[2])+6*S**3*s.p
        return np.sqrt(6)*t
xg,wg=leggauss(300); th=pi/6*(1+xg); wt=pi/6*wg
def body(m,deg,lo):
    while True:
        b=rng.normal(size=deg)*rng.uniform(0.02,0.25)/np.arange(1,deg+1)**1.5; c=np.concatenate([[1.0],b]); P=np.polynomial.Polynomial(c); P1=P.deriv(); P2=P1.deriv()
        h=lambda t:P(np.cos(3*t)); h1=lambda t:-3*np.sin(3*t)*P1(np.cos(3*t)); h2=lambda t:9*np.sin(3*t)**2*P2(np.cos(3*t))-9*np.cos(3*t)*P1(np.cos(3*t))
        r=[h(th)+h2(th)]+[h(th)+h1(th)/np.tan(th-k*pi/3) for k in range(3)]; mn=min(x.min() for x in r); mx=max(x.max() for x in r)
        if mn>lo and mn<lo+0.25: return c,h,h1,h2,r,mn,mx
def test(m,deg,lo,SP,NA,Ns):
    n=3*m+1; c,h,h1,h2,r,mn,mx=body(m,deg,lo); J=np.sin(3*th)**m; J=J*wt/(J*wt).sum(); sK=r[0]*(r[1]*r[2]*r[3])**m
    # s_K is a polynomial in s; rho as a function of the direction: solve for the normal angle at Chebyshev nodes
    D=160; z=np.cos(pi*(np.arange(D)+.5)/D); al=np.arccos(z)/3; lo_=np.zeros(D); hi_=np.full(D,pi/3)
    for _ in range(60):
        t=(lo_+hi_)/2; g=t+np.arctan2(h1(t),h(t))-al; lo_=np.where(g<0,t,lo_); hi_=np.where(g<0,hi_,t)
    t=(lo_+hi_)/2; Rn=Ch.chebfit(z,np.hypot(h(t),h1(t))**n,D-1); tz=np.arccos(z)/3; rz=[h(tz)+h2(tz)]+[h(tz)+h1(tz)/np.tan(tz-k*pi/3) for k in range(3)]
    Sc=Ch.chebfit(z,rz[0]*(rz[1]*rz[2]*rz[3])**m,D-1); Rn=Rn[:max(np.nonzero(abs(Rn)>1e-15*abs(Rn).max())[0])+1]; Sc=Sc[:max(np.nonzero(abs(Sc)>1e-15*abs(Sc).max())[0])+1]
    T=np.linspace(-1,1,2000001); tR=Ch.chebval(T,Rn); tS=Ch.chebval(T,Sc)           # tables; linear interpolation error about 1e-13 f''
    val_=lambda tab,x: np.interp(x,T,tab)
    f1=np.cos(th-pi/6); I1=(J*f1*sK).sum(); I2=(J*Ch.chebval(np.cos(3*th),Rn)*3*m*np.sin(2*th+pi/6)/np.sin(3*th)).sum()/n
    sv=np.cos(pi*(np.arange(Ns)+.5)/(2*Ns)); xa,wa=leggauss(NA); PK=[];AK=[]
    for s in sv:
        tau=np.arccos(s)/3; AK.append(sph(n-1)/n*(SP.w*val_(tR,SP.F(tau,pi/2))).sum()); q=0
        for a0 in (0,pi/2):
            for x,w in zip(a0+pi/4*(1+xa),pi/4*wa): q+=w*abs(np.cos(x))*np.sin(x)**(n-1)*(SP.w*val_(tS,SP.F(tau,x))).sum()
        PK.append(sph(n-1)/2*q)
    PK=np.array(PK);AK=np.array(AK); L=m/2; B=np.array([eval_gegenbauer(2*i,L,sv) for i in range(Ns)]).T; nr=abs(B).max(0); co=np.linalg.solve(B/nr,PK-AK)/nr
    el=np.array([float(ell_geg(m,i)) for i in range(Ns)]); val=(el*co).sum(); scale=abs(el*co).sum()
    print('m=%d deg %d, radii of curvature %.2f..%.2f | (6.2): %.12f %.12f | P_K-A_K in [%.4f,%.4f], l_m(P_K-A_K) = %.1e (sum of |terms| %.2f, last terms %.0e)'%(m,deg,mn,mx,I1,I2,(PK-AK).min(),(PK-AK).max(),val,scale,abs(el*co)[-2:].max()),flush=True)
if __name__=='__main__':
    cfg={1:((34,26,26,2),26,20),2:((26,18,18,10),22,16),4:((24,16,16,10),22,14),8:((22,14,14,9),26,13)}
    for m in [int(x) for x in sys.argv[2].split(',')]:
        a,NA,Ns=cfg[m]; SP=Sphere(m,*a)
        for deg,lo in ((3,0.5),(4,0.3),(5,0.4),(6,0.15)): test(m,deg,lo,SP,NA,Ns)
